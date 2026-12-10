# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "scipy>=1.14", "statsmodels>=0.14.4"]
# ///
# %% [markdown]
# # Lab 2.1 · The unit and the design effect for Manhal
#
# Day 2 · Session 1 (Units, clusters and design effects) · 25 min.
#
# Manhal, the data-sharing platform, is installed office by office. Before choosing a design you
# choose the unit that is randomised, then measure what clustering costs: applications in the same
# office resemble each other, so 3,000 applications in 24 offices carry far less information than
# 3,000 independent ones. You estimate the intraclass correlation from eight weeks of data before the
# rollout and turn it into a design effect and a minimum detectable effect.
#
# **AI policy: AI-tutor.** It may explain the formulas; the choice of unit is yours.
#
# **Reference state.** `data/manhal_pre.csv`: days to decision for each application that needs
# records from other agencies, eight weeks before Manhal. Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Three candidate units, and what leaks between them (5')
# - [ ] 2 · The intraclass correlation from eight weeks (8')
# - [ ] 3 · Design effect and effective sample size (6')
# - [ ] 4 · What 24 offices can detect (6')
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
    while not Path("rawdah.py").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import numpy as np
import pandas as pd
from scipy import stats
import rawdah as U

M = U.manhal_pre()
print(f"{len(M):,} applications in {M.office.nunique()} offices over {M.week.nunique()} weeks")
print(M.groupby("office").days_to_decision.agg(["count", "mean"]).round(1).head(6).to_string())

# %% [markdown]
# ## 1 · Three candidate units (5')
#
# Manhal could be switched on per **application** (a random half of files), per **officer**, or per
# **office**. Contamination happens when the treated and untreated share something the treatment
# changes.
#
# ✏️ **Exercise** · Fill `UNITS`: for each candidate, what leaks between treated and untreated, and
# whether it can be rolled out that way. Set `CHOICE` to the unit you would randomise.

# %%
def units() -> tuple[dict, str]:
    # BEGIN SOLUTION
    u = {
        "application": "the same officer handles both kinds of file and learns to fetch records directly for all of them; Manhal is installed per office, not per file",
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
U.check(CHOICE == "office", "the office: the unit Manhal is installed in, and the one that contains spillover")

# %% [markdown]
# ## 2 · The intraclass correlation (8')
#
# The intraclass correlation (ICC) is the share of the variance that lies between offices. The
# one-way analysis-of-variance estimator:
#
# ICC = (MSB - MSW) / (MSB + (m0 - 1) MSW), with MSB and MSW the mean squares between and within
# offices and m0 the adjusted mean office size, (N - sum(n_j squared) / N) / (k - 1).
#
# ✏️ **Exercise** · Write `icc(df, group, y)`.

# %%
def icc(df: pd.DataFrame, group: str, y: str) -> float:
    # BEGIN SOLUTION
    g = df.groupby(group)[y]
    n, means = g.size(), g.mean()
    N, k, grand = len(df), len(n), df[y].mean()
    ssb = float((n * (means - grand) ** 2).sum())
    ssw = float(((df[y] - g.transform("mean")) ** 2).sum())
    msb, msw = ssb / (k - 1), ssw / (N - k)
    m0 = (N - (n ** 2).sum() / N) / (k - 1)
    return float((msb - msw) / (msb + (m0 - 1) * msw))
    # END SOLUTION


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
print(f"ICC = {ICC:.3f} (95% bootstrap interval over offices {lo:.3f} to {hi:.3f}); the generator's truth is {U.truth()['manhal_icc']}")
U.check(0.05 < ICC < 0.25, "about a tenth of the variance lies between offices")

# %% [markdown]
# A tenth sounds small. The next step shows why it is not.
#
# ## 3 · Design effect and effective sample size (6')
#
# With m applications per office, the variance of a mean is multiplied by the design effect
# DE = 1 + (m - 1) ICC. The effective sample size is N / DE.
#
# ✏️ **Exercise** · Write `design_effect(m, icc)` and compute, for one year of Manhal-relevant
# applications (`m` = the mean per office per week in the data, times 48 weeks), the design effect and
# the effective number of applications out of the year's total.

# %%
def design_effect(m: float, icc: float) -> float:
    # BEGIN SOLUTION
    return 1 + (m - 1) * icc
    # END SOLUTION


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
# 🔍 **Look at** the effective sample: once m is large, it is close to k / ICC, about 24 / 0.12 = 200
# whatever m is. More applications per office barely help; more offices do.
#
# ## 4 · What 24 offices can detect (6')
#
# For a parallel trial with 12 offices on Manhal and 12 without, the minimum detectable effect at 80%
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
# Compared on the year's means alone, 12 offices against 12 can detect only an effect of more than
# two days, and the design would leave 12 offices without Manhal for a year, which the rollout rule
# forbids. Lab 2.2 tries the stepped wedge: every office crosses over and is compared with its own
# weeks before Manhal, which removes most of the difference between offices.
#
# ## ✱ Stretch · A mixed model
#
# Fit `smf.mixedlm("days_to_decision ~ 1", M, groups=M.office)` and compute the ICC from its two
# variance components. Does it agree with step 2?

# %% [markdown]
# ## Checkpoint
#
# 1. Why randomise offices when applications would give far more units? <details><summary>Answer
#    </summary>Manhal is installed per office, and officers in an office share the queue: treated and
#    untreated files would not be independent.</details>
# 2. ICC 0.12 and 600 applications per office: what is the design effect? <details><summary>Answer
#    </summary>1 + 599 x 0.12, about 73.</details>
# 3. Which helps power more: twice the applications per office or twice the offices? <details>
#    <summary>Answer</summary>Twice the offices; with a large m the effective sample is close to the
#    number of offices over the ICC.</details>
#
# **Carry forward.** The ICC and the office-level noise set the simulation of Lab 2.2.
