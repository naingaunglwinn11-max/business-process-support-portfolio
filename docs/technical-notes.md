# Sales notebook and Power BI migration

## Two verification runs

The academic reproduction ran 12 notebook cells with 5,489 original rows. The public notebook separately ran 12 cells using the included 240 fictional rows. The calculations normalize the source schema, parse dates and group net sales by branch, payment, product and period.

## Archived Power BI material

The four archived PBIX variants each contain a legacy Report/Layout entry and an embedded DataModel. A local read-only inspection recovered this aggregate layout evidence.

| Archived variant | Pages | Visuals | Representative types |
| --- | ---: | ---: | --- |
| Dashboard assignment | 1 | 13 | KPI cards, line, column and pie charts, table, matrix and map |
| Assignment report | 1 | 14 | KPI cards, clustered bars, line, donut and pie charts, table, slicers and map |
| Nested submission report | 1 | 15 | The assignment report visual mix plus a line and column combination chart |
| Working dashboard | 1 | 14 | KPI cards, line and bar charts, table, map, treemap and advanced slicers |

This inventory establishes the archived report structure. The embedded model, data, original report layouts and coursework screenshots remain private. No Power BI Desktop refresh was performed.

Use [the sample Power Query import](synthetic-sales.pq) to load the bundled fictional CSV into a new local report. The query is a new migration aid. Reuse the notebook’s aggregation definitions when reproducing the coursework analysis. Exporting a sanitized edition of the original report requires Power BI Desktop, removal of the original inputs and connection metadata, an examination of visible and hidden objects, and an actual refresh after replacement. [Microsoft PBIP guidance](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview)
