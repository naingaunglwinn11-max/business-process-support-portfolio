# Business Process Support Sales Analysis

An HND project that uses pandas, Matplotlib and Seaborn to turn sales exports into branch, payment, month and product summaries.

![Synthetic dashboard preview of branch sales and monthly trends](figures/synthetic-sales-dashboard.png)

The pictured dashboard is a Matplotlib preview of the fictional data. The academic submission used Power BI and Excel. The original PBIX, workbook, dataset, and screenshots remain private because redistribution permissions are unverified.

## Reproduce the public demo

From the repository root, install [requirements.txt](requirements.txt) in a virtual environment and open [sales-analysis.ipynb](sales-analysis.ipynb) in Jupyter. The [sample generator](generate_sample.py) recreates the included CSV. The spelling `brench` preserves the notebook's original input schema.

## Verification

| Edition | Input | Executed code cells |
| --- | --- | ---: |
| Academic reproduction | 5,489 local coursework rows | 12 passed |
| Public demonstration | 240 synthetic records | 12 passed |

The academic reproduction verified Python analysis against a local copy. Public demonstration figures are fictional. Power BI Desktop was unavailable for report refresh or runtime verification.

## Business recommendations

- Pair net sales with transaction counts and average basket value before reallocating stock or staff across branches.
- Account for seasonality and incomplete months when using sales trends for ordering.
- Compare payment mix with fees and refunds before making channel decisions.
- Reconcile branch, payment and product summaries to the same total before reporting.

## Technical walkthrough

![Architecture and verification diagram](docs/architecture.png)

[Read the implementation and verification notes](docs/technical-notes.md).

## Academic report excerpts

Read the [selected original report pages](docs/academic-report-excerpts.pdf) for the Excel, CSV, Python and Power BI workflow and related business recommendations. The public notebook uses the separate fictional dataset.
