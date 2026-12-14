# Data quality log

Every check below was run in `01_clean.ipynb` (Restart → Run All reproduces these numbers). Raw files in `data/raw/` are never edited.

| Dataset | Issue found | Rows affected | What we did | Why |
|---|---|---|---|---|
| A | Rent blank or ≤ 0 | 0 of 218,650 | Checked, none found | Impossible values would distort medians |
| A | Missing values in any column | 0 | Checked, none found | Blanks would drop rows from groupings |
| A | Town / flat-type spelling variants (case, spaces) | 0 (27 town spellings before and after) | Upper-cased and stripped anyway | Guarantees one spelling per town for joins |
| A | Non-standard flat-type labels | 0 | Mapped to the 6 standard labels (no change needed) | All files use `1-ROOM` … `EXECUTIVE` |
| A | High outliers (> Q3 + 1.5×IQR, per flat type) | 486 (0.2%) | Kept | Medians are robust; high rents can be genuine (e.g. renovated or central flats) |
| A | Low outliers (< Q1 − 1.5×IQR, per flat type) | 158 (0.1%) | Kept | Could be family arrangements or genuine low rents; medians barely move |
| A | Identical rows (same month, block, street, type, rent) | 1,742 (0.8%) | Kept | Different flats in one block can be rented in the same month at the same price; the data has no unit number to tell them apart |
| A | 1-ROOM has only 66 rentals in total | 66 | Kept in the file; each team analysis applies the ≥ 30 rentals per period rule | Too few for reliable medians once split by town and period |
| A | TENGAH has only 26 rentals (new town, flats only recently past MOP) | 26 | Kept in the file; falls out of rankings under the ≥ 30 rule | Too few for a reliable median |
| B | `na` median (hidden by HDB: fewer than 20 rentals) | 3,566 of 13,461 | Left blank | Filling would invent data |
| B | `-` median (no rentals at all) | 3,397 | Left blank | Filling would invent data |
| B | Town with a trailing space (`QUEENSTOWN `) | 240 | Stripped the space | Would otherwise count as a separate town |
| B | Town not in dataset A (`LIM CHU KANG`) | All its rows (all blank medians) | Kept as is | Not a spelling error: it is a real estate with no rentals in A |
| B | Flat types written `1-RM` … `EXEC` | All rows | Mapped to `1-ROOM` … `EXECUTIVE` | Same labels as dataset A |
| C | Non-residential blocks (shops, car parks, etc.) | 2,575 of 13,392 | Removed | Not homes |
| C | Public rental flats inside residential blocks | 65,249 flats | Subtracted to make `sold_units` | Owners can't rent these out, so they aren't rental supply |
| C | Towns given as codes (e.g. `TAP`) | All rows | Mapped to names; `CT` spelled `CENTRAL` to match A | All 27 towns now match A exactly |
| C | Repeated block + street | 0 | Checked, none found | Duplicates would multiply rentals during the join |
| D | Salary given as `na` text | 105 of 1,550 | Dropped | Can't take a median of a missing salary |
| A↔C | Rentals with no matching block (join on block + street) | 197 (0.09%); match rate 99.91% | Flat age left blank | All on 4 streets: WEST COAST RD (129), TANGLIN HALT RD (43), MACPHERSON LANE (20), C'WEALTH DR (5); these blocks are not listed in C (possibly older blocks being cleared for redevelopment) |
| A↔C | Row count after join | 218,650 before and after | Checked | Proves the join did not duplicate rentals |

**Flat age check:** 0 to 77 years, median 36, no negative ages.

## Final clean files
| File | Rows | Columns |
|---|---|---|
| `data/clean/rentals_clean.csv` | 218,650 | 9 |
| `data/clean/median_rent_clean.csv` | 13,461 | 5 |
| `data/clean/blocks_clean.csv` | 10,817 | 6 |
| `data/clean/ges_clean.csv` | 1,445 | 4 |

## Limitations
- Rents are declared by owners; HDB does not verify them.
- Whole-flat rentals only: no room rentals, no floor area.
- Dataset A starts in Jan 2021 (dataset B gives earlier history).
- Year completed is used as an approximation for when the 5-year MOP started.
- Distance to the CBD is straight-line, not travel time.
- About 26 towns, so correlations rest on a small sample.
- The Graduate Employment Survey covers university graduates only.
