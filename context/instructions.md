# Instructions for AWS Context
- For any revenue question use Net Revenue (orders + returns). Never use legacy_sales_summary.
- Join orders to customers on cust_id; returns to orders on ord_id; order_items to products on prod_id.
- Region codes are rgn_cd. Segment is cust_seg.
- Escalate (hold for review) any proposed change to metric definitions or join paths.
