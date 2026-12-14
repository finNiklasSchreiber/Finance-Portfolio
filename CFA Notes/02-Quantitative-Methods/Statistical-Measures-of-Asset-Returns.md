# Statistical Measures of Asset Returns

## Introduction to Statistical Distributions
- Statistical analysis is the foundational tool for security analysis and portfolio management
- Learning outcome statements (LOS)
  - LOS 1: Calculate, interpret, and evaluate various measures of central tendency and location and dispersion
  - LOS 2: Describe, interpret, and evaluate measures of skewness and kurtosis
  - LOS 3: Calculate, interpret, and evaluate covariance and correlation
  - LOS 4: Calculate, interpret, and evaluate semi-deviation and coefficient of variation

### Why statistics matter
- Every investment decision involves uncertainty. Statistics gives us a precise language to describe that uncertainty
- Four Moments of a Distribution

| Moment | Measure                       | What it describes              | In understanding terms                      |
|--------|-------------------------------|--------------------------------|---------------------------------------------|
| 1st    | Mean (central tendency)       | Expected return                | What outcome do we expect on average?       |
| 2nd    | Variance / Standard Deviation | Risk (volatility)              | How wrong can we be?                        |
| 3rd    | Skewness                      | Asymmetry of returns           | In what direction are the returns skewed?   |
| 4th    | Kurtosis                      | Likelihood of extreme outcomes | What happens at either end of the extremes? |

- Normal distribution
  - A normal distribution is fully described by its 1st and 2nd moment (mean and variance)
  - Skewness = 0
  - Kurtosis = 3
  - Characterised by the bell-shaped curve on a graph - Mean, Median, Mode are the same and in the middle of the graph
  - For the relationship of Mean, Median and Mode when a distribution is skewed, see Skewness
- You can compute the 1st and 2nd Moment for a single security
- If you hold more than a single asset inside a portfolio you need to consider
  - Covariance/Correlation - How assets move together (diversification)
  - Semi-Deviation - Downside risk only
  - Coefficient of Variation - Risk per unit of return

### Population vs Sample

|                   | Population                                          | Sample                              |
|-------------------|-----------------------------------------------------|-------------------------------------|
| Definition        | Entire set of possible observations                 | A subset of the population          |
| Example           | All daily returns of a stock since it began trading | Daily returns from the last 5 years |
| Mean notation     | μ (mu)                                              | X̄ (x-bar)                          |
| Variance notation | σ² (sigma-squared)                                  | s² (s-squared)                      |


## Measures of Central Tendency and Location (LOS 1)
### Mean
- Can also be called point of central tendency or Arithmetic Average
- Definition - The sum of all observations divided by the number of observations
- Formulas:
  - Population Mean: $$\mu = \sum_{i = 1}^{N} \frac{X_i}{N}$$
  - Sample Mean: $$\bar{X} = \sum_{i = 1}^{n} \frac{X_i}{n}$$
- Properties
  - Uses every data point
  - Carries the same unit as the original data (if returns are in %, mean remains in %)
  - Highly sensitive to outliers
- The Outlier Problem:
  - Dataset A: [2,3,4,5,6] -> Mean = 4.0 (representative)
  - Dataset B: [2,3,4,5,100] -> Mean = 22.8 (not representative!)
    - The single Value of 100 pulls the mean upward, making it unrepresentative of the majority of observations

### Median
- Definition - The middle value when observations are arranged in ascending order
- Formulas:
  - For an odd number of observations: Med = $$X_{\frac{(n+1)}{2}}$$
  - For an even number of observations: Med = $$\frac{X_{(n/2)} + X_{(n/2 + 1)}}{2}$$
- Key Property: Robust to outliers. It considers only the order of observations, not their magnitudes
- Example:
  - Dataset C: [2,4,6,8,100]
    - Mean = 24
    - Median = 6
    - The Median correctly identifies that most values cluster around 6, ignoring the extreme 100
      - Trade-Off: Robustness comes at a cost - the median ignores the actual size of most observations

### Mode
- Definition - The value that appears most frequently in a dataset
- Characteristics
  - A dataset may have one mode (unimodal)
  - It may have multiple modes (multimodal)
  - It may have no mode (all values distinct)
- Examples:
  - Dataset: [1,2,3,3,4,5,6,6] -> Modes are 3 and 6 (bimodal)
  - Dataset: [1,1,1,2,3,4,5,6,7,7] -> Mode is 1 (appears 3 times); 7 (appears 2 times) is only a local mode
- Usefulness:
  - Identifies where data tends to cluster
  - Unlike mean and median, allows for multiple centers of concentration
  - Particularly useful for examining price levels or trading ranges

### Quantiles
- The most general term for a value at or below which a stated fraction of the data lies

| Measure     | Divisions | Percentiles            | Use Case                                        |
|-------------|-----------|------------------------|-------------------------------------------------|
| Quartiles   | 4 parts   | 25th, 50th, 75th       | Performance rankings                            |
| Quintiles   | 5 parts   | 20th, 40th, 60th, 80th | Company size analysis                           |
| Deciles     | 10 parts  | 10th, 20th, ..., 90th  | Detailed distribution views                     |
| Percentiles | 100 parts | 1st through 99th       | Risk metrics (VaR [Value at Risk]), test scores |

### Outliers
- Strategies for handling extreme values
  - Outliers can arise from data errors or legitimate unusual events
  - After verifying accuracy you have three options
    - Strategy 1: Leave Unchanged
      - Appropriate when extreme values contain meaningful information
      - Excluding them would remove valuable insights
    - Strategy 2: Trimmed Mean
      - Discard a stated percentage of lowest and highest values
      - Compute mean of remaining observations
      - Example: 1% trimmed mean excludes lowest 0.5% and highest 0.5%
      - Objective rule, but removes potentially informative data
    - Strategy 3: Winsorized Mean
      - Replace extreme values with specified percentile values
      - Example: Set bottom 2.5% to 2.5th percentile value
      - Set top 2.5% to 97.5th percentile value
      - Compute mean from this adjusted data
      - Balances sensitivity of mean with robustness of median
        - Example: (made up numbers just for showcase)
          - Original Dataset: [-105,-1,0,1,2,4,5,6,105]
          - Updated Dataset: [-1,-1,0,1,2,4,5,6,6]

### Sample Exam Question (Central Tendency)
- An analyst compares the valuation of 10 listed insurance companies and records their price-to-earnings (P/E) ratios:
  - 14.2 - 9.8 - 11.5 - 14.2 - 8.7
  - 12.9 - 10.4 - 16.1 - 11.5 - 14.2
- Calculate the mode, the median, the sample mean and the sample standard deviation of the P/E ratios
  - Solution:
    - Mode: 14.2 (it appears three times, more often than any other value; 11.5 appears only twice)
    - Median: Sort the ratios: 8.7 - 9.8 - 10.4 - 11.5 - 11.5 - 12.9 - 14.2 - 14.2 - 14.2 - 16.1
      - With 10 observations (an even number) the median is the average of the 5th and 6th value
      - Median = $\frac{11.5 + 12.9}{2}$ = 12.2
      - Exam tip: cross out the smallest and the largest value pair by pair until only the middle value(s) remain
    - Sample Mean: Sum of all ratios = 123.5 -> 123.5 / 10 = 12.35
    - Sample Standard Deviation:
      - Sum of squared deviations from the mean = 49.705
      - s² = $\frac{49.705}{10 - 1}$ = 5.523
      - s = $\sqrt5.523 = 2.350$


## Measures of Dispersion (LOS 1)
- Dispersion quantifies variability around the center. In finance, dispersion = risk

### Range
- Range = Maximum Value - Minimum Value
  - Intuitive and easy to calculate
  - Limitation: Defined entirely by two most extreme observations
  - Provides no information about distribution of remaining data

### Mean Absolute Deviation (MAD)
- Formula: MAD = =$$\sum_{i=1}^{n}\frac{|x_i - \bar{X}|}{n}$$
  - Xᵢ = each data point
  - X̄ = mean
- Averages absolute differences from the mean
- Solves the cancellation problem (negative deviations don't cancel positives)
- Uses all observations
- Limitation: Difficult to manipulate mathematically for advanced models

### Variance
- Most widely used measure combined with Standard Deviation - based on squared deviations from the mean
- Why square the deviations?
  - Solves the cancellation problem (negative become positive)
  - Gives more weight to larger deviations (important for risk)
- Population Variance $$(\sigma^2): \sigma^2 = \sum_{i=1}^{N} \frac{(X_i - \mu)^2}{N}$$
- Sample Variance $$(s^2): s^2 = \sum_{i=1}^{n} \frac{(X_i - \mu)^2}{n}$$
  - Bessel's Correction: The n-1 Adjustment
    - When working with a sample, we use the sample mean (X̄) to estimate the unknown population mean
    - This creates a small bias - the sample tends to underestimate true population variance
    - The Correction: Divide by n - 1 instead of n

### Standard Deviation
- Most widely used measure combined with Variance (see Variance for why deviations are squared)
- Why take the square root?
  - Variance is in "squared units" (e.g. %²) which is uninterpretable
  - Standard deviation returns measure to original units (%)
- Population Standard Deviation $(\sigma)$: $$\sigma = \sqrt(\sum_{i=1}^{N}\frac{(X_i - \mu)^2}{N})$$
- Sample Standard Deviation (s): $$s = \sqrt(\sum_{i=1}^{n}\frac{(X_i - \mu)^2}{n})$$
  - The term (n-1) represents degrees of freedom - the number of independent pieces of information available
  - Effect of Sample Size:
    - Small samples: Correction matters significantly
    - Large samples: Difference between n and n-1 becomes negligible


## Downside and Relative Risk Measures (LOS 4)
### Semi-Variance and Semi-Deviation
- Focusing on downside risk only
  - Standard deviation treats upside and downside volatility equally
  - Investors experience losses more acutely than gains
  - Semi-Deviation addresses this by measuring only downside dispersion
    - Semi-Variance: $$σ^2_{Semi} = \sum_{i: X_i < \bar{X}} \frac{(X_i - \bar{X})^2}{n}$$
    - Semi-Deviation: $$σ_Semi = \sqrt{\sum_{i: X_i < \bar{X}} \frac{(X_i - \bar{X})^2}{n}}$$
  - Summation includes only observations below the mean
  - Denominator remains n (total observations)
  - Preserves interpretation as an average squared deviation
- Comparison to Standard Deviation
  - Semi-Deviation ≤ Standard Deviation (always)
  - Not directly comparable to standard deviation
    - Use for comparing downside risk across assets

### Target Semi-Deviation
- Customizing downside risk to investor objectives
  - In many applications the benchmark isn't the mean return but a specific target return
    - Such as minimum acceptable return or liability hurdle rate
- Target Semi-Deviation (Sample): $$s_{Target} = \sqrt{\sum_{i=1}^{n} \frac{(X_i - B)^2}{n - 1}}$$
  - B = Target return threshold
  - Summation includes all observations, but only $X_i$ < B contribute positive values
  - Observations above target contribute zero to numerator
  - Denominator uses n - 1 (following sample variance logic)

### Coefficient of Variation
- Risk per unit of return
- Coefficient of Variation (CV): $$CV = \frac{s}{\bar{X}}$$̄
  - What it measures:
    - Amount of risk (standard deviation) per unit of expected return
      - Standard deviation alone doesn't tell us if the risk level is appropriate given the return
    - Scale-free - comparable across different assets
    - Lower CV = more return per unit of risk (generally more attractive)
- Interpretation guidelines:

| CV        | Meaning                      |
|-----------|------------------------------|
| Lower CV  | Better risk-return trade-off |
| Higher CV | Worse risk-return trade-off  |

- Limitation:
  - Difficult to interpret when mean return is negative or near zero
    - Ratio becomes negative OR extremely large
- Sample Question
  - A portfolio manager screens three funds using annual return statistics:
    - Fund - Mean annual return (%) - Standard Deviation (%)
    - Fund A (global equities) - 8.0 - 16.0
    - Fund B (small-cap equities) - 14.0 - 21.0
    - Fund C (government bonds) - 2.5 - 6.0
  - Rank the funds by their coefficient of variation. Which fund offers the best trade-off between risk and return, and how does this ranking differ from a ranking by standard deviation alone?
    - Solution
      - Step 1: Calculate $$CV = \frac{s}{\bar{X}}$$ for each fund
        - $CV_A$ = 16.0 / 8.0 = 2.000
        - $CV_B$ = 21.0 / 14.0 = 1.500
        - $CV_C$ = 6.0 / 2.5 = 2.400
      - Step 2: Rank by CV (lowest = best)
        - Fund B (1.500) < Fund A (2.000) < Fund C (2.400)
      - Step 3: Compare with standard deviation alone
        - Ranked by standard deviation (lowest = least risky): C (6.0) < A (16.0) < B (21.0) - exactly the reverse order
      - Interpretation
        - Fund B has the highest absolute risk, but its high mean return more than compensates, so it carries the least risk per unit of return
        - Fund C looks safest in absolute terms, but its low mean return gives it the highest risk per unit of return


## Measures of Distribution Shape (LOS 2)
### Skewness
- Measuring Asymmetry
- Skewness indicates whether the distribution is symmetric or has a longer tail on one side

| Type                         | Tail                                              | Mean / Median / Mode | Typical pattern                                 | Investor view          |
|------------------------------|---------------------------------------------------|----------------------|-------------------------------------------------|------------------------|
| Symmetric (Skewness ≈ 0)     | No longer tail on either side (normal bell curve) | Mean ≈ Median ≈ Mode | -                                               | -                      |
| Positive skew (right-tailed) | Long right tail (extreme positive values)         | Mean > Median > Mode | Frequent small losses, occasionally large gains | Generally attractive   |
| Negative skew (left-tailed)  | Long left tail (extreme negative values)          | Mean < Median < Mode | Frequent small gains, occasionally large losses | Generally unattractive |

- Graphic representation
  - Normal distribution (symmetric)
    - Since Mode = Median = Mean -> The highest point of the graph is in the middle
      - Both tail ends look the same as if they were mirrored
  - Positive skew (right skew)
    - Long tail on the right side, so most observations and the highest point of the graph (the Mode) sit on the left side
    - Thickness is determined by the skewness
  - Negative skew (left skew)
    - Long tail on the left side, so most observations and the highest point of the graph (the Mode) sit on the right side
    - Thickness is determined by the skewness
  - Why this order of Mean, Median and Mode?
    - The Mean reacts most strongly to extreme values, so it is pulled furthest into the tail. The Median is pulled a little, the Mode not at all (it stays at the peak)
    - Positive skew: Mean > Median > Mode
    - Negative skew: Mean < Median < Mode

- Interpretation:
  - If Skewness is negative - average magnitude of negative deviations exceeds positive deviations
  - If Skewness is positive - average magnitude of positive deviations exceeds negative deviations
  - Investor preference: All else equal, investors prefer positive skew (potential for outsized gains) and dislike negative skew (risk of outsized losses)

### Kurtosis
- Measuring Tail thickness
  - Kurtosis quantifies the combined weight of the tails of a distribution - the likelihood of extreme outcomes
- The normal distribution benchmark:
  - Normal distribution has kurtosis = 3
  - Excess kurtosis = Kurtosis - 3
- Classification System:

| Type        | Kurtosis | Excess Kurtosis | Tail Thickness              |
|-------------|----------|-----------------|-----------------------------|
| Mesokurtic  | = 3      | = 0             | Normal tails                |
| Leptokurtic | > 3      | > 0             | Fat tails (more extremes)   |
| Platykurtic | < 3      | < 0             | Thin tails (fewer extremes) |

- Kurtosis formulas:
  - Sample Kurtosis: $$(X) = \frac{1}{n}\sum_{i=1}^{n}(\frac{X_i - \bar{X}}{s})^4$$
  - Excess Kurtosis: $$Kurt_E(X) = \frac{1}{n}\sum_{i=1}^{n}(\frac{X_i - \bar{X}}{s})^4 - 3$$
    - Why raise to the fourth power?
      - Eliminates sign (all deviations become positive)
      - Heavily weights extreme observations
      - Scale-free for comparability
- Visualizing Kurtosis:
  - Leptokurtic (Fat-Tailed) Distributions:
    - Higher, sharper central peak
    - Narrow "shoulders"
    - Fatter tails (harder to see visually, but critically important)
  - Why fat tails matter:
    - If an analyst assumes a normal distribution but returns are actually leptokurtic
      - Probability of extreme outcomes will be underestimated
      - Risk models will be too optimistic
      - Derivative prices may be mispriced
      - Portfolio tail risk is higher than expected
- Sample Question
  - A risk analyst estimates the kurtosis of the monthly returns of two funds:
    - Fund X: 5.1
    - Fund Y: 2.4
  - Classify both return distributions relative to a normal distribution, state their excess kurtosis, and explain for which fund a risk model that assumes normally distributed returns is more dangerous
    - Solution:
      - Fund X
        - Excess kurtosis = 5.1 - 3 = 2.1 -> positive -> leptokurtic
        - Fat tails: extreme returns occur more often than a normal distribution implies
      - Fund Y
        - Excess kurtosis = 2.4 - 3 = -0.6 -> negative -> platykurtic
        - Thin tails: extreme returns occur less often than a normal distribution implies
      - Conclusion
        - The normality assumption is more dangerous for Fund X: the model underestimates the probability of extreme outcomes and therefore understates the risk
        - For Fund Y the model would, if anything, overstate tail risk (more conservative)


## Relationships between Assets (LOS 3)
### Covariance
- Measuring how Assets move together
  - Covariance measures the joint variability of two random variables. It is the bivariate extension of variance
- Population Covariance: $$\sigma_{X,Y}=\frac{\sum_{i=1}^{n}(X_i - \mu_x)(Y_i - \mu_Y)}{N} $$
- Example: Asset A (sells for 100), Asset B (sells for 100), Portfolio AB value 200 (100 A, 100 B)

| Day | Asset A | Asset B | Portfolio AB |
|-----|---------|---------|--------------|
| 0   | 100     | 100     | 200          |
| 1   | 95      | 105     | 200          |
| 2   | 110     | 90      | 200          |
| 3   | 80      | 120     | 200          |

  - In this example both Asset A and Asset B are risky assets
  - But the portfolio is risk-free since its value stayed at 200
  - So the risk of portfolio AB depends on how Asset A and Asset B move together
    - Do they move exactly the same or exactly opposite? (Here: exactly opposite, so the movements cancel out)
- Interpretation

| Pattern                    | Sign of products | Covariance | Example |
|----------------------------|------------------|------------|---------|
| Larger X with larger Y     | (+)(+) or (-)(-) | Positive   | 4.5     |
| Larger X with smaller Y    | (+)(-) or (-)(+) | Negative   | -3.2    |
| No systematic relationship | Mix of signs     | Near zero  | 0.02    |

- Limitation:
  - Covariance is expressed in the product of the units of X and Y
  - If both are % returns, covariance is in "percent-squared"
    - Making the magnitude impossible to interpret
  - A large covariance could indicate a strong relationship or simply reflect large variances

### Correlation
- Standardizing Covariance for Interpretability
  - Correlation addresses covariance's interpretability problem by standardizing the measure to a -1 to +1 scale
  - In statistics, whenever you divide by a standard deviation or the product of two standard deviations you standardize that random variable
- Population Correlation: $$\rho_{X,Y} = \frac{\sigma_{X,Y}}{\sigma_x\sigma_y}$$
  - Properties:
    - Scale-free (unitless) - comparable across different assets and datasets
    - Measures strength and direction of linear relationship
    - Range: -1 to +1
- Interpretation guide:
  - Closer to ±1 = stronger linear relationship
  - Closer to 0 = weaker linear relationship

| Correlation value   | Description                           |
|---------------------|---------------------------------------|
| $$\rho_{X,Y} = +1$$ | Perfect positive linear relationship  |
| $$\rho_{X,Y} > 0$$  | Positive relationship (move together) |
| $$\rho_{X,Y} = 0$$  | No linear relationship                |
| $$\rho_{X,Y} < 0$$  | Negative relationship (move opposite) |
| $$\rho_{X,Y} = -1$$ | Perfect negative linear relationship  |

- What correlation does NOT tell you
  - A high correlation between two variables does not mean one causes the other
    - The relationship could be:
      - Coincidental
      - Driven by a third, unobserved factor
    - Classic Example:
      - Ice cream sales and drowning incidents are positively correlated
      - Ice cream does not cause drowning
        - Both are driven by hot weather (the third variable)
  - Spurious Correlation
    - Misleading appearance of a relationship where none exists can arise from
      - Random chance (especially with small samples or many variables)
      - Third-variable effects (indirect relationships)
      - Data mining (searching across variables without theoretical foundation)
  - Sensitivity to outliers
    - A single extreme observation can dramatically inflate or deflate correlation
    - Always visualize data with scatter plots before interpreting
- Sample Question
  - A portfolio manager examines how a European equity fund moves relative to gold and to a high-yield bond index, using four years of monthly data:
    - Statistic - Equity fund - Gold - High-yield index
    - St. Dev (%) - 18.5 - 15.0 - 9.5
  - Covariances with the equity fund:
    - Gold: -55.5
    - High-yield index: 140.6
  - Find ρ(Equity, Gold) and ρ(Equity, High-yield) and judge which asset offers more diversification
    - Solution:
      - Step 1: Recall formula
        - $$\rho = \frac{Cov(X,Y)}{\sigma_X\sigma_Y}$$
      - Step 2: Calculate Equity-Gold Correlation
        - $$\rho_{E,G} = \frac{-55.5}{(18.5)(15.0)} = \frac{-55.5}{277.5} = -0.200$$
      - Step 3: Calculate Equity-High-yield Correlation
        - $$\rho_{E,H} = \frac{140.6}{(18.5)(9.5)} = \frac{140.6}{175.75} = 0.800$$
      - Interpretation
        - The high-yield index moves strongly with the equity fund (+0.800) and therefore adds little diversification
        - Gold has a weak negative correlation (-0.200) and reduces portfolio risk more
        - The covariances alone (140.6 vs. -55.5) could not show how strong the relationships are, because their size depends on the volatilities of the series


## Practical Application
- Comparing investments
  - Mean and standard deviation give each investment's return/risk profile
  - The Coefficient of Variation puts both on one scale (risk per unit of return), so investments with very different return levels can be compared directly
  - Caution: CV is unreliable when the mean return is close to zero or negative
- Measuring volatility and downside risk
  - Standard deviation treats gains and losses equally. Semi-Deviation and Target Semi-Deviation isolate the downside, e.g. relative to a minimum acceptable return or a liability hurdle rate
  - Skewness and kurtosis show what standard deviation hides: a return series with negative skew and fat tails can look harmless in standard deviation terms and still carry a high risk of large losses
- Portfolio diversification
  - Correlation shows how strongly two assets move together. The lower (or more negative) the correlation, the more the portfolio's risk is reduced compared to holding the assets separately
  - Covariance is the raw building block, correlation the interpretable version
- Evaluating investment managers
  - Compare managers on risk-adjusted terms (e.g. CV) instead of raw returns
  - Look beyond mean and standard deviation: a smooth track record combined with strong negative skew and high kurtosis can mean a manager is taking on hidden tail risk
  - Check for outliers and sample size before drawing conclusions, since both distort mean, standard deviation and correlation