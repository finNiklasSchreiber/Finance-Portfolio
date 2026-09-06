import os
from models import FinancialMetric
from models import FinancialData
from dotenv import load_dotenv
from data_normalization import (
    normalize_historical_data,
    filter_entries,
    synthesize_q4_entries,
    normalize_instant_data,
    filter_instant_entries,
)
from calculations import calculate_free_cash_flow
import requests

load_dotenv()

SEC_EMAIL = os.getenv("SEC_EMAIL")

if not SEC_EMAIL:
    raise ValueError(
        "SEC_EMAIL is not set. Please add it to your .env file."
    )

class FinancialDataProvider:
    def get_financial_statement(self, statement_type, period):
        raise NotImplementedError

# Tags that map directly to a single SEC us-gaap XBRL concept.
SEC_TAG_MAP = {
    "Total Revenue": [
    "RevenueFromContractWithCustomerExcludingAssessedTax",
    "Revenues",
    ],
    "Gross Profit": "GrossProfit",
    "Operating Income": "OperatingIncomeLoss",
    "Net Income": "NetIncomeLoss",
    "Operating Cash Flow": "NetCashProvidedByUsedInOperatingActivities",
    "Cost of Revenue": [
    "CostOfGoodsAndServicesSold",
    "CostOfRevenue",
    "CostOfGoodsSold",
    "CostOfServices",
    "CostOfGoodsAndServiceExcludingDepreciationDepletionAndAmortization",
    ],
    "Proceeds From Property and Equipment": "ProceedsFromSaleOfPropertyPlantAndEquipment",
    "Capital Expenditures": [
    "PaymentsToAcquireProductiveAssets",
    "PaymentsToAcquirePropertyPlantAndEquipment",
    ],
}


# Balance sheet metrics
BALANCE_SHEET_TAG_MAP = {
    "Cash and Cash Equivalents": "CashAndCashEquivalentsAtCarryingValue",
    "Total Assets": "Assets",
    "Total Liabilities": "Liabilities",
    "Total Equity": "StockholdersEquity",
    "Current Assets": "AssetsCurrent",
    "Current Liabilities": "LiabilitiesCurrent",
    "Working Capital": None,
}

INSTANT_METRICS = set(BALANCE_SHEET_TAG_MAP.keys())

def _combine_entries(entries_a, entries_b, op):
    """
    Combines two lists of raw SEC XBRL entries into one by matching
    entries with the same 'end' date and form, applying op(val_a, val_b).

    Used to derive metrics that SEC does not tag directly, e.g.
    Free Cash Flow = Operating Cash Flow - Capital Expenditures.
    """
    by_key_b = {}
    for entry in entries_b:
        if "end" in entry and "val" in entry:
            key = (entry["end"], entry.get("form"))
            by_key_b[key] = entry["val"]

    combined = []
    for entry in entries_a:
        if "end" not in entry or "val" not in entry:
            continue

        key = (entry["end"], entry.get("form"))

        if key not in by_key_b:
            continue

        combined_entry = dict(entry)
        combined_entry["val"] = op(entry["val"], by_key_b[key])
        combined.append(combined_entry)

    return combined

class SECProvider(FinancialDataProvider):
    def __init__(self, cik):
        self.cik = str(cik).zfill(10)
        self.url = (
            f"https://data.sec.gov/api/xbrl/companyfacts/"
            f"CIK{self.cik}.json"
        )

        # Input own email for testing purposes - need to ask user beforehand to fill it in
        headers = {
            "User-Agent": f"Indicator research project {SEC_EMAIL}"
        }

        response = requests.get(self.url, headers=headers)
        response.raise_for_status()

        self.data = response.json()

    def _get_raw_entries(self, tag):
        """
        Returns the raw list of SEC XBRL entries for a given us-gaap tag,
        or None if this company does not report that tag at all.
        """
        try:
            fact = self.data["facts"]["us-gaap"][tag]
        except KeyError:
            return None

        unit = next(iter(fact["units"]))
        return fact["units"][unit]

    def _latest_annual_end(self, entries):
        """
        Returns the most recent fiscal-year-end ('end' date) among
        entries with fp == 'FY', or None if there are no annual entries.

        Used to check whether a directly-tagged metric (like the
        'GrossProfit' tag) is still current, or whether the company
        stopped reporting it and older values would silently be used.
        """
        if not entries:
            return None

        fy_ends = [
            entry["end"] for entry in entries
            if entry.get("fp") == "FY" and "end" in entry
        ]

        return max(fy_ends) if fy_ends else None

    def get_entries_for_metric(self, metric):
        """
        Returns the raw (unfiltered) SEC XBRL entries for a metric.

        Handles three cases:
        - Direct tag lookup via SEC_TAG_MAP or BALANCE_SHEET_TAG_MAP
          (most metrics).
        - Gross Profit: uses the 'GrossProfit' tag only if it's at least
          as current as Total Revenue. Some companies (e.g. Amazon)
          reported 'GrossProfit' for a few early years and then stopped,
          which would otherwise silently return stale data. Falls back
          to Revenue - Cost of Revenue when the direct tag is missing
          or outdated.
        - Free Cash Flow: always derived as
          Operating Cash Flow - Capital Expenditures, since SEC has no
          single tag for it.
        """
        if metric == "Gross Profit":
            direct_entries = self._get_raw_entries("GrossProfit")
            revenue_entries = self.get_entries_for_metric("Total Revenue")
            cost_entries = self.get_entries_for_metric("Cost of Revenue")

            calculated_entries = None
            if cost_entries is not None:
                calculated_entries = _combine_entries(
                    revenue_entries,
                    cost_entries,
                    lambda revenue, cost: revenue - cost
                )

            direct_latest = self._latest_annual_end(direct_entries)
            revenue_latest = self._latest_annual_end(revenue_entries)

            if direct_entries is not None and direct_latest == revenue_latest:
                return direct_entries

            if calculated_entries is not None:
                return calculated_entries

            if direct_entries is not None:
                return direct_entries

            raise ValueError(
                "Could not determine Gross Profit: 'GrossProfit' tag is "
                "missing or outdated, and Cost of Revenue is not "
                "available for this company."
            )

        if metric == "Free Cash Flow":
            ocf_entries = self.get_entries_for_metric("Operating Cash Flow")
            capex_entries = self.get_entries_for_metric("Capital Expenditures")

            return _combine_entries(
                ocf_entries,
                capex_entries,
                lambda ocf, capex: ocf - capex
            )

        if metric == "Working Capital":
            current_assets_entries = self.get_entries_for_metric("Current Assets")
            current_liabilities_entries = self.get_entries_for_metric("Current Liabilities")

            return _combine_entries(
                current_assets_entries,
                current_liabilities_entries,
                lambda assets, liabilities: assets - liabilities
            )

        if metric == "Total Liabilities":
            direct_entries = self._get_raw_entries("Liabilities")

            if direct_entries is not None:
                return direct_entries

            assets_entries = self.get_entries_for_metric("Total Assets")
            equity_entries = self.get_entries_for_metric("Total Equity")

            calculated_entries = _combine_entries(
                assets_entries,
                equity_entries,
                lambda assets, equity: assets - equity
            )

            if not calculated_entries:
                raise ValueError(
                    "Could not determine Total Liabilities: 'Liabilities' "
                    "tag is missing, and Total Assets - Total Equity "
                    "could not be computed for this company."
                )

            return calculated_entries

        tag_candidates = SEC_TAG_MAP.get(metric)

        if tag_candidates is None:
            tag_candidates = BALANCE_SHEET_TAG_MAP.get(metric)

        if tag_candidates is None:
            raise ValueError(f"No SEC tag mapped for '{metric}'")

        # Some entries in the maps above are a single tag name (str),
        # others are a list of candidate tags to try in order - normalize
        # to a list either way.
        if isinstance(tag_candidates, str):
            tag_candidates = [tag_candidates]

        for tag in tag_candidates:
            entries = self._get_raw_entries(tag)
            if entries is not None:
                return entries

        raise ValueError(
            f"'{metric}' is not reported by this company under any of "
            f"the known SEC tags: {tag_candidates}"
        )

    def get_historical_data(self, metric, period="annual"):
        entries = self.get_entries_for_metric(metric)

        if metric in INSTANT_METRICS:
            # Instant facts (balance sheet items) never go through
            # Q4 synthesis - every 10-K/10-Q already reports the
            # balance directly as of its own period end.
            return normalize_instant_data(entries, period)

        if period == "quarterly":
            entries = list(entries) + synthesize_q4_entries(entries)

        return normalize_historical_data(
            entries,
            period
        )

    def get_financial_value(self, metric, period="annual"):
        entries = self.get_entries_for_metric(metric)

        if metric in INSTANT_METRICS:
            # Instant facts (balance sheet items) never go through
            # Q4 synthesis - see get_historical_data() above.
            filtered = filter_instant_entries(entries, period)
        else:
            if period == "quarterly":
                entries = list(entries) + synthesize_q4_entries(entries)

            filtered = filter_entries(entries, period)

        # Deduplicate by 'end' date - SEC XBRL data repeats the same fact
        # across multiple filings (e.g. a prior-year comparison value),
        # so without this, sorting + taking the last two entries can
        # accidentally return the same period twice.
        by_end = {}
        for entry in filtered:
            if "end" in entry and "val" in entry:
                by_end[entry["end"]] = entry["val"]

        sorted_ends = sorted(by_end.keys())

        if len(sorted_ends) < 2:
            raise ValueError(
                f"Not enough historical data points for '{metric}' "
                f"({period}) to determine current and previous values."
            )

        current = by_end[sorted_ends[-1]]
        previous = by_end[sorted_ends[-2]]

        return FinancialMetric(current, previous)

_CIK_CACHE = None

def get_cik_from_ticker(ticker):
    """
    Resolves a stock ticker to the SEC CIK required by SECProvider.

    Downloads and caches SEC's ticker-to-CIK mapping on first use.
    Raises ValueError if the ticker isn't a US SEC filer.
    """
    global _CIK_CACHE

    if _CIK_CACHE is None:
        headers = {
            "User-Agent": f"Indicator research project {SEC_EMAIL}"
        }

        response = requests.get(
            "https://www.sec.gov/files/company_tickers.json",
            headers=headers
        )
        response.raise_for_status()

        _CIK_CACHE = {
            entry["ticker"].upper(): entry["cik_str"]
            for entry in response.json().values()
        }

    cik = _CIK_CACHE.get(ticker.upper())

    if cik is None:
        raise ValueError(
            f"No SEC CIK found for ticker '{ticker}'. This company may "
            f"not be a U.S. SEC filer, so SECProvider cannot be used "
            f"for it."
        )

    return cik

# Gets historical data from the selected provider
def get_historical_data(dataprovider, metric, period="annual"):
    return dataprovider.get_historical_data(
        metric,
        period
    )

# Gets financial Data from the stock
def load_financial_data(dataprovider, period="annual"):
    financials = FinancialData()

    financials.revenue = get_financial_value(
        dataprovider,
        "Total Revenue",
        period=period
    )

    financials.gross_profit = try_get_financial_value(
        dataprovider,
        "Gross Profit",
        period=period
    )

    financials.operating_income = try_get_financial_value(
        dataprovider,
        "Operating Income",
        period=period
    )

    financials.net_income = try_get_financial_value(
        dataprovider,
        "Net Income",
        period=period
    )

    financials.operating_cash_flow = try_get_financial_value(
        dataprovider,
        "Operating Cash Flow",
        period=period
    )

    financials.capital_expenditures = try_get_financial_value(
        dataprovider,
        "Capital Expenditures",
        period=period
    )

    financials.free_cash_flow = calculate_free_cash_flow(financials)

    financials.cash_and_cash_equivalents = try_get_financial_value(
        dataprovider,
        "Cash and Cash Equivalents",
        period=period
    )

    financials.total_assets = try_get_financial_value(
        dataprovider,
        "Total Assets",
        period=period
    )

    financials.total_liabilities = try_get_financial_value(
        dataprovider,
        "Total Liabilities",
        period=period
    )

    financials.total_equity = try_get_financial_value(
        dataprovider,
        "Total Equity",
        period=period
    )

    financials.current_assets = try_get_financial_value(
        dataprovider,
        "Current Assets",
        period=period
    )

    financials.current_liabilities = try_get_financial_value(
        dataprovider,
        "Current Liabilities",
        period=period
    )

    financials.working_capital = try_get_financial_value(
        dataprovider,
        "Working Capital",
        period=period
    )

    return financials

#Failsave to generate report
def try_get_financial_value(dataprovider, metric, period="annual"):
    """
    Like get_financial_value(), but returns None instead of raising
    when the metric genuinely can't be determined for this company
    (missing tag, or not enough historical data points) - so one
    unavailable metric doesn't crash the whole report.
    """
    try:
        return get_financial_value(dataprovider, metric, period)
    except ValueError:
        return None

# Gets financial data from the selected provider
def get_financial_value(dataprovider, metric, period="annual"):
    return dataprovider.get_financial_value(
        metric,
        period
    )