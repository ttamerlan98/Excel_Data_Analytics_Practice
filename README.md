# Excel Data Analytics Practice

Practice workbooks, formula notes, and a small sales-vs-budget case built while studying Data Analytics. Workbooks use a fictional Baku office-supplies wholesaler dataset (`data/`) and rely on standard Excel formulas compatible with Excel 2016+, Microsoft 365, Google Sheets, and LibreOffice Calc.

## Topics Covered

- [x] `01-cleaning-and-basics`: `TRIM`, `PROPER`, `UPPER`, `LEFT`, `IF`, `IFERROR`, duplicate/blank checks, basic text and date normalization
- [x] `02-lookups-and-aggregations`: `INDEX`/`MATCH`, `SUMIFS`, `COUNTIFS`, `AVERAGEIFS`, category and region summaries
- [x] `03-mini-case-sales-budget`: multi-sheet monthly sales, gross margin, and budget variance report (`Actual` vs `Budget`) with Pivot Table checklist

## Dataset

Sample CSV files are kept under `data/` so they can be inspected directly on GitHub as well as inside the `.xlsx` workbooks:

| File | Rows | Description |
| --- | ---: | --- |
| `data/products.csv` | 12 | Product catalog: SKU, name, category, unit cost, and list price (AZN) |
| `data/orders_raw.csv` | 122 | Raw order log (Sep-Dec 2026) with intentional extra spaces, mixed casing, missing region values, and 2 exact duplicate rows |
| `data/monthly_budget.csv` | 16 | Monthly revenue targets by category (Sep-Dec 2026) |

## Structure

```text
excel-data-analytics-practice/
├── data/
│   ├── orders_raw.csv
│   ├── products.csv
│   └── monthly_budget.csv
├── 01-cleaning-and-basics/
│   ├── cleaning_practice.xlsx
│   └── README.md
├── 02-lookups-and-aggregations/
│   ├── lookups_and_sumifs.xlsx
│   └── README.md
├── 03-mini-case-sales-budget/
│   ├── sales_budget_report.xlsx
│   └── README.md
├── scripts/
│   └── verify_workbooks.py
├── .gitignore
└── README.md
```

## Formula Compatibility Note

Workbooks use `INDEX`/`MATCH` instead of `XLOOKUP` so formulas open without `#NAME?` errors on older Excel versions and LibreOffice Calc. Equivalent `XLOOKUP` syntax is noted in `02-lookups-and-aggregations/README.md`.

All formula cells store pre-calculated cached values so tables render correctly even in previewers that do not recalculate formulas automatically. Re-opening and saving in Excel recalculates normally.

## Checking Workbook Integrity

No external packages are required — only Python 3 standard library modules:

```bash
python scripts/verify_workbooks.py
```

---

## Azərbaycanca qısa xülasə

Bu repozitoriya Data Analitika üzrə Excel dərslərinin əsas mövzularını əhatə edən işlək `.xlsx` faylları, formul qeydləri və kiçik büdcə-satış keysindən ibarətdir. Nümunə kimi şərti Bakı ofis ləvazimatları topdansatış şirkətinin məlumatları (`data/`) götürülüb.

Əhatə olunan bölmələr:
- `01-cleaning-and-basics`: boşluqların, hərf registrinin, dublikat və boş xanaların təmizlənməsi (`TRIM`, `PROPER`, `IF`, `IFERROR`).
- `02-lookups-and-aggregations`: `INDEX`/`MATCH`, `SUMIFS`, `COUNTIFS`, `AVERAGEIFS` ilə region və kateqoriya xülasələri.
- `03-mini-case-sales-budget`: `Actual vs Budget` fərq cədvəli, aylıq satış/mənfəət hesabatı və Pivot Table yoxlama siyahısı.

Bütün `.xlsx` fayllarında canlı Excel formulları və köhnə Excel versiyaları ilə uyğun sintaksis istifadə olunub.
