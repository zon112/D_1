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
| File | What it is |
|---|---|
| `analysis.ipynb` | All our analysis in one notebook: cleaning, trends, what drives rents, best value |
| `app.py` | Our Streamlit dashboard |
| `data/` | The original data files (never edited) |
| `slides.pdf` | Our presentation slides |
| `README.md` | This file: how to run everything, our datasets, cleaning, write-up and AI use |

## How to run it
1. Install Python 3.11 or newer, then open a terminal in this folder and run:
   ```
   pip install pandas matplotlib seaborn streamlit notebook
   ```
2. **Analysis:** open `analysis.ipynb` (in Jupyter or VS Code) and run all cells from top to bottom. It takes under a minute. All cleaning, charts and results appear inside the notebook.
3. **Dashboard:** in the same folder, run:
   ```
   streamlit run app.py
   ```
   The app opens in your browser. It reads the files in `data/`, so it also works offline (only the map background needs internet).

## Dataset declaration
| ID | Dataset | Source | Link | Accessed | Licence | Rows |
|---|---|---|---|---|---|---|
| A | Renting Out of Flats from Jan 2021 | HDB | https://data.gov.sg/datasets/d_c9f57187485a850908655db0e8cfe651/view | 14 Dec 2026 | Singapore Open Data Licence v1.0 | 218,650 (Jan 2021 – Nov 2026) |
| B | Median Rent by Town and Flat Type | HDB | https://data.gov.sg/datasets/d_23000a00c52996c55106084ed0339566/view | 14 Dec 2026 | Singapore Open Data Licence v1.0 | 13,461 (2005-Q2 – 2026-Q3) |
| C | HDB Property Information | HDB | https://data.gov.sg/datasets/d_17f5382f26140b1fdae0ba2ef6239d2f/view | 14 Dec 2026 | Singapore Open Data Licence v1.0 | 13,392 blocks |
| D | Graduate Employment Survey – NTU, NUS, SIT, SMU, SUSS & SUTD | MOE | https://data.gov.sg/datasets/d_3c55210de27fcccda2ed0c63fdd2b352/view | 14 Dec 2026 | Singapore Open Data Licence v1.0 | 1,550 (2013 – 2024) |
| E | OneMap Search API (town locations, saved as `data/town_coords.csv`) | SLA | https://www.onemap.gov.sg/apidocs/ | 14 Dec 2026 | OneMap Terms of Use | 27 towns |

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

## Write-up

We wanted to answer a question that matters to young people: where should a fresh graduate rent, now that HDB rents have risen so much? We used HDB's record of every approved rental since 2021, compared each town's median rent in 2021 with the latest 12 months, and then tested what the fastest-rising towns had in common. To make the answer useful for a young renter, we added graduate salaries from MOE and each town's distance to the city centre from OneMap.

Our first challenge was messy and missing data. HDB hides median rents when there are fewer than 20 rentals, so about half of the median rent table was blank. We left those gaps empty instead of guessing, and we only compared towns that had at least 30 rentals in both periods. We also found 644 extreme rents and 1,742 identical rows. We kept them, because we used medians and the rows could be real.

Our second challenge was joining datasets. The rental data has no flat age, so we matched each rental to HDB's list of blocks using the block number and street name. 99.91% matched, and we checked that no rows were duplicated.

Our third challenge was not overclaiming. Distance, cheap rents and newer flats all moved together, so we described them as one "catch-up" pattern instead of three causes. Our idea that new supply would slow rents turned out to be wrong, and we reported that too.

## Use of AI

The datathon rules ask every team to record all AI use, however small. We used AI assistants as helpers during this project; this is our complete log. The earlier separate notebooks named below (01_clean, 04_value, 05_geocode, 03_drivers) were later combined into `analysis.ipynb` and are still visible in the repo history.

| Date | Member | AI tool | What we asked | What we used | How we checked it |
|---|---|---|---|---|---|
| 14 Dec 2026 | CYYJ | Claude | Read the briefing doc and workshop slides; plan datasets, roles and timeline; write the four team briefs; set up this repo; write the 03_drivers notebook cells | Overall plan, dataset choice, briefs, repo structure, drivers notebook code | Checked dataset links and rules against the official brief; will verify notebook output once data is ready |
| 14 Dec 2026 | PZM | Claude Code (Claude Opus 5.5, desktop app agent) | Do Sessions 1–2 of PZM_BRIEF: download datasets A–D, write and run 01_clean.ipynb, draft DATA_QUALITY.md, DATASETS.md and chart notes | Downloaded files (via data.gov.sg API), 01_clean.ipynb code, rent_boxplot.png, draft .md text | Notebook re-run from scratch with no errors; row counts checked against the brief (~219k rows, 27 towns, 6 flat types, Jan 2021 – Nov 2026); join row count unchanged; PZM to read every line |
| 15 Dec 2026 | PZM | Claude Code (Claude Opus 5.5, desktop app agent) | Do Session 3 of PZM_BRIEF: write and run 04_value.ipynb (value table, value params, value scatter chart), draft chart notes; pull teammates' files and push PZM files | 04_value.ipynb code, value_table.csv, value_params.csv, value_scatter.png, CHART_NOTES text | Notebook re-run from scratch with no errors or warnings; all 27 towns in town_coords match rentals; no missing distances or bedrooms; label positions checked by eye on the chart; PZM to read every line |
| 14 Dec 2026 | KZP | Claude Code (Claude Opus 5.5) | Explain the brief, clone the repo, collect event rules and links from Discord and the official documents | Explanations and a personal notes file | Claude compared them with the official datathon document and form |
| 14 Dec 2026 | KZP | Claude Code (Claude Opus 5.5) | Write `05_geocode.ipynb` (town coordinates) | Whole notebook drafted by AI from the team brief | KZP ran it on the real OneMap. Claude read the matches, found 5 wrong places (e.g. Punggol Coast for Punggol) and changed the search; KZP re-ran it and Claude rechecked all 27 matches. KZP's code review is still to do |
| 14 Dec 2026 | KZP | Claude Code (Claude Opus 5.5) | Write and test `app.py` (all four tabs) | Whole app drafted by AI from the team brief | Claude ran tests with stand-in files (all options, extreme inputs, missing files); KZP's review is still to do |
| 17 Dec 2026 | CYYJ | Claude | Combine all work into one notebook (analysis.ipynb), write the Streamlit app (app.py), the slides and speaker script, and first drafts of this README and the write-up | All of these, as drafts we then reviewed | Ran the notebook top to bottom with no errors; tested the app with every option and extreme inputs (very low budget, one matching town, low salary); checked every number on the slides against the notebook output; CYYJ to read every line and rewrite the write-up in own words |
