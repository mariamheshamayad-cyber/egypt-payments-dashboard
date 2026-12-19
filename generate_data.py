"""Generates a sample Egyptian digital-payments dataset (SQLite + CSV) and an interactive HTML dashboard.
NOTE: data is synthetic (randomly generated) - for learning/visualization practice only.
Run:  python generate_data.py
"""
import sqlite3, random, json, csv, math
from datetime import date, timedelta

random.seed(42)
CITIES = ["Cairo", "Giza", "Alexandria", "Mansoura", "Tanta", "Assiut"]
CITY_W = [38, 20, 18, 9, 8, 7]
AGES = ["18-22", "23-27", "28-35", "36+"]
AGE_W = [30, 35, 25, 10]
CATS = {  # category: (median EGP, spread)
    "Food & Delivery": (180, 0.6), "Shopping": (650, 0.9), "Transport": (70, 0.5),
    "Bills & Utilities": (420, 0.6), "Entertainment": (150, 0.7),
    "Education": (900, 0.8), "Health": (350, 0.8)}
CAT_W = [26, 22, 18, 14, 9, 6, 5]
METHODS = ["Card", "Mobile Wallet", "InstaPay", "Cash on Delivery", "Fawry"]
METHOD_W = [28, 30, 20, 12, 10]

con_path = "payments.db"
import os
if os.path.exists(con_path): os.remove(con_path)
con = sqlite3.connect(con_path)
con.executescript("""
CREATE TABLE customers(customer_id INTEGER PRIMARY KEY, age_group TEXT NOT NULL, city TEXT NOT NULL);
CREATE TABLE transactions(
  txn_id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
  txn_date TEXT NOT NULL, category TEXT NOT NULL, payment_method TEXT NOT NULL,
  amount_egp REAL NOT NULL, status TEXT NOT NULL);
""")
customers = [(i, random.choices(AGES, AGE_W)[0], random.choices(CITIES, CITY_W)[0]) for i in range(1, 501)]
con.executemany("INSERT INTO customers VALUES (?,?,?)", customers)

MONTH_W = [1.0, 0.95, 1.25, 1.0, 1.0, 1.05, 1.1, 1.1, 1.0, 1.05, 1.6, 1.3]  # Mar (Ramadan) + Nov (Black Friday) peaks
start = date(2025, 1, 1)
rows = []
for t in range(1, 3001):
    while True:
        d = start + timedelta(days=random.randrange(365))
        if random.random() < MONTH_W[d.month - 1] / 1.6: break
    cust = random.choice(customers)
    cat = random.choices(list(CATS), CAT_W)[0]
    med, sd = CATS[cat]
    amt = round(random.lognormvariate(math.log(med), sd), 2)
    if d.month == 11 and cat == "Shopping": amt = round(amt * 1.3, 2)
    status = random.choices(["Success", "Failed", "Refunded"], [93, 5, 2])[0]
    rows.append((t, cust[0], d.isoformat(), cat, random.choices(METHODS, METHOD_W)[0], amt, status))
con.executemany("INSERT INTO transactions VALUES (?,?,?,?,?,?,?)", rows)
con.commit()

joined = con.execute("""SELECT t.txn_id, t.txn_date, t.category, t.payment_method, t.amount_egp, t.status,
  c.customer_id, c.age_group, c.city FROM transactions t JOIN customers c USING(customer_id) ORDER BY t.txn_date""").fetchall()
with open("payments.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["txn_id","txn_date","category","payment_method","amount_egp","status","customer_id","age_group","city"])
    w.writerows(joined)
con.close()

# ---- compact rows for the dashboard: [month, category, method, city, age, amount, status]
compact = [[int(r[1][5:7]) - 1, r[2], r[3], r[8], r[7], r[4], r[5]] for r in joined]
html = open("dashboard_template.html", encoding="utf-8").read().replace("__DATA__", json.dumps(compact))
open("dashboard.html", "w", encoding="utf-8").write(html)
print("OK:", len(joined), "transactions ->", "payments.db, payments.csv, dashboard.html")
