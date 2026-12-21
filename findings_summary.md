# Findings summary for the sales manager (synthetic data)

**Bottom line:** December 2024 revenue was 9,589.94, down 30.4% from November (13,787.39). Three categories bring in about 80% of sales, and the data is clean enough to use after small fixes.

**Findings**
1. **December vs November:** 9,589.94 vs 13,787.39 (-30.4%); 80 completed orders vs 100.
2. **Top 3 categories (share of 169,582.52 yearly revenue):** Electronics 39.7%, Furniture 23.8%, Accessories 16.9%. Lowest: Home Decor 5.7%.
3. **Second-half vs first-half:** Accessories +43.0% and Furniture -19.6%. Electronics shows -40.1%, but one 14,500 order sits in the first half; without it the drop is -8.7%.

**Recommendation:** Ask the team whether the 14,500 Electronics order was a one-off, and check why December orders fell before acting on the drop.

**Assumptions:** Refunded orders are not revenue; one 14,500 bulk order is real and kept.
**Checks:** Six numbers matched an independent SQL or plain-Python calculation (difference 0). 6 duplicate, 5 undated and 5 non-positive rows were removed and counted.
**Limits:** Sample data, one year, so no seasonality and no cause can be claimed; 5 undated orders (764.75) are excluded.
**AI use:** An AI assistant drafted the code and wording; I verified every number against the notebook output.
