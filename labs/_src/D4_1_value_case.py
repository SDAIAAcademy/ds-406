# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "matplotlib>=3.9"]
# ///
# %% [markdown]
# # Lab 4.1 · A value case as a distribution
#
# Day 4 · Session 1 (Value with uncertainty) · 25 min.
#
# The charter promised SAR 6 million a year; the vendor says SAR 3.4 million. You build the permit-decision drafting assistant's value
# case for one year at all 24 offices as a distribution: the effect from Lab 3.2's bootstrap, the
# share of saved minutes that turns into other work, the share of decisions drafted with the drafting assistant, the
# returns it adds or removes by applicant group, and the costs in the charter. Then you find the
# probability of breaking even and the adoption rate at which the drafting assistant pays for itself.
#
# **AI policy: AI-tutor.** It may explain simulation; the inputs and their ranges are yours.
#
# **Reference state.** `data/panel.csv`, `data/activity.csv`, `data/drafting_charter.md`; the effect
# draws of Lab 3.2 (`artifacts/d3_2_att_draws.json` if you ran it, otherwise the reference copy) and
# the returns by group of Lab 3.3 (reference copy).
#
# **Tasks**
# - [ ] 1 · Inputs and their uncertainty (5')
# - [ ] 2 · One year's net value, simulated (8')
# - [ ] 3 · The probability of breaking even (5')
# - [ ] 4 · The break-even adoption rate (7')
# - [ ] ✱ Stretch · Which input matters most? A one-at-a-time table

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

import json
import numpy as np
import pandas as pd
import municipal as U

plt = U.style()
pan = U.panel()
act = U.activity().merge(U.offices(), on="office")
N_SIM = U.pick(20_000, 4_000)
rng = np.random.default_rng(4061)

# The effect: the bootstrap draws of Lab 3.2, or the reference copy.
art = U.ART / "d3_2_att_draws.json"
if art.exists():
    EFFECT_DRAWS = np.array(list(json.loads(art.read_text(encoding="utf-8")).values()), float)
else:
    EFFECT_DRAWS = np.array(U.reference("d3_2_att")["draws"], float)
G_REW = U.reference("d3_3_group_rework").astype(float)
print(f"{len(EFFECT_DRAWS)} draws of the effect, mean {EFFECT_DRAWS.mean():.2f} minutes per decision")

# %% [markdown]
# ## 1 · Inputs and their uncertainty (5')
#
# | Input | Value | Where from |
# |---|---|---|
# | Decisions a year, 24 offices | from the panel | case system |
# | Effect, minutes per decision | Lab 3.2 draws | your estimate |
# | Share of decisions drafted with the drafting assistant when the effect was measured | weeks 8 and later after go-live | Drafting-assistant logs |
# | Share of saved minutes that go to other work | 60% to 100%, most likely 80% | the director of permit offices' estimate, a judgement |
# | Returns by applicant group, points | Lab 3.3, with its interval | your estimate |
# | Cost of a return; of an officer minute | SAR 180; SAR 2.6 | the charter |
# | Licence, integration, blind review a year | 240 × 4,500; 300,000; 250,000 | the charter |
#
# Training (SAR 900 an officer, once) is already spent for 21 offices: it is not part of next year.
#
# ✏️ **Exercise** · Write `inputs()`: return a dict with `decisions` (all decisions in the panel's
# 52 weeks), `decisions_by_group` (a dict), `use_measured` (drafts generated ÷ decisions in
# office-weeks 8 or more weeks after go-live) and `fixed_cost` (licence + integration + blind review).

# %%
def inputs() -> dict:
    # BEGIN SOLUTION
    a = act.assign(event=act.week - act.adopt_week.astype(float))
    late = a[a.event >= 8]
    return {
        "decisions": int(pan.decisions.sum()),
        "decisions_by_group": pan.groupby("group").decisions.sum().astype(int).to_dict(),
        "use_measured": float(late.drafts_generated.sum() / late.decisions.sum()),
        "fixed_cost": 240 * 4_500 + 300_000 + 250_000,
    }
    # END SOLUTION


# %%
try:
    IN = inputs()
except NotImplementedError:
    IN = U.reference("d4_1_inputs")
U.keep("d4_1_inputs", IN)
print(f"decisions a year: {IN['decisions']:,}; by group {IN['decisions_by_group']}")
print(f"decisions drafted with the drafting assistant, weeks 8+ after go-live: {IN['use_measured']:.0%} (the charter promised 90% of officers weekly)")
print(f"fixed cost a year: SAR {IN['fixed_cost']:,}")
U.check(IN["fixed_cost"] == 1_630_000 and 0.6 < IN["use_measured"] < 0.9, "costs from the charter; use measured from the logs")

# %% [markdown]
# ## 2 · One year's net value, simulated (8')
#
# For each simulated year draw: an effect from `EFFECT_DRAWS`; a redeployed share from a triangular
# distribution (0.6, 0.8, 1.0); a use rate around the measured one (normal, sd 0.04, clipped to
# 0 to 1); and a return effect per group from a normal with the estimate and a standard deviation of
# (hi − lo) / 3.92.
#
# - minutes benefit = decisions × (−effect) × (use ÷ use_measured) × redeployed × 2.6
# - returns cost = Σ over groups of decisions_g × return effect_g × 180
# - net = minutes benefit − returns cost − fixed cost
#
# ✏️ **Exercise** · Write `simulate(use=None, fix_individual=False)` returning a DataFrame with one
# row per draw and columns `effect`, `redeployed`, `use`, `benefit`, `returns_cost`, `net`. When
# `use` is given, use that rate instead of drawing it. When `fix_individual` is True, the return
# effect for individual applicants is set to zero (the templates are fixed).

# %%
def simulate(use=None, fix_individual=False, n=N_SIM, seed=4061) -> pd.DataFrame:
    # BEGIN SOLUTION
    r = np.random.default_rng(seed)
    eff = r.choice(EFFECT_DRAWS, n)
    red = r.triangular(0.6, 0.8, 1.0, n)
    u = np.full(n, use) if use is not None else np.clip(r.normal(IN["use_measured"], 0.04, n), 0, 1)
    benefit = IN["decisions"] * (-eff) * (u / IN["use_measured"]) * red * U.MINUTE_SAR
    ret = np.zeros(n)
    for g, d in IN["decisions_by_group"].items():
        sd = (G_REW.loc[g, "hi"] - G_REW.loc[g, "lo"]) / 3.92
        e = r.normal(G_REW.loc[g, "estimate"], sd, n)
        if fix_individual and g == "individual":
            e = np.zeros(n)
        ret += d * e * 180
    return pd.DataFrame({"effect": eff, "redeployed": red, "use": u, "benefit": benefit,
                         "returns_cost": ret, "net": benefit - ret - IN["fixed_cost"]})
    # END SOLUTION


# %%
try:
    SIM = simulate()
    SIM_FIX = simulate(fix_individual=True)
except NotImplementedError:
    SIM = U.reference("d4_1_sim")
    SIM_FIX = U.reference("d4_1_sim_fix")
q = SIM.net.quantile([0.05, 0.5, 0.95])
summary = {"median": float(q[0.5]), "lo90": float(q[0.05]), "hi90": float(q[0.95]),
           "benefit_median": float(SIM.benefit.median()), "returns_cost_median": float(SIM.returns_cost.median())}
U.keep("d4_1_sim", SIM.iloc[:2000].reset_index(drop=True))
U.keep("d4_1_sim_fix", SIM_FIX.iloc[:2000].reset_index(drop=True))
U.keep("d4_1_summary", summary)
print(f"net value a year: median SAR {summary['median'] / 1e6:+.2f} million; 90% of years between "
      f"{summary['lo90'] / 1e6:+.2f} and {summary['hi90'] / 1e6:+.2f} million")
print(f"of which: minutes SAR {summary['benefit_median'] / 1e6:.2f} m, extra returns SAR {summary['returns_cost_median'] / 1e6:.2f} m, fixed cost SAR {IN['fixed_cost'] / 1e6:.2f} m")
fig, ax = plt.subplots()
ax.hist(SIM.net / 1e6, bins=60, alpha=0.7, label="as is")
ax.hist(SIM_FIX.net / 1e6, bins=60, alpha=0.5, label="individual templates fixed")
ax.axvline(0, color="black", lw=1)
ax.set_xlabel("net value in one year, SAR million"); ax.set_ylabel("simulated years"); ax.legend(fontsize=8)
ax.set_title("The drafting assistant at 24 offices: one year's net value")
U.show(fig, "d4_1_value_case.png")
U.check(summary["lo90"] < 0 < summary["hi90"], "the 90% range of net value spans zero")

# %% [markdown]
# Nowhere near SAR 6 million, nor 3.4. Whether the drafting assistant pays for itself depends mostly on how much of
# the saved time goes to other work, and on use.
#
# ## 3 · The probability of breaking even (5')
#
# ✏️ **Exercise** · Compute `P_BE`, the share of simulated years with net value at or above zero, as
# is and with the individual templates fixed, and say each in words with `U.words_for`.

# %%
def p_break_even() -> tuple[float, float]:
    # BEGIN SOLUTION
    return float((SIM.net >= 0).mean()), float((SIM_FIX.net >= 0).mean())
    # END SOLUTION


# %%
try:
    P_BE = p_break_even()
except NotImplementedError:
    P_BE = tuple(U.reference("d4_1_p_be"))
U.keep("d4_1_p_be", list(P_BE))
print(f"P(break even) as is: {P_BE[0]:.0%}, {U.words_for(P_BE[0])}; templates fixed: {P_BE[1]:.0%}, {U.words_for(P_BE[1])}")
U.check(P_BE[1] > P_BE[0], "fixing the harm to individual applicants raises the chance of paying back")

# %% [markdown]
# ## 4 · The break-even adoption rate (7')
#
# The committee can act on use: training, templates for individual applicants, a weekly report.
# What share of decisions must be drafted with the drafting assistant for it to pay for itself half the time?
#
# ✏️ **Exercise** · Write `break_even_use()`: for use rates from 0.5 to 1.0 in steps of 0.01, run
# `simulate(use=u, n=...)` and record P(net ≥ 0). Return the curve as a Series and the lowest rate at
# which P reaches 0.5 (and 0.8).

# %%
def break_even_use() -> tuple[pd.Series, float, float]:
    # BEGIN SOLUTION
    grid = np.round(np.arange(0.5, 1.0001, 0.01), 2)
    curve = pd.Series([float((simulate(use=u, n=U.pick(4000, 800)).net >= 0).mean()) for u in grid], index=grid)
    def first(p):
        hit = curve[curve >= p]
        return float(hit.index[0]) if len(hit) else float("nan")
    return curve, first(0.5), first(0.8)
    # END SOLUTION


# %%
try:
    CURVE, USE_50, USE_80 = break_even_use()
except NotImplementedError:
    CURVE, USE_50, USE_80 = U.reference("d4_1_break_even")
    CURVE.index = CURVE.index.astype(float)
U.keep("d4_1_break_even", [CURVE, USE_50, USE_80])
fig, ax = plt.subplots()
ax.plot(CURVE.index * 100, CURVE.values * 100)
ax.axhline(50, ls=":", color="grey"); ax.axvline(IN["use_measured"] * 100, ls="--", color="grey", label="use measured")
ax.set_xlabel("decisions drafted with the drafting assistant, %"); ax.set_ylabel("chance of breaking even, %"); ax.legend(fontsize=8)
ax.set_title("How use buys the chance of paying back")
U.show(fig, "d4_1_break_even.png")
print(f"use measured {IN['use_measured']:.0%}; break even half the time at {USE_50:.0%}; four times in five at {USE_80:.0%}")
U.save("value_case.json", json.dumps({"inputs": IN, "summary": summary, "p_break_even": P_BE,
                                      "use_for_50pct": USE_50, "use_for_80pct": USE_80}, indent=1))
U.check(USE_50 <= USE_80, "more use buys a higher chance of paying back")

# %% [markdown]
# A value case written this way gives the committee a lever: a use rate to reach, with the chance of
# paying back that it buys. The NDMO Data Value Realization standard asks for a payback and a return
# on investment for each use case; this is the same thing, with its uncertainty.
#
# ## ✱ Stretch · Which input matters most?
#
# Hold every input at its median and move one at a time to its 5th and 95th percentile. Which input
# moves the net value the most? That is the one to measure better next.

# %% [markdown]
# ## Checkpoint
#
# 1. Why is the training cost not in next year's value case? <details><summary>Answer</summary>It is
#    already spent for 21 offices; a decision about next year counts only next year's costs.</details>
# 2. Why scale the effect by use ÷ use measured? <details><summary>Answer</summary>The effect was
#    measured at the use rate of the time; more or less use changes it roughly in proportion.</details>
# 3. Why carry the returns by group, not the average? <details><summary>Answer</summary>The harm to
#    individual applicants is a cost that fixing the templates removes: a lever the average hides.
#    </details>
#
# **Carry forward.** `artifacts/value_case.json` feeds Lab 4.2's view and Lab 4.4's brief (reference
# copies are supplied there).
