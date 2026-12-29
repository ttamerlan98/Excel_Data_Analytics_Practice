# excel-data-analytics-practice

Workbooks I made while going through Excel topics for data analytics. Data under `data/` is a small fake Baku office-supplies wholesaler (`products.csv` 12 rows, `orders_raw.csv` 122 rows with messy spacing/casing/blanks and 2 duplicates, `monthly_budget.csv` 16 rows).

Folders:
- `01-cleaning-and-basics/` has `cleaning_practice.xlsx` (`TRIM`, `PROPER`, `UPPER`, `LEFT`, `IF`, `IFERROR`, duplicate/blank checks).
- `02-lookups-and-aggregations/` has `lookups_and_sumifs.xlsx` (`INDEX`/`MATCH`, `SUMIFS`, `COUNTIFS`, `AVERAGEIFS`).
- `03-mini-case-sales-budget/` has `sales_budget_report.xlsx` (monthly sales, margin, actual vs budget, pivot checklist).

I stuck with `INDEX`/`MATCH` instead of `XLOOKUP` so the files don't throw `#NAME?` in LibreOffice or older Excel. Cached formula results are saved inside the sheets.

To sanity-check the files (stdlib Python only):

```bash
python scripts/verify_workbooks.py
```

Qısaca: Data Analitika dərslərində yığdığım Excel praktika fayllarıdır. Köhnə Excel versiyalarında və LibreOffice-də problemsiz açılması üçün `XLOOKUP` əvəzinə `INDEX`/`MATCH` işlədilib.
