# Customer Churn & Retention Intelligence

**Repository:** `customer-churn-retention-intelligence`

## Business objective
Churn profiling, interpretable logistic regression, retention cohorts and risk segmentation.

## Run locally
```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python python/run_analysis.py
```

The starter generates reproducible **synthetic demonstration data** and analysis outputs under `outputs/`. Replace it with a properly licensed real dataset before presenting findings as real-world evidence. Synthetic results are not evidence of actual business performance.

## Repository contents
- `python/run_analysis.py` — end-to-end analysis starter.
- `sql/schema.sql` — PostgreSQL table design.
- `sql/analysis.sql` — example analytical queries.
- `business_documentation/` — business and requirements templates.
- `outputs/` — generated CSV reports after running the script.

## Portfolio completion checklist
- [ ] Replace synthetic data with a documented, licensed dataset.
- [ ] Add data-quality tests and validation rules.
- [ ] Explain assumptions, definitions and limitations.
- [ ] Build a Power BI dashboard and include screenshots.
- [ ] Add findings supported by calculated results.
- [ ] Add a short demo video and clear setup instructions.
