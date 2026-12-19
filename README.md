# Egypt Digital Payments Dashboard

Data visualization task: a sample database of Egyptian digital payments (2025) and an interactive dashboard.

> The data is **randomly generated** (synthetic) for practice. It is not real customer data.

## Files

| File | What it is |
|------|------------|
| `generate_data.py` | Python script that builds the database, the CSV and the dashboard |
| `payments.db` | SQLite database (tables: `customers`, `transactions`) |
| `payments.csv` | Joined table (3000 rows), ready to import into Power BI / Tableau |
| `dashboard.html` | Interactive dashboard (open it in any browser, needs internet for Chart.js) |

## Run

```bash
python generate_data.py
```

Then open `dashboard.html`.

## Columns of payments.csv

`txn_id, txn_date, category, payment_method, amount_egp, status, customer_id, age_group, city`

## Build the same dashboard in Power BI

1. Home > Get data > Text/CSV > choose `payments.csv` > Load.
2. Check that `txn_date` is Date and `amount_egp` is Decimal number.
3. Add visuals:
   - Line chart: Axis = `txn_date` (Month), Values = Sum of `amount_egp`
   - Donut chart: Legend = `category`, Values = Sum of `amount_egp`
   - Bar chart: Axis = `payment_method`, Values = Sum of `amount_egp`
   - Bar chart: Axis = `city`, Values = Sum of `amount_egp`
   - Cards: Sum of `amount_egp`, Count of `txn_id`, Average of `amount_egp`
   - Slicers: `category`, `city`, `payment_method`
4. Filter all visuals to `status = Success` (Filters pane, "Filters on all pages").

## Build it in Tableau

1. Connect > Text file > `payments.csv`.
2. Drag `txn_date` (Month) to Columns and `amount_egp` (SUM) to Rows for the line chart.
3. Make one sheet per chart, then combine them in a Dashboard and add filters.

## Team workflow

See `GIT_STEPS.md` for the Git and GitHub commands used in this project.
