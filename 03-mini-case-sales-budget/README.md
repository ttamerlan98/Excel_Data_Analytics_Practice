# 03 - Mini-Case: Sales and Budget Variance Report

Workbook: `sales_budget_report.xlsx`

Sheets:
- `Executive_Summary`: KPI banner row, monthly Actual vs Budget variance table, category Actual vs Budget table, and `Region x Category` net sales matrix — all driven by live Excel formulas referencing `Orders_Clean` and `Monthly_Budget`.
- `Orders_Clean`: 120 deduplicated orders (Sep-Dec 2026) enriched with `INDEX`/`MATCH`.
- `Products`: 12-SKU catalog.
- `Monthly_Budget`: 16 monthly category revenue targets.

## Verified Summary Numbers

Headline KPIs:
- Total Net Sales: **14,077.84 AZN**
- Gross Profit: **5,322.24 AZN** (37.8% gross margin)
- Total Budget: **13,370.00 AZN**
- Net Variance: **+707.84 AZN** (+5.3% above budget)

Monthly Actual vs Budget:

| Month | Orders | Actual (AZN) | Budget (AZN) | Variance (AZN) | Variance % | Gross Profit (AZN) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2026-09 | 34 | 3,019.50 | 3,030.00 | -10.50 | -0.3% | 1,114.90 |
| 2026-10 | 33 | 4,974.54 | 4,510.00 | +464.54 | +10.3% | 1,832.14 |
| 2026-11 | 25 | 2,510.75 | 2,400.00 | +110.75 | +4.6% | 1,018.45 |
| 2026-12 | 28 | 3,573.05 | 3,430.00 | +143.05 | +4.2% | 1,356.75 |

Category Actual vs Budget:

| Category | Orders | Actual (AZN) | Budget (AZN) | Variance (AZN) | Variance % | Margin % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Paper | 37 | 2,414.67 | 2,280.00 | +134.67 | +5.9% | 34.0% |
| Stationery | 37 | 1,499.42 | 1,510.00 | -10.58 | -0.7% | 42.6% |
| Desk Tech | 23 | 2,842.80 | 2,820.00 | +22.80 | +0.8% | 43.4% |
| Furniture | 23 | 7,320.95 | 6,760.00 | +560.95 | +8.3% | 35.9% |

Notes:
- Furniture generates 52.0% of total revenue from only 23 orders (high ticket size), while Desk Tech and Stationery hold the highest margins (43.4% and 42.6%).
- Three of four months finished above budget; September missed by 10.50 AZN (-0.3%).

## Pivot Table Practice Checklist
1. Select `Orders_Clean!A1:P121` -> **Insert -> PivotTable**.
2. Drag `region` to Rows, `category` to Columns, and `net_sales_azn` to Values (Sum) to reproduce the matrix.
3. Add a **Timeline** or **Slicer** on `month` and `channel` for interactive filtering.
4. Insert a clustered column chart comparing Monthly Actual vs Budget from `Executive_Summary!A8:D12`.

## Azərbaycanca qısa xülasə
Bu mini-keysdə sentyabr-dekabr 2026 dövrü üçün faktiki satışlarla büdcə hədəfləri (`Actual vs Budget`), aylıq və kateqoriya üzrə fərqlər və `Region x Category` matrisi qurulub. Bütün nəticələr `Executive_Summary` səhifəsində canlı Excel formulları ilə hesablanır.
