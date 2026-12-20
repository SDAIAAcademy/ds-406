# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "statsmodels>=0.14.4", "linearmodels>=6.0"]
# ///
# %% [markdown]
# # Lab 3.4 · Fading, spillover and the sensitivity table
#
# Day 3 · Session 4 (Effects that spill or fade) · 25 min.
#
# Lab 3.2 left two loose ends: the event study falls back after the first weeks, and the truth lies
# just outside the interval. You test whether the effect decays after eight weeks, test whether
# untreated offices improve when offices in their region adopt (spillover, which shrinks the
# estimate by improving the controls), correct the controls, and build the sensitivity table that
# goes into the brief.
#
# **AI policy: AI-tutor.**
#
# **Reference state.** `data/panel.csv`, `data/offices.csv`; `U.att_gt`, `U.region_share`. Nothing
# from another lab.
#
# **Tasks**
# - [ ] 1 · Early against late weeks (6')
# - [ ] 2 · Spillover to untreated offices in the same region (7')
# - [ ] 3 · Correct the controls and estimate again (5')
# - [ ] 4 · The sensitivity table (7')
# - [ ] ✱ Stretch · A novelty test on the last cohort alone

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ds-406.git"
    if not Path("/content/ds-406").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/ds-406"], check=True)
    os.chdir("/content/ds-406/labs")
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements-colab.txt"], check=True)
else:
    while not Path("municipal.py").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
import municipal as U

ow = U.office_week()
ow["share"] = U.region_share(ow)
TRUTH = U.truth()
REPS = U.pick(300, 40)
MAIN = U.aggregate(U.att_gt(ow))
print(f"main estimate (Lab 3.2): {MAIN:.2f} minutes; truth {TRUTH['att_minutes_overall']:.2f}")

# %% [markdown]
# ## 1 · Early against late (6')
#
# ✏️ **Exercise** · Write `fade(rows)`: from `U.att_gt(ow, rows=rows)` aggregated by event week, the
# mean effect in weeks 8 to 20 after go-live minus the mean in weeks 0 to 7. A positive number means
# the effect shrank. Then bootstrap it over offices.

# %%
def fade(rows=None) -> float:
    # BEGIN SOLUTION
    ev = U.aggregate(U.att_gt(ow, rows=rows), "event")
    return float(ev.loc[8:20].mean() - ev.loc[0:7].mean())
    # END SOLUTION


# %%
try:
    FADE = fade()
    FADE_CI = U.interval(U.bootstrap(fade, reps=REPS))
except NotImplementedError:
    FADE, FADE_CI = U.reference("d3_4_fade")
U.keep("d3_4_fade", [FADE, list(FADE_CI)])
ev = U.aggregate(U.att_gt(ow), "event")
print(f"weeks 0-7: {ev.loc[0:7].mean():.2f}; weeks 8-20: {ev.loc[8:20].mean():.2f}; change {FADE:+.2f} minutes (95% interval {FADE_CI[0]:+.2f} to {FADE_CI[1]:+.2f})")
print(f"truth: weeks 0-7 {TRUTH['att_minutes_weeks_0_7']:.2f}, weeks 8 and later {TRUTH['att_minutes_weeks_8_plus']:.2f}")
U.check(FADE_CI[0] > 0, "the effect fades after eight weeks, beyond what chance explains")

# %% [markdown]
# Novelty: officers who just got the permit-decision drafting assistant use it on every file; later they keep it for the files where
# it helps. Any evaluation of the first weeks alone, like the vendor's, overstates the year.
#
# ## 2 · Spillover (7')
#
# Offices of one region share templates and a regional coordinator. When a neighbour adopts the drafting assistant,
# its templates travel. If untreated offices improve because their neighbours adopted, they are no
# longer a clean comparison: the estimate shrinks.
#
# ✏️ **Exercise** · On office-weeks **without** the drafting assistant only, regress `handling_min` on `share` (the
# share of the other offices in the region that have the drafting assistant that week) with office and week effects,
# standard errors clustered by office. Return the coefficient and its standard error.

# %%
def spillover() -> tuple[float, float]:
    # BEGIN SOLUTION
    un = ow[ow.treated == 0]
    fit = smf.ols("handling_min ~ share + C(office) + C(week)", data=un).fit(
        cov_type="cluster", cov_kwds={"groups": un.office.astype("category").cat.codes})
    return float(fit.params["share"]), float(fit.bse["share"])
    # END SOLUTION


# %%
try:
    SPILL = spillover()
except NotImplementedError:
    SPILL = tuple(U.reference("d3_4_spill"))
U.keep("d3_4_spill", list(SPILL))
print(f"untreated offices: {SPILL[0]:.2f} minutes when all their neighbours have the drafting assistant (standard error {SPILL[1]:.2f}); truth {TRUTH['spillover_minutes_per_share_treated']}")
U.check(SPILL[0] + 1.96 * SPILL[1] < 0, "untreated offices get faster as their neighbours adopt")

# %% [markdown]
# ## 3 · Correct the controls (5')
#
# Remove the estimated spillover from the untreated office-weeks (subtract `SPILL[0] * share` where
# `treated == 0`) and run the staggered estimator again.
#
# ✏️ **Exercise** · Write `corrected()`.

# %%
def corrected() -> float:
    # BEGIN SOLUTION
    d = ow.copy()
    d["handling_min"] = np.where(d.treated == 0, d.handling_min - SPILL[0] * d.share, d.handling_min)
    return U.aggregate(U.att_gt(d))
    # END SOLUTION


# %%
try:
    CORR = corrected()
except NotImplementedError:
    CORR = U.reference("d3_4_corrected")
U.keep("d3_4_corrected", CORR)
print(f"main {MAIN:.2f}; spillover-corrected {CORR:.2f}; truth {TRUTH['att_minutes_overall']:.2f} minutes")
U.check(abs(CORR - TRUTH["att_minutes_overall"]) < abs(MAIN - TRUTH["att_minutes_overall"]), "the correction moves the estimate towards the truth")

# %% [markdown]
# The correction rests on a model of the spillover (linear in the share treated, the same for every
# office). It belongs in the sensitivity table, not in place of the main estimate.
#
# ## 4 · The sensitivity table (7')
#
# A sensitivity table shows how the main estimate moves when one choice changes at a time. Rows to
# include: the main specification; never-treated controls only; no anticipation (training week in the
# base); a two-week base window; without the five volunteer offices; spillover-corrected; two-way
# fixed effects.
#
# ✏️ **Exercise** · Write `sensitivity()`: a DataFrame with `specification` and `estimate`, plus `lo`
# and `hi` from a bootstrap for each staggered row (the fixed-effects row takes its clustered
# standard error).

# %%
def sensitivity() -> pd.DataFrame:
    # BEGIN SOLUTION
    volunteers = set(ow[ow.volunteered].office)
    no_vol = ow[~ow.office.isin(volunteers)]
    no_vol = no_vol.assign(office=pd.Categorical(no_vol.office, categories=sorted(no_vol.office.unique())))
    adj = ow.copy()
    adj["handling_min"] = np.where(adj.treated == 0, adj.handling_min - SPILL[0] * adj.share, adj.handling_min)
    specs = [
        ("main: not-yet controls, training week excluded, 4-week base", ow, {}),
        ("never-treated offices only as controls", ow, {"control": "never"}),
        ("training week left in the base", ow, {"anticipation": 0}),
        ("2-week base window", ow, {"base_weeks": 2}),
        ("without the five volunteer offices", no_vol, {}),
        ("spillover-corrected controls", adj, {}),
    ]
    rows = []
    for name, d, kw in specs:
        n = d.office.nunique()
        est = U.aggregate(U.att_gt(d, **kw))
        lo, hi = U.interval(U.bootstrap(lambda r: U.aggregate(U.att_gt(d, rows=r, **kw)), n_offices=n, reps=REPS))
        rows.append((name, est, lo, hi))
    b, se = U.twfe(ow)
    rows.append(("two-way fixed effects (for contrast)", b, b - 1.96 * se, b + 1.96 * se))
    return pd.DataFrame(rows, columns=["specification", "estimate", "lo", "hi"])
    # END SOLUTION


# %%
try:
    SENS = sensitivity()
except NotImplementedError:
    SENS = U.reference("d3_4_sensitivity")
U.keep("d3_4_sensitivity", SENS)
print(SENS.round(2).to_string(index=False))
U.save("sensitivity_table.csv", SENS.to_csv(index=False))
staggered = SENS.iloc[:6]
U.check((staggered.hi < 0).all(), "every staggered specification finds a reduction")

# %% [markdown]
# Read the table for the decision, not for the decimals: in every specification the drafting assistant saves between
# about 5 and 8 minutes a decision, nowhere near 40%. The brief carries the range of the six
# staggered rows, 5.8 to 7.2, beside the interval of the main estimate.
#
# ## ✱ Stretch · The last cohort alone
#
# The week-40 cohort had only 12 weeks after go-live. Estimate its event-time effects alone: does it
# show the same early peak?

# %% [markdown]
# ## Checkpoint
#
# 1. Why does spillover shrink the estimate? <details><summary>Answer</summary>The controls improve
#    too, so the difference between treated and controls is smaller than the effect.</details>
# 2. The effect fades from 8 to 6 minutes. Which number goes in the value case? <details><summary>
#    Answer</summary>The later weeks: the value case is about a year, not the novelty weeks.</details>
# 3. What is a sensitivity table for? <details><summary>Answer</summary>To show whether the decision
#    depends on one modelling choice; a robust finding survives every reasonable row.</details>
#
# **Carry forward.** `artifacts/sensitivity_table.csv` completes LO3's evidence; Lab 4.1 uses the draws
# of the overall effect from Lab 3.2, about -5.9, close to the late weeks' -6.0.
