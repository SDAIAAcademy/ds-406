# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "scipy>=1.13"]
# ///
# %% [markdown]
# # Lab 4.4 · The brief and its three-minute version
#
# Day 4 · Session 4 (Stop, continue or scale) · 25 min.
#
# The committee meets next week. The deputy chief executive wants two pages and three minutes: one recommendation, its
# conditions, what we know in numbers and how sure we are, in words he can repeat to the chief
# executive. You build the brief from your results, so every number in it traces to a cell, then
# rehearse the spoken version with a partner.
#
# **AI policy: AI-tutor.** It may suggest plainer wording; the recommendation and the numbers are
# yours, and no number goes in the brief that you did not compute.
#
# **Reference state.** Reference copies of your results from Labs 3.2 to 4.3 (`data/reference/`).
#
# **Tasks**
# - [ ] 1 · The recommendation and its conditions (5')
# - [ ] 2 · What we know, in numbers with intervals (7')
# - [ ] 3 · Uncertainty in plain words (5')
# - [ ] 4 · The three-minute version (5')
# - [ ] 5 · Rehearse with a partner (3')
# - [ ] ✱ Stretch · Answer the committee's hardest question in two sentences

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

import re
import numpy as np
import pandas as pd
from scipy import stats
import municipal as U

ATT = U.reference("d3_2_att")
SENS = U.reference("d3_4_sensitivity")
FADE = U.reference("d3_4_fade")
G_REW = U.reference("d3_3_group_rework").astype(float)
IN = U.reference("d4_1_inputs")
VALUE = U.reference("d4_1_summary")
P_BE = U.reference("d4_1_p_be")
USE = U.reference("d4_1_break_even")
FOUR = U.reference("d4_2_four")
BASE_MIN = FOUR["effect"]["min"] * 100 / FOUR["effect"]["pct"]

# %% [markdown]
# ## 1 · The recommendation and its conditions (5')
#
# One recommendation: `stop`, `continue` or `scale`. A recommendation with conditions is still one
# recommendation; each condition must be something the committee can check on a date.
#
# ✏️ **Exercise** · Write `recommendation()`: a dict with `decision` and `conditions`, a list of two
# to four conditions, each with a number and a date.

# %%
def recommendation() -> dict:
    # BEGIN SOLUTION
    return {
        "decision": "continue",
        "conditions": [
            "Rewrite the drafting assistant's templates for individual applicants within 8 weeks, and confirm in the next "
            "quarterly blind review that their returns are back to the rate before the drafting assistant (10.2%).",
            f"Raise the share of decisions drafted with the drafting assistant from {IN['use_measured']:.0%} to "
            f"{USE[2]:.0%} by the end of next quarter, measured from the logs.",
            "Decide on the last three offices at the quarterly review in week 13 of next year, against "
            "these two targets, not before.",
        ],
    }
    # END SOLUTION


# %%
try:
    REC = recommendation()
except NotImplementedError:
    REC = U.reference("d4_4_rec")
U.keep("d4_4_rec", REC)
print("Recommendation:", REC["decision"])
for c in REC["conditions"]:
    print(" -", c)
U.check(REC["decision"] in {"stop", "continue", "scale"} and 2 <= len(REC["conditions"]) <= 4
        and all(re.search(r"\d", c) for c in REC["conditions"]), "one recommendation; two to four conditions, each with a number")

# %% [markdown]
# ## 2 · What we know, in numbers with intervals (7')
#
# ✏️ **Exercise** · Write `facts()`: a list of five sentences, each with its number and its interval or
# range: the effect on officer time (minutes and %), the range across the sensitivity table, the fade
# after eight weeks, returns for individual applicants, and one year's net value with its 90% range.

# %%
def facts() -> list[str]:
    # BEGIN SOLUTION
    s = SENS.astype({"estimate": float})
    stag = s.iloc[:6]
    ind = G_REW.loc["individual"] * 100
    return [
        f"The drafting assistant saves {abs(ATT['att']):.1f} minutes of officer time per decision (95% interval "
        f"{abs(ATT['hi']):.1f} to {abs(ATT['lo']):.1f}), about {abs(FOUR['effect']['pct']):.0f}% of the time a decision took; the charter promised 40%.",
        f"Across six reasonable ways of estimating it, the saving lies between {abs(stag.estimate.max()):.1f} and "
        f"{abs(stag.estimate.min()):.1f} minutes.",
        f"The saving is largest in the first eight weeks and shrinks by {FADE[0]:.1f} minutes after them "
        f"(95% interval {FADE[1][0]:.1f} to {FADE[1][1]:.1f}).",
        f"Decisions for individual applicants are returned for correction {ind.estimate:.1f} points more often "
        f"(95% interval {ind.lo:.1f} to {ind.hi:.1f}); businesses and developers see fewer returns.",
        f"Next year at 24 offices, the net value is SAR {VALUE['median'] / 1e6:+.2f} million in a typical year, and "
        f"between {VALUE['lo90'] / 1e6:+.2f} and {VALUE['hi90'] / 1e6:+.2f} million in 90% of simulated years.",
    ]
    # END SOLUTION


# %%
try:
    FACTS = facts()
except NotImplementedError:
    FACTS = U.reference("d4_4_facts")
U.keep("d4_4_facts", FACTS)
for f in FACTS:
    print("-", f)
U.check(len(FACTS) == 5 and all("interval" in f or "between" in f or "range" in f for f in FACTS),
        "five facts, each with its uncertainty")

# %% [markdown]
# ## 3 · Uncertainty in plain words (5')
#
# A committee hears "very likely" more reliably than "p < 0.05". The course uses one scale
# (`U.words_for`): almost certain (≥ 95%), very likely (≥ 80%), likely (≥ 60%), about as likely as
# not (≥ 40%), unlikely (≥ 20%), very unlikely (≥ 5%), almost certainly not.
#
# ✏️ **Exercise** · Write `in_words()`: a dict from each statement to its probability, then print
# each with its words. Statements: the drafting assistant saves officer time (share of effect draws below zero); it
# saves 40% (share of draws at or beyond 40% of `BASE_MIN`); individual applicants get more returns
# (normal approximation from the interval); a year pays back as is; a year pays back with the
# templates fixed.

# %%
def in_words() -> dict:
    # BEGIN SOLUTION
    d = np.array(ATT["draws"], float)
    ind = G_REW.loc["individual"]
    sd = (ind.hi - ind.lo) / 3.92
    return {
        "The drafting assistant saves officer time": float((d < 0).mean()),
        "The drafting assistant saves 40% of officer time": float((d <= -0.4 * BASE_MIN).mean()),
        "individual applicants get more returns": float(1 - stats.norm.cdf(0, ind.estimate, sd)),
        "a year pays back as it is": float(P_BE[0]),
        "a year pays back once the templates are fixed": float(P_BE[1]),
    }
    # END SOLUTION


# %%
try:
    WORDS = in_words()
except NotImplementedError:
    WORDS = U.reference("d4_4_words")
U.keep("d4_4_words", WORDS)
for k, p in WORDS.items():
    print(f"{k[0].upper() + k[1:]}: {U.words_for(p)} ({p:.0%})")
U.check(U.words_for(WORDS["The drafting assistant saves officer time"]) == "almost certain"
        and U.words_for(WORDS["The drafting assistant saves 40% of officer time"]) == "almost certainly not", "the two ends of the scale")

# %% [markdown]
# ## 4 · The three-minute version (5')
#
# Spoken at about 130 words a minute, three minutes is about 390 words. Order: the recommendation;
# why, in three numbers; how sure we are, in words; the conditions; what the committee is asked to
# decide today.
#
# ✏️ **Exercise** · Write `three_minutes()`: the spoken text, at most 390 words, opening with the
# recommendation.

# %%
def three_minutes() -> str:
    # BEGIN SOLUTION
    w = {k: U.words_for(p) for k, p in WORDS.items()}
    return (
        "We recommend that the drafting assistant continues in the 21 offices that have it, with two conditions, and that "
        "the last three offices wait for the next quarterly review.\n\n"
        f"Three numbers. First, the drafting assistant saves about {abs(ATT['att']):.0f} minutes of officer time on each decision: about "
        f"a tenth, not the 40% the charter promised. We are {w['The drafting assistant saves officer time']} "
        "it saves time, and it is almost certainly not 40%. The saving is largest in the first weeks and settles "
        "after two months, which is why the vendor's numbers look better than ours.\n\n"
        f"Second, individual applicants, almost half of all decisions, are returned for correction more often: about "
        f"{G_REW.loc['individual', 'estimate'] * 100:.1f} points, one more return in every forty decisions. It is "
        f"{w['individual applicants get more returns']} that this harm is real. The templates were written from business "
        "files; individual files are different.\n\n"
        f"Third, money. Next year the drafting assistant costs SAR {IN['fixed_cost'] / 1e6:.2f} million to run. The time it saves, less the "
        f"extra returns, is worth about the same. It is {w['a year pays back as it is']} that a year pays back as things "
        f"stand. Once the templates are fixed, it is {w['a year pays back once the templates are fixed']}.\n\n"
        "So the conditions are these. One: rewrite the templates for individual applicants within eight weeks, and "
        "check their returns in the next blind review. Two: raise the share of decisions drafted with the drafting assistant from "
        f"{IN['use_measured']:.0%} to {USE[2]:.0%} by the end of next quarter; at that level a year pays back four times "
        "in five.\n\n"
        "What we are not saying: we are not saying the vendor's report is wrong about the direction. The drafting assistant helps. "
        "It helps less than claimed, and it costs one group of citizens something we can fix.\n\n"
        "Today we ask the committee to approve continuing with these two conditions, and to put the decision on the "
        "last three offices on the agenda of the quarterly review."
    )
    # END SOLUTION


# %%
try:
    TALK = three_minutes()
except NotImplementedError:
    TALK = U.reference("d4_4_talk")
U.keep("d4_4_talk", TALK)
n = len(TALK.split())
print(TALK, f"\n\n({n} words, about {n / 130:.1f} minutes spoken)")
U.check(n <= 390 and REC["decision"] in TALK.split(".")[0].lower(), "under three minutes, opening with the recommendation")

# %%
brief = "\n\n".join([
    "# The drafting assistant after one year: brief to the executive committee",
    f"## Recommendation: {REC['decision']}",
    "\n".join(f"{i}. {c}" for i, c in enumerate(REC["conditions"], 1)),
    "## What we know",
    "\n".join(f"- {f}" for f in FACTS),
    "## How sure we are",
    "\n".join(f"- {k[0].upper() + k[1:]}: {U.words_for(p)} ({p:.0%})." for k, p in WORDS.items()),
    "## How we know",
    "A phased rollout to 24 offices, compared week by week with offices not yet using the drafting assistant; officer "
    "minutes and returns from the case system; quality from blind review; costs from the charter. The "
    "vendor's report was reviewed and does not support immediate scaling (see the decision memo).",
    "![The programme view](programme_view.png)",
])
U.save("brief.md", brief + "\n")
print(f"brief: {len(brief.split())} words")

# %% [markdown]
# ## 5 · Rehearse with a partner (3')
#
# Read the three-minute version aloud to a partner, with a timer. The partner checks:
#
# - Did the first sentence say what to do?
# - Could they repeat the three numbers afterwards?
# - Did every probability come in words?
# - Did it end with what the committee is asked to decide today?
#
# Swap. Change one sentence each from what you heard.
#
# ## ✱ Stretch · The hardest question
#
# The deputy chief executive asks: "The vendor says 18%, you say 10%. Why should I believe you?" Answer in two sentences.

# %% [markdown]
# ## Checkpoint
#
# 1. Why is "continue, with conditions" one recommendation? <details><summary>Answer</summary>It is
#    one decision; the conditions say when it will be revisited and against what.</details>
# 2. Why say "about as likely as not" instead of 53%? <details><summary>Answer</summary>The committee
#    can repeat it correctly; the percentage stays in the brief for those who want it.</details>
# 3. What must every number in the brief have? <details><summary>Answer</summary>A cell that computed
#    it, and its uncertainty.</details>
#
# **Carry forward.** `artifacts/brief.md` is the pattern of the capstone brief; the capstone adds the
# measurement plan and the sensitivity table.
