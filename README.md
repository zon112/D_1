# HDB Rent Explorer
BuildingBloCS Datathon 2026 - group D_1

our project looks at which HDB towns and flat types had rent go up the fastest since 2021, why, and where a fresh grad should rent.

basically the cheaper towns further from the city went up the most (Jurong West 4-room +66.7%), it looks like they were catching up. for a fresh grad the best deal is sharing a 4-room with 2 friends in Hougang, Serangoon or Marine Parade, around \$1,070-1,170 each per month.

## how to run it
you need python. first install the libraries:
```
pip install -r requirements.txt
```
then start the dashboard:
```
streamlit run app.py
```
it opens in your browser (http://localhost:8501). if streamlit is "not found" try `python -m streamlit run app.py`

for the analysis just open `analysis.ipynb` (VS Code, Jupyter or Colab) and run all the cells. keep it in the same folder as `data/`

## files
- app.py is the streamlit dashboard
- analysis.ipynb is where we did the cleaning, charts and analysis
- data/ has the csv files. rentals_clean.csv is the cleaned one made by the notebook
- slides.pdf is our slides

## datasets
we got all of these on 14 Dec 2026

1. Renting Out of Flats from Jan 2021 (HDB) - https://data.gov.sg/datasets/d_c9f57187485a850908655db0e8cfe651/view - Singapore Open Data Licence v1.0. this is our main data, every HDB rental since 2021
2. Graduate Employment Survey (MOE) - https://data.gov.sg/datasets/d_3c55210de27fcccda2ed0c63fdd2b352/view - Singapore Open Data Licence v1.0. we used it for fresh grad salary
3. OneMap search (SLA) - https://www.onemap.gov.sg/apidocs/ - OneMap Terms of Use. we used it to get where each town is, saved in data/town_coords.csv

we picked these because they are official government data so we can trust them. we didnt use URA private rents (too expensive for fresh grads) or rental listing websites (those are asking prices, not the real rent).

## cleaning
- no missing rents
- 1,742 rows looked like duplicates but we kept them, theres no unit number so 2 flats in the same block can look the same
- some rents are very high or low (\$300 to \$9,200) but we kept them since we use medians
- we only compared towns with 30+ rentals in both 2021 and the last 12 months
- some MOE salaries were "na" so we dropped those
- we didnt use block and street name because we compare whole towns

## limitations
- rents are what the owners told HDB, and its only whole flats, so rent per person assumes 1 person per bedroom
- distance is a straight line, not travel time
- the salary (\$4,400) is the median for uni grads before CPF, so take-home pay is lower
- only 26 towns so the links we found are correlations, not proof
