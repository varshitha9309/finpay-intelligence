# FinPay — Statistical Analysis Findings

## 1. Objective
Analyze transaction amounts and identify product categories with higher fraud rates.

## 2. Dataset Overview
- Total transactions: 590,540
- Legitimate transactions: 569,877
- Fraudulent transactions: 20,663
- Overall fraud rate: 3.50%

## 3. Transaction Amount Analysis

| Metric | Legitimate | Fraud |
|---|---:|---:|
| Average | 134.51 | 149.24 |
| Median | 68.50 | 75.00 |
| Standard deviation | 239.40 | 232.21 |

### Statistical Test
- Test: Mann–Whitney U Test
- U statistic: 5,858,540,820.5
- P-value: 0.2259
- Result: No statistically significant difference detected at the 5% significance level.

**Finding:** Transaction amount alone is not sufficient to distinguish fraudulent transactions from legitimate ones.

## 4. Fraud Analysis by Product Category

| Product | Transactions | Fraud Cases | Fraud Rate |
|---|---:|---:|---:|
| C | 68,519 | 8,008 | 11.69% |
| S | 11,628 | 686 | 5.90% |
| H | 33,024 | 1,574 | 4.77% |
| R | 37,699 | 1,426 | 3.78% |
| W | 439,670 | 8,969 | 2.04% |

### Key Findings
1. Product C has the highest observed fraud rate at 11.69%.
2. Product W contributes the highest number of fraud cases.
3. Product C's fraud rate is approximately 5.7 times Product W's.

## 5. Business Recommendations
- Investigate transactions in Product C more closely.
- Do not rely on transaction amount as a standalone fraud indicator.
- Combine product, card, email and device information for risk analysis.
- Validate these patterns using additional statistical and predictive methods.

## 6. Limitations
These findings are based on the IEEE-CIS dataset. They show associations, not causation, and may not represent every real-world payment system.