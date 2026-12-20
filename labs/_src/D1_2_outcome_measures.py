# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 1.2 · From activity counts to outcome measures
#
# Day 1 · Session 2 (Outcomes that matter) · 25 min.
#
# The vendor's dashboard for the permit-decision drafting assistant shows five activity counts. None of them can say whether a
# citizen got a correct decision sooner. You replace them with measures of speed, quality and value
# computed from the case management data, including rework and its cost, and write the measure table
# with a source and an owner for each.
#
# **AI policy: AI-tutor.** An assistant may explain pandas; the choice of measures is yours.
#
# **Reference state.** `data/activity.csv` (the dashboard counts), `data/panel.csv` (decisions,
# handling minutes, returns, days to decision by office, week and applicant group). Nothing from
# another lab.
#
# **Tasks**
# - [ ] 1 · The five activity counts on the vendor dashboard (4')
# - [ ] 2 · Speed: minutes per decision and days to decision (6')
# - [ ] 3 · Quality: returns for correction within 30 days (5')
# - [ ] 4 · Value: the cost of rework in riyals (5')
# - [ ] 5 · The measure table with source and owner (5')
# - [ ] ✱ Stretch · Find an office whose drafts rose while its returns rose too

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

act = U.activity()
pan = U.panel()
off = U.offices()
print(act.head(3).to_string())
print(pan.head(3).to_string())

# %% [markdown]
# ## 1 · The dashboard (4')
#
# ✏️ **Exercise** · Write `dashboard(act)`: for the whole authority (the case organisation), the totals of the five counts
# (`drafts_generated`, `logins`, `templates_used`, `chat_prompts`, `training_hours`) in weeks 1 to 26
# and weeks 27 to 52. Return a DataFrame with one row per count and the two halves as columns.

# %%
COUNTS = ["drafts_generated", "logins", "templates_used", "chat_prompts", "training_hours"]


def dashboard(act: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    half = np.where(act.week <= 26, "weeks 1-26", "weeks 27-52")
    return act.groupby(half)[COUNTS].sum().T
    # END SOLUTION


# %%
try:
    DASH = dashboard(act)
except NotImplementedError:
    DASH = U.reference("d1_2_dashboard")
U.keep("d1_2_dashboard", DASH)
print(DASH.to_string())
U.check(int(DASH.loc["drafts_generated"].iloc[1]) > int(DASH.loc["drafts_generated"].iloc[0]), "drafts grew in the second half")

# %% [markdown]
# Four of the five counts grow because more offices adopted; training hours fall because most offices
# had trained already. That is all they can show.
#
# ## 2 · Speed (6')
#
# Two speeds matter, to two different people: officer minutes per decision (the authority's cost)
# and days from application to decision (the citizen's wait). Both must be averaged **per decision**,
# not per row: a row of the panel is an office, a week and an applicant group.
#
# ✏️ **Exercise** · Write `speed(pan)`: by week, the decision-weighted mean of `handling_min` and of
# `wait_days` over all offices. Return a DataFrame indexed by week.

# %%
def speed(pan: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    d = pan.assign(m=pan.handling_min * pan.decisions, w=pan.wait_days * pan.decisions)
    g = d.groupby("week")[["m", "w", "decisions"]].sum()
    return pd.DataFrame({"minutes_per_decision": g.m / g.decisions, "days_to_decision": g.w / g.decisions})
    # END SOLUTION


# %%
try:
    SPEED = speed(pan)
except NotImplementedError:
    SPEED = U.reference("d1_2_speed")
U.keep("d1_2_speed", SPEED)
print(SPEED.iloc[[0, 9, 25, 39, 51]].round(2).to_string())
unweighted = pan.groupby("week").handling_min.mean()
print(f"week 1, decision-weighted {SPEED.iloc[0, 0]:.2f} against unweighted {unweighted.iloc[0]:.2f} minutes")
U.check(SPEED.iloc[-4:, 0].mean() < SPEED.iloc[:4, 0].mean(), "minutes per decision lower at the end of the year than at the start")

# %% [markdown]
# 🔍 **Look at** the drop from start to end. Is it the drafting assistant? Every office also gets a little faster
# each week, and the summer season slows everyone. Day 3 separates these.
#
# ## 3 · Quality: returns for correction (5')
#
# A decision returned for correction within 30 days is the cheapest quality measure the authority
# already logs. Measure it as a rate per decision, by applicant group.
#
# ✏️ **Exercise** · Write `returns(pan)`: the return rate (`rework / decisions`) by applicant group,
# for office-weeks with and without the drafting assistant (`week >= adopt_week`). Return a DataFrame with groups as
# rows and two columns, `without` and `with`.

# %%
def returns(pan: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    d = pan.merge(off[["office", "adopt_week"]], on="office")
    d["assistant"] = np.where(d.week >= d.adopt_week.astype(float).fillna(1e9), "with", "without")
    g = d.groupby(["group", "assistant"])[["rework", "decisions"]].sum()
    return (g.rework / g.decisions).unstack()[["without", "with"]]
    # END SOLUTION


# %%
try:
    RET = returns(pan)
except NotImplementedError:
    RET = U.reference("d1_2_returns")
U.keep("d1_2_returns", RET)
print((100 * RET).round(2).to_string())
U.check(RET.loc["individual", "with"] > RET.loc["individual", "without"], "returns for individual applicants are higher with the drafting assistant")

# %% [markdown]
# A raw comparison, not an effect yet: offices with the drafting assistant differ from offices without it (Day 3).
# But it is the first sign that one group may lose.
#
# ## 4 · Value: the cost of rework (5')
#
# The charter prices an officer minute at SAR 2.6 and a returned decision at about SAR 180.
#
# ✏️ **Exercise** · Write `cost_per_100(pan)`: by week, the cost of 100 decisions in riyals, as
# officer time plus rework: `100 * (minutes_per_decision * 2.6 + return_rate * 180)`.

# %%
RETURN_SAR = 180


def cost_per_100(pan: pd.DataFrame) -> pd.Series:
    # BEGIN SOLUTION
    g = pan.assign(m=pan.handling_min * pan.decisions).groupby("week")[["m", "rework", "decisions"]].sum()
    return 100 * (g.m / g.decisions * U.MINUTE_SAR + g.rework / g.decisions * RETURN_SAR)
    # END SOLUTION


# %%
try:
    COST = cost_per_100(pan)
except NotImplementedError:
    COST = U.reference("d1_2_cost")
U.keep("d1_2_cost", COST)
print(f"cost of 100 decisions: week 1 SAR {COST.iloc[0]:,.0f}, week 52 SAR {COST.iloc[-1]:,.0f}")
share_rework = (pan.rework.sum() / pan.decisions.sum() * RETURN_SAR) / (COST.mean() / 100)
print(f"rework is {100 * share_rework:.1f}% of the cost of a decision")
U.check(10_000 < COST.mean() < 20_000, "about SAR 15,000 per 100 decisions over the year")

# %% [markdown]
# ## 5 · The measure table (5')
#
# ✏️ **Exercise** · Fill `MEASURES`: one row per measure with `measure`, `kind` (activity, speed,
# quality or value), `claim` (C1 to C5), `definition`, `source` and `owner`. Keep at least one
# activity count, as an output, and cover C1 to C3 with outcome measures.

# %%
def measures() -> pd.DataFrame:
    # BEGIN SOLUTION
    rows = [
        ("officer minutes per decision", "speed", "C1", "decision-weighted mean handling minutes, by office-week",
         "case management system", "director of permit offices"),
        ("days to decision", "speed", "C2", "days from complete application to signed decision",
         "case management system", "director of permit offices"),
        ("return rate within 30 days", "quality", "C3", "decisions returned for correction within 30 days / decisions, by applicant group",
         "case management system", "quality unit"),
        ("blind-rated quality", "quality", "C3", "mean rubric score of sampled decisions, raters blind to drafting",
         "blind review (Lab 1.3)", "head of programme evaluation"),
        ("cost per 100 decisions", "value", "C5", "100 x (minutes x SAR 2.6 + return rate x SAR 180)",
         "case management system and finance", "finance directorate"),
        ("weekly active officers", "activity", "C4", "officers with at least one draft in the week / officers",
         "Drafting-assistant logs", "The vendor, reported to the chief data office"),
    ]
    return pd.DataFrame(rows, columns=["measure", "kind", "claim", "definition", "source", "owner"])
    # END SOLUTION


# %%
try:
    MEASURES = measures()
except NotImplementedError:
    MEASURES = U.reference("d1_2_measures")
U.keep("d1_2_measures", MEASURES)
print(MEASURES[["measure", "kind", "claim", "source", "owner"]].to_string(index=False))
U.check({"activity", "speed", "quality", "value"} <= set(MEASURES.kind), "all four kinds present")
U.check(MEASURES[MEASURES.kind != "activity"].claim.isin(["C1", "C2", "C3"]).groupby(MEASURES.claim).any().reindex(["C1", "C2", "C3"]).all(),
        "C1, C2 and C3 each have an outcome measure")
U.check(MEASURES.source.str.len().gt(0).all() and MEASURES.owner.str.len().gt(0).all(), "every measure has a source and an owner")
U.save("measure_table.csv", MEASURES.to_csv(index=False))

# %% [markdown]
# ## ✱ Stretch · Busy and worse
#
# Find the office whose drafts rose most from its first four weeks with the drafting assistant to weeks 9 to 12, and
# check its return rate for individual applicants over the same weeks.

# %% [markdown]
# ## Checkpoint
#
# 1. Why average minutes per decision, not per panel row? <details><summary>Answer</summary>A row
#    is an office, a week and a group; a small office's row would count as much as a large one's.
#    </details>
# 2. Drafts doubled. What does that tell the committee? <details><summary>Answer</summary>That more
#    officers used the drafting assistant. Nothing about time, quality or cost.</details>
# 3. Why name an owner for each measure? <details><summary>Answer</summary>Someone must keep the
#    definition stable and answer for the number; a measure without an owner drifts.</details>
#
# **Carry forward.** `artifacts/measure_table.csv` is the start of LO1's evidence; Lab 3.3 returns to
# the return rate by group.
