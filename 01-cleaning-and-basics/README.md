# 01 - Cleaning and Basics

Workbook: `cleaning_practice.xlsx`

Sheets:
- `Raw_Orders`: 122 raw order rows imported from `../data/orders_raw.csv`, including extra spaces, mixed casing, 4 blank/whitespace-only regions, and 2 exact duplicate rows.
- `Cleaning_Formulas`: formula-driven cleanup referencing `Raw_Orders`.

## Key Formulas Used

| Column | Formula | Purpose |
| --- | --- | --- |
| `order_id` | `=TRIM(Raw_Orders!A2)` | Remove stray spaces from IDs |
| `month` | `=LEFT(B2,7)` | Extract `YYYY-MM` period from ISO date |
| `client_clean` | `=PROPER(TRIM(Raw_Orders!C2))` | Normalize client name casing and spaces |
| `sku` | `=UPPER(TRIM(Raw_Orders!D2))` | Standardize SKU codes |
| `region_clean` | `=IF(TRIM(Raw_Orders!E2)="","Unknown",PROPER(TRIM(Raw_Orders!E2)))` | Fill blank/whitespace-only regions explicitly |
| `dup_check` | `=IF(COUNTIFS($A$2:$A$123,A2,$B$2:$B$123,B2,$E$2:$E$123,E2,$H$2:$H$123,H2)>1,"Duplicate","OK")` | Flag duplicate records before removing them |

## Manual Step After Flagging
Filter `dup_check` to `Duplicate` to review matches, then use **Data -> Remove Duplicates** on a copy of the table before loading into downstream lookup/summary sheets.

## Azərbaycanca qısa xülasə
Bu faylda xam CSV cədvəlindəki boşluqların, hərf registrinin, boş region xanalarının və 2 dublikat sətrin Excel formulları ilə (`TRIM`, `PROPER`, `UPPER`, `LEFT`, `IF`, `COUNTIFS`) necə təmizləndiyi göstərilir.
