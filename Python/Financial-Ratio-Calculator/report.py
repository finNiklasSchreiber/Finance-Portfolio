import os
import subprocess

from calculations import (
    calculate_growth,
    calculate_margin
)

#Making table for a better structure for the report
def create_revenue_table(revenue, period):

    rows = ""

    for date, value in revenue.items():

        if period == "quarterly":
            label = f"Q{date.quarter} {date.year}"
        else:
            label = str(date.year)

        rows += f"""
        <tr>
            <td>{label}</td>
            <td class="numeric">${value / 1_000_000_000:.2f}B</td>
        </tr>
        """

    return rows

def create_growth_table(historical_growth, period):

    rows = ""

    for date, growth in historical_growth.items():

        if period == "quarterly":
            label = f"Q{date.quarter} {date.year}"
        else:
            label = str(date.year)

        rows += f"""
        <tr>
            <td>{label}</td>
            <td class="numeric">
                <span class="growth-{'positive' if growth > 0 else 'negative' if growth < 0 else ''}">
                    {growth:.2f}%
                </span>
            </td>
        </tr>
        """

    return rows

def format_metric(value):
    if value is None:
        return "N/A"
    return f"${value / 1_000_000_000:.2f}B"

def format_percent(value):
    if value is None:
        return "N/A"
    return f"{value:.2f}%"

def growth_class(value):
    if value is None:
        return ""
    if value > 0:
        return "positive"
    if value < 0:
        return "negative"
    return ""

def calculate_report_metrics(financials):
    # Current values
    revenue_current = financials.revenue.current
    gross_profit_current = financials.gross_profit.current if financials.gross_profit is not None else None
    operating_income_current = financials.operating_income.current if financials.operating_income is not None else None
    net_income_current = financials.net_income.current if financials.net_income is not None else None
    fcf_current = financials.free_cash_flow.current if financials.free_cash_flow is not None else None

    # Current growth
    revenue_growth = calculate_growth(
        financials.revenue.current,
        financials.revenue.previous
    )

    fcf_growth = (
        calculate_growth(
            financials.free_cash_flow.current,
            financials.free_cash_flow.previous
        )
        if financials.free_cash_flow is not None
        else None
    )

    # Current margins
    gross_margin = (
        calculate_margin(
            financials.gross_profit.current,
            financials.revenue.current
        )
        if financials.gross_profit is not None
        else None
    )

    operating_margin = (
        calculate_margin(
            financials.operating_income.current,
            financials.revenue.current
        )
        if financials.operating_income is not None
        else None
    )

    net_margin = (
        calculate_margin(
            financials.net_income.current,
            financials.revenue.current
        )
        if financials.net_income is not None
        else None
    )

    fcf_margin = (
        calculate_margin(
            financials.free_cash_flow.current,
            financials.revenue.current
        )
        if financials.free_cash_flow is not None
        else None
    )
    #Balance Sheet metrics
    return {
        "revenue_current": revenue_current,
        "gross_profit_current": gross_profit_current,
        "operating_income_current": operating_income_current,
        "net_income_current": net_income_current,
        "fcf_current": fcf_current,
        "revenue_growth": revenue_growth,
        "fcf_growth": fcf_growth,
        "gross_margin": gross_margin,
        "operating_margin": operating_margin,
        "net_margin": net_margin,
        "fcf_margin": fcf_margin,
        "cash_current": financials.cash_and_cash_equivalents.current if financials.cash_and_cash_equivalents is not None else None,
        "total_assets_current": financials.total_assets.current if financials.total_assets is not None else None,
        "total_liabilities_current": financials.total_liabilities.current if financials.total_liabilities is not None else None,
        "total_equity_current": financials.total_equity.current if financials.total_equity is not None else None,
        "current_assets_current": financials.current_assets.current if financials.current_assets is not None else None,
        "current_liabilities_current": financials.current_liabilities.current if financials.current_liabilities is not None else None,
        "working_capital_current": financials.working_capital.current if financials.working_capital is not None else None,
    }

#Actual HTML report Structure
def create_report_html(
    company_name,
    ticker,
    period,
    metrics,
    revenue_table,
    growth_table,
    chart_filename,
    balance_sheet_chart_filename
):
    revenue_current = metrics["revenue_current"]
    gross_profit_current = metrics["gross_profit_current"]
    operating_income_current = metrics["operating_income_current"]
    net_income_current = metrics["net_income_current"]
    fcf_current = metrics["fcf_current"]

    revenue_growth = metrics["revenue_growth"]
    fcf_growth = metrics["fcf_growth"]

    gross_margin = metrics["gross_margin"]
    operating_margin = metrics["operating_margin"]
    net_margin = metrics["net_margin"]
    fcf_margin = metrics["fcf_margin"]

    # HTML
    report = f"""
    <!DOCTYPE html>

    <html>

    <head>
        <meta charset="UTF-8">
        <title>Indicator - {ticker}</title>

        <style>

            body {{
                font-family: Arial, sans-serif;
                max-width: 1000px;
                margin: 40px auto;
                padding: 0 30px;
            }}

            h1 {{
                margin-bottom: 5px;
                font-size: 32px;
                letter-spacing: 1px;
                color: #1f4e79;
            }}

            .report-subtitle{{
                color: #555;
                font-size: 18px;
                margin-top: 0;
                margin-bottom: 30px;
            }}

            .company-name{{
                font-size: 24px;
                font-weight: bold;
                margin-bottom: 5px;
            }}

            .report-meta{{
                color: #666;
                font-size: 14px;
                padding-bottom: 20px;
                border-bottom: 1px solid #ccc;
            }}

            h2 {{
                margin-top: 45px;
                margin-bottom: 18px;
                font-size: 22px;
                border-left: 4px solid #1f4e79;
                padding-left: 10px;
            }}

            table {{
                width: 100%;
                border-collapse: collapse;
            }}

            th,
            td {{
                padding: 9px;
                text-align: left;
                border-bottom: 1px solid #ddd;
            }}

            th {{
                font-weight: bold;
                text-align: left;
                border-bottom: 2px solid #333;
            }}

            .numeric {{
                text-align: right;
            }}
            
            .report-chart{{
                width: 100%;
                height: auto;
                display: block;
                margin-top: 15px;
            }}

            .growth-positive {{
                color: #2e7d32;
            }}

            .growth-negative {{
                 color: #c62828;
            }}

        </style>
    </head>

    <body>

        <header class="report-header">

            <h1>INDICATOR</h1>

            <p class="report-subtitle">
            Financial Analysis Report
            </p>

            <div class="company-name">
            {company_name}
            </div>

            <div class="report-meta">
            {ticker} · {period.title()} Analysis
            </div>
        </header>


        <h2>Financial Overview</h2>

        <table>

            <tr>
                <th>Metric</th>
                <th class="numeric">Value</th>
            </tr>

            <tr>
                <td>Revenue</td>
                <td class="numeric">{format_metric(revenue_current)}</td>
            </tr>

            <tr>
                <td>Gross Profit</td>
                <td class="numeric">{format_metric(gross_profit_current)}</td>
            </tr>

            <tr>
                <td>Operating Income</td>
                <td class="numeric">{format_metric(operating_income_current)}</td>
            </tr>

            <tr>
                <td>Net Income</td>
                <td class="numeric">{format_metric(net_income_current)}</td>
            </tr>

            <tr>
                <td>Free Cash Flow</td>
                <td class="numeric">{format_metric(fcf_current)}</td>
            </tr>

        </table>


        <h2>Performance</h2>

        <table>

            <tr>
                <th>Metric</th>
                <th class="numeric">Value</th>
            </tr>

            <tr>
                <td>Revenue Growth</td>
                <td class="numeric">
                    <span class="growth-{growth_class(revenue_growth)}">
                        {format_percent(revenue_growth)}
                    </span>
                </td>
            </tr>

            <tr>
                <td>FCF Growth</td>
                <td class="numeric">
                    <span class="growth-{growth_class(fcf_growth)}">
                        {format_percent(fcf_growth)}
                    </span>
                </td>
            </tr>

            <tr>
                <td>Gross Margin</td>
                <td class="numeric">{format_percent(gross_margin)}</td>
            </tr>

            <tr>
                <td>Operating Margin</td>
                <td class="numeric">{format_percent(operating_margin)}</td>
            </tr>

            <tr>
                <td>Net Margin</td>
                <td class="numeric">{format_percent(net_margin)}</td>
            </tr>

            <tr>
                <td>FCF Margin</td>
                <td class="numeric">{format_percent(fcf_margin)}</td>
            </tr>

        </table>
        
        <h2>Balance Sheet</h2>

        <table>
            <tr>
                 <th>Metric</th>
                 <th class="numeric">Value</th>
             </tr>
            <tr>
                <td>Cash and Cash Equivalents</td>
                <td class="numeric">{format_metric(metrics["cash_current"])}</td>
            </tr>
            <tr>
             <td>Current Assets</td>
             <td class="numeric">{format_metric(metrics["current_assets_current"])}</td>
            </tr>
            <tr>
              <td>Current Liabilities</td>
                <td class="numeric">{format_metric(metrics["current_liabilities_current"])}</td>
            </tr>
            <tr>
                <td>Working Capital</td>
                <td class="numeric">{format_metric(metrics["working_capital_current"])}</td>
            </tr>
            <tr>
                <td>Total Assets</td>
                <td class="numeric">{format_metric(metrics["total_assets_current"])}</td>
            </tr>
            <tr>
                <td>Total Liabilities</td>
                <td class="numeric">{format_metric(metrics["total_liabilities_current"])}</td>
            </tr>
            <tr>
                <td>Total Equity</td>
                <td class="numeric">{format_metric(metrics["total_equity_current"])}</td>
            </tr>
        </table>
        
        <h2>Balance Sheet Development</h2>

            <img
                src="{balance_sheet_chart_filename}"
                alt="Balance Sheet Development"
                class="report-chart"
            >
            
        <h2>Revenue Development</h2>

        <img
            src="{chart_filename}"
            alt="Revenue Development"
            class="report-chart"
        >


        <h2>Historical Revenue</h2>

        <table>

            <tr>
                <th>Period</th>
                <th class="numeric">Revenue</th>
            </tr>

            {revenue_table}

        </table>


        <h2>Historical Revenue Growth</h2>

        <table>

            <tr>
                <th>Period</th>
                <th class="numeric">Revenue Growth</th>
            </tr>

            {growth_table}

        </table>


    </body>

    </html>
    """

    return report


def create_report(
        company_name,
        ticker,
        period,
        financials,
        revenue,
        historical_growth,
        chart_path,
        balance_sheet_chart_path
):

    chart_filename = os.path.basename(chart_path)
    balance_sheet_chart_filename = os.path.basename(
        balance_sheet_chart_path
    )

    metrics = calculate_report_metrics(financials)

    revenue_table = create_revenue_table(
        revenue,
        period
    )

    growth_table = create_growth_table(
        historical_growth,
        period
    )

    report = create_report_html(
        company_name,
        ticker,
        period,
        metrics,
        revenue_table,
        growth_table,
        chart_filename,
        balance_sheet_chart_filename
    )

    # Making sure folder exists
    output_folder = os.path.join(
        "output",
        "contents"
    )
    os.makedirs(output_folder, exist_ok=True)

    file_path = os.path.join(
        output_folder,
        f"{ticker}_{period}_report.html"
    )

    with open(
            file_path,
            "w",
            encoding="utf-8"
    ) as file:
        file.write(report)

    pdf_path = os.path.join(
        "output",
        f"{ticker}_{period}_report.pdf"
    )

    weasyprint_path = os.path.join(
        os.path.dirname(__file__),
        "tools",
        "weasyprint.exe"
    )

    subprocess.run(
        [
            weasyprint_path,
            file_path,
            pdf_path
        ],
        check=True,
        capture_output=True
    )

    return pdf_path