# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "statsmodels>=0.14.4"]
# ///
# %% [markdown]
# # Lab 1.3 · A blind-rating plan and rater agreement
#
# Day 1 · Session 3 (Measuring quality by blind review) · 25 min.
#
# Returns for correction catch only the errors someone noticed. To measure the quality of a decision
# letter, two trained raters score a sample of decisions on a four-point rubric without knowing which
# were drafted with the permit-decision drafting assistant. You write the plan, compute how far the two raters agree on 40 rated
# cases, and see what the manager's unblinded ratings, quoted by the vendor, would have told you.
#
# **AI policy: AI-tutor.**
#
# **Reference state.** `data/ratings.csv`: 40 decisions, `rater_a` and `rater_b` (blind, 1 to 4),
# `manager_unblinded` (the same decisions, rated by a manager who knew how each was drafted) and
# `drafted_with_assistant`, which the raters never saw. Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · The plan: sample, rubric, blinding (6')
# - [ ] 2 · Percent agreement and kappa on 40 cases (7')
# - [ ] 3 · Weighted kappa and the lenient rater (6')
# - [ ] 4 · Blind against unblinded (6')
# - [ ] ✱ Stretch · How many rated cases for a kappa interval no wider than 0.2?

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
from statsmodels.stats.inter_rater import cohens_kappa
import municipal as U

R = U.ratings()
print(R.head(6).to_string(index=False))

# %% [markdown]
# ## 1 · The plan (6')
#
# A blind review is only as good as its plan. Decide each part before anyone rates anything.
#
# ✏️ **Exercise** · Fill `PLAN` with the keys `sample` (how many decisions a quarter, drawn how),
# `strata` (what the draw is balanced on), `rubric` (the four levels), `raters`, `blinding` (what is
# removed from each letter before rating), `agreement` (the statistic and the level that triggers
# retraining) and `adjudication` (what happens when raters disagree).

# %%
def plan() -> dict:
    # BEGIN SOLUTION
    return {
        "sample": "120 decisions a quarter, drawn at random from signed decisions by the quality unit",
        "strata": ["office", "applicant group", "drafted with the drafting assistant or by hand"],
        "rubric": {1: "wrong decision or missing legal basis", 2: "right decision, reasons incomplete",
                   3: "right decision, complete reasons, minor wording issues", 4: "right, complete and clear to the applicant"},
        "raters": "two trained officers from other offices, never rating their own office",
        "blinding": ["office name and code", "officer name", "Drafting-assistant template footer and draft identifiers",
                     "document metadata", "letter formatting normalised to one style"],
        "agreement": "quadratic-weighted kappa on every batch; below 0.6 triggers a calibration session",
        "adjudication": "a third rater scores every case where the two differ by two points or more",
    }
    # END SOLUTION


# %%
try:
    PLAN = plan()
except NotImplementedError:
    PLAN = U.reference("d1_3_plan")
U.keep("d1_3_plan", PLAN)
for k, v in PLAN.items():
    print(f"{k:>12}: {v}")
U.check({"sample", "strata", "rubric", "raters", "blinding", "agreement", "adjudication"} <= set(PLAN), "every part of the plan")
U.check(any("assistant" in s.lower() or "template" in s.lower() for s in PLAN["blinding"]), "the plan removes what reveals the drafting assistant")

# %% [markdown]
# ## 2 · Agreement on 40 cases (7')
#
# Collapse the rubric to pass (3 or 4) and fail (1 or 2). Percent agreement counts the cases where
# the two raters agree. Cohen's kappa subtracts the agreement two raters would reach by chance with
# the same pass rates: kappa = (p_observed - p_chance) / (1 - p_chance).
#
# ✏️ **Exercise** · Write `kappa(a, b)` for two arrays of 0 and 1. Return `(p_observed, kappa)`.

# %%
def kappa(a: np.ndarray, b: np.ndarray) -> tuple[float, float]:
    # BEGIN SOLUTION
    a, b = np.asarray(a), np.asarray(b)
    po = float(np.mean(a == b))
    pa, pb = a.mean(), b.mean()
    pe = pa * pb + (1 - pa) * (1 - pb)
    return po, float((po - pe) / (1 - pe))
    # END SOLUTION


# %%
pa, pb = (R.rater_a >= 3).astype(int).to_numpy(), (R.rater_b >= 3).astype(int).to_numpy()
try:
    PO, K = kappa(pa, pb)
except NotImplementedError:
    PO, K = U.reference("d1_3_kappa")
U.keep("d1_3_kappa", [PO, K])
table = pd.crosstab(pa, pb).to_numpy()
K_sm = cohens_kappa(table).kappa
print(f"pass rates: A {pa.mean():.2f}, B {pb.mean():.2f}")
print(f"percent agreement {PO:.2f}; Cohen's kappa {K:.2f} (statsmodels {K_sm:.2f})")
U.check(abs(K - K_sm) < 1e-9, "your kappa matches statsmodels")

# %% [markdown]
# ## 3 · Weighted kappa and the lenient rater (6')
#
# On the four-point scale, a disagreement of one point is not as bad as one of three. Quadratic
# weights count a disagreement by the square of its size. A rater who is systematically higher also
# lowers kappa: compare the two raters' means.
#
# ✏️ **Exercise** · Compute `WK`, the quadratic-weighted kappa of `rater_a` and `rater_b` on the 1 to 4
# scale, with `cohens_kappa(table, wt="quadratic")` on the 4 x 4 table of counts (all four levels as
# rows and columns, even when a level is empty).

# %%
def weighted_kappa(a: pd.Series, b: pd.Series) -> float:
    # BEGIN SOLUTION
    t = pd.crosstab(a, b).reindex(index=[1, 2, 3, 4], columns=[1, 2, 3, 4], fill_value=0).to_numpy()
    return float(cohens_kappa(t, wt="quadratic").kappa)
    # END SOLUTION


# %%
try:
    WK = weighted_kappa(R.rater_a, R.rater_b)
except NotImplementedError:
    WK = U.reference("d1_3_weighted")
U.keep("d1_3_weighted", WK)
shift = R.rater_b.mean() - R.rater_a.mean()
print(f"quadratic-weighted kappa {WK:.2f}; rater B scores {shift:+.2f} points higher on average")
print(pd.crosstab(R.rater_a, R.rater_b, rownames=["A"], colnames=["B"]).to_string())
U.check(shift > 0.2, "rater B is lenient")

# %% [markdown]
# 🔍 **Look at** the table: most disagreements sit just above the diagonal. Rater B is not random,
# just lenient. A calibration session on anchor letters fixes that; more raters do not.
#
# ## 4 · Blind against unblinded (6')
#
# The vendor quotes the manager's ratings: assistant-drafted letters scored higher. The manager knew which
# letters were drafted with the drafting assistant.
#
# ✏️ **Exercise** · Write `quality_gap(R, col)`: the mean score of assistant-drafted letters minus the
# mean of hand-written ones, for one rating column. Then compute it for the blind average
# `(rater_a + rater_b) / 2` and for `manager_unblinded`.

# %%
def quality_gap(R: pd.DataFrame, col: str) -> float:
    # BEGIN SOLUTION
    return float(R.loc[R.drafted_with_assistant == 1, col].mean() - R.loc[R.drafted_with_assistant == 0, col].mean())
    # END SOLUTION


# %%
R["blind"] = (R.rater_a + R.rater_b) / 2
try:
    GAPS = {"blind": quality_gap(R, "blind"), "manager_unblinded": quality_gap(R, "manager_unblinded")}
except NotImplementedError:
    GAPS = U.reference("d1_3_gaps")
U.keep("d1_3_gaps", GAPS)
rng = np.random.default_rng(13)
flag, blind = R.drafted_with_assistant.to_numpy(), R.blind.to_numpy()
perm = []
for _ in range(U.pick(4000, 1000)):
    f = rng.permutation(flag)
    perm.append(blind[f == 1].mean() - blind[f == 0].mean())
p_blind = float(np.mean(np.abs(perm) >= abs(GAPS["blind"])))
print(f"Assistant-drafted minus hand-written: blind {GAPS['blind']:+.2f} points (permutation p = {p_blind:.2f}); manager {GAPS['manager_unblinded']:+.2f}")
U.check(GAPS["manager_unblinded"] > GAPS["blind"] + 0.2, "the unblinded rating flatters the drafting assistant")

# %% [markdown]
# Forty cases is a small sample: the blind gap is at the edge of what chance produces, and a
# quarter's 120 cases would settle it. What the 40 show clearly is that the manager's ratings cannot
# be used: the manager knew, and the manager's gap is larger.
#
# ## ✱ Stretch · How many cases?
#
# Resample the 40 cases with replacement to get a bootstrap interval for the weighted kappa. Then
# resample n cases (n = 80, 120, 200) from the same 40 and find the smallest n whose interval is no
# wider than 0.2.

# %% [markdown]
# ## Checkpoint
#
# 1. Two raters agree on 80% of cases. Why can kappa still be low? <details><summary>Answer</summary>
#    If both pass almost everything, they would agree often by chance; kappa removes that.</details>
# 2. What does a lenient rater do to kappa, and what fixes it? <details><summary>Answer</summary>It
#    lowers it; calibration on anchor cases, not more raters.</details>
# 3. Why can the manager's ratings not support claim C3? <details><summary>Answer</summary>The
#    manager knew how each letter was drafted; the gap may be the manager's expectation.</details>
#
# **Carry forward.** The plan is part of the measurement plan in Lab 2.4; the vendor's R4 is graded in
# Lab 4.3.
