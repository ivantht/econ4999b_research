# Where the Numbers Come From — Result Provenance

A slide-by-slide map of `master_presentation.html` / `.qmd` back to the CSV, script, and
markdown that produced each number, including **which git branch** holds each file.

Last verified: 2026-11-29 · deck branch: **`14-ppt`**

---

## How to read this

- **Verified** = I traced the actual coefficients / sample sizes in the CSV to the slide cells
  and they match.
- **Linked** = the file is the documented source (e.g. named in a source-of-truth doc) but I did
  not cell-by-cell reconcile every value.
- **Hand-authored** = no data file backs the slide; the text was written by hand.

Branch column notes:
- `14-ppt` is the branch the current deck lives on.
- `origin/15-quarter-model` is where the correlation analysis (slide 11) was actually done.

---

## 1. The deck files

| File | Purpose | Branch |
|---|---|---|
| `master_presentation.html` | Hand-edited Reveal.js deck (the one you present) | `14-ppt` |
| `master_presentation.qmd` | Quarto source for the deck | `14-ppt` |
| `master_presentation.pptx` | Legacy PowerPoint export (Nov 16, **not** regenerated since; has no images) | `14-ppt` |

---

## 2. Slide-by-slide data sources

| # | Slide | Data / figure file | Script | Branch | Status |
|---|---|---|---|---|---|
| 1 | Cover | — | — | — | text only |
| 2 | Definition of GPR, IQ, FX | — | — | — | text only |
| 3 | Content | — | — | — | text only |
| 4 | Motivation — Russia–Ukraine | `output/usd_gel_kzt_monthly_pct_change.csv`<br>`output/figures/usd_per_KZT_monthly_pct_change.png`<br>`output/figures/usd_per_GEL_monthly_pct_change.png` | — | `14-ppt` | Linked |
| 5 | Channel 1 overview | — | — | — | text only |
| 6 | Channel 2 overview | — | — | — | text only |
| 7 | **Result Overview** | *no data file* | — | — | **Hand-authored** |
| 8 | Channel 1 · IQ on REER (**Monthly**) | `output/model1_monthly_emerging_results.csv`<br>*emerging rows: n = 3,315, 14 countries* | `output/run_model1_emerging_monthly.py` | `14-ppt` | **Verified** |
| 9 | Channel 1 · IQ on REER (Quarterly) | **no committed CSV reproduces this**<br>*note: 1,104 country-quarters, 14 economies* | `output/run_model2_quarterly.py` (candidate) | script on `16-capital-flow-vol` | **⚠ Unreproduced** |
| 10 | Channel 1 · IQ on REER (Annual) | **no committed CSV reproduces this**<br>*note: 273 country-years, 14 economies* | — | — | **⚠ Unreproduced** |
| 11 | **Correlation: GPR–REER vs WGI** | **`1. Source of Truth/Correlation_GPR_REER.md`** (table "Correlation between the annual correlation and average WGI, emerging economies")<br>chart: `output/correlation_annual_gpr_reer_and_wgi_emerging.html`<br>fig: `output/figures/corr_annual_emerging_va.png` | (no saved .py) | **`origin/15-quarter-model`**<br>*(not on `14-ppt`)* | **Verified** |
| 12 | Channel 1 · Model 2 (debt) | `output/equation2_equation3_two_stage.csv` | `output/run_equation2_equation3_two_stage.py` | `14-ppt` | Linked |
| 13 | Channel 1 · Model 3 (capital flow) | `output/capital_flow_wgi_results.csv`<br>`output/capital_flow_wgi_results_all6.csv`<br>*n = 926 country-quarters, 16 emerging* | `output/run_capital_flow_wgi.py` | `14-ppt` | **Verified** |
| 14 | Channel 2 · Monthly volatility | `output/capital_flow_volatility_wgi_results.csv`<br>*CLOSEST MATCH: n = 2,081, 10 countries*<br>*slide says 2,567 / 14* ⚠ | `output/run_capital_flow_volatility_wgi.py` | `14-ppt` | Coefs ✓ / n ✗ |
| 15 | Channel 2 · Quarterly volatility | **no committed CSV reproduces this**<br>*slide note: 859 country-quarters, 14 economies* | — | — | **⚠ Unreproduced** |
| 16 | Channel 2 · Annual volatility | **no committed CSV reproduces this**<br>*slide note: 204 country-years, 14 economies* | — | — | **⚠ Unreproduced** |
| 17 | **Result Overview (recap)** | *duplicate of slide 7* | — | — | **Hand-authored** |
| 18 | Conclusion | — | — | — | text only |
| 19 | Questions | — | — | — | text only |

### Notes on the ⚠ rows

- **Slides 9, 10, 15, 16 are unreproduced.** All four cite **14 emerging economies**, but no
  committed `output/*.csv` carries a 14-country sample for these specifications. The only
  14-country artefact is the *markdown* table in `Correlation_GPR_REER.md` (branch 15, slide 11),
  which is a separate 15-country correlation sample — it does not back these four slides.
  Their sample sizes (1,104 / 273 / 859 / 204) appear nowhere in `output/`.
  Either these runs were never saved, or they were produced on another branch and only the
  numbers were transcribed into the deck. **You cannot audit these four slides from the repo as it
  stands.**
- **Slide 14 (monthly volatility)** — the coefficients reconcile with
  `capital_flow_volatility_wgi_results.csv` (n = 2,081, 10 countries), but the slide note claims
  2,567 country-months and 14 economies. The coefficient values come from the 10-country run; the
  sample note does not match it. Check which one you want to present.
- **Slide 11 caveat:** the deck's correlation table comes from `Correlation_GPR_REER.md` on branch 15,
  which is computed over **15** emerging economies. It is *not* from
  `country_wgi_gpr_export_correlations.csv` on `14-ppt` — that CSV is a different, wider country
  panel and will not reproduce the slide. Values match the markdown exactly
  (VA 0.484, PS 0.407, GE 0.260, RQ 0.360, RL 0.381, CC 0.331).

---

## 3. Underlying data panel

Every regression above reads the cleaned monthly panel:

| File | Contents | Branch |
|---|---|---|
| `cleaned/replication_cleaned/country_month.csv` | Country × month panel: `d_log_reer`, `gpr_z`, `wgi`, controls, `group` (Advanced/Emerging) | `14-ppt` (all branches) |
| `cleaned/gepu_current.csv` | Geopolitical uncertainty index | `14-ppt` |
| `input/Effective exchange rate raw.csv`, `input/WS_EER_csv_col.csv` | Raw REER inputs | `14-ppt` |

---

## 4. Source-of-truth markdown — where each one lives

There are **7** source-of-truth docs across the repo. Only **2** are on your current branch.

| Document | What it contains | Branches |
|---|---|---|
| `1. Source of Truth/how GRP affect FX and capital flow.md` | The paper draft: abstract, intro, data & methodology, baseline results, heterogeneity, dynamic effects, conclusions, appendix, references (764 lines) | **All branches** incl. `14-ppt` |
| `1. Source of Truth/how GRP affect FX and capital flow.pdf` | Same, as PDF | **All branches** incl. `14-ppt` |
| `1. Source of Truth/Correlation_GPR_REER.md` | **All correlation tables** — monthly, annual, quarterly, quarterly-lead per country; plus the correlation-vs-average-WGI tables that back slide 11 (210 lines, no `#` headings) | `main`, `origin/main`, `origin`, `origin/paper`, `origin/15-quarter-model`, `16-capital-flow-vol`, `origin/16-capital-flow-vol`<br>**NOT on `14-ppt`** |
| `1. Source of Truth/Correlation_GPR_REER copy.md` | Working copy of the above | `16-capital-flow-vol`, `origin/16-capital-flow-vol` |
| `1. Source of Truth/model1.md` | Model 1: equation, variables, sample, estimator, estimates (95 lines) | `main`, `origin/main`, `origin`, `origin/paper`, `origin/15-quarter-model`, `16-capital-flow-vol`, `origin/16-capital-flow-vol`<br>**NOT on `14-ppt`** |
| `1. Source of Truth/model 2.md` | Model 2 in full: equation, variables, sample, estimator, estimates, correlations, magnitudes, quarterly estimates (366 lines) | `16-capital-flow-vol`, `origin/16-capital-flow-vol` |
| `1. Source of Truth/replication table 2 col 1.md` | Audit of the paper's Table 2 Col 1: what was held fixed, outcome construction, standardization, window, coverage (97 lines) | `16-capital-flow-vol`, `origin/16-capital-flow-vol` |
| `1. Source of Truth/final_paper_edit_tracker.md` | Paper edit checklist (37 lines) | `origin/paper` |

### Important gap

**`14-ppt` — the branch your deck is on — has only the paper draft.** It does **not** have
`Correlation_GPR_REER.md`, `model1.md`, `model 2.md`, or the Table 2 audit. So the slide 11
correlations and the Model 1 / Model 2 write-ups are not documented anywhere on the branch you
are presenting from.

---

## 5. Quick recipes

Pull a source doc without switching branches:

```bash
git show origin/15-quarter-model:"1. Source of Truth/Correlation_GPR_REER.md"
git show origin/16-capital-flow-vol:"1. Source of Truth/model 2.md"
```

Pull the correlation chart (slide 11) from branch 15:

```bash
git show origin/15-quarter-model:output/correlation_annual_gpr_reer_and_wgi_emerging.html > /tmp/corr.html
```

Bring the two missing docs onto `14-ppt`:

```bash
git checkout origin/15-quarter-model -- "1. Source of Truth/Correlation_GPR_REER.md" \
                                        "1. Source of Truth/model1.md"
```

Note: `model 2.md`, `replication table 2 col 1.md`, and `final_paper_edit_tracker.md` are not on
branch 15 — pull them from `origin/16-capital-flow-vol` and `origin/paper` respectively.

Regenerate the monthly REER table (slide 8):

```bash
python output/run_model1_emerging_monthly.py   # -> output/model1_monthly_emerging_results.csv
```

Regenerate capital flow (slide 13) and volatility (slides 14–16):

```bash
python output/run_capital_flow_wgi.py
python output/run_capital_flow_volatility_wgi.py
```

---

## 6. Open questions

1. **Slide 8 is confirmed** (it was an open question in earlier notes). Source:
   `output/model1_monthly_emerging_results.csv`, emerging rows (n = 3,315, 14 countries), produced
   by `run_model1_emerging_monthly.py`. Coefficients match the slide (GE 0.0033\*\*, RQ 0.0041\*,
   VA 0.0020).
2. **Four slides are not reproducible from the repo:** 9, 10, 15, 16. Each claims 14 emerging
   economies; no committed CSV has a 14-country sample for those specifications.
3. **Slide 14's sample note contradicts its own CSV** (2,567/14 on the slide vs 2,081/10 in
   `capital_flow_volatility_wgi_results.csv`).
4. **Slides 7 and 17** are hand-authored summary matrices with no backing data file.
5. **Branch hygiene:** the deck's analytical sources live on other branches. `14-ppt` has only
   2 of the 7 source-of-truth docs. Consider bringing the rest over so the deck branch is
   self-documenting.
