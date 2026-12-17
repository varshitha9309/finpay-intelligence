# FinPay — Exploratory Data Analysis Findings

## 1. Transaction Distribution
- Legitimate transactions: 569,877
- Fraudulent transactions: 20,663
- Overall fraud rate: 3.50%
- The dataset has significant class imbalance.

## 2. Product Category Analysis
- Product C has the highest fraud rate: 11.69%.
- Product W has the lowest fraud rate: 2.04%.
- Product W contributes the highest fraud count: 8,969.
- Product C contributes 8,008 fraud cases.

## 3. Transaction Amount Analysis
- The 500–1,000 amount range has the highest observed fraud rate: 5.31%.
- The 1,000+ range has the lowest observed fraud rate: 2.46%.
- Fraud rates do not increase consistently with transaction amount.

## 4. Transaction Time Analysis
- Period 7 has the highest fraud rate: 4.32%.
- Period 2 has the lowest fraud rate: 2.02%.
- Fraud rates fluctuate across chronological groups.

## 5. Card Analysis
- Discover credit: 7.93%.
- Mastercard credit: 6.92%.
- Visa credit: 6.81%.
- Visa debit: 2.55%.
- Mastercard debit: 2.16%.

## 6. Device Analysis
- Mobile: 10.17%.
- Desktop: 6.52%.
- Unknown: 2.10%.

## 7. Identity Availability Analysis
- No identity record: 2.09% fraud rate.
- Identity record available: 7.85% fraud rate.
- Identity availability is associated with different observed fraud rates.

## 8. Purchaser Email Analysis
- mail.com: 18.96%.
- outlook.com: 9.46%.
- live.com.mx: 5.47%.
- hotmail.com: 5.30%.
- gmail.com: 4.35%.

Only domains with at least 500 transactions were included in the visualization.

## 9. Fraudulent Transaction Value
- Product W: 2,054,325.46.
- Product C: 391,421.40.
- Product R: 348,050.00.
- Product H: 246,632.00.
- Product S: 43,416.00.

Combined transaction value associated with fraud labels: 3,083,844.86.

## 10. Business Recommendations
1. Investigate Product C because of its high observed fraud rate.
2. Prioritize Product W when analysing fraud volume and transaction value.
3. Examine mobile transactions using additional risk signals.
4. Combine card, device, email and identity information.
5. Avoid using transaction amount or any single attribute as a standalone fraud indicator.

## Limitations
These are observational findings from the IEEE-CIS dataset. They do not establish causation. Transaction amounts associated with fraud labels are not confirmed financial losses. Chronological groups are not equal calendar periods.