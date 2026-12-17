# HDB Rent Explorer 🏠
BuildingBloCS Datathon 2026

Which HDB towns and flat types had the fastest rent increases, why, and where should a fresh grad rent?

**Our answer:** the cheaper outer towns rose the most (Jurong West 4-room +66.7% since 2021). For a fresh grad, sharing a 4-room with 2 friends in a town like Hougang, Serangoon or Marine Parade is the best deal, about $1,070-1,170 each per month.

## Files
- `analysis.ipynb` - all our cleaning, charts and analysis
- `app.py` - our streamlit dashboard
- `data/` - the csv files we downloaded
- `slides.pdf` - our slides

## How to run
```
pip install pandas matplotlib seaborn streamlit notebook
```
- analysis: open `analysis.ipynb` and run all cells
- dashboard: `streamlit run app.py`

## Datasets
| Dataset | From | Link | Accessed | Licence |
|---|---|---|---|---|
| Renting Out of Flats from Jan 2021 | HDB | https://data.gov.sg/datasets/d_c9f57187485a850908655db0e8cfe651/view | 14 Dec 2026 | Singapore Open Data Licence v1.0 |
| Median Rent by Town and Flat Type | HDB | https://data.gov.sg/datasets/d_23000a00c52996c55106084ed0339566/view | 14 Dec 2026 | Singapore Open Data Licence v1.0 |
| HDB Property Information | HDB | https://data.gov.sg/datasets/d_17f5382f26140b1fdae0ba2ef6239d2f/view | 14 Dec 2026 | Singapore Open Data Licence v1.0 |
| Graduate Employment Survey | MOE | https://data.gov.sg/datasets/d_3c55210de27fcccda2ed0c63fdd2b352/view | 14 Dec 2026 | Singapore Open Data Licence v1.0 |
| OneMap search (town locations, in `data/town_coords.csv`) | SLA | https://www.onemap.gov.sg/apidocs/ | 14 Dec 2026 | OneMap Terms of Use |

The cleaning steps and our reasons are explained inside `analysis.ipynb`.

## Write-up
We wanted to answer a question that matters to young people: where should a fresh graduate rent, now that HDB rents have risen so much? We used HDB's record of every approved rental since 2021, compared each town's median rent in 2021 with the latest 12 months, and then tested what the fastest-rising towns had in common. To make the answer useful for a young renter, we added graduate salaries from MOE and each town's distance to the city centre from OneMap.

Our first challenge was messy and missing data. HDB hides median rents when there are fewer than 20 rentals, so about half of the median rent table was blank. We left those gaps empty instead of guessing, and we only compared towns that had at least 30 rentals in both periods. We also found 644 extreme rents and 1,742 identical rows. We kept them, because we used medians and the rows could be real.

Our second challenge was joining datasets. The rental data has no flat age, so we matched each rental to HDB's list of blocks using the block number and street name. 99.91% matched, and we checked that no rows were duplicated.

Our third challenge was not overclaiming. Distance, cheap rents and newer flats all moved together, so we described them as one "catch-up" pattern instead of three causes. Our idea that new supply would slow rents turned out to be wrong, and we reported that too.

## AI use
We used Claude (an AI assistant) to help us plan, write the code, make the slides and draft this README. We ran and checked everything ourselves and went through the code so we can explain it.
