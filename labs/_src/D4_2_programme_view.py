# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "matplotlib>=3.9"]
# ///
# %% [markdown]
# # Lab 4.2 · One screen for the committee
#
# Day 4 · Session 2 (A programme view for leadership) · 25 min.
#
# The deputy chief executive's committee will look at one screen for two minutes before deciding whether to keep the permit-decision drafting assistant,
# change it or stop it. The vendor's dashboard showed drafts generated and satisfaction. You build the
# screen that answers the committee's question instead: four numbers, what would have happened without
# the drafting assistant, the effect against the charter's target, and who pays for it.
#
# **AI policy: AI-tutor.** It may help with matplotlib; which numbers go on the screen is yours.
#
# **Reference state.** `data/panel.csv` and `data/offices.csv`; reference copies of your results from
# Labs 3.2, 3.3 and 4.1 (`data/reference/`).
#
# **Tasks**
# - [ ] 1 · What the committee decides, and the four numbers (5')
# - [ ] 2 · Observed against the counterfactual line (8')
# - [ ] 3 · Intervals and the target (6')
# - [ ] 4 · Quality by group and the value case (6')
# - [ ] ✱ Stretch · The same view as a Quarto page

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
ATT = U.reference("d3_2_att")
G_REW = U.reference("d3_3_group_rework").astype(float)
IN = U.reference("d4_1_inputs")
P_BE = U.reference("d4_1_p_be")
USE_80 = U.reference("d4_1_break_even")[2]  # use at which a year pays back four times in five
SIM = U.reference("d4_1_sim").astype(float)
BASE_MIN = float(ow[ow.treated == 0].handling_min.mean())

# %% [markdown]
# ## 1 · The four numbers (5')
#
# The committee decides one thing: keep the drafting assistant as it is, keep it with conditions, or stop it. Four
# numbers bear on that: the effect on officer time with its interval, as a share of the time before;
# the change in returns for the group that is harmed; the chance that a year pays back; the share of
# decisions drafted by the assistant against the share at which a year pays back four times in five
# (Lab 4.1). The charter's 90% counts officers using it weekly, a different measure. Drafts generated, logins
# and satisfaction are activity: they do not go on the screen.
#
# ✏️ **Exercise** · Write `four_numbers()`: a dict with `effect` (min, lo, hi and `pct` of
# `BASE_MIN`), `harm` (points for individual applicants, lo, hi), `p_break_even` and `use`.

# %%
def four_numbers() -> dict:
    # BEGIN SOLUTION
    ind = G_REW.loc["individual"]
    return {
        "effect": {"min": ATT["att"], "lo": ATT["lo"], "hi": ATT["hi"], "pct": 100 * ATT["att"] / BASE_MIN},
        "harm": {"points": 100 * ind.estimate, "lo": 100 * ind.lo, "hi": 100 * ind.hi},
        "p_break_even": P_BE[0],
        "use": IN["use_measured"],
    }
    # END SOLUTION


# %%
try:
    FOUR = four_numbers()
except NotImplementedError:
    FOUR = U.reference("d4_2_four")
U.keep("d4_2_four", FOUR)
e, h = FOUR["effect"], FOUR["harm"]
print(f"officer time: {e['min']:.1f} min per decision ({e['lo']:.1f} to {e['hi']:.1f}), {e['pct']:.0f}% against a target of -40%")
print(f"returns, individual applicants: {h['points']:+.1f} points ({h['lo']:+.1f} to {h['hi']:+.1f})")
print(f"chance a year pays back: {FOUR['p_break_even']:.0%}; decisions drafted by the assistant: {FOUR['use']:.0%} ({USE_80:.0%} needed)")
U.check(-15 < e["pct"] < -5, "the effect is about a tenth of officer time")

# %% [markdown]
# ## 2 · Observed against the counterfactual line (8')
#
# For each office-week with the drafting assistant, the minutes without the drafting assistant are the observed minutes minus the
# effect for its week since go-live (`U.aggregate(U.att_gt(ow), "event")`; beyond the last estimated
# week, the last value). Averaged over offices, the gap between the two lines is what the drafting assistant did.
#
# ✏️ **Exercise** · Write `counterfactual()`: a DataFrame indexed by week with `observed` (the
# decision-weighted mean minutes over all 24 offices) and `without` (the same with the effect
# removed from treated office-weeks).

# %%
def counterfactual() -> pd.DataFrame:
    # BEGIN SOLUTION
    ev = U.aggregate(U.att_gt(ow), "event")
    ev = ev[ev.index >= 0]
    d = ow.copy()
    eff = d.event.clip(upper=ev.index.max()).map(ev).where(d.treated == 1, 0.0).fillna(0.0)
    d["without"] = d.handling_min - eff
    w = d.groupby("week").apply(lambda x: pd.Series({
        "observed": np.average(x.handling_min, weights=x.decisions),
        "without": np.average(x.without, weights=x.decisions)}), include_groups=False)
    return w
    # END SOLUTION


# %%
try:
    CF = counterfactual()
except NotImplementedError:
    CF = U.reference("d4_2_cf")
    CF.index = CF.index.astype(int)
U.keep("d4_2_cf", CF)
gap = (CF.without - CF.observed).loc[49:52].mean()
print(f"weeks 49-52: observed {CF.observed.loc[49:52].mean():.1f}, without the drafting assistant {CF.without.loc[49:52].mean():.1f} minutes; gap {gap:.1f}")
U.check(gap > 3, "by the end of the year the drafting assistant saves several minutes a decision across the authority")


def panel_counterfactual(ax):
    ax.plot(CF.index, CF.without, ls="--", color="grey", label="without the drafting assistant (estimated)")
    ax.plot(CF.index, CF.observed, color="C0", label="observed")
    ax.fill_between(CF.index, CF.observed, CF.without, color="C0", alpha=0.15)
    for w in (10, 18, 26, 40):
        ax.axvline(w, color="black", lw=0.5, ls=":")
    ax.set_title("Minutes per decision, all 24 offices", fontsize=10); ax.set_xlabel("week"); ax.legend(fontsize=7)

# %% [markdown]
# ## 3 · Intervals and the target (6')
#
# ✏️ **Exercise** · Write `panel_target(ax)`: on a horizontal axis in % of officer time, the effect
# as a point with its interval, the charter's target (−40%) and the vendor's claim (−18%) as labelled
# vertical lines. An interval drawn next to the target shows the gap better than any sentence.

# %%
def panel_target(ax):
    # BEGIN SOLUTION
    k = 100 / BASE_MIN
    ax.errorbar([e["min"] * k], [0], xerr=[[(e["min"] - e["lo"]) * k], [(e["hi"] - e["min"]) * k]],
                fmt="o", color="C0", capsize=4, label="estimate, 95% interval")
    ax.axvline(-40, color="C3", ls="--"); ax.text(-40, 0.35, " charter target", color="C3", fontsize=8)
    ax.axvline(-18, color="C1", ls="--"); ax.text(-18, -0.4, " vendor claim", color="C1", fontsize=8)
    ax.axvline(0, color="black", lw=0.8)
    ax.set_xlim(-45, 5); ax.set_ylim(-0.6, 0.6); ax.set_yticks([])
    ax.set_title("Change in officer time per decision, %", fontsize=10); ax.legend(fontsize=7, loc="lower right")
    # END SOLUTION


# %%
fig, ax = plt.subplots(figsize=(8, 2.2))
try:
    panel_target(ax)
    TARGET_OK = True
except NotImplementedError:
    TARGET_OK = False
    ax.text(0.5, 0.5, "panel_target not written yet", ha="center", transform=ax.transAxes)
U.show(fig)
U.check(TARGET_OK or not U.STRICT, "the target panel draws")

# %% [markdown]
# ## 4 · Quality by group and the value case (6')
#
# ✏️ **Exercise** · Write `panel_quality(ax)` (returns by applicant group, points, with intervals and
# a line at zero) and `panel_value(ax)` (the histogram of one year's net value with a line at zero
# and the chance of paying back in the title). Then assemble the screen.

# %%
def panel_quality(ax):
    # BEGIN SOLUTION
    d = G_REW * 100
    y = np.arange(len(d))
    for i, (g, r) in enumerate(d.iterrows()):
        c = "C3" if r.lo > 0 else "C0"   # red when the whole interval is a harm
        ax.errorbar([r.estimate], [i], xerr=[[r.estimate - r.lo], [r.hi - r.estimate]], fmt="o", capsize=4, color=c)
    ax.axvline(0, color="black", lw=0.8)
    ax.set_yticks(y, [g for g in d.index]); ax.set_xlabel("percentage points")
    ax.set_title("Returns for correction, change by applicant group", fontsize=10)
    # END SOLUTION


def panel_value(ax):
    # BEGIN SOLUTION
    ax.hist(SIM.net / 1e6, bins=40, color="C0", alpha=0.7)
    ax.axvline(0, color="black", lw=1)
    ax.set_xlabel("net value in one year, SAR million")
    ax.set_title(f"Value case: {P_BE[0]:.0%} chance a year pays back", fontsize=10)
    # END SOLUTION


# %%
def screen():
    fig = plt.figure(figsize=(12, 7.5))
    gs = fig.add_gridspec(3, 2, height_ratios=[0.55, 2, 2])
    head = fig.add_subplot(gs[0, :]); head.axis("off")
    cells = [(f"{e['pct']:.0f}%", "officer time per decision\n(target -40%)"),
             (f"{h['points']:+.1f} pts", "returns, individual applicants"),
             (f"{FOUR['p_break_even']:.0%}", "chance a year pays back"),
             (f"{FOUR['use']:.0%}", f"decisions drafted by the assistant\n({USE_80:.0%} needed)")]
    for i, (big, small) in enumerate(cells):
        head.text(0.02 + i * 0.25, 0.55, big, fontsize=20, weight="bold", transform=head.transAxes)
        head.text(0.02 + i * 0.25, 0.0, small, fontsize=9, transform=head.transAxes)
    fig.suptitle("The drafting assistant after one year: keep, change or stop?", fontsize=13, x=0.02, ha="left")
    panels = [(gs[1, 0], panel_counterfactual), (gs[1, 1], panel_target), (gs[2, 0], panel_quality), (gs[2, 1], panel_value)]
    done = 0
    for spec, f in panels:
        ax = fig.add_subplot(spec)
        try:
            f(ax); done += 1
        except NotImplementedError:
            ax.text(0.5, 0.5, f"{f.__name__} not written yet", ha="center", transform=ax.transAxes); ax.axis("off")
    fig.tight_layout()
    U.show(fig, "programme_view.png")
    return done


DONE = screen()
U.check(DONE == 4 or not U.STRICT, "all four panels are on the screen")

# %% [markdown]
# Look at the screen as the deputy chief executive would: the gap between the two lines is real and steady; it is a
# tenth of officer time, not 40%; one group of citizens pays for part of it; and whether it pays
# back is a coin toss that the committee can change. Nothing on it counts drafts.
#
# ## ✱ Stretch · A Quarto page
#
# Put the same four numbers and figure into a Quarto page (`programme_view.qmd`) that renders from
# the notebook's outputs, so the quarterly review re-runs it instead of rebuilding slides.

# %% [markdown]
# ## Checkpoint
#
# 1. Why is the drafts count not on the screen? <details><summary>Answer</summary>It is activity:
#    it rises whether or not anything improves.</details>
# 2. What does the dashed line show? <details><summary>Answer</summary>The estimated minutes without
#    the drafting assistant: observed minus the effect for each office's week since go-live.</details>
# 3. Why show the target next to the interval? <details><summary>Answer</summary>The committee sees
#    at once that the whole interval is far from the promise.</details>
#
# **Carry forward.** `artifacts/programme_view.png` goes into your brief in Lab 4.4.
