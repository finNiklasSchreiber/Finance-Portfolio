# Time Value of Money

## Core Idea
- What matters is not only how much money you have but also when you receive it
- TVM encompasses the means to calculate, evaluate and interpret the relationship between cashflows occurring at different points in time
- The fundamental principle is that a cash flow available today can be invested and grow over time, while a future cash flow cannot be used today
  - Therefore, cash flows occurring at different points in time cannot be directly compared without adjusting them to the same point in time
- TVM allows us to:
  - Calculate the future value of money available today
  - Calculate the present value of money received in the future
  - Determine the rate of return or discount rate implied by different cash flows
  - Compare cashflows occurring at different points in time
- Compounding moves a present value forward through time
- Discounting moves a future value backward through time
- Discounted Cash Flow (DCF) valuation is an application of TVM
- Opportunity cost and inflation are important factors in understanding why the timing of cash flows matter
- Risk affects the appropriate discount rate used when valuing future cash flows
- Comparing cashflows
  - To compare cash flows occurring at different points in time they must first be expressed at the same point in time
  - This can be done by
    - Converting them to Present Value
    - Converting them to Future Value

## Why does TVM exist?
- Money available at different points in time has different economic value
- TVM provides a framework for measuring that difference and allows us to
  - Compare present and future cash flows
  - Evaluate investments with cash flows occurring at different times
  - Value financial assets whose payments occur in the future
  - Determine the present value of future cash flows
  - Determine the future value of current cash flows
- Fundamental to financial valuation including
  - Bond valuation
  - DCF valuation
- Inflation also affects the economic value of money over time

## Present Value and Future Value
- Present Value
  - Represents the value today of a cashflow that will be received in the future
  - Formula for a single future cashflow: PV = $\frac{FV}{(1 + dr)^n}$
    - PV = Present Value
    - FV = Future Value
    - dr = discount rate per period
    - n = number of periods
  - Example:
    - What is the PV of €65 received in one year assuming a 10 % discount rate?
      - PV = $\frac{65}{1.10}$ = €59.09
      - Therefor €65 received one year in the future now has a present value of €59.09 assuming a 10 % discount rate
- Future Value
  - Represents what a current amount of money will be worth at a future point in time after earning a specific rate of return
    - Formula for a single period: FV = PV * (1 + r)
      - FV = Future Value
      - PV = Present Value
      - r = rate of return
  - Example:
    - What is the FV of €100 invested for one year at 5%:
      - FV = 100 * (1.05) = €105
      - Therefor €100 invested for one year at a 5% annual return now has a future value of €105
    - Multi-period formula: FV = PV * $(1 + r)^n$
      - FV = Future Value
      - PV = Present Value
      - r = rate of return
      - n = number of periods
- Comparing FV and PV
  - Suppose you can choose between:
    - €100 today
    - €110 in one year
    - Assuming a 5 % discount rate: PV = $\frac{110}{1.05}$ = €104.76
      - The €110 received in one year has a present value of €104.76
      - Therefor under this discount-rate assumption, the €110 future payment is economically more valuable than receiving €100 today

## Discount Rate
- Discount rate is used to convert future cash flows into their present value
- Formula for a single cash flow: PV = $\frac{FV}{(1 + dr)^n}
- Formula to get the discount rate: dr = $$(\frac{FV}{PV})^{(\frac{1}{n})} - 1$$
  - dr = discount rate
  - FV = Future Value
  - PV = Present Value
  - n = number of periods
- The appropriate discount rate depends on the context and the cash flows being valued
- For example:
  - In a DCF valuation using FCFF - WACC is commonly used as the discount rate
  - This is because FCFF represents cash flows available to both debt and equity holders

## Compounding and Annuities
- Compounding
  - Compounding is the process through which an investment earns returns on both its original principal and previously accumulated returns
  - Simple Compounding formula for periodic compounding:
    - $$FV = PV * (1 + (\frac{r}{n}))^{(n * t)}$$
      - FV = Future Value
      - PV = Present Value
      - r = growth rate
      - n = Compounding Frequency
      - t = Total number of years
  - Example:
    - n = 12
    - Over 5 years nt = 60
    - Therefor the investment compounds 60 times
- Annuities
  - An annuity is a series of equal cash flows occurring at regular intervals for a specified number of periods
  - The timing of the payments is important when calculating their value
  - Type of Annuities
    - Ordinary/Immediate Annuity
      - Payments occur at the end of each period
    - Annuity due
      - Payments occur at the beginning of each period
        - Because of this an annuity due generally has a higher PV than otherwise identical ordinary annuities
  - PV of an ordinary Annuity: PV = PMT[(1 - (1 + dr)$^{-n})$ / dr]
    - PMT = payment per period
    - dr = discount rate per period
    - n = number of periods
  - FV of an ordinary Annuity: $$FV = PMT [\frac{((1 + r)^n - 1)}{r}]$$
  - The term annuity can also be used for financial products, particularly retirement and insurance products
    - Real-World Annuity Products
      - Fixed annuity
        - provides a specified or guaranteed rate under the product's terms
      - Variable annuity
        - returns and or payouts depend on the performance of the underlying investments
      - Fixed indexed annuity
        - returns are linked to the performance of an index according to the product's terms and may provide downside protection
  - PV of an annuity due: PV(due) = PV(ordinary) * (1 + dr)
  - FV of an annuity due: FV(due) = FV(ordinary) * (1 + r)
  - These product classifications are distinct from the mathematical classification of cashflow timing used in TVM


## Perpetuity
- A perpetuity is a stream of equal cash flows that continues indefinitely
- It can therefor be viewed as an annuity with no end date
- Zero-Growth perpetuity
  - Formula: PV = $\frac{CF}{dr}$
  - CF = periodic cash flow
  - dr = discount rate per period
- Growing perpetuity
  - Formula: PV = $\frac{CF₁}{dr - g}$
  - CF₁ = cash flow in the next period
  - dr = discount rate
  - g = constant growth rate
  - For the formula to produce a finite value dr > g

## Practical Application
- TVM is used throughout finance including:
  - Bond valuation 
  - Equity valuation / DCF 
  - Comparing investment alternatives 
  - Calculating implied rates of return 
  - Retirement planning 
  - Loan and mortgage amortization 
  - Saving for future financial goals 
  - Evaluating debt costs 
  - Valuing streams of future cash flows