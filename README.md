# HDB Rent Explorer
BuildingBloCS Datathon 2026, group D_1

we looked at which HDB towns and flat types had the fastest rent increase, what the fast ones have in common, and where a fresh grad should rent.

**short answer:** the cheaper outer towns went up the most (Jurong West 4-room +66.7% since 2021), they were kind of catching up to the rest. For a fresh grad the best deal is to share a 4-room with 2 friends in Hougang, Serangoon or Marine Parade, its around $1,070-1,170 each a month.

## whats inside
- `app.py` - our streamlit dashboard (4 tabs: overview, fastest risers, what is linked to it, best-value finder)
- `analysis.ipynb` - all the cleaning, charts and analysis. run it top to bottom
- `data/` - the csv files we downloaded, plus `rentals_clean.csv` which is our cleaned version (the notebook makes it)
- `requirements.txt` - libraries you need
- `slides.pdf` - our slides

## how to run the dashboard
1. install the libraries (only need to do once)
```
pip install -r requirements.txt
```
2. run it
```
streamlit run app.py
```
it should open in your browser at http://localhost:8501

if it says streamlit is not found, try `python -m streamlit run app.py` instead. (on windows if you have more then one python, use the same one that pip used)

the notebook can be opened in VS Code, Jupyter or Google Colab, just keep it in the same folder as `data/`.

## datasets we used
we accessed all of them on 14 Dec 2026.

- Renting Out of Flats from Jan 2021, by HDB - https://data.gov.sg/datasets/d_c9f57187485a850908655db0e8cfe651/view (Singapore Open Data Licence v1.0)
- Median Rent by Town and Flat Type, HDB - https://data.gov.sg/datasets/d_23000a00c52996c55106084ed0339566/view (Singapore Open Data Licence v1.0)
- HDB Property Information (HDB), we used it for flat age - https://data.gov.sg/datasets/d_17f5382f26140b1fdae0ba2ef6239d2f/view , licence: Singapore Open Data Licence v1.0
- Graduate Employment Survey from MOE, for fresh grad salary: https://data.gov.sg/datasets/d_3c55210de27fcccda2ed0c63fdd2b352/view (Singapore Open Data Licence v1.0)
- OneMap search by SLA for where each town is (saved in `data/town_coords.csv`) https://www.onemap.gov.sg/apidocs/ - OneMap Terms of Use

why these ones: theyre all official government data so we trust them, and the HDB rental data has every approved rental by month and block which is exactly what the question asks about. the other 3 we added for flat age, salary and distance. we didnt use URA private rents (too expensive for a fresh grad anyway) or rental listing websites (those are asking prices, not the real rent).

## cleaning (short version)
the full steps and why we did them are in the notebook, but basically:
- no missing or zero rents, so nothing to remove
- we kept the 644 outliers and 1,742 identical rows because we only use medians and they can be real rentals
- HDB hides the median when theres too few rentals ("na" or "-"), we left those blank and didnt guess
- we only compare a town if it has 30+ rentals in both periods
- matched each rental to its block to get flat age, 99.91% matched

## things to note
- rents are what owners declared to HDB, and its whole flats only. so rent per person assumes 1 person per bedroom
- distance is a straight line to Raffles Place, not travel time
- only 26 towns, so the links we found are correlations not proof
