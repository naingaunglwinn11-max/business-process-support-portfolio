# Sales notebook and Power BI migration

## Two verification runs

The academic reproduction ran 12 notebook cells with 5,489 original rows. The public notebook separately ran 12 cells using the included 240 fictional rows. The calculations normalize the source schema, parse dates and group net sales by branch, payment, product and period.

## Archived Power BI material

The locally reviewed coursework PBIX artifacts contain legacy report layouts and embedded model components. The inspected variants have one report page each, with 13 or 14 visual containers. This did not establish refreshability, permission to redistribute the model or the ability to replace every original connection. The exports and course screenshots remain private.

Use [the sample Power Query import](synthetic-sales.pq) to load the bundled fictional CSV into a new local report. The query is a new migration aid. Reuse the notebook’s aggregation definitions when reproducing the coursework analysis. Exporting a sanitized edition of the original report requires Power BI Desktop, removal of the original inputs and connection metadata, an examination of visible and hidden objects, and an actual refresh after replacement. [Microsoft PBIP guidance](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview)
