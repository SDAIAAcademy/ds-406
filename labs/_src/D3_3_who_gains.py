# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 3.3 · Effects by office and citizen group
#
# Day 3 · Session 3 (Who gains and who loses) · 25 min.
#
# An average gain can hide a loss. You estimate the permit-decision drafting assistant's effect separately by office size and region,
# then by applicant group, for minutes and for returns for correction, and check whether the average
# hides harm to one group. Then you write the subgroup table so that it is honest about how many
# comparisons were made.
#
# **AI policy: AI-tutor.**
#
# **Reference state.** `data/panel.csv` and `data/offices.csv`; the estimator `U.att_gt`. Nothing from
# another lab.
#
# **Tasks**
# - [ ] 1 · Minutes by office size and region (6')
# - [ ] 2 · Minutes and returns by applicant group (7')
# - [ ] 3 · The harm the average hides (6')
# - [ ] 4 · A subgroup table that is honest about chance (6')
# - [ ] ✱ Stretch · Days to decision by applicant group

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

ow = U.office_week()
TRUTH = U.truth()
REPS = U.pick(300, 40)


def estimate(d: pd.DataFrame, y: str = "handling_min") -> dict:
    """The staggered estimate on a subset of office-weeks, with a bootstrap interval over its offices."""
    n = d.office.nunique()
    offices_ = sorted(d.office.unique())
    d = d.assign(office=pd.Categorical(d.office, categories=offices_))
    est = U.aggregate(U.att_gt(d, y=y))
    draws = U.bootstrap(lambda rows: U.aggregate(U.att_gt(d, y=y, rows=rows)), n_offices=n, reps=REPS)
    lo, hi = U.interval(draws)
    return {"estimate": est, "lo": lo, "hi": hi, "offices": n}


# %% [markdown]
# ## 1 · By office size and region (6')
#
# ✏️ **Exercise** · Write `by_office(col)`: for each value of `col` (`size` or `region`), `estimate()`
# on the office-weeks of those offices. Return a DataFrame, one row per value.

# %%
def by_office(col: str) -> pd.DataFrame:
    # BEGIN SOLUTION
    return pd.DataFrame({v: estimate(ow[ow[col] == v]) for v in sorted(ow[col].unique())}).T
    # END SOLUTION


# %%
try:
    SIZE, REGION = by_office("size"), by_office("region")
except NotImplementedError:
    SIZE, REGION = U.reference("d3_3_size"), U.reference("d3_3_region")
U.keep("d3_3_size", SIZE)
U.keep("d3_3_region", REGION)
print("minutes per decision by office size\n", SIZE.astype(float).round(2).to_string())
print("by region\n", REGION.astype(float).round(2).to_string())
U.check(float(SIZE.loc["small", "estimate"]) < float(SIZE.loc["large", "estimate"]), "small offices gain more minutes than large ones")

# %% [markdown]
# Regions and sizes have five to ten offices each: the intervals are wide, and a region that adopted
# late has few weeks after go-live.
#
# ## 2 · By applicant group (7')
#
# The panel has a row per office, week and applicant group, so the estimator can run on one group at
# a time: `U.office_week(groups=[g])`.
#
# ✏️ **Exercise** · Write `by_group(y)`: for each applicant group, `estimate()` of `y` on that group's
# office-weeks. Run it for `handling_min` and `rework_rate`.

# %%
def by_group(y: str) -> pd.DataFrame:
    # BEGIN SOLUTION
    return pd.DataFrame({g: estimate(U.office_week(groups=[g]), y) for g in U.GROUPS}).T
    # END SOLUTION


# %%
try:
    G_MIN, G_REW = by_group("handling_min"), by_group("rework_rate")
except NotImplementedError:
    G_MIN, G_REW = U.reference("d3_3_group_min"), U.reference("d3_3_group_rework")
U.keep("d3_3_group_min", G_MIN)
U.keep("d3_3_group_rework", G_REW)
print("minutes per decision by applicant group\n", G_MIN.astype(float).round(2).to_string())
show = G_REW.astype(float).copy()
show[["estimate", "lo", "hi"]] *= 100
print("returns for correction, percentage points\n", show.round(2).to_string())

# %% [markdown]
# ## 3 · The harm the average hides (6')
#
# ✏️ **Exercise** · Compute `ALL_REWORK`, the estimate on all groups together (`estimate(ow,
# "rework_rate")`), and `HARMED`, the list of groups whose 95% interval for returns lies entirely
# above zero.

# %%
def harm() -> tuple[dict, list]:
    # BEGIN SOLUTION
    all_ = estimate(ow, "rework_rate")
    return all_, [g for g in G_REW.index if float(G_REW.loc[g, "lo"]) > 0]
    # END SOLUTION


# %%
try:
    ALL_REWORK, HARMED = harm()
except NotImplementedError:
    ALL_REWORK, HARMED = U.reference("d3_3_harm")
U.keep("d3_3_harm", [ALL_REWORK, HARMED])
print(f"all applicants: {100 * ALL_REWORK['estimate']:+.2f} points ({100 * ALL_REWORK['lo']:+.2f} to {100 * ALL_REWORK['hi']:+.2f})")
print("groups with more returns:", HARMED, "| truth by group:", TRUTH["rework_effect_by_group"])
U.check(HARMED == ["individual"] and ALL_REWORK["lo"] < 0 < ALL_REWORK["hi"], "no change on average; more returns for individual applicants")

# %% [markdown]
# On average the drafting assistant changes nothing in returns. For individual applicants it adds about two and a
# half points: one more return in every 40 decisions, each one a second visit for a citizen who is
# not a business or a developer. That is a finding for the brief, not a footnote.
#
# ## 4 · An honest subgroup table (6')
#
# You looked at 3 sizes, 4 regions and 3 groups for minutes, and 3 groups for returns: 13 intervals.
# At 95%, about one interval in 20 misses by chance. The individual finding was expected from Day 1 (the raw return
# rates, the rubric's template problem) and is large; a lone region that "differs" is not evidence.
#
# ✏️ **Exercise** · Build `TABLE`: every subgroup estimate in one DataFrame with columns `outcome`,
# `split`, `subgroup`, `estimate`, `lo`, `hi`, `offices`, and `planned` (True for the applicant-group
# rows, which the plan would have named in advance; False for the others).

# %%
def table() -> pd.DataFrame:
    # BEGIN SOLUTION
    parts = []
    for outcome, split, d, planned in [("minutes", "size", SIZE, False), ("minutes", "region", REGION, False),
                                       ("minutes", "applicant group", G_MIN, True), ("returns", "applicant group", G_REW, True)]:
        x = d.astype(float).reset_index(names="subgroup")
        x.insert(0, "split", split)
        x.insert(0, "outcome", outcome)
        x["planned"] = planned
        parts.append(x)
    return pd.concat(parts, ignore_index=True)
    # END SOLUTION


# %%
try:
    TABLE = table()
except NotImplementedError:
    TABLE = U.reference("d3_3_table")
U.keep("d3_3_table", TABLE)
print(TABLE.round(3).to_string(index=False))
U.save("subgroup_table.csv", TABLE.to_csv(index=False))
U.check(len(TABLE) == 13 and TABLE.planned.sum() == 6, "13 subgroup estimates, 6 of them planned")

# %% [markdown]
# Report the planned subgroups as findings, the others as description, and say how many you looked
# at. DS-302 covers corrections for many comparisons; here the plan does most of the work.
#
# ## ✱ Stretch · Days to decision
#
# Run `by_group("wait_days")`. Do individual applicants wait less, even though more of their decisions
# come back?

# %% [markdown]
# ## Checkpoint
#
# 1. Why can the average return rate show no change while one group is harmed? <details><summary>
#    Answer</summary>Fewer returns for businesses and developers offset more returns for individuals.
#    </details>
# 2. Why are region estimates so uncertain? <details><summary>Answer</summary>Five to seven offices
#    each, some adopting late: few clusters and few weeks after go-live.</details>
# 3. Which subgroup findings deserve the headline? <details><summary>Answer</summary>Those planned in
#    advance and large; the others are described, with the count of comparisons made.</details>
#
# **Carry forward.** `artifacts/subgroup_table.csv` is part of LO3's evidence; the harm to individual
# applicants enters the value case in Lab 4.1 as the cost of extra returns.
