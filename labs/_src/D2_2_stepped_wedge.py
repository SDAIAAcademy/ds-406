# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "scipy>=1.14", "matplotlib>=3.9"]
# ///
# %% [markdown]
# # Lab 2.2 · Power of a six-step stepped wedge
#
# Day 2 · Session 2 (Stepped-wedge rollouts) · 25 min.
#
# Every office must have the data-sharing platform within a year, so a trial that keeps half the offices waiting is not
# allowed. A stepped wedge randomises the **order**: after four baseline weeks, four offices switch
# on every eight weeks, until all 24 have it. You lay out the schedule, simulate one trial and
# estimate its effect, then simulate many to find the power, and compare it with a parallel trial of
# 12 offices against 12.
#
# **AI policy: AI-tutor.**
#
# **Reference state.** The office-level and application-level noise measured before the data-sharing platform (Lab
# 2.1's numbers are supplied below), 24 offices, 52 weeks. Nothing from another lab is needed.
#
# **Tasks**
# - [ ] 1 · The schedule: 24 offices, six steps (5')
# - [ ] 2 · Simulate one trial and estimate the effect (7')
# - [ ] 3 · Power over many simulated trials (8')
# - [ ] 4 · Against a parallel trial of 12 and 12 (5')
# - [ ] ✱ Stretch · A time trend nobody planned for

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
from scipy import stats
import municipal as U

plt = U.style()
OFFICES, WEEKS = 24, 52
SD_OFFICE, SD_APP = 2.3, 6.2           # days: between offices, between applications (Lab 2.1)
SD_WEEK = 1.5                          # days: an office's week-to-week swings in backlog, from the case system
APPS = (U.offices().officers.to_numpy() * 2.0)   # applications that need other agencies' records, per office per week
EFFECT = -0.7                          # days: the smallest effect worth acting on, agreed with the owner
print(f"{APPS.sum():.0f} applications a week; office means have noise {SD_APP / np.sqrt(APPS.mean()):.2f} days a week")

# %% [markdown]
# ## 1 · The schedule (5')
#
# ✏️ **Exercise** · Write `schedule(rng)`: a 24 x 52 array of 0 and 1, one row per office (in the
# order of `U.offices()`), 1 from the week the office has the data-sharing platform. Weeks 1 to 4 are baseline for
# everyone; steps start in weeks 5, 13, 21, 29, 37 and 45; four offices per step, the order drawn
# at random with `rng.permutation`.

# %%
STEPS = [5, 13, 21, 29, 37, 45]


def schedule(rng: np.random.Generator) -> np.ndarray:
    # BEGIN SOLUTION
    start = np.repeat(STEPS, 4)[rng.permutation(OFFICES)]
    weeks = np.arange(1, WEEKS + 1)
    return (weeks[None, :] >= start[:, None]).astype(int)
    # END SOLUTION


# %%
try:
    X = schedule(np.random.default_rng(406))
except NotImplementedError:
    X = np.array(U.reference("d2_2_schedule"))
U.keep("d2_2_schedule", X)
fig, ax = plt.subplots(figsize=(8, 3.6))
order = np.argsort(-X.sum(axis=1))
ax.imshow(X[order], aspect="auto", cmap="Greens", interpolation="nearest")
ax.set_xlabel("week"); ax.set_ylabel("office (sorted by start)"); ax.set_title("Stepped wedge: 6 steps of 4 offices")
U.show(fig, "d2_2_schedule.png")
U.check(X.shape == (24, 52) and X[:, :4].sum() == 0 and X[:, -1].sum() == 24 and sorted(set(X.sum(axis=1))) == [8, 16, 24, 32, 40, 48],
        "4 baseline weeks, six steps, every office treated by week 45")

# %% [markdown]
# ## 2 · One trial (7')
#
# The model of an office-week mean: y = mu + u_office + week effect + EFFECT x treated + noise,
# with u_office of standard deviation 2.3 days, a weekly swing in each office's backlog (1.5 days)
# and sampling noise 6.2 / sqrt(applications that week). The
# week effects carry the season: everyone is slower in summer. Estimate EFFECT by regression with
# office and week effects: in a balanced panel that is the treated flag and the outcome each demeaned
# by office and by week (two-way demeaning), then one slope. Standard errors are clustered by office.
#
# `simulate(X, rng)` is supplied. ✏️ **Exercise** · Write `estimate(y, X)` returning
# `(effect, standard error)`.

# %%
def simulate(X: np.ndarray, rng: np.random.Generator, effect: float = EFFECT, trend: float = 0.0) -> np.ndarray:
    weeks = np.arange(1, WEEKS + 1)
    season = 1.2 * np.exp(-((weeks - 24) / 5.0) ** 2) + trend * (weeks - 1)
    u = rng.normal(0, SD_OFFICE, (X.shape[0], 1))
    noise = rng.normal(0, 1, X.shape) * np.sqrt(SD_WEEK ** 2 + SD_APP ** 2 / APPS[: X.shape[0], None])
    return 14 + u + season[None, :] + effect * X + noise


def demean2(a: np.ndarray) -> np.ndarray:
    return a - a.mean(axis=1, keepdims=True) - a.mean(axis=0, keepdims=True) + a.mean()


def estimate(y: np.ndarray, X: np.ndarray) -> tuple[float, float]:
    # BEGIN SOLUTION
    yd, xd = demean2(y), demean2(X.astype(float))
    b = float((xd * yd).sum() / (xd ** 2).sum())
    resid = yd - b * xd
    score = (xd * resid).sum(axis=1)                  # one score per office: the cluster
    k = X.shape[0]
    se = float(np.sqrt(k / (k - 1) * (score ** 2).sum()) / (xd ** 2).sum())
    return b, se
    # END SOLUTION


# %%
y1 = simulate(X, np.random.default_rng(1))
try:
    ONE = estimate(y1, X)
except NotImplementedError:
    ONE = tuple(U.reference("d2_2_one"))
U.keep("d2_2_one", list(ONE))
naive = y1[X == 1].mean() - y1[X == 0].mean()
print(f"one simulated trial: effect {ONE[0]:.2f} days (standard error {ONE[1]:.2f}); true effect {EFFECT}")
print(f"treated weeks minus untreated weeks, ignoring time: {naive:.2f} days")
U.check(abs(ONE[0] - EFFECT) < 3 * ONE[1], "the estimate is within three standard errors of the truth")

# %% [markdown]
# 🔍 **Look at** the naive difference. In this draw the slower offices have more weeks with the
# data-sharing platform, and that hides about 0.25 days of the effect; office effects remove it. The
# summer moves it by only 0.04 days here. But treated weeks are later weeks: in a stepped wedge, time
# and treatment are entangled, so the week effects are not optional.
#
# ## 3 · Power (8')
#
# ✏️ **Exercise** · Write `power(design, sims, rng)`: simulate `sims` trials, each with a fresh random
# schedule from `design(rng)`, estimate each, and return the share whose 95% interval excludes zero
# (use the t distribution with 23 degrees of freedom: 24 clusters).

# %%
CRIT = stats.t.ppf(0.975, OFFICES - 1)


def power(design, sims: int, rng: np.random.Generator, **kw) -> float:
    # BEGIN SOLUTION
    hits = 0
    for _ in range(sims):
        Xs = design(rng)
        b, se = estimate(simulate(Xs, rng, **kw), Xs)
        hits += abs(b / se) > CRIT
    return hits / sims
    # END SOLUTION


# %%
SIMS = U.pick(1000, 200)
try:
    P_SW = power(schedule, SIMS, np.random.default_rng(7))
    P_NULL = power(schedule, SIMS, np.random.default_rng(8), effect=0.0)
except NotImplementedError:
    P_SW, P_NULL = U.reference("d2_2_power")
U.keep("d2_2_power", [P_SW, P_NULL])
print(f"stepped wedge, effect {EFFECT} days: power {P_SW:.2f}; with no effect, false positives {P_NULL:.3f} ({SIMS} trials each)")
U.check(P_SW > 0.8 and P_NULL < 0.1, "the six-step plan has the power, and the test holds its size")

# %% [markdown]
# ## 4 · Against a parallel trial (5')
#
# ✏️ **Exercise** · Write `parallel(rng)`: 12 offices chosen at random get the data-sharing platform from week 5, the
# other 12 never do within the year. Compute its power for the same effect.

# %%
def parallel(rng: np.random.Generator) -> np.ndarray:
    # BEGIN SOLUTION
    start = np.where(rng.permutation(OFFICES) < 12, 5, 10_000)
    weeks = np.arange(1, WEEKS + 1)
    return (weeks[None, :] >= start[:, None]).astype(int)
    # END SOLUTION


# %%
try:
    P_PAR = power(parallel, SIMS, np.random.default_rng(9))
except NotImplementedError:
    P_PAR = U.reference("d2_2_parallel")
U.keep("d2_2_parallel", P_PAR)
print(f"power for {EFFECT} days: stepped wedge {P_SW:.2f}, parallel 12 and 12 {P_PAR:.2f}")
U.check(P_SW > P_PAR, "the wedge is more powerful here, and it treats every office within the year")

# %% [markdown]
# The wedge wins here because each office is compared with itself before and after, which removes
# the large differences between offices. The price is that the effect is identified partly through
# time: an unplanned trend can bias it, which is the stretch.
#
# ## ✱ Stretch · A trend nobody planned for
#
# Run `power(schedule, SIMS, rng, effect=0.0, trend=0.05)`: a trend of 0.05 days a week, the same in
# every office. Does the false positive rate stay near 5%? Now make the trend differ by step. What
# would protect the trial?

# %% [markdown]
# ## Checkpoint
#
# 1. Why are week effects needed in a stepped wedge? <details><summary>Answer</summary>Treated
#    weeks are later weeks; without week effects, anything that changes with time looks like the
#    treatment.</details>
# 2. What is randomised in a stepped wedge? <details><summary>Answer</summary>The order in which
#    offices cross over, not whether they do.</details>
# 3. Why use 23 degrees of freedom? <details><summary>Answer</summary>There are 24 clusters; with
#    few clusters the normal distribution makes intervals too narrow.</details>
#
# **Carry forward.** The power and the schedule go into the measurement plan of Lab 2.4 (its
# reference copy is supplied there).
