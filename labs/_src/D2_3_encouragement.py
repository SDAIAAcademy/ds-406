# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "linearmodels>=6.0"]
# ///
# %% [markdown]
# # Lab 2.3 · The chatbot's effect among compliers
#
# Day 2 · Session 3 (When use cannot be forced) · 25 min.
#
# Applicants cannot be made to use the citizen service chatbot, so the trial randomised the **invitation**:
# a random half of 20,000 applicants received a text message with a link. You compare users with
# non-users to see why that misleads, then estimate the effect of the invitation (intention to
# treat), the take-up it caused (the first stage) and their ratio: the effect of the chatbot on the
# applicants who used it because they were invited, the compliers.
#
# **AI policy: AI-tutor.**
#
# **Reference state.** `data/chatbot_trial.csv`: `encouraged` (randomised), `used_chatbot`, `incomplete`
# (the application was returned as incomplete), `calls` to the contact centre, applicant group.
# Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Users against non-users (4')
# - [ ] 2 · Intention to treat (5')
# - [ ] 3 · Take-up: the first stage (5')
# - [ ] 4 · The complier effect and its interval (7')
# - [ ] 5 · Who the estimate is about (4')
# - [ ] ✱ Stretch · Calls to the contact centre as a second outcome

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
from linearmodels.iv import IV2SLS
import municipal as U

T = U.chatbot_trial()
print(pd.crosstab(T.encouraged, T.used_chatbot, margins=True).to_string())


def diff(d: pd.DataFrame, y: str, by: str) -> tuple[float, float]:
    """Difference in means of y between by == 1 and by == 0, with its standard error."""
    a, b = d.loc[d[by] == 1, y], d.loc[d[by] == 0, y]
    return float(a.mean() - b.mean()), float(np.sqrt(a.var() / len(a) + b.var() / len(b)))


# %% [markdown]
# ## 1 · Users against non-users (4')
#
# ✏️ **Exercise** · Compute `NAIVE`: the incomplete rate of applicants who used the chatbot minus that of
# applicants who did not, with `diff`.

# %%
def naive() -> tuple[float, float]:
    # BEGIN SOLUTION
    return diff(T, "incomplete", "used_chatbot")
    # END SOLUTION


# %%
try:
    NAIVE = naive()
except NotImplementedError:
    NAIVE = tuple(U.reference("d2_3_naive"))
U.keep("d2_3_naive", list(NAIVE))
print(f"users minus non-users: {100 * NAIVE[0]:+.1f} points")
U.check(NAIVE[0] < -0.10, "users look much better")

# %% [markdown]
# Users chose to use it. Applicants who use a chatbot before applying are also the ones who read
# the requirements carefully. Part of this gap is who they are.
#
# ## 2 · Intention to treat (5')
#
# The invitation was randomised, so its effect is estimated without bias, whoever accepted it.
#
# ✏️ **Exercise** · Compute `ITT`: the incomplete rate of encouraged applicants minus that of the
# others, with `diff`.

# %%
def itt() -> tuple[float, float]:
    # BEGIN SOLUTION
    return diff(T, "incomplete", "encouraged")
    # END SOLUTION


# %%
try:
    ITT = itt()
except NotImplementedError:
    ITT = tuple(U.reference("d2_3_itt"))
U.keep("d2_3_itt", list(ITT))
print(f"intention to treat: {100 * ITT[0]:+.2f} points (standard error {100 * ITT[1]:.2f})")
U.check(ITT[0] < 0 and abs(ITT[0]) < abs(NAIVE[0]) / 4, "a real but much smaller effect")

# %% [markdown]
# ## 3 · Take-up (5')
#
# ✏️ **Exercise** · Compute `FS`, the first stage: the share using the chatbot among encouraged applicants
# minus the share among the others.

# %%
def first_stage() -> tuple[float, float]:
    # BEGIN SOLUTION
    return diff(T, "used_chatbot", "encouraged")
    # END SOLUTION


# %%
try:
    FS = first_stage()
except NotImplementedError:
    FS = tuple(U.reference("d2_3_fs"))
U.keep("d2_3_fs", list(FS))
use = T.groupby("encouraged").used_chatbot.mean()
print(f"use: {100 * use[0]:.1f}% without the message, {100 * use[1]:.1f}% with it; first stage {100 * FS[0]:.1f} points")
U.check(FS[0] > 0.15, "the message moved about a fifth of applicants to use the chatbot")

# %% [markdown]
# ## 4 · The complier effect (7')
#
# If the message changes outcomes only through use (the exclusion restriction) and nobody avoids
# the chatbot because they were invited (monotonicity), the effect among compliers is ITT / first stage.
# Two-stage least squares gives the same number with a standard error.
#
# ✏️ **Exercise** · Write `cace()`: the Wald ratio, and the coefficient and standard error of
# `used_chatbot` from `IV2SLS.from_formula("incomplete ~ 1 + [used_chatbot ~ encouraged]", T)` with robust
# standard errors.

# %%
def cace() -> dict:
    # BEGIN SOLUTION
    fit = IV2SLS.from_formula("incomplete ~ 1 + [used_chatbot ~ encouraged]", T).fit(cov_type="robust")
    return {"wald": ITT[0] / FS[0], "iv": float(fit.params["used_chatbot"]), "se": float(fit.std_errors["used_chatbot"])}
    # END SOLUTION


# %%
try:
    CACE = cace()
except NotImplementedError:
    CACE = U.reference("d2_3_cace")
U.keep("d2_3_cace", CACE)
lo, hi = CACE["iv"] - 1.96 * CACE["se"], CACE["iv"] + 1.96 * CACE["se"]
print(f"complier effect: Wald {100 * CACE['wald']:+.1f} points; two-stage least squares {100 * CACE['iv']:+.1f} (95% interval {100 * lo:+.1f} to {100 * hi:+.1f})")
print(f"truth: {100 * U.truth()['chatbot_effect_compliers']:+.1f} points; users against non-users said {100 * NAIVE[0]:+.1f}")
U.check(abs(CACE["wald"] - CACE["iv"]) < 1e-6 and lo < U.truth()["chatbot_effect_compliers"] < hi, "Wald and 2SLS agree, and the interval covers the truth")

# %% [markdown]
# ## 5 · Who the estimate is about (4')
#
# The complier effect is about one group: applicants who use the chatbot when texted and not otherwise.
# Not about the applicants who would use it anyway, nor about those who never will.
#
# ✏️ **Exercise** · Fill `SHARES` with the estimated shares of always-takers (use among the
# non-encouraged), compliers (the first stage) and never-takers (the rest).

# %%
def shares() -> dict:
    # BEGIN SOLUTION
    always = float(T.loc[T.encouraged == 0, "used_chatbot"].mean())
    return {"always": always, "compliers": FS[0], "never": 1 - always - FS[0]}
    # END SOLUTION


# %%
try:
    SHARES = shares()
except NotImplementedError:
    SHARES = U.reference("d2_3_shares")
U.keep("d2_3_shares", SHARES)
print({k: f"{100 * v:.0f}%" for k, v in SHARES.items()})
U.check(SHARES["never"] > 0.6, "most applicants would not use the chatbot either way")

# %% [markdown]
# For the citizen channels manager this matters twice. Scaling the text message reaches compliers like these; making the chatbot
# the default channel would reach never-takers, about whom this trial says nothing.
#
# ## ✱ Stretch · Calls
#
# Repeat steps 2 to 4 for `calls`. Is the complier effect on calls large enough to price in the
# value case?

# %% [markdown]
# ## Checkpoint
#
# 1. Why is the users-against-non-users gap biased? <details><summary>Answer</summary>Users chose to
#    use the chatbot; careful applicants both use it and submit complete applications.</details>
# 2. What does the intention-to-treat effect answer? <details><summary>Answer</summary>What sending
#    the message to everyone would change, averaged over those who ignore it.</details>
# 3. When would the complier effect be biased? <details><summary>Answer</summary>If the message
#    itself changed behaviour (it listed required documents, say), not only through using the chatbot.
#    </details>
#
# **Carry forward.** Capstone option B evaluates the chatbot's next wave with this design.
