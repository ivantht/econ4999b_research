"""Channel 1 (IQ on REER) quarterly regression, with the outcome LEAD one quarter.

Slide 9 of the deck used to print

    dlogREER_{i,q-1} = b1*GPR_{i,q} + b2*WGI_{i,q-1} + b3*(WGI x GPR) + g'X_{i,q-1} + d_i + e_{i,q-1}

which places the exchange-rate change BEFORE the geopolitical-risk shock. This
script estimates the intended ordering: risk in quarter q, exchange-rate change in
quarter q+1.

    dlogREER_{i,q+1} = b1*GPR_{i,q} + b2*WGI_{i,q-1} + b3*(WGI_{i,q-1} x GPR_{i,q})
                       + g'X_{i,q-1} + d_i + e_{i,q+1}

Estimator is identical to the monthly Model 1 script
(output/run_model1_emerging_monthly.py): OLS with country indicators,
country-clustered errors, small-sample factor G/(G-1)*(N-1)/(N-k), two-sided t
p-values with G-1 degrees of freedom.

The contemporaneous (same-quarter) specification is written alongside so the two
can be compared cell by cell.

Input : cleaned/data_for_quarter_model.csv  (quarterly panel, emerging + advanced)
Output: output/model1_quarterly_lead_results.csv
        output/model1_quarterly_contemporaneous_results.csv
"""

import os
import sys

import numpy as np
import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from run_model1_emerging_monthly import fit  # noqa: E402  same estimator

PANEL = os.path.join(ROOT, "cleaned", "data_for_quarter_model.csv")
OUT_LEAD = os.path.join(ROOT, "output", "model1_quarterly_lead_results.csv")
OUT_CONTEMP = os.path.join(ROOT, "output", "model1_quarterly_contemporaneous_results.csv")

DIMS = ["va", "pv", "ge", "rq", "rl", "cc"]
DIM_LABEL = {
    "va": "Voice and accountability",
    "pv": "Political stability",
    "ge": "Government effectiveness",
    "rq": "Regulatory quality",
    "rl": "Rule of law",
    "cc": "Control of corruption",
}

CONTROLS = [
    "d_policy_rate_lag1q",
    "d_inflation_lag1q",
    "d_log_oil_lag1q",
    "d_log_gepu_lag1q",
    "d_financial_development_lag1q",
    "d_public_debt_gdp_lag1q",
    "ln_vix_lag1q",
]

GROUP = "Emerging"
WINDOW = ("2002-Q2", "2022-Q1")


def build():
    q = pd.read_csv(PANEL)
    q = q[q["group"] == GROUP].copy()
    q = q.sort_values(["country", "year_quarter"]).reset_index(drop=True)

    # Lead the outcome one quarter inside each country.
    q["d_log_reer_lead1"] = q.groupby("country")["d_log_reer"].shift(-1)

    q = q[(q["year_quarter"] >= WINDOW[0]) & (q["year_quarter"] <= WINDOW[1])].copy()
    return q


def run(frame, ycol, tag):
    out = []
    for dim in DIMS:
        wgi = f"wgi_{dim}_lag1q"
        inter = f"wgi_{dim}_lag1q_x_gpr_z"
        xcols = ["gpr_z", wgi, inter, *CONTROLS]
        res = fit(frame, ycol, xcols)

        key = {"gpr_z": "gpr_z", wgi: "wgi_lag1", inter: "wgi_x_gpr"}
        focused = res[res["term"].isin(xcols)].copy()
        focused["term"] = focused["term"].map(lambda t: key.get(t, t))
        focused["dimension"] = DIM_LABEL[dim]
        focused["n"] = res.attrs["n"]
        focused["countries"] = res.attrs["G"]
        focused["r2_within"] = res.attrs["r2_within"]
        focused["r2"] = res.attrs["r2"]
        focused["spec"] = tag
        out.append(focused)

    df = pd.concat(out, ignore_index=True)
    return df[["spec", "dimension", "term", "coef", "se", "p", "stars",
               "n", "countries", "r2_within", "r2"]]


def show(df, title):
    b = df[df["spec"] == title]
    print(f"\n=== {title}: N={b['n'].iloc[0]}, G={b['countries'].iloc[0]}, "
          f"window={WINDOW[0]}..{WINDOW[1]} ===")
    piv = b.pivot(index="term", columns="dimension", values="coef")
    se = b.pivot(index="term", columns="dimension", values="se")
    pv = b.pivot(index="term", columns="dimension", values="p")
    st = b.pivot(index="term", columns="dimension", values="stars")
    for term in ["wgi_lag1", "gpr_z", "wgi_x_gpr"]:
        cells = []
        for dim in [DIM_LABEL[d] for d in DIMS]:
            cells.append(f"{piv.loc[term, dim]:+.4f}{st.loc[term, dim]:3s}"
                         f"(p={pv.loc[term, dim]:.3f})")
        print(f"  {term:9s} " + " | ".join(cells))
    print(f"  within R2 {b['r2_within'].iloc[0]:.4f}   R2 {b['r2'].iloc[0]:.4f}")


def main():
    q = build()
    lead = run(q, "d_log_reer_lead1", "lead")
    contemp = run(q, "d_log_reer", "contemporaneous")

    lead.to_csv(OUT_LEAD, index=False)
    contemp.to_csv(OUT_CONTEMP, index=False)

    show(lead, "lead")
    show(contemp, "contemporaneous")
    print(f"\nwrote {OUT_LEAD}")
    print(f"wrote {OUT_CONTEMP}")


if __name__ == "__main__":
    main()
