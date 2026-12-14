# Returns of Financial Assets and Instruments

## Learning Outcome Statements
- LOS 1: Describe, compare, and interpret returns
- LOS 2: Describe, compare, and interpret required rates of return, risk-free rates, risk premia, and inflation

## Capital Appreciation (LOS 1)
- Capital appreciation is a way of generating returns
- Change in price relative to the initial price
- Formula: $R_{\text{price}} = \frac{P_1 - P_0}{P_0}$
  - $R_{\text{price}}$ = Price return (in %)
  - $P_1$ = Price at point 1 on the timeline (one time period in the future, usually years or months)
  - $P_0$ = Price at point 0 on the timeline (starting point)
- Example:
  - $$R_{\text{price}} = \frac{55 - 50}{50} = \frac{5}{50} = 0.1 = 10\%$$

## Capital Distributions (LOS 1)
- Capital distributions are a way of generating returns
- Income from dividends or interest
  - for equities: dividend yield
  - for bonds: current yield
- Formula: $R_{\text{dist}} = \frac{\text{Inc}}{P_0}$
  - $R_{\text{dist}}$ = Distribution return (in %)
  - $\text{Inc}$ = Income from the dividend/interest
  - $P_0$ = Price at point 0 (starting point)
- Example:
  - $$R_{\text{dist}} = \frac{5}{50} = 0.1 = 10\%$$

## Total Return (LOS 1)
- Total return over one holding period = Holding Period Return (HPR)
  - Holding period: the time between two points on the timeline ($P_0$ to $P_1$) for which the return is measured
  - HPR combines both components: price return and distribution return
- Formula: $R = R_{\text{price}} + R_{\text{dist}} = \frac{P_1 - P_0 + \text{Inc}}{P_0}$
- Example:
  - $$R = \frac{55 - 50 + 5}{50} = \frac{10}{50} = 0.2 = 20\%$$
  - This equals the sum of both components from above: 10% + 10%
- The HPR is the building block for the average returns (arithmetic, geometric) and for annualizing returns below
- Types of returns
  - Expected returns (Ex Ante): Forecast based on analysis - but not guaranteed
  - Actual returns (Ex Post): Realized after the investment period
  - Realized vs. Unrealized returns
    - Gains/Losses are unrealized until the asset is sold or income has been received
    - Only realized gains are typically taxed

## Arithmetic Returns (LOS 1)
- Simple average of the holding period returns
  - Add all the returns together, then divide by the total number of returns
- Denoted by $\bar{R}_i$ for asset i
- Formula: $$\bar{R}_i = \frac{R_{i,1} + R_{i,2} + \dots + R_{i,T-1} + R_{i,T}}{T} = \frac{1}{T} \sum_{t=1}^{T} R_{i,t}$$
  - $R_{i,t}$ = Return of asset i in period t
  - $T$ = Total number of returns
- Example: A share of a stock had the following returns over the past 5 years
  - 20%, 13%, -8%, 23%, 10%
  - $$\bar{R} = \frac{20 + 13 + (-8) + 23 + 10}{5} = \frac{58}{5} = 11.6\%$$
  - So the average return is 11.6% per year

## Geometric Return and Compounding (LOS 1)
- Geometric mean return gives the average rate per period on an investment that has been compounding for multiple periods
- Takes into account compounding
- For returns with any variability geometric mean < arithmetic mean (they are only equal if all returns are identical)
  - With greater volatility the gap becomes larger
- Denoted by $\bar{R}_{Gi}$
- Formula: $$\bar{R}_{Gi} = \sqrt[T]{(1+R_{i,1})(1+R_{i,2})\cdots(1+R_{i,T-1})(1+R_{i,T})} - 1$$
  - Short form: $$\bar{R}_{Gi} = \sqrt[T]{\prod_{t=1}^{T}(1 + R_{i,t})} - 1$$
- Example: Same stock, same returns (20%, 13%, -8%, 23%, 10%)
  - $$\bar{R}_G = (1.20 \cdot 1.13 \cdot 0.92 \cdot 1.23 \cdot 1.10)^{\frac{1}{5}} - 1 = 1.11037 - 1 = 0.11037$$
  - So the geometric mean return is 11.04% (below the arithmetic mean of 11.6%)

### Arithmetic vs. Geometric Return Example
- To illustrate the difference between the two we take a harsh example
- Portfolio A starts at €200 - after 1 year it sits at €400 - after year 2 it's back at €200
  - Year 1: +100%, year 2: -50%
- Arithmetic mean return: 25%
  - $$\bar{R}_A = \frac{100\% + (-50\%)}{2} = \frac{50\%}{2} = 25\%$$
- Geometric mean return: 0%
  - $$\bar{R}_{G,A} = \left((1 + 1.00)(1 - 0.50)\right)^{\frac{1}{2}} - 1 = (2 \cdot 0.50)^{\frac{1}{2}} - 1 = 1 - 1 = 0\%$$
- The portfolio ends exactly where it started, so the true average growth is 0%
  - The arithmetic mean (25%) overstates it because it ignores compounding
- Which one to use
  - Arithmetic mean: estimate of the expected return of a single period
  - Geometric mean: historical performance over multiple periods

## Annualized Returns (LOS 1)
- If we want to annualize a return, no matter if it is based on a couple of days or a couple of years
  - Useful for time periods less than a year and more than a year
- Formula: $$R_{\text{annual}} = (1 + R_{\text{period}})^{c} - 1$$
  - $R_{\text{period}}$ = Quoted return for the period
  - $c$ = Number of periods in a year
- Example 1:
  - Monthly return is 0.53%
    - $$R_{\text{annual}} = (1 + 0.0053)^{12} - 1 = 0.0655$$
    - So the annual return is 6.55%
- Example 2:
  - Period of 16 months with a return of 23%
    - $$R_{\text{annual}} = (1 + 0.23)^{\frac{12}{16}} - 1 = 1.23^{\frac{3}{4}} - 1 = 0.16796$$
    - So the annual return is 16.80%
- Example 3:
  - An investor compares two bonds. Which bond has the higher annualized return?

| Bond | Time     | Return (%) |
|------|----------|------------|
| A    | 160 Days | 3.40       |
| B    | 7 Months | 8.00       |

- Bond A:
  - $$R_{\text{annual}} = (1 + 0.034)^{\frac{365}{160}} - 1 = 0.0793$$
  - Annualized return = 7.93%
- Bond B:
  - 7 months × 30 days = 210 days
  - $$R_{\text{annual}} = (1 + 0.08)^{\frac{365}{210}} - 1 = 0.1431$$
  - Annualized return = 14.31%
- Answer: Bond B has the higher annualized return (14.31% vs. 7.93%)

## Periodic and Continuous Compounding (LOS 1)
- Continuously compounded return is defined as the natural logarithm of one plus a holding period return
- Formula: compounding from t to t+1
  - $$r_{t,t+1} = \ln\left(\frac{P_{t+1}}{P_t}\right) = \ln(1 + R_{t,t+1})$$
- Example:
  - If the month's holding period return is 2.4%
  - The continuously compounded return is $\ln(1.024) = 0.02372$ -> 2.37%
- Multi-period continuously compounded return: time horizon t = 0 to t = T
  - $$r_{0,T} = \ln\left(\frac{P_T}{P_0}\right)$$
  - Example: $$r_{0,1} = \ln\left(\frac{55}{50}\right) = 0.0953 = 9.53\%$$
- To do the reverse, apply the exponential function on both sides:
  - $$P_T = P_0 \, e^{r_{0,T}}$$
- To do this over time:
  - $$\frac{P_T}{P_0} = \frac{P_T}{P_{T-1}} \cdot \frac{P_{T-1}}{P_{T-2}} \cdots \frac{P_1}{P_0}$$
  - Taking the natural logarithm on both sides:
  - $$\Rightarrow r_{0,T} = r_{T-1,T} + r_{T-2,T-1} + \dots + r_{0,1}$$
- Continuously compounded return to time T is the sum of the one-period continuously compounded returns

## Required Rate of Return and the Building Blocks Model (LOS 2)
- Minimum amount of return an investor expects to earn to commit capital
- Representation of the investor's opportunity cost
- Building Blocks Model
  - $$\text{Required Return} \approx \text{Real Risk-Free Rate} + \text{Inflation Premium} + \sum \text{Risk Premia}$$
    - Real risk-free interest rate: single period interest rate for a risk-free security if no inflation was expected
      - Usually the 1-year Treasury bill rate is used as a proxy
    - Inflation premium: compensates investors for expected inflation
      - Reflects the average inflation rate over the maturity of the debt

## Opportunity Cost (LOS 2)
- Measure of what you give up for doing something else (the return of the next-best alternative)
  - If you invest today you give up the best alternative use of that money
  - If you sell an investment you give up the future returns of said investment

## Risk Premiums and Required Return (LOS 2)
- Risk premia
  - Equity-related risk premia (stock side)
    - Size risk premium
      - Example: Small-cap stock vs. large-cap stock
      - Small-cap stocks, for example, have higher risk because investors don't know much about them
        - Compare a small cloud provider to Amazon
    - Value risk premium
      - Value stocks vs. growth stocks
  - Debt-related risk premia (bond side)
    - Default risk premium
      - Bond issuer cannot pay back the invested money
    - Liquidity risk premium
      - Risk of not being able to sell the investment quickly without a price discount to its fair value
      - The less liquid the investment, the higher the premium investors require
    - Maturity risk premium
      - Longer-term bonds are more sensitive to interest rate changes, so investors require a higher premium

## Relationship between Nominal Interest Rate, Inflation and Real Interest Rate (LOS 2)
- The nominal risk-free interest rate combines the real risk-free interest rate and the inflation premium
  - Exact formula:
    - $$(1 + \text{Nominal Risk-Free Rate}) = (1 + \text{Real Risk-Free Rate})(1 + \text{Inflation Premium})$$
  - Approximated formula: Nominal risk-free rate ≈ Real risk-free rate + Inflation premium
    - You should almost never use the approximated formula for calculations because it does not account for compounding
    - The building blocks model uses the additive form as a conceptual overview

## Real Returns in International Investments (LOS 1)
- Just like the relationship above, nominal and real returns are linked
  - $$(1 + \text{Nominal Return}) = (1 + \text{Real Return})(1 + \text{Infl})$$
- Solved for the real return:
  - $$R_{\text{real}} = \frac{1 + R_{\text{nom}}}{1 + \text{Infl}} - 1$$
    - $\text{Infl}$ = Inflation rate
- Real returns are helpful when
  - comparing returns across different time periods, different countries, or both
  - returns are expressed in local currencies
  - inflation rates differ between countries

### After-Tax Real Returns
- The amount an investor receives as payment
  - for delaying consumption
  - for taking on risk
  - after paying taxes on the investment
- Example:
  - A fund manager reviews the long-run geometric returns of three asset classes:
    - Equities: 6.8%
    - Bonds: 3.1%
    - Cash: 0.4%
  - Inflation averaged 2.5%. Calculate the real return of each asset class
  - Equities: $$\frac{1.068}{1.025} - 1 = 0.04195 = 4.20\%$$
  - Bonds: $$\frac{1.031}{1.025} - 1 = 0.00585 = 0.59\%$$
  - Cash: $$\frac{1.004}{1.025} - 1 = -0.02049 = -2.05\%$$
  - Cash has a positive nominal return but a negative real return: it loses purchasing power
  - After-tax variant for equities (tax rate 25% on the return):
    - $$R_{\text{after-tax}} = 6.8\% \cdot (1 - 0.25) = 5.1\%$$
    - $$R_{\text{real, after-tax}} = \frac{1.051}{1.025} - 1 = 0.02537 = 2.54\%$$

## Gross vs. Net Returns (LOS 1)
- Gross return is the return before fees are applied
  - Management fees
  - Custodial fees
  - etc.
- Net return is the return after deduction of fees
  - Example:
    - An investor has a gross return of €100,000
    - The management fee is 4% of the gross return
    - Then the net return is €96,000
      - $$100{,}000 \cdot (1 - 4\%) = 96{,}000$$

## After-Tax Returns (LOS 1)
- All returns are pre-tax nominal returns unless stated otherwise
  - Capital gains and income may be taxed differently
- The after-tax nominal return is computed by
  - total return - allowance for taxes on dividends, interest and realized gains
- Example (simplified: one tax rate for the whole return):
  - An investor has a pre-tax return of 33%
  - Applying a 26% tax rate you get a post-tax return of 24.42%
    - $$33\% \cdot (1 - 26\%) = 0.33 \cdot (1 - 0.26) = 0.33 \cdot 0.74 = 0.2442 = 24.42\%$$

## Leveraged Returns (LOS 1)
- If an investor borrows money to invest or uses derivative instruments, leverage is introduced
- Leverage amplifies returns both upwards and downwards
- Leveraged return considers
  - the actual return on the investment
  - the cost of the borrowed money
- Formula:
  - $$R_L = \frac{\text{Portfolio Return}}{\text{Portfolio Equity}} = \frac{R_P (V_E + V_B) - V_B \, r_D}{V_E} = R_P + \frac{V_B}{V_E}(R_P - r_D)$$
    - $R_L$ = Return earned on the leveraged portfolio (return on equity)
    - $R_P$ = Total return on the portfolio's total assets (equity + debt)
    - $V_B$ = Value of borrowed funds (debt)
    - $V_E$ = Value of equity
    - $r_D$ = Borrowing cost on debt
- Example:
  - An investor manages a €1,800,000 portfolio, financed 35% with debt at 4.8% per annum
  - The portfolio generates an annual total return of 9.5%. Calculate the leveraged return
  - $V_B = 0.35 \cdot 1{,}800{,}000 = 630{,}000$ and $V_E = 1{,}170{,}000$
  - $$R_L = 9.5\% + \frac{630{,}000}{1{,}170{,}000}(9.5\% - 4.8\%) = 9.5\% + 0.5385 \cdot 4.7\% = 9.5\% + 2.53\% = 12.03\%$$
    - The original return of the portfolio was 9.5%
    - The borrowed money (35% of the portfolio) amplifies the return by an additional 2.53 percentage points
    - If the portfolio's total return is below the cost of debt, leverage amplifies the return downwards!

## Practical Application
- Comparing investments
  - Annualizing returns makes investments with different holding periods comparable
- Judging performance
  - Geometric mean for historical performance over several periods, arithmetic mean as the estimate for a single future period
- Understanding what an investor actually keeps
  - Real, net and after-tax returns show the return after inflation, fees and taxes
- Valuation
  - The required return is the hurdle rate (discount rate) used to value future cash flows, e.g. in a DCF
- Risk
  - Leverage amplifies gains and losses, so it also amplifies risk