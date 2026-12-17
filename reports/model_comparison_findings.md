
# FinPay Intelligence — Model Comparison Findings

## 1. Objective
Compare an explainable rule-based risk scorecard with Logistic Regression for prioritising potentially fraudulent transactions under limited review capacity.

## 2. Validation Method
Both models were evaluated using three chronological walk-forward folds. Each model was trained or configured using development-period information and evaluated on a subsequent unseen period.

## 3. Average Performance

| Review Capacity | Scorecard Fraud Capture (%) | Logistic Fraud Capture (%) | Scorecard Precision (%) | Logistic Precision (%) |
|---|---:|---:|---:|---:|
| 1% | 5.28 | 7.37 | 18.92 | 26.46 |
| 2% | 10.30 | 14.14 | 18.47 | 25.31 |
| 5% | 21.18 | 26.71 | 15.23 | 19.19 |
| 10% | 37.15 | 41.17 | 13.38 | 14.82 |
| 15% | 46.58 | 51.99 | 11.19 | 12.49 |

## 4. Key Findings
- Logistic Regression achieved higher average fraud capture at all five review capacities.
- Logistic Regression also achieved higher average precision at all five capacities.
- At 10% review capacity, Logistic Regression captured 41.17% of fraud cases compared with 37.15% for the scorecard.
- The rule-based scorecard remains useful because its risk indicators are straightforward to explain to business stakeholders.
- Increasing review capacity increases fraud capture but reduces precision.

## 5. Business Recommendation
Use Logistic Regression as the stronger predictive benchmark and retain the rule-based scorecard as an interpretable alternative. A final operational decision should also consider review costs, false positives, model governance, and additional validation.

## 6. Limitations
- Results are based on an anonymised public research dataset.
- Performance is based on historical offline evaluation, not live deployment.
- Expected results at tied risk scores use proportional allocation.
- Fraud capture does not represent confirmed financial losses prevented.
