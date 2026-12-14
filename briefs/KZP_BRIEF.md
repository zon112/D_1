# KZP — Streamlit App & Map Brief
**BuildingBloCS Datathon 2026 · Team: CYYJ (leader & presenter), PZM, CGT, KZP**
**This file is for KZP. It is complete: assume no other context exists. Read all of it before doing anything.**

---

## 0. HOW KZP USES THIS FILE (for the human)

**Team repo (private until submission):** https://github.com/zon112/hdb-rent-datathon

### 0.1 One-time setup (about 20 minutes)
1. **Accept the GitHub invite:** check your email (or https://github.com/notifications) and accept the invite to `zon112/hdb-rent-datathon`.
2. **Install:**
   - **Python 3.11+** from https://www.python.org/downloads/ (on Windows, tick **"Add Python to PATH"**)
   - **VS Code** from https://code.visualstudio.com/, then the **Python** and **Jupyter** extensions inside VS Code
   - **GitHub Desktop** from https://desktop.github.com/, signed in with your GitHub account
3. **Clone:** in GitHub Desktop, **File → Clone repository** → choose `zon112/hdb-rent-datathon` → put it somewhere easy (e.g. Documents).
4. **Install the libraries:** in VS Code, **File → Open Folder** → the `hdb-rent-datathon` folder. Then **Terminal → New Terminal** and run:
   `pip install -r requirements.txt` (on Mac, use `pip3` if `pip` fails).
5. **Notebooks:** open or create the `.ipynb` file named in Section 8 at the **top level** of the repo. Click **Select Kernel** (top right) → **Python Environments** → the Python you installed.

### 0.2 Every work session
1. **Pull first:** in GitHub Desktop, click **Fetch origin**, then **Pull origin**. This gets your teammates' latest files.
2. **Run Cell 0:** open your notebook and run Cell 0 (Section 6). It shows which team files are READY, MISSING or have WRONG COLUMNS.
3. **Start the AI:** open a new chat in any AI assistant and paste, in one message:
   - **this whole file**
   - the **Cell 0 output**
   - any group-chat updates from teammates since your last session
   - "I am doing Session S_"
4. **Run the code:** the AI gives you the session's code. Paste the cells into your notebook in order, then click **Run All**.
   - If there's an error: paste the error to the AI and replace the cell with its fix.
   - When everything runs: paste the printed results back to the AI.
5. **Read the AI's final reply**, which has 3 parts:
   - **(a) a group-chat message:** copy it into the team group chat;
   - **(b) an AI-log row:** paste it at the bottom of `docs/AI_USE_LOG_KZP.md`;
   - **(c) any text for a `.md` file** this session needs: paste it into that file.
6. **Push:** in GitHub Desktop, tick **only your own files** (Section 5.3), write a short summary (e.g. "PZM: clean rentals"), click **Commit to main**, then **Push origin**.
7. **Understand the code:** read it in your own time, and ask the AI about any line you can't explain. **Judges may ask.**

### 0.3 Can all four of us work at the same time? Yes.
Git lets everyone work in parallel. It only breaks if two people change the **same file**, so:
- Each person edits **only the files they own** (Section 5.3). Never edit a teammate's notebook, CSV or `.md` file.
- **Pull before you start, and push as soon as you finish.**
- If Push says "rejected, fetch first": click **Pull origin**, then **Push origin** again.
- If GitHub Desktop ever shows a **conflict**, stop and message CYYJ. Don't guess.

---

## 1. INSTRUCTIONS FOR THE AI ASSISTANT

You're helping **KZP**, a beginner student on a 4-person datathon team. **You write the code; KZP pastes it, runs it and must be able to explain it.** Four different AI chats (one per member, possibly different AI products) are working in parallel. They stay in sync **only if each follows this brief exactly**. Your goal is to help the team win: score well on the rubric (Section 2.4) and appeal to the judges (Section 3).

**A. Start of session**
1. KZP pastes the **Cell 0 output** (which team files are READY / MISSING / WRONG COLUMNS) and any recent teammate updates. If the Cell 0 output is missing, ask for it first.
2. Reply briefly:
   - ✅ which input files this session needs are ready;
   - ⏳ which aren't, and who owes them (Section 5.3);
   - ⚠️ any WRONG COLUMNS, with who should fix them.
3. Then deliver the session.

**B. Deliver the whole session in one response**
- One response = all the code for the session in Section 8, as **ordered Jupyter cells**. Start each cell with a one-line comment heading, e.g. `# Task 2 – Clean rentals`. Don't repeat Cell 0.
- About **150 lines of code or fewer** per session. After the code, give a short **"What you should see"** list (one line per task).
- If a cell needs a file that isn't ready, still write it, but start its heading with `# RUN LATER – needs <file> from <person>`. Cells above it must run without it.
- **Errors:** reply with **only the corrected cell(s)**.
- If the chat gets long, tell KZP to start a new chat with this brief + a fresh Cell 0 output + "Session S_ done up to Task _".

**C. Code style: extremely simple (the most important rule)**
The team must be able to explain every line, and the organisers discourage AI. The code must look like what the **BuildingBloCS workshop slides** teach, or the most common usage shown in the official pandas / Matplotlib / Seaborn / Streamlit docs.
- Use **only** the functions in **Section 7.2**. If something else is truly unavoidable, say why first and keep it to one line.
- **One step per line.** Plain variable names (`rent_2021`, `latest`, `growth`).
- **Never use:** `lambda`, list or dict comprehensions, `.apply()`, `.agg()` with dicts, `.assign()`, method chains longer than 2 calls, classes, regex, f-string formatting tricks, `try/except`, type hints, or custom functions (the only exception is KZP's app, which may use `@st.cache_data` loader functions).
- **Comments:** only the one heading line per cell, plus at most one short comment where a line is not obvious.
- Use **exact** file names, column names, metric names and chart names (Sections 5.3 and 8). Paths are **relative to the repo's top folder**, e.g. `pd.read_csv('data/clean/rentals_clean.csv')`.
- `print(df.shape)` after each cleaning step. Print every number that matters (row counts, medians, r values).
- Charts follow Section 7.3.
- Explain code only when KZP asks, in plain English a 15-year-old understands.

**D. End of session: your final reply has exactly these parts**
1. **Group-chat message** (in a code block for easy copying). Keep to this format:
```
[KZP – Session S_ done]
DONE: <what was finished>
FILES TO PUSH: <exact paths>
KEY NUMBERS: <row counts, latest month, key results others need>
DECISIONS (for CYYJ's write-up): <each decision → why, in one plain sentence each, with real numbers>
NEXT / NEEDS: <what's left; who needs to do what>
PROBLEMS SEEN: <anything wrong in teammates' files, or "none">
```
2. **AI-log row** for `docs/AI_USE_LOG_KZP.md`:
   `| <date> | <AI tool> | <what we asked> | <what we used> | <how we checked it> |`
3. **Any `.md` text** this session must add (e.g. DATA_QUALITY.md, DATASETS.md, CHART_NOTES), in a code block, with the target file named.
4. **The list of files to tick in GitHub Desktop** before pushing.

**E. Sync rules: never break these**
1. **Never rename** a file, column, metric, chart or notebook from this brief. Never add or remove contract columns (Section 5.3).
2. **Never change a definition** (Section 7.1).
3. **Town spelling master = dataset A** as cleaned by PZM. Every other file uses the same spellings.
4. If the real data differs from what this brief expects (e.g. a different column name), **adapt the code but keep the outputs identical to the contract**, and report it under PROBLEMS SEEN.
5. If something truly can't be done as written, **don't invent a different approach**. Do everything else and report "BLOCKER: …" so KZP can alert CYYJ.
6. **Never invent numbers or facts.** Outside facts need a real source link KZP can check.
7. Relationships are "**associated with**", never "caused", with one alternative explanation each.
8. Never put passwords, tokens or API keys in any file.
9. **Don't write the WRITEUP.** CYYJ writes it.

---

## 2. ABOUT THE DATATHON

### 2.0 Official links (the human can open these; an AI may not be able to)
| What | Link |
|---|---|
| **Datathon briefing doc** (problem, rubric, submission rules, judging schedule, code of conduct) | http://docs.google.com/document/d/1w2c3kYzm5EWMKtADGjUzKV0-tNi_bsX8Tvo-ZTrWQPs/edit?tab=t.0#heading=h.sji1uojaue3g |
| Workshop slides: **Python** | https://docs.google.com/presentation/d/1vp1FYFVu2bBxGdNipioncmrA8LB8BuTLXehDCioHrTo/edit |
| Workshop slides: **NumPy** | https://docs.google.com/presentation/d/12aiqs2HfH6hH5QUdDXiJ6xYh-e_oJwgtx-PIk06wooE/edit |
| Workshop slides: **pandas** | https://docs.google.com/presentation/d/1wST9LQfjrZjMdDR2wLHXKxrFxblaCkXfM9qjKAsGxeQ/edit |
| Workshop slides: **Matplotlib + Seaborn** | https://docs.google.com/presentation/d/1p3NVdz18RGJO3mhYBVKDebtIgIq7R8V6ArUF0nilgms/edit |
| Workshop slides: **Streamlit** (HDB resale app example, filtering, OneMap API) | https://docs.google.com/presentation/d/1lzc-pKXT9cQBkbh7IFqIC98F78QHQQybmOxSYM3TV90/edit |
| Team repo | https://github.com/zon112/hdb-rent-datathon |
| data.gov.sg | https://data.gov.sg |
| OneMap API docs | https://www.onemap.gov.sg/apidocs/ |
| pandas docs | https://pandas.pydata.org/docs/ |
| Streamlit docs | https://docs.streamlit.io/ |

### 2.1 What it is
- **BuildingBloCS Datathon 2026**, run alongside BuildingBloCS's December "deconference" workshops. Judges come from **Open Government Products (data.gov.sg), Microsoft, ST Engineering and IBM**.
- The workshops taught the following (judges expect these tools used **well**, not exotic ones):
  - **Python basics, NumPy.**
  - **pandas:** DataFrames, `read_csv`, `head`, `describe`, `loc`, `query`, filtering. The workshop's example dataset was the Graduate Employment Survey.
  - **Matplotlib + Seaborn:** line, bar, barh, histogram, pie and scatter charts; legends, colormaps, annotations; `lineplot`, `countplot`, `barplot`, `boxplot`, `histplot`, KDE.
  - **Streamlit:**
    - widgets: `selectbox`, `multiselect`, `slider`, `select_slider`, text input
    - display: `st.dataframe`, `column_config`, `st.line_chart` / `area_chart` / `scatter_chart`
    - layout: columns, sidebar, tabs
    - logic: filtering with `df.query`, `session_state`, caching
  - **The Streamlit workshop's example:** an HDB resale-price explorer that filtered by town and flat type. It also covered the **OneMap API**: a key from https://www.onemap.gov.sg/apidocs/register that expires in 3 days, a 300 requests/min limit, and the key kept in Streamlit secrets.
- **What this means:** many teams will build a similar "filter by town" app. Ours must stand out through **insight** (drivers, the supply wave, affordability for a young renter).

### 2.2 The problem statement
> **Rents are rising in Singapore.** Identify **which towns and flat types have seen the fastest increases**, **what drives them**, and **where a young renter would find the best value**. Support your answer with **at least one additional dataset** of your choice.

**Organiser background:**
- HDB reported **58,698 active cases** of flats being rented out as at 31 March 2026 (HDB Key Statistics 2025/2026).
- URA reported private rents rose **1.9% over 2025** and **1.3% in Q3 2026**.
- Suggested starting datasets: HDB's "Renting Out of Flats from Jan 2021" and "Median Rent by Town and Flat Type".

### 2.3 Key dates and logistics (Singapore time)
| When | What |
|---|---|
| **Thu 17 Dec, 11:59pm** | Submit the GitHub repo link on the official form. **No edits after submitting; late submissions are rejected.** Team target: **8pm** |
| Thu 17 Dec, before **10pm** | Last chance to report technical problems (Discord ticket) |
| **Fri 18 Dec, 9:30am–12:30pm** | Judging at **T15 Level 6, Rooms 1–4**: **10-min presentation + 5-min Q&A**. Bring your own laptop. **The live Streamlit demo is compulsory.** Organisers check we use the last version from before the deadline |

**Judging slots:** report 30 min before your slot; the 4 teams in each slot use Rooms 1–4.
| Groups | Report | Judged |
|---|---|---|
| D1–D4 | 9:00 | 9:30–9:50 |
| D5–D8 | 9:20 | 9:50–10:10 |
| D9–D12 | 9:40 | 10:10–10:30 |
| D13–D16 | 10:00 | 10:30–10:50 |
| D17–D20 | 10:20 | 10:50–11:10 |
| D21–D24 | 10:40 | 11:10–11:30 |
| D25–D28 | 11:00 | 11:30–11:50 |
| D29–D32 | 11:20 | 11:50–12:10 |
| D33–D36 | 11:40 | 12:10–12:30 |

**Other logistics:**
- After the Streamlit workshop, rooms are open 3:30–5:30pm for team work.
- Questions about rules → Discord ticket.
- Look at the submission form early, submit early, and check every file.

### 2.4 How we're scored (official rubric)
| Criterion | Weight | What judges check |
|---|---|---|
| **Insight & reasoning** | **35%** | Meaningful patterns and why they matter; separating correlation from likely cause; stating assumptions and limitations; combining several data types and angles; specific recommendations that follow from the evidence |
| **Data analysis & technical execution** | **30%** | Cleaning missing values, outliers and inconsistent entries, **with reasons**; relevant features, no misleading columns; suitable methods (groupby, correlation, time series); **readable, reproducible code**; accurate, clear Matplotlib/Seaborn charts and a **functional Streamlit dashboard** |
| **Presentation** | **25%** | Clear structure (problem → approach → findings → recommendations); visuals that support the story; explaining dataset choice to a non-technical decision-maker; justifying decisions with data in plain terms; professionalism and timing |
| **Dataset selection** | **10%** | Relevant datasets, why chosen and alternatives rejected; credible sources; quality check (coverage, granularity, missing data, bias, limitations); extra datasets integral (not token) and joined sensibly; every dataset declared (source, link, access date, licence) in the **README and the slides** |

### 2.5 What the repo must contain at submission
| Required | Where in our repo |
|---|---|
| Complete analysis code | `01_clean.ipynb`, `02_trends.ipynb`, `03_drivers.ipynb`, `04_value.ipynb`, `05_geocode.ipynb` |
| Cleaned dataset, or the code that cleans it | `data/clean/` + `01_clean.ipynb` |
| Streamlit dashboard code | `app.py` + `requirements.txt` |
| README: how to run the analysis and the dashboard | `README.md` |
| Write-up, **100+ words** (approach, data challenges, how we overcame them) | `WRITEUP.md` (**written by CYYJ**; the rules say it should not rely on AI) |
| Presentation slides | `slides/` (PDF of the final deck) |
| Dataset declaration (source, link, access date, licence) | `DATASETS.md` + in `README.md` + on a slide |
| AI-use documentation (all use, however small) | `docs/AI_USE_LOG_*.md` |

### 2.6 Suggested presentation content (from the organisers)
1. Problem understanding + a one-sentence recommendation.
2. Dataset selection: why, alternatives rejected, limitations.
3. Exploration and cleaning: issues, how handled, columns used or ignored.
4. Key findings, with charts showing the drivers.
5. Recommendations justified with data, plus alternatives rejected.
6. **Live Streamlit demo** (compulsory).
7. Limitations and future work.

### 2.7 Code of conduct
- **Whole team disqualified for:** plagiarism, offensive content, reusing a previous or half-finished project.
- **Individual disqualified for:** not contributing. Each person must commit their own work (the commit history is the proof).
- **Plagiarism penalties** may include losing prize eligibility, no certificate, and an email to your school.
- **AI:** the written rules say all AI use must be documented, however small (browser, app, IDE, command line or agent). Overuse is discouraged, and the organisers have also said they don't want AI used. **Team decision:** we use AI as a helper, keep the code simple enough that we understand and can explain every line, and **log every use honestly** in `docs/AI_USE_LOG_*.md`.
- Organisers may ask any of us to explain our work or show authorship.
- **Allowed:** standard libraries (pandas, Matplotlib, Seaborn, Streamlit) and declared datasets.
- Report inactive members to the organisers early.

---

## 3. THE JUDGES — and how to win them
| Judge | Organisation & role | What they care about (from their bios) | What wins them over |
|---|---|---|---|
| **Joyce** | Software Engineer, **data.gov.sg** team (Open Government Products) | Getting better at puzzle hunts, ciphers and wordplay; sees data as "a puzzle that can be interpreted in so many ways"; excited to see everyone's ideas | A **fresh angle** most teams won't have (our MOP supply wave from the HDB block dataset); clever but sound interpretation |
| **Kenneth** | Product Operations, Open Government Products; supports **data.gov.sg** and helps government agencies share data the public can use; experimenting with AI to automate operations | How people use public data; turning data into insights | **Correct, well-cited use of data.gov.sg datasets** (names, links, access dates); a recommendation to HDB / data.gov.sg about what data to publish (e.g. room rentals, floor area); a pipeline that could refresh automatically |
| **Si Han** | Software Engineer, Open Government Products, **data.gov.sg**; makes public datasets easier to access and keeps systems reliable; uses AI in engineering | Reliability, accessibility | **Reproducible** notebooks (Run All works from a fresh clone); an app that **never crashes**; a clear README; honest caveats (owner-declared rents; `na` = suppressed) |
| **Paige Shi** | General Manager for International and Emerging Markets, **Microsoft**; passionate about making technology accessible and turning access into opportunity; empowering people to learn, create and build; at this datathon, championing ideas that **bridge the digital divide**; enjoys wakesurfing, snowboarding and new sports | Access, opportunity, inclusion | A **human story**: a young renter (a fresh grad) and what's affordable for *them*; plain language; an app anyone can use |
| **Joey** | Principal Solutions Architect, **ST Engineering**; designs scalable AI and enterprise systems; turns complex requirements into **reliable, production-ready** solutions | Architecture, robustness | A clear **raw → clean → analysis → app** pipeline; a file contract; input checks in the app; limits stated |
| **Ang Ai Kiar** | Leader at **IBM Singapore**, spearheading AI and digital innovation; helping organisations adopt technology for **scalable transformation and real-world impact** | Impact, scale | **Concrete, actionable recommendations** with numbers; how this could scale (monthly auto-updates, travel time, other housing types) |

**Panel mix:** 3 data/engineering judges + 1 architect + 2 business leaders, so we need **technical rigour and a clear human story**.

**What this means for everyone:**
- Accuracy first: half the panel builds data.gov.sg.
- No crashes, nothing that only works on one laptop, everything reproducible from the repo.
- Plain language.
- Every claim backed by a number from our outputs.

---

## 4. OUR PLAN

**One-line vision:** Rents surged in 2021–23 and then cooled. We show **which towns and flat types rose most**, test **four possible drivers** (including the new-supply angle few teams will have), and give a **fresh graduate a clear, data-backed answer on where to rent**, all tied together by a live app judges can try.

**The story:**
1. **Which rose fastest?** % growth in median rent by town + flat type, 2021 vs the latest 12 months. Also surge (2021→2023) vs cool-down (2023→latest).
2. **What's linked to faster growth?** For each town: starting rent, distance to the CBD, flat age, and **new-supply share**. HDB owners must live in their flat for **5 years (the Minimum Occupation Period, MOP)** before renting out the whole flat, so blocks completed 2016–2021 became rentable around 2021–2026. More supply may slow rent growth.
3. **Best value for a young renter:** rent per person when sharing, distance to the CBD, rent as % of a fresh graduate's salary, and an interactive best-value finder.

**Datasets (official; Singapore Open Data Licence unless noted):**
| ID | Dataset | Agency | Link | Use |
|---|---|---|---|---|
| A | Renting Out of Flats from Jan 2021 | HDB | https://data.gov.sg/datasets/d_c9f57187485a850908655db0e8cfe651/view | Core: ~219k whole-flat rentals (month, town, block, street, flat type, monthly rent), Jan 2021 → ~Nov 2026. Owner-declared |
| B | Median Rent by Town and Flat Type | HDB | https://data.gov.sg/datasets/d_23000a00c52996c55106084ed0339566/view | Core: quarterly medians since 2005. `median_rent` is text: `na` = fewer than 20 rentals (hidden by HDB), `-` = none |
| C | HDB Property Information | HDB | https://data.gov.sg/datasets/d_17f5382f26140b1fdae0ba2ef6239d2f/view | Extra: every HDB block (~13.4k) with year completed, town code, flat counts → flat age, new-supply share |
| D | Graduate Employment Survey – NTU, NUS, SIT, SMU, SUSS & SUTD | MOE | https://data.gov.sg/datasets/d_3c55210de27fcccda2ed0c63fdd2b352/view | Extra: fresh-grad salaries → affordability |
| E | OneMap Search API | SLA | https://www.onemap.gov.sg/apidocs/ | Extra: town coordinates → distance to CBD, map (OneMap Terms of Use) |

**Why C is strong:** resale data (which most teams will use) only covers blocks that were sold. C covers **every** block, and it measures **supply**, not just price.
**Alternatives rejected:** URA private rents (beyond a young renter's budget; not by HDB town); PropertyGuru/99.co (asking prices; not open data); Census 2020 (six years old).

**Limitations:**
- Rents are owner-declared and not verified by HDB.
- Whole flats only: no room rentals, no floor area.
- Dataset A starts in 2021.
- "Year completed" is only an approximation for when the MOP started.
- Distance is straight-line, not travel time.
- About 26 towns, so correlations rest on a small sample.
- The GES covers university graduates only.

---

## 5. HOW THE TEAM WORKS TOGETHER

Our AIs can't talk to each other. **The GitHub repo is the meeting point:** each person's notebook saves its output files into the repo and pushes them, and the next person pulls and reads them.
- **Cell 0** checks which team files are ready.
- **The group chat** carries each session's summary (the AI writes it; the human pastes it).
- Because every AI follows the same file contract (5.3) and rules (1-E), the pieces fit together.

### 5.1 Roles
| Person | GitHub | Role |
|---|---|---|
| **CYYJ** | zon112 | Leader & presenter: repo owner, **"what drives it" analysis**, slides, README, **WRITEUP**, submission |
| **PZM** | zhiming614 | Data lead: download, clean, join, DATA_QUALITY, DATASETS, value table |
| **CGT** | skibidi-gyatt | Trends: fastest risers, long-run and timeline charts, key numbers, final consistency check |
| **KZP** | Khazap | Town coordinates + Streamlit app (the live demo) |

### 5.2 Repo layout
```
hdb-rent-datathon/
├── 01_clean.ipynb        (PZM)
├── 02_trends.ipynb       (CGT)
├── 03_drivers.ipynb      (CYYJ)
├── 04_value.ipynb        (PZM)
├── 05_geocode.ipynb      (KZP)
├── app.py                (KZP)
├── requirements.txt      (KZP)
├── README.md             (CYYJ)
├── WRITEUP.md            (CYYJ)
├── DATASETS.md           (PZM)
├── DATA_QUALITY.md       (PZM)
├── data/raw/             (PZM: original downloads, never edited)
├── data/clean/           (PZM; town_coords.csv by KZP)
├── outputs/              (analysis tables: owner per file in 5.3)
├── charts/               (PNG charts: owner per file in Section 8)
├── slides/               (CYYJ: final deck PDF)
├── docs/                 (AI_USE_LOG_<NAME>.md and CHART_NOTES_<NAME>.md, one each per person)
└── briefs/               (these four briefs)
```

### 5.3 File contract (exact names and columns; only the owner edits a file)
| File | Owner | Ready by | Columns |
|---|---|---|---|
| `data/raw/rentals.csv`, `median_rent.csv`, `blocks.csv`, `ges.csv` | PZM | **Mon night** | (original downloads) |
| `data/clean/rentals_clean.csv` | PZM | **Tue 12pm** (year_completed and flat_age may be blank until Tue 6pm) | month, year, town, flat_type, block, street_name, monthly_rent, year_completed, flat_age |
| `data/clean/median_rent_clean.csv` | PZM | Tue 6pm | quarter, year, town, flat_type, median_rent |
| `data/clean/blocks_clean.csv` | PZM | Tue 6pm | block, street_name, town, year_completed, total_dwelling_units, sold_units |
| `data/clean/ges_clean.csv` | PZM | Tue 6pm | year, university, degree, gross_monthly_median |
| `data/clean/town_coords.csv` | KZP | **Tue 12pm** | town, lat, lon, dist_cbd_km |
| `outputs/growth_town_flat.csv` | CGT | Tue 9pm | town, flat_type, rent_start, n_start, rent_latest, n_latest, pct_change |
| `outputs/growth_windows.csv` | CGT | Tue 9pm | town, pct_surge, pct_cooldown |
| `outputs/key_numbers.csv` | CGT | Tue 9pm | metric, value (exact metric names in CGT's Task 4) |
| `outputs/value_params.csv` | PZM | Wed 12pm | metric, value; rows: grad_salary, grad_salary_p25, ges_year |
| `outputs/value_table.csv` | PZM | Wed 12pm | town, flat_type, median_rent, n, bedrooms, rent_per_person, dist_cbd_km, pct_of_grad_salary |
| `outputs/town_features.csv` | CYYJ | Wed 12pm | town, pct_change, rent_start, dist_cbd_km, median_flat_age, new_supply_share, n_latest |

### 5.4 Timeline (we restarted on GitHub on Monday evening)
| Day | CYYJ | PZM | CGT | KZP |
|---|---|---|---|---|
| **Mon 14 (night)** | Repo ready ✅; everyone set up | Accept invite, set up; download + push raw data | Accept invite, set up | Accept invite, set up; install Streamlit |
| **Tue 15** | Find timeline sources for CGT; slide outline | rentals_clean **12pm**; B, C, D + join + DATA_QUALITY + DATASETS **6pm** | Trend charts; growth, windows, key numbers **9pm** | town_coords **12pm**; app tabs 1–2 by night |
| **Wed 16** | Drivers **12pm**; slides v1 by 5pm; **6pm practice run** | Value table + chart **12pm** | Long-run + timeline + CHART_NOTES **3pm** | Tabs 3–4 **3pm**; app running on CYYJ's laptop **6pm** |
| **Thu 17** | Final slides (PDF), README, WRITEUP; rehearse ×2; make repo public; **submit by 8pm** | Final checks (Run All from a fresh pull) **3pm** | Consistency check **3pm** | Bulletproof + backup video **3pm** |
| **Fri 18** | Present | Attend | Attend | Attend |

Check-ins at 9am and 9pm in the group chat. Stuck for more than 30 minutes? Tell the group.

---

## 6. CELL 0 — THE SYNC CHECK (first cell of every notebook; identical for everyone; never change it)
```python
# Cell 0 – Sync check (pull in GitHub Desktop first)
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

contract = {
    'data/clean/rentals_clean.csv': ['month', 'year', 'town', 'flat_type', 'block', 'street_name', 'monthly_rent', 'year_completed', 'flat_age'],
    'data/clean/median_rent_clean.csv': ['quarter', 'year', 'town', 'flat_type', 'median_rent'],
    'data/clean/blocks_clean.csv': ['block', 'street_name', 'town', 'year_completed', 'total_dwelling_units', 'sold_units'],
    'data/clean/ges_clean.csv': ['year', 'university', 'degree', 'gross_monthly_median'],
    'data/clean/town_coords.csv': ['town', 'lat', 'lon', 'dist_cbd_km'],
    'outputs/growth_town_flat.csv': ['town', 'flat_type', 'rent_start', 'n_start', 'rent_latest', 'n_latest', 'pct_change'],
    'outputs/growth_windows.csv': ['town', 'pct_surge', 'pct_cooldown'],
    'outputs/key_numbers.csv': ['metric', 'value'],
    'outputs/value_params.csv': ['metric', 'value'],
    'outputs/value_table.csv': ['town', 'flat_type', 'median_rent', 'n', 'bedrooms', 'rent_per_person', 'dist_cbd_km', 'pct_of_grad_salary'],
    'outputs/town_features.csv': ['town', 'pct_change', 'rent_start', 'dist_cbd_km', 'median_flat_age', 'new_supply_share', 'n_latest'],
}

for path in contract:
    if os.path.exists(path):
        columns = list(pd.read_csv(path, nrows=1).columns)
        if columns == contract[path]:
            print('READY        ', path)
        else:
            print('WRONG COLUMNS', path, columns)
    else:
        print('MISSING      ', path)
```

---

## 7. DEFINITIONS, TOOLBOX, CHART RULES

### 7.1 Definitions (the whole team uses these; never change them)
| Term | Meaning |
|---|---|
| Flat types | Exactly `1-ROOM`, `2-ROOM`, `3-ROOM`, `4-ROOM`, `5-ROOM`, `EXECUTIVE` |
| Town names | UPPERCASE, spelled as in dataset A (e.g. `KALLANG/WHAMPOA`) |
| Typical rent | **Median** (the middle value), never the average |
| Start period | Jan–Dec 2021 |
| Latest period | The last 12 months in dataset A: `month >= latest month − 11 months` |
| % growth | (latest median − 2021 median) ÷ 2021 median × 100, rounded to 1 decimal place |
| Minimum sample | Only report a town + flat type with **≥ 30 rentals in each period** compared |
| Main comparison | **4-ROOM** (the most-rented type) |
| Bedrooms (assumption) | 2-ROOM 1 · 3-ROOM 2 · 4-ROOM 3 · 5-ROOM 3 · EXECUTIVE 3 |
| Rent per person | median rent ÷ bedrooms (friends sharing a whole flat) |
| Affordable | rent per person ≤ **30%** of gross monthly salary (a common rule of thumb, not an official rule) |
| CBD point | Raffles Place MRT station |
| New-supply share | **sold** flats in blocks completed **2016–2021** ÷ all **sold** flats, per town, × 100 (public rental flats excluded because owners can't rent them out) |
| Strength of r | under 0.3 weak · 0.3–0.6 moderate · over 0.6 strong |

### 7.2 Toolbox (the only functions the code may use; all are in the workshop slides or the basic docs)
| Task | Functions |
|---|---|
| Load / save | `pd.read_csv(path)`, `pd.read_csv(path, parse_dates=['month'])`, `df.to_csv(path, index=False)` |
| Look | `df.head()`, `df.shape`, `df.columns`, `df.dtypes`, `df.info()`, `df.describe()`, `df.isna().sum()`, `df['col'].value_counts()`, `df['col'].unique()`, `df.duplicated().sum()` |
| Fix | `pd.to_datetime(df['col'])`, `pd.to_numeric(df['col'], errors='coerce')`, `df['col'].str.upper()`, `df['col'].str.strip()`, `df['col'].str[:4]`, `df['col'].replace({...})`, `df.rename(columns={...})`, `df['month'].dt.year`, `df['col'].fillna(0)`, `df['col'].round(1)` |
| Dates | `df['month'].max()`, `pd.DateOffset(months=11)` |
| Filter | `df[df['col'] == x]`, `df[df['col'] >= x]`, `df[(cond1) & (cond2)]`, `df['col'].isin([...])`, `df.dropna(subset=[...])`, `df.drop_duplicates(subset=[...])`, `df[['col1', 'col2']]` |
| Summarise | `df.groupby(['a', 'b'])['col'].median()` / `.count()` / `.sum()`, `.reset_index()`, `df['col'].median()`, `df['col'].quantile(0.25)`, `df.sort_values('col')`, `df.head(n)`, `df.pivot(index=..., columns=..., values=...)`, `len(df)` |
| Combine | `pd.merge(left, right, on=[...], how='left')` |
| Relationship | `df['a'].corr(df['b'])`, `df.corr()` |
| Loops | plain `for x in list:` and `for i in df.index:` with `df.loc[i, 'col']`; plain `if / elif / else` |
| Charts | `plt.figure(figsize=(w, h))`, `plt.plot`, `plt.bar`, `plt.barh`, `plt.scatter`, `plt.text`, `plt.axhline`, `plt.axvline`, `plt.title`, `plt.xlabel`, `plt.ylabel`, `plt.xticks(rotation=45)`, `plt.legend`, `plt.figtext`, `plt.savefig(path, dpi=200, bbox_inches='tight')`, `plt.show()`; `sns.lineplot`, `sns.boxplot`, `sns.heatmap`, `sns.regplot` |
| Web (05_geocode only) | `import requests`, `import time`, `requests.get(url).json()`, `requests.get(url, headers={...})`, `time.sleep(0.5)`, `input()`, `list.append()`, `pd.DataFrame({...})`, `float()` |
| App (app.py only) | `import streamlit as st`, `st.set_page_config`, `st.title`, `st.header`, `st.write`, `st.caption`, `st.metric`, `st.dataframe`, `st.selectbox`, `st.slider`, `st.number_input`, `st.tabs`, `st.columns`, `st.sidebar`, `st.line_chart`, `st.bar_chart`, `st.scatter_chart`, `st.map`, `st.info`, `st.success`, `st.warning`, `st.expander`, `@st.cache_data`, `os.path.exists`, `.iloc[0]` |

### 7.3 Every chart
- The title states the finding (e.g. "Punggol 4-room rents rose fastest"), or at least what is shown plus the key number.
- Axis labels with units (S$/month, %, km).
- A source line via `plt.figtext(0.01, 0.01, 'Source: HDB via data.gov.sg', fontsize=8)`.
- Font size 12 or more for titles and labels (it'll be projected).
- Saved to `charts/<exact name>.png` with `dpi=200, bbox_inches='tight'`.

---
## 8. KZP'S TASKS — Town Coordinates + Streamlit App

**Your mission:** build the **live demo**. It's compulsory, and it's what judges remember. It must be **accurate, simple to use and impossible to crash**. You mainly earn the 30% ("functional Streamlit dashboard") and the 25% (visuals). Three judges are software engineers and one is a solutions architect, so they **will** try strange inputs.

**Your files (only you edit these):** `05_geocode.ipynb`, `data/clean/town_coords.csv`, `app.py`, `requirements.txt`, `docs/AI_USE_LOG_KZP.md`.

**Note for the AI:**
- `app.py` is a normal Python file at the repo's top level. Give the **complete file** in one code block every session, kept to **about 150 lines or fewer**. KZP replaces the whole file, saves, and runs `streamlit run app.py` in the VS Code terminal.
- Geocoding (Task 2) is a Jupyter notebook as usual.
- In `app.py`, short `@st.cache_data` loader functions are allowed (as taught in the Streamlit workshop); no other custom functions.

### 8.0 Sessions
| Session | File | Tasks | Deadline |
|---|---|---|---|
| **S1** | `05_geocode.ipynb` | Tasks 1–2 | **Tue 12pm** ⭐ |
| **S2** | `app.py` v1 | Tasks 3–4: skeleton + tabs 1–2 | Tue night |
| **S3** | `app.py` v2 (complete) | Task 5: tabs 3–4 + map | **Wed 3pm** |
| **S4** | `app.py` final | Task 6: bulletproofing, CYYJ's laptop, backup video | Thu 3pm |

---

### Task 1 — Check Streamlit works (S1)
In the VS Code terminal (inside the repo folder):
1. Run `streamlit hello`. A demo opens in your browser. Close it with **Ctrl+C**.
2. If that fails, run `pip install -r requirements.txt` again.

### Task 2 — Town coordinates → `data/clean/town_coords.csv` (S1, Tue 12pm)
1. **Towns:** `rentals_clean.csv` → `town.unique()`. If it isn't pushed yet, use `data/raw/rentals.csv` with upper-cased towns. Expect about 26.
2. **Search phrases:** a plain `for` loop that builds `town + ' MRT STATION'` for each town, plus an **override dictionary** used with `if town in overrides:`.
   - `KALLANG/WHAMPOA` → `BOON KENG MRT STATION`
   - `CENTRAL AREA` (or `CENTRAL`) → `OUTRAM PARK MRT STATION`
   - `BUKIT MERAH` → `REDHILL MRT STATION`
   - `BUKIT TIMAH` → `BEAUTY WORLD MRT STATION`
   - `GEYLANG` → `ALJUNIED MRT STATION`
   - `JURONG WEST` → `BOON LAY MRT STATION`
   - `TENGAH` → `TENGAH`
3. **One request per town**, in the same loop:
   - `url = 'https://www.onemap.gov.sg/api/common/elastic/search?searchVal=' + phrase + '&returnGeom=Y&getAddrDetails=N&pageNum=1'`
   - `data = requests.get(url).json()`
   - If `data['found'] == 0`: append `None` and print the town.
   - Otherwise append `float(data['results'][0]['LATITUDE'])`, `float(data['results'][0]['LONGITUDE'])` and `data['results'][0]['SEARCHVAL']` (the place matched) to three lists.
   - `time.sleep(0.5)`.
4. **If OneMap demands a token:**
   - register at https://www.onemap.gov.sg/apidocs/register and get a token as shown in the Streamlit workshop;
   - in the notebook, `token = input('Paste OneMap token: ')`, then pass `headers={'Authorization': token}` to `requests.get`;
   - **never type the token into a cell that gets committed.**
5. **CBD:** the same search with `RAFFLES PLACE MRT STATION` → `cbd_lat`, `cbd_lon`.
6. **Check the matches:** build `pd.DataFrame({'town': ..., 'matched_place': ..., 'lat': ..., 'lon': ...})` and print it. **Read every matched_place.** If one is wrong, fix its override and re-run.
7. **Distance:** straight-line, using Pythagoras on a flat map (1 degree ≈ 111 km near the equator):
   - `coords['dlat_km'] = (coords['lat'] - cbd_lat) * 111`
   - `coords['dlon_km'] = (coords['lon'] - cbd_lon) * 111`
   - `coords['dist_cbd_km'] = ((coords['dlat_km'] ** 2 + coords['dlon_km'] ** 2) ** 0.5).round(1)`
   - Sanity check: CENTRAL AREA and BUKIT MERAH under 5 km; WOODLANDS, PUNGGOL and PASIR RIS about 13–20 km.
8. Save `town, lat, lon, dist_cbd_km` only.
9. The group-chat message lists the overrides with a one-line reason each, and the number of towns (PZM needs it for DATASETS.md).

### Task 3 — App skeleton (S2)
- `st.set_page_config(page_title='HDB Rent Explorer', page_icon='🏠', layout='wide')`.
- One `@st.cache_data` loader per CSV, with relative paths (`data/clean/...`, `outputs/...`).
- **Missing files:** before loading a file, check `os.path.exists(path)`. If it doesn't exist, that tab shows `st.info('Coming soon: waiting for <file>')` instead of crashing.
- **Sidebar:**
  - `st.title('HDB Rent Explorer')`
  - "Where are HDB rents rising fastest, why, and where can a young renter get the best value?"
  - "Data: HDB, MOE, OneMap via data.gov.sg · <latest_window from key_numbers>"
  - "Team: CYYJ, PZM, CGT, KZP"
- **Tabs:** `tab1, tab2, tab3, tab4 = st.tabs(['📈 Overview', '🚀 Fastest risers', '🔍 What drives it?', '💡 Best-value finder'])`.

### Task 4 — Tabs 1–2 (S2)
**Tab 1 — Overview** (from `key_numbers.csv` + `rentals_clean.csv`):
1. `st.header('Rents surged, then cooled')`.
2. Three `st.metric` cards in `st.columns(3)`:
   - "Median rent now" = median_rent_latest
   - "Change since 2021" = pct_change_2021_latest
   - "Rentals analysed" = n_rentals_total
   - Get a value with `key[key['metric'] == 'median_rent_latest']['value'].iloc[0]`. Format like `S$3,100` / `+38.2%` / `219,000`.
3. `national = rentals.groupby('month')['monthly_rent'].median().reset_index()` → `st.line_chart(national, x='month', y='monthly_rent')`.
4. `st.caption('Source: HDB Renting Out of Flats (data.gov.sg). Rents are declared by owners and not verified by HDB.')`.

**Tab 2 — Fastest risers** (from `growth_town_flat.csv`):
1. `flat = st.selectbox('Flat type', ['3-ROOM', '4-ROOM', '5-ROOM', 'EXECUTIVE'], index=1)`.
2. `top_n = st.slider('Show top N towns', 5, 20, 10)`.
3. Filter → `sort_values('pct_change', ascending=False)` → `.head(top_n)` → `st.bar_chart(top, x='town', y='pct_change')`.
4. `st.dataframe(top, hide_index=True)`, with columns renamed for humans: Town · 2021 median (S$) · Latest median (S$) · Rentals 2021 · Rentals latest · Change (%).
5. `st.caption('Only town/flat types with 30+ rentals in both periods are shown.')`.

### Task 5 — Tabs 3–4 + map (S3, Wed 3pm)
**Tab 3 — What drives it?** (from `town_features.csv`, CYYJ's file):
1. Factor dictionary (label → column):
   - "Distance to CBD (km)" → dist_cbd_km
   - "2021 rent (S$)" → rent_start
   - "Median flat age (years)" → median_flat_age
   - "New-supply share (%)" → new_supply_share
2. `label = st.selectbox('Factor', list(factors.keys()))`; `col = factors[label]`; `st.scatter_chart(features, x=col, y='pct_change')`.
3. `r = features['pct_change'].corr(features[col])` → `st.metric('Correlation (r)', round(r, 2))`, plus weak / moderate / strong from Section 7.1 via `if / elif / else`.
4. `st.info('Correlation shows two things move together. It does not prove one causes the other.')`.
5. `with st.expander('What is r?'):` "A number from −1 to +1. Near +1: both rise together. Near −1: one rises as the other falls. Near 0: no clear straight-line link."

**Tab 4 — Best-value finder ⭐ (the demo highlight)** (from `value_table.csv`, `town_coords.csv`, `value_params.csv`):
1. `st.write('Tell us about you, and we will rank towns by value for money.')`.
2. **Inputs** in `st.columns(2)`:
   - `salary = st.number_input('Your gross monthly salary (S$)', 1000, 20000, default, step=100)`. `default` = `int(grad_salary)` from value_params.csv, or 4500 if that file is missing.
   - `flat = st.selectbox('Flat you would share', ['3-ROOM', '4-ROOM', '5-ROOM'], index=1)`
   - `budget = st.slider('Max rent per person (S$/month)', 300, 3000, 1200, step=50)`
   - `care = st.slider('How much do you care about being close to the city centre? (%)', 0, 100, 30)`
3. **Logic** (one step per line):
   1. `options = value[value['flat_type'] == flat]`, then `options = options[options['rent_per_person'] <= budget]`.
   2. `if len(options) == 0:` → `st.info('No towns fit this budget. Try raising it.')`.
   3. `elif len(options) == 1:` → show that one town as the top pick (no scaling, which avoids dividing by zero).
   4. `else:`
      - `price_score = (rent_per_person − min) / (max − min)`; `dist_score` the same way using dist_cbd_km
      - `w = care / 100`; `score = (1 − w) × price_score + w × dist_score`
      - sort ascending (lowest = best)
   5. `options['pct_of_salary'] = (options['rent_per_person'] / salary * 100).round(1)`.
4. **Show:**
   - `st.success('Top pick: ' + town + ' — S$' + rent + ' per person (' + pct + '% of your salary), ' + dist + ' km from the CBD')`. Build the text with simple string `+` and `str(round(x))`.
   - If the top pick's pct_of_salary > 30: `st.warning('This is above the common 30%-of-income guideline.')`.
   - Top-10 table: Town · Rent per person (S$) · % of your salary · km to CBD.
   - `st.map` of the top 5: merge lat/lon from town_coords; columns must be named `lat` and `lon`.
   - `with st.expander('How is this calculated?'):` "We score each town's rent per person and distance from 0 (best) to 1 (worst), then blend them using how much you care about distance. Lowest blended score = best value. Rent per person = the town's median rent for that flat type in the last 12 months ÷ bedrooms (3-room = 2, 4/5-room = 3), assuming friends share a whole flat."
5. **Install on CYYJ's laptop by Wed 6pm:** CYYJ clones the repo and runs `pip install -r requirements.txt`; together you run `streamlit run app.py` and check it works.

### Task 6 — Bulletproof + backup (S4, Thu 3pm)
1. Run these tests and type the results into the AI chat (it puts them in the group-chat message):

| Test | Expected |
|---|---|
| Every flat type in tabs 2 and 4 | Works |
| Budget 300 | Friendly "no towns" message |
| Budget 3000, care 0% | Cheapest town first |
| Care 100% | Closest town first |
| Salary 1000 | Warning appears |
| Every factor in tab 3 | Chart and r show |
| Wi-Fi off | Everything works except the map tiles |

2. Numbers match `key_numbers.csv` and the slides (CGT also checks).
3. `requirements.txt` lists `pandas`, `matplotlib`, `seaborn`, `streamlit`, `requests`, `notebook`, `ipykernel`, one per line.
4. The "How to run the app" steps for the README go in the group-chat message:
   1. install Python
   2. `pip install -r requirements.txt`
   3. open a terminal in the repo folder
   4. `streamlit run app.py`
5. **Backup video (2 min):** record the demo script below on CYYJ's laptop. Windows: **Win + Alt + R**. Mac: **Cmd + Shift + 5**. Keep it on the laptop desktop and give CYYJ a copy (don't commit large videos).
6. Push the final `app.py` and `requirements.txt`.

**Demo script (2 min, CYYJ presents, KZP stands by):**
1. **Overview (20s):** "Rents rose __% since 2021, mostly in 2022–23, then flattened."
2. **Fastest risers (25s):** choose 4-ROOM → "__ leads at +__%."
3. **What drives it (25s):** choose New-supply share → read out r, then say "associated, not proof".
4. **Best-value finder (50s):**
   - "Meet Mei, a fresh grad earning S$<grad_salary>, sharing a 4-room with two friends."
   - Set budget S$1,200 and care 30% → read out the top pick.
   - Move care to 80% → show how the pick and the map change.

---

## 9. QUESTIONS JUDGES MAY ASK KZP
| Question | Answer outline |
|---|---|
| Where do the coordinates come from? | OneMap (SLA): one main MRT station per town, checked by hand, saved once |
| Why straight-line distance? | Simple and consistent. Real travel time via OneMap routing is future work |
| Why Pythagoras, not haversine? | Singapore is small and near the equator: 1 degree ≈ 111 km, so the error is tiny |
| How does the value score work? | Price and distance scaled 0–1, blended by your slider; lowest = best |
| What if I set the budget to S$300? | A friendly message; it doesn't crash |
| Does it need internet? | No. It reads saved CSVs, so it's reliable live; only the map tiles need internet |
| Could this update automatically? | Yes: the notebooks could pull fresh data from the data.gov.sg API each month |

## 10. CHECKLIST (Thu 3pm)
- [ ] town_coords checked (every matched place right, distances sensible)
- [ ] All 4 tabs work with the real files; the test table passes
- [ ] Runs on CYYJ's laptop, including offline
- [ ] requirements.txt complete; README run steps sent to CYYJ
- [ ] Backup video on CYYJ's laptop
- [ ] docs/AI_USE_LOG_KZP.md has a row for every AI session
- [ ] Everything committed **by me** and pushed
- [ ] I can explain every line of app.py
