import pandas as pd

#Filtering for Duration data
def filter_entries(entries, period="annual"):
    """
    Filters raw SEC XBRL entries to the requested reporting period.
    """

    filtered = []

    for entry in entries:
        start = entry.get("start")
        end = entry.get("end")

        if start is None or end is None:
            continue

        if period == "annual":

            if entry.get("form") != "10-K":
                continue

            if entry.get("fp") != "FY":
                continue

            duration_days = (
                pd.Timestamp(end) - pd.Timestamp(start)
            ).days

            if not 300 <= duration_days <= 400:
                continue

        elif period == "quarterly":

            # Synthetic Q4 entries are already normalized.
            if entry.get("synthetic"):
                pass

            # Some companies provide a directly reported Q4
            # in the 10-K with a Q4 frame.
            elif (
                entry.get("form") == "10-K"
                and entry.get("frame", "").endswith("Q4")
            ):
                pass

            # Normal standalone Q1-Q3 entries.
            elif entry.get("form") == "10-Q":

                if "frame" not in entry:
                    continue

            else:
                continue

            duration_days = (
                pd.Timestamp(end) - pd.Timestamp(start)
            ).days

            if not 70 <= duration_days <= 100:
                continue

        else:
            raise ValueError(
                "Period must be 'annual' or 'quarterly'"
            )

        filtered.append(entry)

    return filtered

def synthesize_q4_entries(entries):
    """
    SEC filers don't submit a standalone 10-Q for Q4.

    If a directly reported Q4 value exists, it is used instead.

    Otherwise Q4 is reconstructed as:

        Q4 = Annual value - Q1-Q3 YTD value

    Synthetic entries are marked with 'synthetic': True.
    """

    annual_by_fy = {}
    ytd_by_fy = {}
    existing_q4 = set()

    for entry in entries:

        if (
            "start" not in entry
            or "end" not in entry
            or "val" not in entry
        ):
            continue

        # Check whether SEC already provides a standalone Q4.
        if (
            entry.get("frame", "").endswith("Q4")
            and entry.get("form") == "10-K"
        ):
            existing_q4.add(entry["end"])

        # Annual values
        if (
            entry.get("form") == "10-K"
            and entry.get("fp") == "FY"
        ):
            start = entry["start"]
            end = entry["end"]

            duration_days = (
                pd.Timestamp(end) - pd.Timestamp(start)
            ).days

            if 300 <= duration_days <= 400:
                fy = end[:4]
                annual_by_fy[fy] = entry

        # Q3 YTD values
        elif (
            entry.get("form") == "10-Q"
            and entry.get("fp") == "Q3"
            and "frame" not in entry
        ):
            start = entry["start"]
            end = entry["end"]

            duration_days = (
                pd.Timestamp(end) - pd.Timestamp(start)
            ).days

            # Genuine 9-month YTD period.
            if not 250 <= duration_days <= 290:
                continue

            fy = end[:4]

            # Keep the matching fiscal-year YTD value.
            ytd_by_fy[fy] = entry

    synthetic = []

    for fy, annual_entry in annual_by_fy.items():

        # Don't synthesize Q4 if SEC already reported it directly.
        if annual_entry["end"] in existing_q4:
            continue

        ytd_entry = ytd_by_fy.get(fy)

        if ytd_entry is None:
            continue

        synthetic.append({
            "start": f"{fy}-10-01",
            "end": annual_entry["end"],
            "val": (
                annual_entry["val"]
                - ytd_entry["val"]
            ),
            "form": annual_entry.get("form"),
            "fp": "Q4",
            "fy": annual_entry.get("fy"),
            "accn": annual_entry.get("accn"),
            "filed": annual_entry.get("filed"),
            "synthetic": True,
        })

    return synthetic

def normalize_historical_data(entries, period="annual"):
    """
    Converts filtered SEC entries into a pandas Series
    indexed by reporting period end date.
    """

    data = {}

    for entry in filter_entries(entries, period):

        if "end" in entry and "val" in entry:
            data[pd.Timestamp(entry["end"])] = entry["val"]

    return pd.Series(data).sort_index()


#For Balance Sheet instant data
def filter_instant_entries(entries, period="annual"):
    """
    Filters raw SEC XBRL 'instant' facts (balance sheet items - a
    point-in-time value with only an 'end' date, no 'start') to the
    requested period.

    Unlike duration facts, there's no Q4-synthesis problem here: the
    10-K itself already reports the fiscal-year-end balance directly,
    so no reconstruction from annual - 9M YTD is needed.
    """
    filtered = []

    for entry in entries:
        if entry.get("end") is None:
            continue

        if period == "annual":
            if entry.get("form") != "10-K":
                continue
            if entry.get("fp") != "FY":
                continue

        elif period == "quarterly":
            if entry.get("form") != "10-Q":
                continue
            if "frame" not in entry:
                continue

        else:
            raise ValueError("Period must be 'annual' or 'quarterly'")

        filtered.append(entry)

    return filtered

def normalize_instant_data(entries, period="annual"):
    data = {}

    for entry in filter_instant_entries(entries, period):
        if "end" in entry and "val" in entry:
            data[pd.Timestamp(entry["end"])] = entry["val"]

    return pd.Series(data).sort_index()