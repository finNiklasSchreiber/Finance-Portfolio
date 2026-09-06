import os
import requests

"""Collecting the Data that is needed for the program"""
from financial_data import(
    SECProvider,
    load_financial_data,
    get_historical_data,
    get_cik_from_ticker
)
#Uncomment this if you want the output to be displayed in the console as well
from charting import plot_revenue, plot_balance_sheet
from calculations import(
    calculate_historical_numbers,
    calculate_growth
)
from report import(
    create_report
)

"""Stock Ticker Assignment"""
#Asks for input, resolves the ticker through SEC, and gets the company name from SEC data
while True:
    ticker = input("Enter ticker to analyze: ").upper()

    try:
        dataprovider = SECProvider(
            get_cik_from_ticker(ticker)
        )
        company_name = dataprovider.data["entityName"]
        break

    except ValueError:
        print(
            f"Couldn't find an SEC filing for ticker '{ticker}'. "
            "Please enter ticker again."
        )

    except requests.exceptions.RequestException as error:
        print(
            f"Couldn't reach the SEC servers right now ({error}). "
            "Please check your internet connection and try again."
        )

while True:
    print("\nSelect analysis period:")
    print("[1] Annual")
    print("[2] Quarterly")

    choice = input("Enter Choice: ").strip().lower()

    if choice in("1", "annual"):
        period = "annual"
        break
    elif choice in("2", "quarterly"):
        period = "quarterly"
        break
    else:
        print("Invalid Choice. Please try again.")


"""Financial Data"""
financials = load_financial_data(
    dataprovider,
    period=period
)

"""Historical Data"""
revenue = get_historical_data(
        dataprovider,
        "Total Revenue",
        period= period
    )
total_assets_history = get_historical_data(
    dataprovider,
    "Total Assets",
    period=period
)

total_liabilities_history = get_historical_data(
    dataprovider,
    "Total Liabilities",
    period=period
)

total_equity_history = get_historical_data(
    dataprovider,
    "Total Equity",
    period=period
)

"""Historical Revenue Growth"""
historical_growth = calculate_historical_numbers(
    revenue,
    calculate_growth
)

"""Making sure output folders exist"""
os.makedirs("output", exist_ok=True)
os.makedirs(
    os.path.join("output", "contents"),
    exist_ok=True
)

"""Revenue Chart"""
chart_path = os.path.join(
    "output",
    "contents",
    f"{ticker}_{period}_revenue.png"
)

plot_revenue(
    revenue,
    period=period,
    save_path=chart_path
)

"""Balance Sheet Chart"""
balance_sheet_chart_path = os.path.join(
    "output",
    "contents",
    f"{ticker}_{period}_balance_sheet.png"
)

plot_balance_sheet(
    total_assets_history,
    total_liabilities_history,
    total_equity_history,
    period=period,
    save_path=balance_sheet_chart_path
)

"""Creating output"""
report_path = create_report(
    company_name,
    ticker,
    period,
    financials,
    revenue,
    historical_growth,
    chart_path,
    balance_sheet_chart_path
)

print(f"\nReport generated for {company_name} ({ticker}, {period}) in {report_path}.")