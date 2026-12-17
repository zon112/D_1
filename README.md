# HDB Rent Explorer — BuildingBloCS Datathon 2026

**Team:** CYYJ · PZM · CGT · KZP

## The question
Rents are rising in Singapore. Which HDB towns and flat types have seen the fastest increases, what is linked to them, and where would a young renter find the best value?

## Our answer in one sentence
Rents rose fastest in the cheaper outer towns as they caught up with the rest. A fresh graduate gets the best value by **sharing a 4-room flat with two friends** in a mid-distance town such as **Hougang, Serangoon or Marine Parade**: about S$1,070–1,170 each per month, under 30% of a typical fresh-grad salary.

## Key findings
- The median HDB rent rose **52%**, from S$2,100 (2021) to S$3,200 (Dec 2025 – Nov 2026). Most of that came in 2021–2023 (+43%); it has risen only 7% since.
- The fastest 4-room rises were all in outer towns: **Jurong West +66.7%**, Pasir Ris +63.4%, Sembawang, Choa Chu Kang and Woodlands +63.2%. The slowest was Serangoon (+47.8%).
- The towns that surged most in 2021–23 have **barely risen since** (r = −0.79 between the two periods).
- Growth is linked to **distance from the city centre** (r = 0.67), a **low 2021 rent** (r = −0.53) and **newer flats** (r = −0.46). These three move together, so we read them as one pattern: cheaper outer towns caught up. This is a correlation across 26 towns, not proof.
- More flats becoming rentable after their 5-year Minimum Occupation Period (MOP) did **not** slow rents (r = 0.22, weak).
- Three friends sharing a 4-room pay about **S$1,150 each** in a typical town, compared with S$1,425 each for two people in a 3-room. This stays under 30% of a fresh grad's S$4,400 salary in **22 of 26 towns**.

## What's in this repo
| File / folder | What it is |
|---|---|
| `analysis.ipynb` | All our analysis in one notebook: cleaning, trends, drivers, best value |
| `app.py` | The Streamlit dashboard |
| `requirements.txt` | Python libraries needed |
| `data/raw/` | The original downloads (never edited) |
| `data/clean/` | Cleaned data (made by `analysis.ipynb`) |
| `outputs/` | Result tables used by the app (made by `analysis.ipynb`) |
| `charts/` | All charts (made by `analysis.ipynb`) |
| `slides/` | Our presentation slides (PDF) |
| `WRITEUP.md` | Our write-up |
| `AI_USE_LOG.md` | Every use of AI in this project |

## How to run it
1. Install Python 3.11 or newer, then open a terminal in this folder and run:
   ```
   pip install -r requirements.txt
   ```
2. **Analysis:** open `analysis.ipynb` (in Jupyter or VS Code) and run all cells from top to bottom. It takes under a minute and rebuilds everything in `data/clean/`, `outputs/` and `charts/`.
3. **Dashboard:** in the same folder, run:
   ```
   streamlit run app.py
   ```
   The app opens in your browser. It only reads the saved files, so it also works offline (only the map background needs internet).

## Dataset declaration
| ID | Dataset | Source | Link | Accessed | Licence | Rows |
|---|---|---|---|---|---|---|
| A | Renting Out of Flats from Jan 2021 | HDB | https://data.gov.sg/datasets/d_c9f57187485a850908655db0e8cfe651/view | 14 Dec 2026 | Singapore Open Data Licence v1.0 | 218,650 (Jan 2021 – Nov 2026) |
| B | Median Rent by Town and Flat Type | HDB | https://data.gov.sg/datasets/d_23000a00c52996c55106084ed0339566/view | 14 Dec 2026 | Singapore Open Data Licence v1.0 | 13,461 (2005-Q2 – 2026-Q3) |
| C | HDB Property Information | HDB | https://data.gov.sg/datasets/d_17f5382f26140b1fdae0ba2ef6239d2f/view | 14 Dec 2026 | Singapore Open Data Licence v1.0 | 13,392 blocks |
| D | Graduate Employment Survey – NTU, NUS, SIT, SMU, SUSS & SUTD | MOE | https://data.gov.sg/datasets/d_3c55210de27fcccda2ed0c63fdd2b352/view | 14 Dec 2026 | Singapore Open Data Licence v1.0 | 1,550 (2013 – 2024) |
| E | OneMap Search API (town locations) | SLA | https://www.onemap.gov.sg/apidocs/ | 14 Dec 2026 | OneMap Terms of Use | 27 towns |

Licence text: https://data.gov.sg/open-data-licence

**Why these datasets:** A and B are HDB's official rental records (A since 2021, B for the longer history since 2005). C lists **every** HDB block with the year it was completed, so we can find each rented flat's age and how many flats recently became rentable. Resale data only covers blocks that happened to be sold. D tells us what a fresh graduate earns. E gives each town's distance to the city centre.

**Rejected:** URA private rents (mostly beyond a young renter's budget, and not by HDB town); listing sites such as PropertyGuru (asking prices, not agreed rents, and not open data); Census 2020 (too old).

**Event sources used on the timeline chart:** CAAS, "Singapore Reopens Borders to All Fully Vaccinated Travellers" (24 Mar 2022); MND/MAS/HDB property market measures (30 Sep 2022); MND written answer on HDB rents (6 Aug 2024).

## Data cleaning
| Dataset | What we checked | Rows affected | What we did | Why |
|---|---|---|---|---|
| A | Rent blank or ≤ S$0 | 0 of 218,650 | Checked, none found | Impossible values would distort medians |
| A | Very high / very low rents (1.5 × IQR rule, per flat type) | 486 high, 158 low (0.3%) | Kept | We use medians, which barely move; high rents can be real |
| A | Identical rows | 1,742 (0.8%) | Kept | Two flats in one block can rent for the same price in the same month |
| A | Town names, spacing and capitals | 27 towns | Made UPPERCASE, spaces removed | One spelling per town, so joins work |
| B | `na` (HDB hides medians with fewer than 20 rentals) and `-` (no rentals) | 3,566 and 3,397 | Left blank | Filling them in would invent data |
| B | Flat types written `3-RM`, `EXEC` | All rows | Renamed to `3-ROOM`, `EXECUTIVE` | Same labels as dataset A |
| C | Non-residential blocks | 2,575 | Removed | Not homes |
| C | Public rental flats inside blocks | 65,249 flats | Taken out of "sold" flats | Owners can't rent these out |
| C | Town given as a code (e.g. `TAP`) | All rows | Changed to the full name | To match dataset A |
| A↔C | Rentals that couldn't be matched to a block | 197 (0.09%) | Flat age left blank | Those blocks aren't in dataset C |
| D | Salary written as `na` | 105 | Dropped | Can't use a missing salary |

## Method and assumptions
- **Typical rent = median** (the middle value), not the average.
- **Growth** compares 2021 with the latest 12 months (Dec 2025 – Nov 2026). A town + flat type is only compared if it had **30 or more rentals in both periods** (95 of 125 groups).
- **Drivers:** correlation (r, from −1 to +1) between each town's 4-room rent growth and its distance to the CBD, 2021 rent, median flat age and new-supply share. We read under 0.3 as weak, 0.3–0.6 as moderate and over 0.6 as strong.
- **New-supply share** = sold flats in blocks completed 2016–2021 ÷ all sold flats in the town. Owners must live in a flat for 5 years before renting it out, so these flats became rentable around 2021–2026.
- **Rent per person** = median rent ÷ bedrooms (2-room = 1, 3-room = 2, 4-room = 3, 5-room = 3), assuming friends share a whole flat.
- **Affordable** = rent per person at most 30% of gross monthly salary (a common rule of thumb, not an official rule). The salary is the median of all university courses' median gross pay in the 2024 survey (S$4,400).
- **Distance** = straight-line km from a main MRT station in each town to Raffles Place MRT.

## Limitations
- Rents are declared by owners; HDB does not check them.
- The data covers whole-flat rentals only: no room rentals and no floor area, so rent per person depends on our bedroom assumption.
- Distance is straight-line, not travel time.
- With 26 towns, our links are correlations, not proof of cause.
- The salary survey covers university graduates only.

## Use of AI
We used an AI assistant (Claude) during this project. Every use is recorded in `AI_USE_LOG.md`.
