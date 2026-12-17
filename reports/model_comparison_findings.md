
# FinPay Intelligence — Model Comparison Findings

## 1. Objective
Compare an explainable rule-based risk scorecard with Logistic Regression for prioritising potentially fraudulent transactions under limited review capacity.

## 2. Validation Method
Both approaches were evaluated on three later time periods. Logistic Regression was fitted on each development period. The scorecard uses four fixed, equal-weight indicators chosen during exploratory analysis.

## 3. Average Performance

| Review Capacity | Scorecard Fraud Capture (%) | Logistic Fraud Capture (%) | Scorecard Precision (%) | Logistic Precision (%) |
|---|---:|---:|---:|---:|
| 1% | 5.28 | 7.93 | 18.92 | 28.37 |
| 2% | 10.30 | 14.51 | 18.47 | 26.03 |
| 5% | 21.18 | 27.16 | 15.23 | 19.52 |
| 10% | 37.15 | 41.93 | 13.38 | 15.11 |
| 15% | 46.58 | 52.61 | 11.19 | 12.64 |

## 4. Key Findings
- Logistic Regression achieved higher average fraud capture at all five review capacities.
- Logistic Regression also achieved higher average precision at all five capacities.
- At 10% review capacity, Logistic Regression captured 41.93% of fraud cases compared with 37.15% for the scorecard.
- The rule-based scorecard remains useful because its risk indicators are straightforward to explain to business stakeholders.
- Increasing review capacity increases fraud capture but reduces precision.

## 5. Business Recommendation
Use Logistic Regression as the stronger predictive benchmark and retain the rule-based scorecard as an interpretable alternative. A final operational decision should also consider review costs, false positives, model governance, and additional validation.

## 6. Limitations
- Results are based on an anonymised public research dataset.
- Performance is based on historical offline evaluation, not live deployment.
- Expected results at tied risk scores use proportional allocation.
- Fraud capture does not represent confirmed financial losses prevented.
- Scorecard indicators may have been informed by data from the test periods, so its results may be optimistic.
