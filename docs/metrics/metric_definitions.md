# Metric Definitions (Finance-approved, v3)
## Net Revenue (authoritative)
Net Revenue = SUM(gross_amt) - SUM(disc_amt) - SUM(refund_amt) for orders with ord_status in (DELIVERED, SHIPPED, RETURNED).
Source of truth: tables orders and returns. CANCELLED orders are excluded.
NOTE: table legacy_sales_summary is DEPRECATED. Its `revenue` column is gross of returns and must not be used for reporting.

## High-Value Customer
A customer whose trailing 12-month Net Revenue exceeds $2,000.

## Return Rate
Return Rate = count(orders with ord_status = RETURNED) / count(orders with ord_status in (DELIVERED, RETURNED)).

## Churn
churn_flg = 1 means no order in the last 180 days as of the nightly job. NULL means not yet scored.

## Marketing ROI
Marketing ROI = Net Revenue attributed to channel / spend_usd for the same month and region.

## Region codes
NA-East, NA-West, EMEA, APAC, LATAM (rgn_cd in customers and marketing_spend).
