# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "scipy>=1.14", "statsmodels>=0.14.4"]
# ///
# %% [markdown]
# # Lab 2.1 · A design the data-sharing platform rollout can run
#
# Day 2 · Session 1 (Choosing a design the rollout can run) · 25 min.
#
# The data-sharing platform is installed office by office, and every office must have it
# within a year. That rule decides which designs are possible before any power is computed. You choose
# the unit that is randomised, read the intraclass correlation from eight weeks before the rollout,
# apply DS-205's design effect to it, and compare what a year-long parallel trial and a half-year
# waitlist can detect.
#
# **AI policy: AI-tutor.** It may explain the formulas; the choice of unit and design is yours.
#
# **Reference state.** `data/platform_pre.csv`: days to decision for each application that needs
# records from other agencies, eight weeks before the data-sharing platform. Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Three candidate units, and what leaks between them (5')
# - [ ] 2 · The intraclass correlation from eight weeks, with the estimator given (5')
# - [ ] 3 · Recall: the design effect and what 12 offices against 12 detect (7')
# - [ ] 4 · Which designs the rollout rule allows, and what a waitlist detects (8')
# - [ ] ✱ Stretch · The intraclass correlation from a mixed model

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

M = U.platform_pre()
print(f"{len(M):,} applications in {M.office.nunique()} offices over {M.week.nunique()} weeks")
print(M.groupby("office").days_to_decision.agg(["count", "mean"]).round(1).head(6).to_string())

# %% [markdown]
# ## 1 · Three candidate units (5')
#
# The data-sharing platform could be switched on per **application** (a random half of files), per **officer**, or per
# **office**. Contamination happens when the treated and untreated share something the treatment
# changes.
#
# ✏️ **Exercise** · Fill `UNITS`: for each candidate, what leaks between treated and untreated, and
# whether it can be rolled out that way. Set `CHOICE` to the unit you would randomise.

# %%
def units() -> tuple[dict, str]:
    # BEGIN SOLUTION
    u = {
        "application": "the same officer handles both kinds of file and learns to fetch records directly for all of them; the data-sharing platform is installed per office, not per file",
        "officer": "officers in one office share the records clerk and the queue; a faster colleague changes everyone's wait",
        "office": "little: offices have their own queues and clerks; only regional templates are shared",
    }
    return u, "office"
    # END SOLUTION


# %%
try:
    UNITS, CHOICE = units()
except NotImplementedError:
    UNITS, CHOICE = U.reference("d2_1_units")
U.keep("d2_1_units", [UNITS, CHOICE])
for k, v in UNITS.items():
    print(f"{k:>11}: {v}")
U.check(CHOICE == "office", "the office: the unit the data-sharing platform is installed in, and the one that contains spillover")

# %% [markdown]
# ## 2 · The intraclass correlation (5')
#
# The intraclass correlation (ICC) is the share of the variance that lies between offices. It is an
# input to the design, read from the weeks before the rollout, when no office is treated. The function
# below is given: the one-way analysis-of-variance estimator, which handles offices of different sizes.
# Run it, and read the bootstrap interval over offices.

# %%
def icc(df: pd.DataFrame, group: str, y: str) -> float:
    """One-way ANOVA estimator: (MSB - MSW) / (MSB + (m0 - 1) MSW)."""
    g = df.groupby(group)[y]
    n, means = g.size(), g.mean()
    N, k, grand = len(df), len(n), df[y].mean()
    ssb = float((n * (means - grand) ** 2).sum())
    ssw = float(((df[y] - g.transform("mean")) ** 2).sum())
    msb, msw = ssb / (k - 1), ssw / (N - k)
    m0 = (N - (n ** 2).sum() / N) / (k - 1)
    return float((msb - msw) / (msb + (m0 - 1) * msw))


# %%
try:
    ICC = icc(M, "office", "days_to_decision")
except NotImplementedError:
    ICC = U.reference("d2_1_icc")
U.keep("d2_1_icc", ICC)
rng = np.random.default_rng(21)
offices_ = M.office.unique()
try:
    boot = []
    for _ in range(U.pick(400, 100)):
        pick_ = rng.choice(offices_, len(offices_))
        d = pd.concat([M[M.office == o].assign(office=f"{o}-{i}") for i, o in enumerate(pick_)])
        boot.append(icc(d, "office", "days_to_decision"))
    lo, hi = (float(x) for x in np.quantile(boot, [0.025, 0.975]))
except NotImplementedError:
    lo, hi = U.reference("d2_1_icc_interval")
U.keep("d2_1_icc_interval", [lo, hi])
print(f"ICC = {ICC:.3f} (95% bootstrap interval over offices {lo:.3f} to {hi:.3f}); the generator's truth is {U.truth()['platform_icc']}")
U.check(0.05 < ICC < 0.25, "about a tenth of the variance lies between offices")

# %% [markdown]
# A tenth sounds small. The next step shows why it is not.
#
# ## 3 · Recall: the design effect, and what 12 offices against 12 detect (7')
#
# DS-205 gave the design effect, DE = 1 + (m - 1) ICC, for m units per cluster: the variance of a mean
# is multiplied by DE, so N units are worth N / DE independent ones. It is given below. Apply it to one
# year of applications that need other agencies' records: `m` is the mean per office per week in the data, times 48 weeks.

# %%
def design_effect(m: float, icc: float) -> float:
    return 1 + (m - 1) * icc


# %%
per_week = M.groupby("office").size().mean() / M.week.nunique()
m_year = per_week * 48
N_year = m_year * 24
try:
    DE = design_effect(m_year, ICC)
except NotImplementedError:
    DE = U.reference("d2_1_de")
U.keep("d2_1_de", DE)
print(f"{per_week:.1f} applications per office per week; m = {m_year:.0f} per office over 48 weeks")
print(f"design effect {DE:.0f}: {N_year:,.0f} applications are worth {N_year / DE:,.0f} independent ones")
U.check(DE > 20, "clustering costs most of the sample")

# %% [markdown]
# 🔍 **Look at** the effective sample: once m is large, it is close to k / ICC, 24 / 0.11, about 220,
# whatever m is. More applications per office barely help; more offices do.
#
# For a parallel trial with 12 offices on the data-sharing platform and 12 without, the minimum detectable effect at 80%
# power and a two-sided 5% test is about (z_0.975 + z_0.8) times the standard error of the difference,
# and that standard error is sqrt(2 sigma squared DE / (N / 2)), with sigma the standard deviation of
# days to decision.
#
# ✏️ **Exercise** · Write `mde(sigma, N, de)` and compute it for the year.

# %%
def mde(sigma: float, N: float, de: float, power: float = 0.8, alpha: float = 0.05) -> float:
    # BEGIN SOLUTION
    z = stats.norm.ppf(1 - alpha / 2) + stats.norm.ppf(power)
    return float(z * np.sqrt(2 * sigma ** 2 * de / (N / 2)))
    # END SOLUTION


# %%
sigma = M.days_to_decision.std()
try:
    MDE = mde(sigma, N_year, DE)
    MDE_naive = mde(sigma, N_year, 1.0)
except NotImplementedError:
    MDE, MDE_naive = U.reference("d2_1_mde")
U.keep("d2_1_mde", [MDE, MDE_naive])
print(f"sigma {sigma:.1f} days; minimum detectable effect {MDE:.2f} days (ignoring clustering it would look like {MDE_naive:.2f})")
U.check(MDE > 4 * MDE_naive, "ignoring clustering would promise a trial four times more sensitive than it is")

# %% [markdown]
# ## 4 · Which designs the rollout rule allows (8')
#
# The year-long parallel trial leaves 12 offices without the data-sharing platform for 48 weeks: the rollout rule forbids
# it. A **waitlist** design installs the data-sharing platform in 12 offices chosen at random now and in the other 12 after
# 24 weeks, and compares the two groups during those first 24 weeks. Every office has the data-sharing platform within a
# year.
#
# ✏️ **Exercise** · Write `mde_parallel(weeks)`: the minimum detectable effect of a 12-against-12
# comparison of means over `weeks` weeks, using `per_week`, `ICC`, `sigma`, `design_effect` and `mde`.

# %%
def mde_parallel(weeks: float) -> float:
    # BEGIN SOLUTION
    m = per_week * weeks
    return mde(sigma, m * 24, design_effect(m, ICC))
    # END SOLUTION


# %%
try:
    DESIGNS = {w: mde_parallel(w) for w in (48, 24, 12)}
except NotImplementedError:
    DESIGNS = {int(k): v for k, v in U.reference("d2_1_designs").items()}
U.keep("d2_1_designs", {str(k): v for k, v in DESIGNS.items()})
table = pd.DataFrame([
    ["parallel trial, 48 weeks", "12 offices for 48 weeks", "no", f"{DESIGNS[48]:.2f} days"],
    ["waitlist, 24 weeks", "12 offices for 24 weeks", "yes", f"{DESIGNS[24]:.2f} days"],
    ["waitlist, 12 weeks", "12 offices for 12 weeks", "yes", f"{DESIGNS[12]:.2f} days"],
    ["stepped wedge (Lab 2.2)", "offices in turn, until their step", "yes", "each office against itself"],
    ["encouragement (Lab 2.3)", "nobody: use is invited, not forced", "yes", "among compliers"],
], columns=["design", "who waits", "meets the one-year rule", "minimum detectable effect"])
print(table.to_string(index=False))
U.check(DESIGNS[24] < 1.02 * DESIGNS[48], "half a year of waiting costs almost no power when clustering dominates")

# %% [markdown]
# 🔍 **Look at** the waitlist rows. With hundreds of applications per office, the effective sample is
# close to the number of offices over the ICC whatever the period, so 24 weeks detect almost what 48
# weeks would. The waitlist meets the rule; but a comparison of means still needs more than two days.
# Lab 2.2 tries the stepped wedge: every office crosses over and is compared with its own weeks before
# the data-sharing platform, which removes most of the difference between offices.
#
# ## ✱ Stretch · A mixed model
#
# Fit `smf.mixedlm("days_to_decision ~ 1", M, groups=M.office)` and compute the ICC from its two
# variance components. Does it agree with step 2?

# %% [markdown]
# ## Checkpoint
#
# 1. Why randomise offices when applications would give far more units? <details><summary>Answer
#    </summary>The data-sharing platform is installed per office, and officers in an office share the queue: treated and
#    untreated files would not be independent.</details>
# 2. Why does a 24-week waitlist detect almost what a 48-week parallel trial would? <details><summary>
#    Answer</summary>With many applications per office the effective sample is close to the number of
#    offices over the ICC; halving the period halves m but barely changes N / DE.</details>
# 3. Which helps power more: twice the applications per office or twice the offices? <details>
#    <summary>Answer</summary>Twice the offices; with a large m the effective sample is close to the
#    number of offices over the ICC.</details>
#
# **Carry forward.** The ICC and the office-level noise set the simulation of Lab 2.2.
