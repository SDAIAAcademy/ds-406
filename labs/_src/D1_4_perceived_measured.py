# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 1.4 · Self-reports against the logs
#
# Day 1 · Session 4 (Perceived versus measured gains) · 25 min.
#
# Six weeks after each office adopted the permit-decision drafting assistant, officers were asked how many minutes it saves them
# per decision. The case management system logged how long each decision took. You compare the two
# for the same offices, using offices not yet on the drafting assistant to remove what changed for everyone, and find
# where the gap is largest.
#
# **AI policy: AI-tutor.**
#
# **Reference state.** `data/survey.csv` (one survey per adopting office), `data/panel.csv` and
# `data/offices.csv`. Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · The survey: minutes saved as reported (4')
# - [ ] 2 · Measured: each office against not-yet offices (9')
# - [ ] 3 · The gap, office by office (6')
# - [ ] 4 · Who over-reports, and why (6')
# - [ ] ✱ Stretch · Who answered the survey? Response rates by office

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

S = U.survey()
ow = U.office_week()
off = U.offices()

# %% [markdown]
# ## 1 · As reported (4')
#
# ✏️ **Exercise** · Compute `REPORTED`: the mean of `self_reported_min_saved` across offices,
# weighted by respondents, and the same in the five volunteer offices.

# %%
def reported(S: pd.DataFrame) -> dict:
    # BEGIN SOLUTION
    v = S.merge(off[["office", "volunteered"]], on="office")
    return {"all": float(np.average(v.self_reported_min_saved, weights=v.respondents)),
            "volunteers": float(np.average(v[v.volunteered].self_reported_min_saved, weights=v[v.volunteered].respondents))}
    # END SOLUTION


# %%
try:
    REPORTED = reported(S)
except NotImplementedError:
    REPORTED = U.reference("d1_4_reported")
U.keep("d1_4_reported", REPORTED)
print(f"reported minutes saved per decision: all offices {REPORTED['all']:.1f}, volunteers {REPORTED['volunteers']:.1f}")
U.check(REPORTED["volunteers"] > REPORTED["all"], "volunteers report more")

# %% [markdown]
# ## 2 · Measured (9')
#
# For one office adopting in week g, the measured change is its mean handling minutes in weeks g to
# g + 5 minus its mean in weeks g - 5 to g - 2 (week g - 1 is the training week), **minus** the same
# change over the same weeks in the offices not yet on the drafting assistant at week g + 5. Everyone got a little
# faster and the season moved everyone; the second difference removes that.
#
# ✏️ **Exercise** · Write `measured(ow, office)`: that difference in differences, in minutes
# (negative means faster).

# %%
def measured(ow: pd.DataFrame, office: str) -> float:
    # BEGIN SOLUTION
    g = int(ow.loc[ow.office == office, "adopt"].iloc[0])
    pre, post = range(g - 5, g - 1), range(g, g + 6)
    ctrl = ow[ow.adopt > g + 5]

    def change(d):
        return d[d.week.isin(post)].handling_min.mean() - d[d.week.isin(pre)].handling_min.mean()

    return float(change(ow[ow.office == office]) - ctrl.groupby("office").apply(change, include_groups=False).mean())
    # END SOLUTION


# %%
try:
    MEAS = pd.Series({o: measured(ow, o) for o in S.office})
except NotImplementedError:
    MEAS = U.reference("d1_4_measured")
U.keep("d1_4_measured", MEAS)
print((-MEAS).round(1).rename("measured minutes saved").to_string())
U.check(-MEAS.mean() < REPORTED["all"] / 1.5, "measured savings are well below reported ones")

# %% [markdown]
# Offices that adopted in week 40 have only three offices left as controls: their measured change
# is noisier. Keep that in mind when you read one office's number.
#
# ## 3 · The gap (6')
#
# ✏️ **Exercise** · Build `GAP`: a DataFrame by office with `reported`, `measured` (as minutes saved,
# a positive number), `gap` (reported minus measured) and `volunteered`, sorted by gap.

# %%
def gap_table() -> pd.DataFrame:
    # BEGIN SOLUTION
    d = S.set_index("office")[["self_reported_min_saved"]].rename(columns={"self_reported_min_saved": "reported"})
    d["measured"] = -MEAS
    d["gap"] = d.reported - d.measured
    d = d.join(off.set_index("office")[["volunteered", "adopt_week"]])
    return d.sort_values("gap", ascending=False)
    # END SOLUTION


# %%
try:
    GAP = gap_table()
except NotImplementedError:
    GAP = U.reference("d1_4_gap")
U.keep("d1_4_gap", GAP)
print(GAP.round(1).to_string())
print(f"mean reported {GAP.reported.mean():.1f}, mean measured {GAP.measured.mean():.1f}, mean gap {GAP.gap.mean():.1f} minutes")
U.check((GAP.gap > 0).mean() > 0.8, "almost every office reports more than it measures")

# %% [markdown]
# ## 4 · Who over-reports (6')
#
# ✏️ **Exercise** · Compare the mean gap of volunteer offices with the others, and write in
# `WHY` two reasons the gap exists that a survey design could not remove.

# %%
def why() -> dict:
    # BEGIN SOLUTION
    g = GAP.groupby("volunteered").gap.mean()
    return {"gap_volunteers": float(g.loc[True]), "gap_others": float(g.loc[False]),
            "reasons": ["Officers remember the drafting they no longer do, not the reviewing and editing they now do.",
                        "Keen offices chose the tool and want it to work; the people most invested answer most often."]}
    # END SOLUTION


# %%
try:
    WHY = why()
except NotImplementedError:
    WHY = U.reference("d1_4_why")
U.keep("d1_4_why", WHY)
print(f"mean gap: volunteers {WHY['gap_volunteers']:.1f}, others {WHY['gap_others']:.1f} minutes")
for r in WHY["reasons"]:
    print("-", r)
U.check(WHY["gap_volunteers"] > WHY["gap_others"], "volunteer offices over-report most")

# %% [markdown]
# Report both numbers. The survey tells you how officers experience the drafting assistant, which matters for
# adoption; the logs decide C1.
#
# ## ✱ Stretch · Who answered?
#
# `respondents / officers` is the response rate. Is it higher in the offices that report the most?

# %% [markdown]
# ## Checkpoint
#
# 1. Why subtract the change in not-yet offices? <details><summary>Answer</summary>Handling time
#    fell a little for everyone, and the season moved everyone; that change is not the drafting assistant's.</details>
# 2. The survey says 18 minutes; the logs say 8. Which goes in the value case? <details><summary>
#    Answer</summary>The logs; the survey is evidence about experience, not time.</details>
# 3. Why are early adopters' self-reports the least reliable? <details><summary>Answer</summary>
#    They chose the tool, champion it and answer most often.</details>
#
# **Carry forward.** The measured change here is a rough first look. Day 3 estimates it properly,
# with all offices and an interval.
