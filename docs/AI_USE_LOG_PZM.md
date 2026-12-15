# AI use log — PZM

Required by the datathon rules: log all AI use, however small, including ideation.

| Date | AI tool | What we asked | What we used | How we checked it |
|---|---|---|---|---|
| 14 Dec 2026 | Claude Code (Claude Opus 5.5, desktop app agent) | Do Sessions 1–2 of PZM_BRIEF: download datasets A–D, write and run 01_clean.ipynb, draft DATA_QUALITY.md, DATASETS.md and chart notes | Downloaded files (via data.gov.sg API), 01_clean.ipynb code, rent_boxplot.png, draft .md text | Notebook re-run from scratch with no errors; row counts checked against the brief (~219k rows, 27 towns, 6 flat types, Jan 2021 – Nov 2026); join row count unchanged; PZM to read every line |
| 15 Dec 2026 | Claude Code (Claude Opus 5.5, desktop app agent) | Do Session 3 of PZM_BRIEF: write and run 04_value.ipynb (value table, value params, value scatter chart), draft chart notes; pull teammates' files and push PZM files | 04_value.ipynb code, value_table.csv, value_params.csv, value_scatter.png, CHART_NOTES text | Notebook re-run from scratch with no errors or warnings; all 27 towns in town_coords match rentals; no missing distances or bedrooms; label positions checked by eye on the chart; PZM to read every line |
