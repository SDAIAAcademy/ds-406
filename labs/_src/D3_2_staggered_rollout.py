# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "linearmodels>=6.0", "matplotlib>=3.9"]
# ///
# %% [markdown]
# # Lab 3.2 · The drafting assistant's phased rollout, read for the committee
#
# Day 3 · Session 2 (Reading a phased rollout for the committee) · 25 min.
#
# The permit-decision drafting assistant reached offices in four waves. Each wave can be compared with the offices that had not
# adopted yet, before and after its go-live: a difference in differences per cohort and week (a
# group-time effect, in the manner of Callaway and Sant'Anna). The estimator is supplied; here you
# apply it to a rollout and make the choices it forces: the controls, the base window around the
# training week, the horizon and the weights. You audit the helper on one wave by hand, aggregate all
# waves with each office-week counted once and a bootstrap interval, read the event study, and write the result for the committee.
#
# **AI policy: AI-tutor.** It explains estimators; it does not choose the specification.
#
# **Reference state.** `data/panel.csv` and `data/offices.csv` through `U.office_week()`. Nothing from
# another lab.
#
# **Tasks**
# - [ ] 1 · The training week and the base window (4')
# - [ ] 2 · One wave by hand, to audit the helper (6')
# - [ ] 3 · All waves, each office-week counted once, with a bootstrap interval (6')
# - [ ] 4 · The event study: anticipation, peak and fade (6')
# - [ ] 5 · Fixed effects for contrast, and the result in three sentences (3')
# - [ ] ✱ Stretch · Offices never treated in the window as the only controls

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
ow = U.office_week()
TRUTH = U.truth()
act = U.activity()

# %% [markdown]
# ## 1 · The training week and the base window (4')
#
# Each office trained its officers in the week before go-live (`training_hours` in the activity
# log). A week of training is a slow week. If that week were the base of the comparison, every later
# week would look faster than it is.
#
# ✏️ **Exercise** · With `U.att_gt(ow, anticipation=1)` (the base window ends the week before the
# training week) and `U.aggregate(..., "event")`, return the event-study value of the training week
# (event week -1) and the mean of the leads, event weeks -10 to -6.

# %%
def training_week() -> tuple[float, float]:
    # BEGIN SOLUTION
    ev = U.aggregate(U.att_gt(ow, anticipation=1), "event")
    return float(ev.loc[-1]), float(ev.loc[-10:-6].mean())
    # END SOLUTION


# %%
train = act.groupby(act.week - act.merge(U.offices(), on="office").adopt_week.astype(float)).training_hours.sum()
print("training hours by week relative to go-live:", {int(k): int(v) for k, v in train.items() if v > 0})
try:
    TW = training_week()
except NotImplementedError:
    TW = U.reference("d3_2_training")
U.keep("d3_2_training", list(TW))
print(f"training week (event -1): {TW[0]:+.2f} minutes; leads (weeks -10 to -6) average {TW[1]:+.2f}")
U.check(TW[0] > 1 and abs(TW[1]) < 1, "the training week is slower; the leads are close to zero")

# %% [markdown]
# From here on the base window is the four weeks before the training week (`anticipation=1`, the
# default of `U.att_gt`).
#
# ## 2 · One wave by hand, to audit the helper (6')
#
# ✏️ **Exercise** · For the cohort that adopted in week 18, compute its effect in weeks 18 to 25: the
# mean over those weeks of [cohort mean in week t minus its mean in weeks 13 to 16] minus [the same
# for the offices not yet treated in week t]. Not-yet offices in week t: `adopt > t + 1`.

# %%
def by_hand(g: int = 18, weeks=range(18, 26)) -> float:
    # BEGIN SOLUTION
    m = ow.pivot(index="office", columns="week", values="handling_min")
    adopt = ow.drop_duplicates("office").set_index("office").adopt.reindex(m.index)
    base = list(range(g - 5, g - 1))
    out = []
    for t in weeks:
        coh, ctrl = adopt == g, (adopt > max(t, g - 1) + 1) & (adopt != g)
        d_t = (m.loc[coh, t] - m.loc[coh, base].mean(axis=1)).mean()
        d_c = (m.loc[ctrl, t] - m.loc[ctrl, base].mean(axis=1)).mean()
        out.append(d_t - d_c)
    return float(np.mean(out))
    # END SOLUTION


# %%
try:
    HAND = by_hand()
except NotImplementedError:
    HAND = U.reference("d3_2_hand")
U.keep("d3_2_hand", HAND)
gt = U.att_gt(ow)
lib = gt[(gt.cohort == 18) & gt.week.between(18, 25)].att.mean()
print(f"cohort 18, weeks 18-25: by hand {HAND:.3f}, U.att_gt {lib:.3f} minutes")
U.check(abs(HAND - lib) < 1e-9, "your cohort matches the helper")

# %% [markdown]
# ## 3 · All cohorts, with an interval (6')
#
# `U.aggregate(gt)` averages the post-adoption group-time effects, each weighted by the number of
# offices in its cohort. So every office-week after go-live counts once, and earlier waves count more. The
# interval comes from resampling **offices** (the cluster), recomputing everything.
#
# ✏️ **Exercise** · Compute `ATT` and its 95% bootstrap interval with
# `U.bootstrap(lambda rows: U.aggregate(U.att_gt(ow, rows=rows)))` and `U.interval`.

# %%
def att_with_interval() -> dict:
    # BEGIN SOLUTION
    draws = U.bootstrap(lambda rows: U.aggregate(U.att_gt(ow, rows=rows)))
    lo, hi = U.interval(draws)
    return {"att": U.aggregate(gt), "lo": lo, "hi": hi, "draws": draws.tolist()}
    # END SOLUTION


# %%
try:
    ATT = att_with_interval()
except NotImplementedError:
    ATT = U.reference("d3_2_att")
U.keep("d3_2_att", ATT)
print(f"The drafting assistant's effect: {ATT['att']:.2f} minutes per decision (95% interval {ATT['lo']:.2f} to {ATT['hi']:.2f}); "
      f"{len(ATT['draws'])} resamples of 24 offices")
print(f"as a share of minutes before the drafting assistant: {100 * ATT['att'] / ow[ow.treated == 0].handling_min.mean():.0f}%; truth {TRUTH['att_minutes_overall']:.2f} minutes")
U.save("d3_2_att_draws.json", pd.Series(ATT["draws"]).to_json())
U.check(ATT["hi"] < 0 and ATT["lo"] > -10, "a clear reduction, far below the charter's 40%")

# %% [markdown]
# 🔍 **Look at** the truth: it lies just outside the interval. The estimator is right about the
# design but something in the comparison group is off. Lab 3.4 finds it.
#
# ## 4 · The event study (6')
#
# ✏️ **Exercise** · Plot the event-time effects (`U.aggregate(gt, "event")`) from -10 to 24 weeks with
# a 95% band from the bootstrap (resample offices, aggregate by event, take quantiles per event week),
# a horizontal line at zero and a vertical line at go-live. Return the DataFrame you plotted.

# %%
def event_study() -> pd.DataFrame:
    # BEGIN SOLUTION
    ev = U.aggregate(gt, "event").loc[-10:24]
    draws = U.bootstrap(lambda rows: U.aggregate(U.att_gt(ow, rows=rows), "event").reindex(ev.index).to_numpy(),
                        reps=U.pick(200, 40))
    band = pd.DataFrame({"att": ev, "lo": np.nanquantile(draws, 0.025, axis=0), "hi": np.nanquantile(draws, 0.975, axis=0)})
    fig, ax = plt.subplots()
    ax.fill_between(band.index, band.lo, band.hi, alpha=0.25, label="95% band, offices resampled")
    ax.plot(band.index, band.att, marker="o", ms=3, label="estimate")
    tr = pd.Series(TRUTH["att_minutes_by_event_week"]).astype(float)
    tr.index = tr.index.astype(int)
    ax.plot(tr.index, tr.values, ls="--", color="grey", label="truth")
    ax.axhline(0, color="black", lw=0.8); ax.axvline(-0.5, color="black", lw=0.8, ls=":")
    ax.set_xlabel("weeks since go-live"); ax.set_ylabel("minutes per decision"); ax.legend(fontsize=8)
    ax.set_title("The drafting assistant: event study, not-yet-treated offices as controls")
    U.show(fig, "d3_2_event_study.png")
    return band
    # END SOLUTION


# %%
try:
    EV = event_study()
except NotImplementedError:
    EV = U.reference("d3_2_event")
    EV.index = EV.index.astype(int)
U.keep("d3_2_event", EV)
print(EV.loc[[-10, -6, -1, 0, 2, 7, 8, 12, 20]].round(2).to_string())
U.check(EV.loc[-10:-6, "att"].abs().max() < 1.5 and EV.loc[2:7, "att"].mean() < EV.loc[16:24, "att"].mean(),
        "flat before go-live; largest in the first weeks, smaller later")

# %% [markdown]
# Read it in this order: leads (flat, so the not-yet offices are a fair comparison before go-live);
# week -1 (the training week, slower); the first weeks (the largest effect); later weeks (smaller:
# the effect fades, which Lab 3.4 tests).
#
# ## 5 · Fixed effects for contrast, and the result in three sentences (3')
#
# ✏️ **Exercise** · Compute `U.twfe(ow)` and compare it with the staggered estimate.

# %%
def contrast() -> tuple[float, float]:
    # BEGIN SOLUTION
    return U.twfe(ow)
    # END SOLUTION


# %%
try:
    TWFE = contrast()
except NotImplementedError:
    TWFE = tuple(U.reference("d3_2_twfe"))
U.keep("d3_2_twfe", list(TWFE))
print(f"two-way fixed effects: {TWFE[0]:.2f} (standard error {TWFE[1]:.2f}); staggered: {ATT['att']:.2f}")
U.check(abs(TWFE[0] - ATT["att"]) > 1, "the two differ by more than a minute")

# %% [markdown]
# Two-way fixed effects uses offices that adopted earlier as controls for later ones. When the effect
# changes over time, as the drafting assistant's fades, those comparisons distort the average; its weights are not
# the ones you would choose. That it lands closer to the truth here is luck: two biases offsetting.
# Report the staggered estimate, and the fixed-effects number only for contrast.
#
# ✏️ **Write** the result for the committee in three sentences: the estimate with its interval; its
# shape over time from the event study; and the known limit, with its direction (Session 4 measures it).
#
# ## ✱ Stretch · Never-treated controls only
#
# Run `U.att_gt(ow, control="never")`: only the three offices without the drafting assistant all year. What happens
# to the estimate and to its interval?

# %% [markdown]
# ## Checkpoint
#
# 1. Why exclude the training week from the base? <details><summary>Answer</summary>It was slower
#    because of training; as a base it would make every later week look faster.</details>
# 2. What do flat leads show, and what not? <details><summary>Answer</summary>That cohorts and
#    controls moved together before go-live; not that they would have afterwards.</details>
# 3. Why resample offices, not office-weeks? <details><summary>Answer</summary>Weeks of one office are
#    correlated; the office is the unit that was (not randomly) assigned.</details>
#
# **Carry forward.** `artifacts/d3_2_att_draws.json` holds the bootstrap draws Lab 4.1 turns into a
# value case (a reference copy is supplied there).
