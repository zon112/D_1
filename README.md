# HDB Rent Explorer 🏠
BuildingBloCS Datathon 2026 — team CYYJ, PZM, CGT, KZP

Our question: rents in Singapore keep going up, so which HDB towns and flat types went up the most, why, and where should a young person (like a fresh grad) rent?

**Short answer:** the cheaper outer towns went up the most (they kind of "caught up" with the rest). For a fresh grad, the best deal we found is sharing a 4-room flat with 2 friends in a town like Hougang, Serangoon or Marine Parade, which works out to around $1,070-1,170 each per month.

## What we found
- median HDB rent went from $2,100 (2021) to $3,200 (Dec 2025 - Nov 2026), up 52%. most of it happened in 2021-2023 (+43%), only +7% since then
- fastest for 4-room: Jurong West +66.7%, then Pasir Ris, Sembawang, Choa Chu Kang, Woodlands (all around +63%). slowest was Serangoon (+47.8%)
- the towns that jumped the most in 2021-23 basically stopped rising after (r = -0.79)
- towns further from the CBD rose more (r = 0.67). but they were also the cheaper towns with newer flats, so we can't say distance *caused* it
- we thought towns with lots of flats just past MOP (more flats available to rent) would rise slower. they didn't (r = 0.22), so that idea was wrong
- 3 friends sharing a 4-room pay about $1,150 each in a normal town, vs $1,425 each for 2 people in a 3-room. sharing a 4-room is under 30% of a fresh grad's pay ($4,400) in 22 of 26 towns

## Files
- `analysis.ipynb` - everything (cleaning, charts, analysis)
- `app.py` - our streamlit dashboard
- `data/` - the original csv files we downloaded (we don't edit them)
- `slides.pdf` - our slides

## How to run
```
pip install pandas matplotlib seaborn streamlit notebook
```
For the analysis, open `analysis.ipynb` and run all the cells (takes less than a minute).

For the dashboard:
```
streamlit run app.py
```
It should open in your browser.

## Datasets
| | Dataset | From | Link | Accessed | Licence |
|---|---|---|---|---|---|
| A | Renting Out of Flats from Jan 2021 (218,650 rows) | HDB | https://data.gov.sg/datasets/d_c9f57187485a850908655db0e8cfe651/view | 14 Dec 2026 | Singapore Open Data Licence v1.0 |
| B | Median Rent by Town and Flat Type (2005-2026) | HDB | https://data.gov.sg/datasets/d_23000a00c52996c55106084ed0339566/view | 14 Dec 2026 | Singapore Open Data Licence v1.0 |
| C | HDB Property Information (every HDB block) | HDB | https://data.gov.sg/datasets/d_17f5382f26140b1fdae0ba2ef6239d2f/view | 14 Dec 2026 | Singapore Open Data Licence v1.0 |
| D | Graduate Employment Survey | MOE | https://data.gov.sg/datasets/d_3c55210de27fcccda2ed0c63fdd2b352/view | 14 Dec 2026 | Singapore Open Data Licence v1.0 |
| E | OneMap search (town locations, saved in `data/town_coords.csv`) | SLA | https://www.onemap.gov.sg/apidocs/ | 14 Dec 2026 | OneMap Terms of Use |

Why these: A and B are HDB's own rent data. We used C to get each flat's age and to count flats that recently became rentable. Most people would use resale prices for that, but resale data only has blocks that were sold, and C has all of them. D is for what a fresh grad earns, E is for distance to the CBD.

We didn't use URA private rents (too expensive for a fresh grad anyway) or PropertyGuru-type sites (those are asking prices, not real rents, and not open data).

Sources for the events on our timeline chart: CAAS (borders reopened 1 Apr 2022), MND/MAS (cooling measures 30 Sep 2022), MND written answer 6 Aug 2024 (rents rose because of COVID construction delays + strong demand).

## Cleaning (what we found and what we did)
- no blank or $0 rents (0 out of 218,650)
- 644 rents were outliers (486 high, 158 low). we **kept** them because we use the median, which doesn't really change, and some flats really are expensive
- 1,742 rows look exactly the same. we **kept** them too, because two flats in the same block can rent at the same price in the same month (there's no unit number to tell)
- in dataset B, HDB writes "na" when there were fewer than 20 rentals (3,566 rows) and "-" when there were none (3,397). we left these blank instead of filling them in, because we didn't want to make up numbers
- dataset B uses "3-RM" etc, so we changed it to "3-ROOM" to match A
- dataset C: removed 2,575 non-residential blocks, took out 65,249 public rental flats (owners can't rent those out), and changed town codes like "TAP" to "TAMPINES"
- joining rentals to blocks (by block + street): 99.91% matched. 197 didn't match, so we left their flat age blank
- dataset D: 105 salaries were "na", so we dropped those

## Assumptions / limitations
- we always use the median rent, not the average
- we only compare a town + flat type if it had at least 30 rentals in both 2021 and the latest 12 months
- rent per person = rent ÷ bedrooms (3-room = 2 bedrooms, 4-room and 5-room = 3). this is our guess because the data has no room rentals
- "affordable" = rent per person is 30% or less of monthly pay. it's a common rule of thumb, not an official rule
- distance is a straight line from a main MRT station in each town to Raffles Place, not actual travel time
- rents are declared by flat owners and HDB doesn't check them
- only 26 towns, so the correlations are just links, not proof
- the salary survey only covers university grads

## Write-up
We wanted to answer a question that matters to young people: where should a fresh graduate rent, now that HDB rents have risen so much? We used HDB's record of every approved rental since 2021, compared each town's median rent in 2021 with the latest 12 months, and then tested what the fastest-rising towns had in common. To make the answer useful for a young renter, we added graduate salaries from MOE and each town's distance to the city centre from OneMap.

Our first challenge was messy and missing data. HDB hides median rents when there are fewer than 20 rentals, so about half of the median rent table was blank. We left those gaps empty instead of guessing, and we only compared towns that had at least 30 rentals in both periods. We also found 644 extreme rents and 1,742 identical rows. We kept them, because we used medians and the rows could be real.

Our second challenge was joining datasets. The rental data has no flat age, so we matched each rental to HDB's list of blocks using the block number and street name. 99.91% matched, and we checked that no rows were duplicated.

Our third challenge was not overclaiming. Distance, cheap rents and newer flats all moved together, so we described them as one "catch-up" pattern instead of three causes. Our idea that new supply would slow rents turned out to be wrong, and we reported that too.

## AI use
The rules say to record all AI use, so here it is. We used Claude (an AI assistant) throughout:
- 14 Dec: planning (picking datasets, splitting the work) and setting up this repo
- 14-15 Dec: PZM and KZP used it to write and test their first notebooks (cleaning, the value table, getting town locations from OneMap) and a first version of the app
- 17 Dec: combining everything into one notebook, the final app, the slides and first drafts of this README and the write-up

How we checked it: we ran everything ourselves from start to end, tested the app with weird inputs (very low budget, low salary, etc), and checked the numbers on the slides against the notebook. We went through the code so we can explain each step.
