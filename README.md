# FinPay — Intelligent Payment Analytics, Fraud Detection & Risk Intelligence Platform

An end-to-end payment fraud analytics and business intelligence project combining Python, PostgreSQL, SQL, statistical analysis, machine learning, explainable risk scoring, and interactive Power BI dashboarding.

## Business Problem

Payment fraud teams have limited investigation capacity. The challenge is to identify high-risk transactions, prioritize investigations, monitor fraud patterns, and evaluate whether risk detection methods remain effective over time.

FinPay explores how data-driven risk prioritization and business intelligence dashboards can support these decisions.

## Project Objectives

- Analyze transaction and fraud patterns.
- Identify meaningful fraud risk indicators.
- Build an explainable rule-based risk scorecard.
- Compare the scorecard with Logistic Regression.
- Evaluate performance using chronological walk-forward validation.
- Measure fraud capture at different investigation capacities.
- Build interactive Power BI dashboards for fraud monitoring and business decision-making.
- Translate analytical results into actionable business recommendations.

## Technology Stack

- Python — data preparation, analysis and modeling.
- PostgreSQL — data storage and SQL analysis.
- SQL — fraud patterns, risk segments and business metrics.
- Pandas and NumPy — data processing.
- Scikit-learn — Logistic Regression.
- Matplotlib — exploratory and model-comparison visualizations.
- Power BI — interactive dashboards, KPI cards, trend analysis, risk segmentation and model performance monitoring.

## Dashboarding — Power BI

The project includes three planned interactive dashboard pages:

### 1. Executive Overview
- Total transaction volume.
- Total fraudulent transactions.
- Overall fraud rate.
- Transaction trends over time.
- Fraud distribution and key risk indicators.

### 2. Risk Intelligence
- Fraud rates by product category.
- Card network and card type analysis.
- Device-based fraud patterns.
- Identity availability analysis.
- Explainable transaction risk score distribution.

### 3. Model Performance & Review Capacity
- Rule-based scorecard versus Logistic Regression.
- Fraud capture rate and precision.
- Investigation capacity analysis.
- Comparison across 1%, 2%, 5%, 10% and 15% review capacities.
- Interactive capacity selection to support operational decisions.

*Dashboard implementation is currently in progress.*

## Methodology

1. Dataset inspection and data quality analysis.
2. Exploratory data analysis and statistical testing.
3. PostgreSQL integration and SQL-based fraud analysis.
4. Explainable four-indicator risk scorecard.
5. Chronological walk-forward validation.
6. Logistic Regression benchmark.
7. Review-capacity and random-review baseline comparison.
8. Power BI dashboard development and business insights.

## Key Findings

At a 10% investigation capacity:

| Approach | Average fraud capture |
|---|---:|
| Random review baseline | 10.00% |
| Rule-based scorecard | 37.15% |
| Logistic Regression | 41.17% |

Logistic Regression achieved approximately 4.02 percentage points higher fraud capture than the rule-based scorecard at this capacity.

These are historical, offline evaluation results—not proof of fraud prevented or actual financial savings.

## Model Evaluation

The project uses three chronological test periods to assess performance on later transactions.

Evaluation focuses on:
- Fraud capture rate.
- Precision among reviewed transactions.
- Performance across different review capacities.
- Consistency across future test periods.

## Limitations

- Historical anonymized research dataset.
- No live payment gateway integration.
- Offline evaluation does not establish real-world fraud prevention.
- Risk patterns may change over time.
- Model results depend on the selected dataset and evaluation design.

## Future Enhancements

- Complete and publish interactive Power BI dashboards.
- Add dynamic investigation-capacity analysis.
- Explore model calibration and explainability.
- Develop a deployment-oriented monitoring framework.

## Author

**Varshitha Lokasani**

B.Tech — Artificial Intelligence and Data Science, 2027
