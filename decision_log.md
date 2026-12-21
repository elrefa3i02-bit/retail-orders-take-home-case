# Decision log

All numbers come from `analysis.ipynb` / `validation_numbers.json` (synthetic data).

## D1: Exclude refunded orders from revenue
- **Decision:** Revenue = orders with `status = completed` only.
- **Reason:** A refunded order returned the money, so counting it overstates revenue.
- **Evidence:** 96 refunded orders worth 14,352.26 were removed (7.8% of the 183,934.78 gross after the other cleaning steps). Revenue is 169,582.52.
- **Alternative:** Keep refunds and report gross revenue. Rejected because the data has no refund date, so I cannot tell which month the money actually came back; gross would overstate every month.
- **Impact:** Every total and share is net of refunds; Dec 2024 = 9,589.94.
- **Limitation:** Refunds are removed from the month of the original order, not the month of the refund, because no refund date exists.

## D2: Keep the 14,500 bulk order and say its effect
- **Decision:** Keep order 14,500.00 (14 Jun 2024, Electronics, completed) in the totals; do not remove it as an outlier.
- **Reason:** It is a completed order with a valid date and amount; there is no proof it is an error. Removing it would silently change the total.
- **Evidence:** Mean order value 155.01 vs median 124.37; mean without this order 141.89. It is 8.6% of year revenue and 21.5% of Electronics revenue. Electronics H2 vs H1 is -40.1% with it, but only -8.7% without it (27,605.17 H1 without it vs 25,211.11 H2).
- **Alternative:** Remove it as an outlier. Rejected: it would be removing a real sale without evidence of an error. Using the median for "typical order" instead of the mean is used only when I describe a typical order.
- **Impact:** The "Electronics is falling" signal is mostly this one order, so the summary reports the size of the drop both ways and does not call Electronics a decline.
- **Limitation:** I cannot tell from the data whether the bulk order is a one-off contract; the business should confirm.

## D3: Drop the 5 rows with no order date instead of guessing a date
- **Decision:** Remove the 5 rows with a missing `order_date` from the monthly analysis.
- **Reason:** Any imputed date would put revenue in a month without evidence.
- **Evidence:** 5 rows, 764.75 in total (0.45% of 169,582.52 + 764.75).
- **Alternative:** Fill with the median date or the order_id neighbour's date. Rejected: order_id is not proven to follow date order.
- **Impact:** Monthly numbers exclude 764.75; the 5 order ids are listed in the notebook inputs (5101, 5334, 5641, 5902, 6112).
- **Limitation:** Year total understated by up to 764.75; the lost amount per month is unknown.
