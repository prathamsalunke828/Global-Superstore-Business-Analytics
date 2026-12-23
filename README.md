# Global Superstore – End-to-End Business Data Analytics & Interactive Dashboard

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/) [![Pandas](https://img.shields.io/badge/Pandas-data%20analysis-150458)](https://pandas.pydata.org/) [![Streamlit](https://img.shields.io/badge/Streamlit-dashboard-FF4B4B)](https://streamlit.io/) [![SQL](https://img.shields.io/badge/SQL-SQLite-003B57)](https://www.sqlite.org/) [![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A reproducible Global Superstore business analytics project covering data loading, cleaning, exploratory analysis, descriptive statistics, SQL, professional charts, and an interactive Streamlit dashboard.

## Dataset status

The supplied `Assesmentno5.docx` contains the finished assessment report and chart images, but it does not contain `Global_Superstore2.csv` or `Global_Superstore2.xlsx`. The project is therefore implemented and ready for the original transaction file, but no new transaction-level findings or charts are claimed until that file is supplied.

Place the original file here:

```text
data/raw/Global_Superstore2.csv
```

or here:

```text
data/raw/Global_Superstore2.xlsx
```

The source assessment is preserved at `reports/source_assessment.docx`, and its stated findings are recorded at `reports/reference_findings.md`.

## Business problem

Management needs to understand how sales growth translates into profit, where losses are concentrated, whether discounting is sustainable, and which products, markets, regions, segments, and shipping patterns deserve attention.

## Technical objectives

- Build an auditable Pandas cleaning pipeline.
- Calculate KPIs, yearly growth, margins, descriptive statistics, correlations, and loss-making lines.
- Demonstrate SQL analysis through a reproducible SQLite database.
- Produce Matplotlib, Seaborn, and Plotly visualizations.
- Provide a filtered, downloadable Streamlit dashboard.
- Keep the implementation understandable for technical interviews.

## Reference findings from the supplied report

The assessment reports 51,290 transaction lines, 25,035 distinct orders, 1,590 customers, 10,292 products, recorded sales of 12,642,501.91, recorded profit of 1,467,457.29, and an 11.6% overall margin for 2011–2014. It identifies Technology as the leading category, Tables as loss-making, discounts of 30% or more as loss-associated, APAC as the largest market, EMEA and Southeast Asia as profitability concerns, and Consumer as the largest segment.

These are documented reference points, not hardcoded outputs. Once the original dataset is added, use the pipeline to validate them. The analysis distinguishes association from causation because discount, product mix, market, cost, and order characteristics may be related.

## Architecture

```text
data/raw/                 Original CSV or Excel input
data/processed/           Generated database and analysis exports
notebooks/                 Reproducible EDA notebook
src/data_cleaning.py      Loading, validation, typing, and quality summary
src/analysis.py           KPIs, grouped metrics, statistics, and loss analysis
src/visualization.py      Matplotlib, Seaborn, and Plotly figures
src/sql_analysis.py       SQLite database creation
dashboard/app.py          Streamlit interface
sql/business_queries.sql  Business SQL queries
reports/                  Source assessment and reference findings
tests/                    Basic unit tests
```

## Installation

```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run the analysis

```bash
python -c "from src.data_cleaning import load_and_clean; from src.analysis import save_outputs; df, quality = load_and_clean('data/raw'); print(quality); save_outputs(df)"
python -c "from src.data_cleaning import load_and_clean; from src.visualization import make_static_charts; df, _ = load_and_clean('data/raw'); print(make_static_charts(df))"
python -c "from src.data_cleaning import load_and_clean; from src.sql_analysis import create_database; df, _ = load_and_clean('data/raw'); print(create_database(df))"
pytest -q
```

## Run the dashboard

```bash
streamlit run dashboard/app.py
```

The dashboard provides KPI cards for sales, profit, margin, orders, and customers; filters for year, region, category, and segment; interactive Plotly charts; product profitability; discount analysis; and a filtered CSV download.

## Business recommendations from the assessment

- Review Tables at SKU level, including pricing, cost, shipping economics, and discounts.
- Add approval guardrails for discounts of 30% or more and use margin-based thresholds.
- Develop targeted profitability plans for Southeast Asia and EMEA.
- Review Furniture cost-to-serve and pricing.
- Scale Technology and strong APAC, EU, and US performance while monitoring margin.
- Add returns, promised delivery dates, customer satisfaction, acquisition cost, and retention data to future reporting.

## Limitations

The original transaction file is not present in the supplied DOCX. The assessment does not state a currency label. Postal Code is missing on most records. The source data does not include all cost, return, delivery-promise, satisfaction, acquisition, or retention drivers. Discount-profit relationships are descriptive and do not establish causation.

## Future improvements

Add automated data-quality checks, a CI workflow, SKU-level margin alerts, cohort retention, RFM segmentation, forecast models, user authentication, and a hosted dashboard.

## License

MIT for the project code. Dataset licensing and attribution remain subject to the original Global Superstore source.
