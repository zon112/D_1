# HDB Rent Explorer — BuildingBloCS Datathon 2026

**Team:** CYYJ (lead & presenter) · PZM (data) · CGT (trends) · KZP (app)

> 🚧 Work in progress. CYYJ completes this README by Thu 17 Dec (see `briefs/CYYJ_BRIEF.md`, Task 3).

## Question
Which HDB towns and flat types have seen the fastest rent increases, what drives them, and where can a young renter find the best value?

## How to run
1. `git clone https://github.com/zon112/hdb-rent-datathon.git` and `cd hdb-rent-datathon`
2. `pip install -r requirements.txt`
3. Run the notebooks in order (Restart → Run All): `01_clean` → `05_geocode` → `02_trends` → `04_value` → `03_drivers`
4. Start the dashboard: `streamlit run app.py`

## Datasets
See `DATASETS.md` (source, link, access date, licence).

## Use of AI
AI assistants were used as helpers; every use is logged in `docs/AI_USE_LOG_*.md`.
