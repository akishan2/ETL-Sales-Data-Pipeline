README.md
# ETL Sales Data Pipeline

A Python-based ETL (Extract, Transform, Load) project that processes raw sales data, performs data quality checks, stores cleaned data in an SQLite database, and generates sales reports and visualizations.

## Project Overview

This project automates the processing of sales data through six stages:

1. **Extract:** Read raw sales data from a CSV file using Pandas.
2. **Transform:** Remove duplicates, handle missing values, clean invalid records, and calculate total sales.
3. **Validate:** Check data quality and verify required fields.
4. **Load:** Store cleaned data in an SQLite database.
5. **SQL Analysis:** Analyze revenue, top-performing products, regions, and average order value.
6. **Visualization:** Generate charts to understand sales performance.

## Technologies Used

- Python
- Pandas
- SQLite
- SQL
- SQLAlchemy
- Matplotlib
- Pytest
- Git and GitHub

## Project Structure

```text
ETL-Sales-Data-Pipeline/
│
├── data/
│   └── raw/
│       └── sales_data.csv
│
├── etl/
│   ├── __init__.py
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
│   ├── load.py
│   └── logger.py
│
├── reports/
│   ├── sales_analysis.py
│   ├── visualize_sales.py
│   ├── revenue_by_product.png
│   ├── revenue_by_region.png
│   └── sales_by_category.png
│
├── tests/
│   └── test_etl.py
│
├── main.py
├── verify_database.py
├── requirements.txt
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Open the project folder:

```bash
cd ETL-Sales-Data-Pipeline
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it on macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run the Pipeline

Execute:

```bash
python main.py
```

The pipeline will extract, clean, validate, and load the data. It will then perform SQL analysis and generate visualizations.

## Run Automated Tests

Execute:

```bash
python -m pytest tests/test_etl.py -v
```

The project includes nine automated tests covering data transformation and validation.

## Sample Results

| Metric | Result |
|---|---:|
| Raw records | 16 |
| Clean records | 10 |
| Removed records | 6 |
| Total revenue | ₹234,175.00 |
| Top product | Laptop |
| Top region | South |
| Average order value | ₹23,417.50 |
| Total orders | 10 |

## Visualizations

### Revenue by Product

![Revenue by Product](reports/revenue_by_product.png)

### Revenue by Region

![Revenue by Region](reports/revenue_by_region.png)

### Sales by Category

![Sales by Category](reports/sales_by_category.png)

## Logging

The project uses Python's logging module to record pipeline execution details.

Log file location:

```text
logs/pipeline.log
```

## Future Improvements

- Schedule automatic ETL execution.
- Connect to external sales data sources.
- Build an interactive sales dashboard.
- Add more data quality checks.
- Support larger datasets.

## Author

Kishan
