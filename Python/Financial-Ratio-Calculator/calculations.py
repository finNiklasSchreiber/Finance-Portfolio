import pandas as pd
from models import FinancialMetric

#Calculation formula for margins
def calculate_margin(numerator, denominator):
    if numerator is None or denominator is None:
        return None
    return (numerator / denominator) * 100
#Calculation formula for growth
def calculate_growth(current, previous):
    if current is None or previous is None:
        return None
    return ((current - previous) / previous) * 100
#Growth Calculations
def calculate_revenue_growth(financials):

    return calculate_growth(
        financials.revenue.current,
        financials.revenue.previous
    )
def calculate_fcf_growth(financials):
    if financials.free_cash_flow is None:
        return None
    return calculate_growth(
        financials.free_cash_flow.current,
        financials.free_cash_flow.previous
    )
# Free Cash Flow Calculation
def calculate_free_cash_flow(financials):
    if financials.operating_cash_flow is None or financials.capital_expenditures is None:
        return None

    current = (
        financials.operating_cash_flow.current
        - financials.capital_expenditures.current
    )

    previous = (
        financials.operating_cash_flow.previous
        - financials.capital_expenditures.previous
    )

    return FinancialMetric(current, previous)

def calculate_historical_numbers(values, calculation_function):

    results = []

    for i in range (1, len(values)):
        current = values.iloc[i]
        previous = values.iloc[i - 1]

        result = calculation_function(
            current,
            previous
        )
        results.append(result)
    return pd.Series(
        results,
        index = values.index[1:]
    )

#Margin Calculations
def calculate_gross_margin(financials):
    if financials.gross_profit is None:
        return None
    return calculate_margin(
        financials.gross_profit.current,
        financials.revenue.current
    )
def calculate_operating_margin(financials):
    if financials.operating_income is None:
        return None
    return calculate_margin(
        financials.operating_income.current,
        financials.revenue.current
    )
def calculate_net_margin(financials):
    if financials.net_income is None:
        return None
    return calculate_margin(
        financials.net_income.current,
        financials.revenue.current
    )
def calculate_fcf_margin(financials):
    if financials.free_cash_flow is None:
        return None
    return calculate_margin(
        financials.free_cash_flow.current,
        financials.revenue.current
    )