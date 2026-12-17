# HDB Rent Explorer
BuildingBloCS Datathon 2026

Our question: which HDB towns and flat types had the fastest rent increase, why, and where should a fresh grad rent?

**Short answer:** the cheaper outer towns went up the most (Jurong West 4-room +66.7% since 2021). For a fresh grad the best deal is sharing a 4-room with 2 friends in a town like Hougang, Serangoon or Marine Parade, around $1,070-1,170 each a month.

## Files
- `analysis.ipynb` - cleaning, charts and analysis
- `app.py` - the streamlit dashboard
- `data/` - the csv files we used
- `slides.pdf` - our slides

## How to run
```
pip install pandas matplotlib seaborn streamlit notebook
```
- for the analysis, open `analysis.ipynb` and run all cells
- for the dashboard, run `streamlit run app.py`

## Datasets
All accessed on 14 Dec 2026.

- Renting Out of Flats from Jan 2021, by HDB - https://data.gov.sg/datasets/d_c9f57187485a850908655db0e8cfe651/view (Singapore Open Data Licence v1.0)
- Median Rent by Town and Flat Type, HDB - https://data.gov.sg/datasets/d_23000a00c52996c55106084ed0339566/view (Singapore Open Data Licence v1.0)
- HDB Property Information (HDB), we used it for flat age - https://data.gov.sg/datasets/d_17f5382f26140b1fdae0ba2ef6239d2f/view , licence: Singapore Open Data Licence v1.0
- Graduate Employment Survey from MOE: https://data.gov.sg/datasets/d_3c55210de27fcccda2ed0c63fdd2b352/view (Singapore Open Data Licence v1.0)
- OneMap search by SLA for the town locations (saved in `data/town_coords.csv`) https://www.onemap.gov.sg/apidocs/ - OneMap Terms of Use

cleaning steps and why we did them are in the notebook.

## Write-up
We compared every town's median rent in 2021 with the last 12 months using HDB rental data, then looked at what the fastest rising towns have in common. We also added MOE graduate salaries and the distance to the city so we can say where a fresh grad gets best value.

The data was messy. Around half of HDB's median rent table was hidden because there was too few rentals, we left those blank instead of guessing and only compared towns with at least 30 rentals in both periods. The rental data also dont have flat age, so we matched each rental to HDB's block list by block and street name, 99.91% matched.

Lastly distance, cheap rent and flat age all move together so we cant say which one is the real cause. We called it a "catch up" pattern instead. We also thought new flats would slow rents but it was wrong, so we said that too.

## AI use
We used Claude (an AI assistant) to help us plan, write the code, make the slides and draft this README. We ran and checked everything ourselves and went through the code so we can explain it.
