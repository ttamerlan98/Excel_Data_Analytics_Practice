# 02 - Lookups and Conditional Aggregations

Workbook: `lookups_and_sumifs.xlsx`

Sheets:
- `Orders_Clean`: 120 deduplicated orders enriched from `Products` using `INDEX`/`MATCH`, plus calculated net sales, COGS, gross profit, and margin %.
- `Products`: 12-SKU lookup reference table.
- `Region_Summary`: live `COUNTIFS`, `SUMIFS`, and `AVERAGEIFS` summaries by region and sales channel.
- `Category_KPIs`: live revenue, share %, gross profit, and margin % by product category.

## Key Formulas Used

| Purpose | Formula (`Orders_Clean` / summary sheets) |
| --- | --- |
| Lookup category by SKU | `=INDEX(Products!$C$2:$C$13,MATCH(E2,Products!$A$2:$A$13,0))` |
| Net sales after discount | `=ROUND(I2*L2*(1-J2),2)` |
| Safe margin calculation | `=IFERROR(O2/M2,0)` |
| Conditional revenue sum | `=SUMIFS(Orders_Clean!$M$2:$M$121,Orders_Clean!$G$2:$G$121,A5)` |
| Conditional order count | `=COUNTIFS(Orders_Clean!$G$2:$G$121,A5)` |
| Conditional average order | `=IFERROR(AVERAGEIFS(Orders_Clean!$M$2:$M$121,Orders_Clean!$G$2:$G$121,A5),0)` |

## `XLOOKUP` Equivalent (Microsoft 365 / Excel 2021+)
```excel
=XLOOKUP(E2, Products!$A$2:$A$13, Products!$C$2:$C$13, "Not Found")
```
`INDEX`/`MATCH` is used inside the workbook so it works across older Excel versions and LibreOffice Calc without `#NAME?` errors.

## Azərbaycanca qısa xülasə
Bu bölmədə `Products` cədvəlindən məlumatların `INDEX`/`MATCH` ilə gətirilməsi və region, kanal, kateqoriya üzrə `SUMIFS`, `COUNTIFS`, `AVERAGEIFS` ilə dinamik xülasə cədvəllərinin qurulması yer alır.
