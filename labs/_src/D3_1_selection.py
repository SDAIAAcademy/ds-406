# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "matplotlib>=3.9"]
# ///
# %% [markdown]
# # Lab 3.1 · How the naive comparison overstates
#
# Day 3 · Session 1 (Selection into adoption) · 25 min.
#
# The permit-decision drafting assistant's rollout was not randomised: five offices volunteered and went first. You show who adopted
# first, then compute the two comparisons a dashboard would show, adopters against non-adopters and
# the pilot offices before and after, and set each against the truth the generator planted.
#
# **AI policy: AI-tutor.** It may explain pandas; the reasoning about bias is yours.
#
# **Reference state.** `data/panel.csv`, `data/offices.csv`, `data/truth.json`. Nothing from another
# lab.
#
# **Tasks**
# - [ ] 1 · Who adopted first (5')
# - [ ] 2 · Adopters against non-adopters (6')
# - [ ] 3 · Before and after in the pilot offices (7')
# - [ ] 4 · The two biases side by side (7')
# - [ ] ✱ Stretch · Match on minutes before the rollout: does it fix it?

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
import municipal as U

plt = U.style()
ow = U.office_week()          # office x week, decision-weighted; adopt, treated, event
TRUTH = U.truth()
print(ow[["office", "week", "decisions", "handling_min", "adopt", "treated"]].head(3).to_string(index=False))

# %% [markdown]
# ## 1 · Who adopted first (5')
#
# ✏️ **Exercise** · Write `before_rollout(ow)`: for each adoption cohort (the `adopt` week; 10000
# means not yet), the number of offices and their mean handling minutes in weeks 1 to 9, before any
# office had the drafting assistant.

# %%
def before_rollout(ow: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    pre = ow[ow.week <= 9]
    return pre.groupby("adopt").agg(offices=("office", "nunique"), minutes_weeks_1_9=("handling_min", "mean"))
    # END SOLUTION


# %%
try:
    PRE = before_rollout(ow)
except NotImplementedError:
    PRE = U.reference("d3_1_pre")
    PRE.index = PRE.index.astype(float)
U.keep("d3_1_pre", PRE)
print(PRE.round(1).to_string())
U.check(PRE.minutes_weeks_1_9.is_monotonic_increasing, "the earlier a cohort adopted, the faster it already was")

# %% [markdown]
# Before anyone had the drafting assistant, the pilot offices were already about 13 minutes faster than the offices
# that have not adopted yet. Keenness, management, staff: whatever made them volunteer also made them
# fast.
#
# ## 2 · Adopters against non-adopters (6')
#
# ✏️ **Exercise** · Write `cross_section(ow, weeks)`: in the given weeks, mean minutes of office-weeks
# with the drafting assistant minus office-weeks without it. Compute it for weeks 27 to 30, the weeks of the vendor's
# report.

# %%
def cross_section(ow: pd.DataFrame, weeks: range) -> float:
    # BEGIN SOLUTION
    w = ow[ow.week.isin(weeks)]
    return float(w[w.treated == 1].handling_min.mean() - w[w.treated == 0].handling_min.mean())
    # END SOLUTION


# %%
try:
    NAIVE = cross_section(ow, range(27, 31))
except NotImplementedError:
    NAIVE = U.reference("d3_1_naive")
U.keep("d3_1_naive", NAIVE)
truth_27_30 = TRUTH["att_minutes_treated_weeks_27_30"]
print(f"adopters minus non-adopters, weeks 27 to 30: {NAIVE:.2f} minutes; truth for those office-weeks {truth_27_30:.2f}")
U.check(NAIVE < truth_27_30 - 3, "the naive comparison overstates the effect by more than 3 minutes")

# %% [markdown]
# ## 3 · Before and after in the pilot offices (7')
#
# The vendor's R1: the pilot offices in weeks 1 to 9 against weeks 12 to 17.
#
# ✏️ **Exercise** · Write `before_after(ow, before, after)`: mean minutes of the pilot offices (adopt
# week 10) in the `after` weeks minus the `before` weeks, weighted by decisions. Then compute the same
# change for the offices not yet treated at week 17, which never had the drafting assistant in those weeks.

# %%
def before_after(ow: pd.DataFrame, before: range, after: range, adopt=10) -> float:
    # BEGIN SOLUTION
    d = ow[ow.adopt == adopt] if adopt is not None else ow[ow.adopt > max(after)]
    def m(weeks):
        x = d[d.week.isin(weeks)]
        return np.average(x.handling_min, weights=x.decisions)
    return float(m(after) - m(before))
    # END SOLUTION


# %%
try:
    BA = before_after(ow, range(1, 10), range(12, 18))
    BA_CTRL = before_after(ow, range(1, 10), range(12, 18), adopt=None)
except NotImplementedError:
    BA, BA_CTRL = U.reference("d3_1_before_after")
U.keep("d3_1_before_after", [BA, BA_CTRL])
truth_pilot = TRUTH["att_minutes_pilot_weeks_12_17"]
print(f"pilot offices, weeks 12-17 minus weeks 1-9: {BA:.2f} minutes; offices without the drafting assistant over the same weeks: {BA_CTRL:.2f}")
print(f"truth for the pilot offices in weeks 12-17: {truth_pilot:.2f}")
U.check(BA_CTRL < 0, "offices without the drafting assistant also got faster over the same weeks")

# %% [markdown]
# 🔍 **Look at** the offices without the drafting assistant: they too got faster. Every office improves a little each
# week as the case system matures, and the summer slows everyone. Over eight weeks that drift is
# small; over a year it is about six minutes, as large as the drafting assistant's effect.

# %%
yearly = ow[ow.adopt >= U.NOT_YET].groupby("week").handling_min.mean()
fig, ax = plt.subplots()
for a, d in ow.groupby("adopt"):
    m = d.groupby("week").handling_min.mean()
    ax.plot(m.index, m.values, label="not yet" if a >= U.NOT_YET else f"adopted week {int(a)}")
ax.set_xlabel("week"); ax.set_ylabel("minutes per decision"); ax.legend(fontsize=8); ax.set_title("Mean handling minutes by adoption cohort")
U.show(fig, "d3_1_cohorts.png")
print(f"offices never treated in the window: week 1-4 {yearly.loc[1:4].mean():.1f}, week 49-52 {yearly.loc[49:52].mean():.1f} minutes")

# %% [markdown]
# ## 4 · The two biases side by side (7')
#
# ✏️ **Exercise** · Build `BIASES`: a DataFrame with one row per comparison (`adopters vs
# non-adopters`, `pilot before-after`, `pilot before-after minus the drift of untreated offices`),
# with the estimate, the truth for the same office-weeks, the bias, and a column `source` naming
# where the bias comes from.

# %%
def biases() -> pd.DataFrame:
    # BEGIN SOLUTION
    rows = [
        ("adopters vs non-adopters, weeks 27-30", NAIVE, truth_27_30, "selection: faster offices adopted first"),
        ("pilot before-after, weeks 12-17", BA, truth_pilot, "drift and season shared by every office"),
        ("pilot before-after minus untreated drift", BA - BA_CTRL, truth_pilot, "removes the drift: a first difference in differences"),
    ]
    d = pd.DataFrame(rows, columns=["comparison", "estimate", "truth", "source"])
    d["bias"] = d.estimate - d.truth
    return d[["comparison", "estimate", "truth", "bias", "source"]]
    # END SOLUTION


# %%
try:
    BIASES = biases()
except NotImplementedError:
    BIASES = U.reference("d3_1_biases")
U.keep("d3_1_biases", BIASES)
print(BIASES.round(2).to_string(index=False))
U.check(abs(BIASES.bias.iloc[0]) > abs(BIASES.bias.iloc[2]), "subtracting the untreated offices' change removes most of the bias")

# %% [markdown]
# The last row is still 0.7 minutes from the truth. Most of that is weighting: the pilot estimates count
# each decision once, the truth counts each office-week once. Weighted by decisions, the truth is -8.5.
#
# Two things the estimator of Lab 3.2 must hold fixed: each office's own level (selection is mostly
# in levels here) and each week's shared shocks (drift and season). That is a difference in
# differences, done for every cohort with the offices not yet treated as controls.
#
# ## ✱ Stretch · Matching on the past
#
# Pair each pilot office with the not-yet office closest in weeks 1 to 9 minutes, and compare them
# in weeks 27 to 30. Does matching on the past level remove the bias here? When would it not?

# %% [markdown]
# ## Checkpoint
#
# 1. Why does the cross-section overstate? <details><summary>Answer</summary>The offices that
#    adopted were already faster before the drafting assistant.</details>
# 2. Why is before-after biased even without selection? <details><summary>Answer</summary>Everything
#    that changed over the same weeks for every office is counted as the drafting assistant's.</details>
# 3. What two things must the estimator hold fixed? <details><summary>Answer</summary>Each office's
#    level and each week's shared change.</details>
#
# **Carry forward.** The naive comparison is part of LO3's evidence: keep it for the contrast in your
# capstone notebook.
