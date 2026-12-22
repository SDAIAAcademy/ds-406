# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 4.3 · Review the vendor's report
#
# Day 4 · Session 3 (Reviewing an impact report) · 25 min.
#
# An analytics vendor recommends scaling the permit-decision drafting assistant "immediately". The deputy chief executive asks you one question: does the
# report support that? You mark each claim against a catalogue of flaws, grade it, re-run two claims
# from the data, and write the half-page memo the committee will read.
#
# **AI policy: AI-tutor.** It may explain a flaw; the grades and the memo are yours.
#
# **Reference state.** `data/vendor_report.md`, `data/panel.csv`, `data/ratings.csv`; reference copies
# of Lab 3.1 and Lab 4.1 results.
#
# **Tasks**
# - [ ] 1 · Read the report and mark the flaws (7')
# - [ ] 2 · Grade each claim (6')
# - [ ] 3 · Re-run two claims from the data (7')
# - [ ] 4 · The scaling decision memo (5')
# - [ ] ✱ Stretch · What evidence would have made R1 sound?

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

ow = U.office_week()
REPORT = U.text("vendor_report.md")
print(REPORT)

# %% [markdown]
# ## 1 · Mark the flaws (7')
#
# The catalogue of flaws this course has met:
#
# | Code | Flaw | Met on |
# |---|---|---|
# | `BEFORE_AFTER` | before and after with no comparison group: shared drift counts as effect | Day 3 |
# | `SELECTION` | units that chose the programme compared with those that did not | Day 3 |
# | `NOVELTY` | measured only in the first weeks, when the effect is largest | Day 3 |
# | `SELF_REPORT` | a perceived gain reported as a measured one | Day 1 |
# | `ACTIVITY` | use or output counted as an outcome | Day 1 |
# | `UNBLINDED` | quality rated by someone who knew which cases had the tool | Day 1 |
# | `EXTRAPOLATION` | a biased estimate scaled up, with no costs or interval | Day 4 |
#
# ✏️ **Exercise** · Fill `FLAWS`: for each claim R1 to R7, the list of codes that apply (one or two).

# %%
def mark() -> dict:
    # BEGIN SOLUTION
    return {
        "R1": ["BEFORE_AFTER", "NOVELTY"],
        "R2": ["SELF_REPORT"],
        "R3": ["ACTIVITY"],
        "R4": ["UNBLINDED"],
        "R5": ["SELF_REPORT", "ACTIVITY"],
        "R6": ["SELECTION", "NOVELTY"],
        "R7": ["EXTRAPOLATION"],
    }
    # END SOLUTION


# %%
try:
    FLAWS = mark()
except NotImplementedError:
    FLAWS = U.reference("d4_3_flaws")
U.keep("d4_3_flaws", FLAWS)
KEY = {"R1": "BEFORE_AFTER", "R2": "SELF_REPORT", "R3": "ACTIVITY", "R4": "UNBLINDED", "R5": "SELF_REPORT",
       "R6": "SELECTION", "R7": "EXTRAPOLATION"}
found = sum(KEY[c] in FLAWS.get(c, []) for c in KEY)
for c in KEY:
    print(c, FLAWS.get(c), "✓" if KEY[c] in FLAWS.get(c, []) else f"(the main flaw is {KEY[c]})")
U.check(found == 7, f"the main flaw of each claim found: {found} of 7")

# %% [markdown]
# ## 2 · Grade each claim (6')
#
# Three grades: `supported` (the data back the claim as stated), `partly` (the direction holds, the
# size or scope does not), `unsupported` (the evidence cannot show it, or the data contradict it).
#
# ✏️ **Exercise** · Fill `GRADES` with a grade and a reason of one line for each claim. Use what you
# found on Days 1 to 3.

# %%
def grade() -> dict:
    # BEGIN SOLUTION
    return {
        "R1": ("partly", "pilot offices did get faster than they would have, but in the novelty weeks; a year is about 10%"),
        "R2": ("unsupported", "self-reported; the logs show less than half the reported saving"),
        "R3": ("unsupported", "drafts are activity, not impact; they rise whatever happens to decisions"),
        "R4": ("partly", "blind raters see a smaller gain, 0.5 points on 40 cases, at the edge of chance"),
        "R5": ("unsupported", "satisfaction of volunteers is not an outcome for citizens or the authority"),
        "R6": ("unsupported", "the pilot offices were already 7 minutes faster than the others before the drafting assistant"),
        "R7": ("unsupported", "scales a biased 18% with no costs; the value case is near break-even"),
    }
    # END SOLUTION


# %%
try:
    GRADES = grade()
except NotImplementedError:
    GRADES = {k: tuple(v) for k, v in U.reference("d4_3_grades").items()}
U.keep("d4_3_grades", {k: list(v) for k, v in GRADES.items()})
print(pd.DataFrame(GRADES, index=["grade", "reason"]).T.to_string())
U.check(sum(g == "supported" for g, _ in GRADES.values()) == 0, "no claim is supported as stated")

# %% [markdown]
# ## 3 · Re-run two claims (7')
#
# ✏️ **Exercise** · Re-run R1 and R4 from the data.
#
# - R1: the pilot offices' change from weeks 1 to 9 to weeks 12 to 17, minus the change of offices
#   without the drafting assistant in those weeks, as minutes and as a share of the pilot's minutes in weeks 1 to 9.
# - R4: the gap in mean rubric score, assistant-drafted minus hand-written, on the **blind** ratings (the mean of
#   rater A and rater B), and on the manager's.

# %%
def rerun() -> dict:
    # BEGIN SOLUTION
    def change(d):
        m = lambda w: np.average(d[d.week.isin(w)].handling_min, weights=d[d.week.isin(w)].decisions)
        return m(range(12, 18)) - m(range(1, 10)), m(range(1, 10))
    pilot, base = change(ow[ow.adopt == 10])
    ctrl, _ = change(ow[ow.adopt > 17])
    r = U.ratings()
    blind = (r.rater_a + r.rater_b) / 2
    s = r.drafted_with_assistant == 1
    return {"R1_minutes": float(pilot - ctrl), "R1_pct": float(100 * (pilot - ctrl) / base),
            "R1_vendor_pct": float(100 * pilot / base),
            "R4_blind": float(blind[s].mean() - blind[~s].mean()),
            "R4_manager": float(r.manager_unblinded[s].mean() - r.manager_unblinded[~s].mean())}
    # END SOLUTION


# %%
try:
    RERUN = rerun()
except NotImplementedError:
    RERUN = U.reference("d4_3_rerun")
U.keep("d4_3_rerun", RERUN)
print(f"R1: vendor's before-after {RERUN['R1_vendor_pct']:.0f}%; with the untreated offices' change removed "
      f"{RERUN['R1_minutes']:.1f} minutes, {RERUN['R1_pct']:.0f}% (pilot offices, novelty weeks)")
print(f"R4: blind gap {RERUN['R4_blind']:+.2f} points; manager, who knew, {RERUN['R4_manager']:+.2f}")
U.check(abs(RERUN["R1_pct"]) < abs(RERUN["R1_vendor_pct"]) and RERUN["R4_blind"] < RERUN["R4_manager"],
        "both claims shrink when re-run properly")

# %% [markdown]
# Even corrected, R1 measures the pilot offices in their best weeks; Lab 3.2's estimate for all
# offices over the year is about 10%.
#
# ## 4 · The memo (5')
#
# ✏️ **Exercise** · Write `memo()`: at most 200 words to the deputy chief executive, in this order: the answer in one
# sentence; the two re-run claims with numbers; what the report cannot show; what to do instead.
# Use your numbers from `RERUN` and the value case (`U.reference("d4_1_p_be")`).

# %%
P_BE = U.reference("d4_1_p_be")


def memo() -> str:
    # BEGIN SOLUTION
    return (
        "To: deputy chief executive. From: head of programme evaluation. Subject: The vendor's impact report on the drafting assistant.\n\n"
        "The report does not support scaling the drafting assistant immediately. None of its seven claims holds as stated.\n\n"
        f"Re-run from our data, the pilot's 18% faster decisions (R1) become {abs(RERUN['R1_pct']):.0f}% once the change "
        "in offices without the drafting assistant is removed, and that is in the pilot's first weeks, its best. Across all offices "
        "over the year, our estimate is about 10%. The quality gain (R4) falls from 0.8 points with managers who knew "
        f"which letters the drafting assistant drafted to {RERUN['R4_blind']:.1f} with blind raters, on 40 cases.\n\n"
        "The report cannot show impact from drafts, survey savings or satisfaction (R2, R3, R5), compares offices "
        "that were faster before the drafting assistant (R6) and scales a biased number without costs (R7). Our value case gives "
        f"The drafting assistant a {P_BE[0]:.0%} chance of paying back next year, and individual applicants see more returns.\n\n"
        "Recommendation: keep the drafting assistant in the 21 offices, fix the individual-applicant templates, and decide on the "
        "last three offices at the quarterly review against the use and returns targets in our brief."
    )
    # END SOLUTION


# %%
try:
    MEMO = memo()
except NotImplementedError:
    MEMO = U.reference("d4_3_memo")
U.keep("d4_3_memo", MEMO)
n_words = len(MEMO.split())
print(MEMO, f"\n\n({n_words} words)")
U.save("decision_memo.md", MEMO + "\n")
U.check(n_words <= 200, "the memo fits in 200 words")

# %% [markdown]
# ## ✱ Stretch · What would have made R1 sound?
#
# Write three sentences: the design that Day 2 would have chosen, the comparison it gives, and the
# weeks it would measure.

# %% [markdown]
# ## Checkpoint
#
# 1. Why is R1 "partly" and R6 "unsupported"? <details><summary>Answer</summary>R1's direction holds
#    once drift is removed; R6 compares the pilot offices with offices that were already about 7 minutes slower, so it
#    cannot separate the drafting assistant from that head start. Our data can: of R6's 15.2 minutes, 6.9 were there
#    before the launch and 8.3 remain. But R6 gives no figure from before the launch, and those 8.3 minutes are the
#    R1 re-run again, not new evidence for R6.</details>
# 2. Why does the manager's rating gap not count? <details><summary>Answer</summary>The manager knew
#    which letters the drafting assistant drafted; expectation enters the score.</details>
# 3. What should a memo on a report lead with? <details><summary>Answer</summary>The answer to the
#    question asked: does it support the decision, in one sentence.</details>
#
# **Carry forward.** `artifacts/decision_memo.md` is a model for the review section of your capstone
# brief.
