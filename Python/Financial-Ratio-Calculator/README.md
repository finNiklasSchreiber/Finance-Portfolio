# Indicator
**Financial Ratio Calculator**


A modular Python-based financial analysis tool for equity research.

## Current Features

### Financial Analysis
- Financial Statement Analysis
- Free Cash Flow
- Revenue and FCF Growth
- Profitability Margins
- Working Capital

### Data & Financial Statements
- SEC EDGAR as the primary financial data source
- SEC XBRL Company Facts API integration
- Annual and quarterly financial data
- Automatic Q4 reconstruction
- Historical financial data normalization
- Balance Sheet analysis
- Multi-company support
- Handling of company-specific SEC reporting structures
- Graceful handling of unavailable metrics

### Data Visualization
- Historical revenue visualization
- Balance Sheet development charts
- Annual and quarterly period labeling

### Reporting
- HTML and PDF financial analysis reports
- Financial overview, performance, and Balance Sheet sections
- Historical revenue and revenue growth tables
- Integrated financial charts
- Positive and negative growth highlighting
- Annual and quarterly period labeling

### Data Sources
Indicator uses publicly available financial data from the U.S. Securities and Exchange Commission (SEC) EDGAR system.

SEC EDGAR provides public access to company filings and extracted XBRL financial data through its APIs.

Indicator uses the SEC's public XBRL Company Facts data and does not require an SEC API key.

For automated access, Indicator provides the SEC with a declared User-Agent containing a contact email address. The email address is stored locally in an environment variable and is not included in the repository.

## SEC documentation:
- [SEC EDGAR APIs](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Accessing EDGAR Data](https://www.sec.gov/search-filings/edgar-search-assistance/accessing-edgar-data)
- [SEC Webmaster FAQ](https://www.sec.gov/about/webmaster-frequently-asked-questions)

### Technologies
- Python
- Pandas
- SEC EDGAR APIs
- Matplotlib
- WeasyPrint
- python-dotenv

## Setup
Indicator is currently set up for Windows.

### Requirements
- Python 3.13 or later
- Git

### Installation
1. Clone the repository
2. Navigate to `Python/Financial-Ratio-Calculator` in PowerShell
3. Create a virtual environment:

   `python -m venv .venv`
4. Activate the virtual environment:

   `.\.venv\Scripts\Activate.ps1`
5. Install the required Python packages:

   `pip install -r requirements.txt`
6. Create a .env file in the project root
7. Add your SEC contact email:
   `SEC_EMAIL=your@email.com`
8. Run Indicator:

   `python main.py`

### SEC User-Agent

The SEC requires scripted requests to identify themselves through a User-Agent header.

Indicator reads the contact email from the SEC_EMAIL environment variable:

SEC_EMAIL=your@email.com

The .env file is excluded from version control and should never be committed to the repository.

### PDF Generation

Indicator uses a bundled WeasyPrint executable for PDF generation.

The executable is located at:

`tools/weasyprint.exe`

No separate WeasyPrint Python package or native PDF library installation is required.

This bundled executable includes third-party components (WeasyPrint,
Pango, GLib, and Cairo) distributed under their respective licenses
(BSD 3-Clause and LGPL-2.1). See `tools/THIRD_PARTY_LICENSES.txt`
for the full license texts and links to the original source code.


### Output Structure

Generated reports are organized as follows:
```
output/
├── COMPANY_period_report.pdf
└── contents/
    ├── COMPANY_period_report.html
    ├── COMPANY_period_revenue.png
    └── COMPANY_period_balance_sheet.png
```

The PDF is stored directly in output/, while the HTML report and supporting charts are stored in output/contents/.


## Added in Last Update — v0.7

- Migrated financial data source from yfinance to SEC EDGAR 
- Added SEC CIK resolution 
- Added SEC XBRL financial data handling 
- Added annual and quarterly data normalization 
- Added automatic Q4 reconstruction 
- Added Balance Sheet analysis 
  - Added Balance Sheet visualization 
- Added fallback logic for missing SEC tags 
- Added N/A handling for unavailable metrics 
- Added environment-based SEC User-Agent configuration 
- Reorganized report output structure 
- Improved reporting and console workflow 
- Added project license (MIT) and third-party license documentation 
- Improved error handling for SEC network requests


### Project Status
Learning project - actively developed.

### Roadmap
- Generic financial metric charting 
- Historical profitability charts 
- Cash flow visualization 
- More advanced financial ratios 
- Cross-platform support 
- Expanded financial statement analysis

## License

Indicator's own source code is licensed under the MIT License — see
the [LICENSE](LICENSE) file for details.

Third-party components bundled with the application (the WeasyPrint
executable and its dependencies) are licensed separately — see
[tools/THIRD_PARTY_LICENSES.txt](tools/THIRD_PARTY_LICENSES.txt).