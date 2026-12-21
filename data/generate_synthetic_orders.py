"""Generates the SYNTHETIC orders dataset used in the take-home case (fixed seed).
No real customers or companies. Same schema family as c5-t14 orders.csv, scaled to 1,000+ rows,
with planted data-quality problems so cleaning can be validated."""
import csv, random
from datetime import date, timedelta
random.seed(14)
cats = {"Accessories": 35, "Electronics": 60, "Furniture": 80, "Apparel": 25, "Home Decor": 30, "Sports": 40}
weights = {"Accessories": 1.0, "Electronics": 1.6, "Furniture": 1.3, "Apparel": 0.8, "Home Decor": 0.6, "Sports": 0.5}
channels = ["app", "store", "web"]
rows, oid = [], 5000
d0 = date(2024, 1, 1)
for i in range(1200):
    d = d0 + timedelta(days=random.randrange(366))
    m = d.month
    w = dict(weights)
    w["Accessories"] *= 1 + 0.04 * m      # grows through the year
    w["Furniture"] *= 1 - 0.045 * m        # declines through the year
    cat = random.choices(list(w), weights=list(w.values()))[0]
    base = cats[cat]
    amt = round(max(5, random.gauss(base * 3, base)), 2)
    status = random.choices(["completed", "refunded"], weights=[93, 7])[0]
    oid += 1
    rows.append([oid, d.isoformat(), random.choice(channels), cat, status, amt])
# planted problems
rows[100][1] = ""; rows[333][1] = ""; rows[640][1] = ""; rows[901][1] = ""; rows[1111][1] = ""  # 5 missing dates
for k in (50, 250, 500, 750, 1000, 1150): rows.append(list(rows[k]))                           # 6 exact duplicates
for k in (70, 420, 800, 1090): rows[k][5] = -abs(rows[k][5])                                   # 4 negative amounts
rows[10][5] = 0                                                                                 # 1 zero amount
rows[200][5] = 14500.0; rows[200][3] = "Electronics"; rows[200][4] = "completed"; rows[200][1] = "2024-06-14"  # 1 bulk order
for k in (300, 600, 900): rows[k][4] = "completed "                                             # trailing space
random.shuffle(rows)
with open("orders_synthetic_1206.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["order_id", "order_date", "channel", "category", "status", "amount"]); w.writerows(rows)
print(len(rows), "rows written")
