# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 2.4 · The measurement plan for the data-sharing platform
#
# Day 2 · Session 4 (The measurement plan) · 25 min.
#
# Before the first office switches the data-sharing platform on, the plan is fixed: the primary outcome, the analysis,
# when the trial may stop, which result would change the decision, how the data about officers and
# applicants are handled, and what officers are told. Then the plan is fingerprinted, so anyone can
# check later that it was not changed after the data arrived. The capstone requires the same: a
# plan fingerprinted before its data are released.
#
# **AI policy: AI-tutor.** An assistant may comment on wording; the decisions in the plan are yours.
#
# **Reference state.** The stepped-wedge design and its power from Lab 2.2, supplied in
# `data/reference/`. Nothing else.
#
# **Tasks**
# - [ ] 1 · Primary outcome and analysis (6')
# - [ ] 2 · Stopping rule and the result that changes the decision (6')
# - [ ] 3 · Data terms: purpose, minimisation, retention (6')
# - [ ] 4 · The notice to staff (4')
# - [ ] 5 · Fingerprint the plan (3')
# - [ ] ✱ Stretch · A plan for the chatbot's next encouragement wave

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
import municipal as U

P_SW, P_NULL = U.reference("d2_2_power")   # supplied: the stepped wedge's power from Lab 2.2
print(f"Lab 2.2: six steps of four offices, power {P_SW:.2f} for 0.7 days, false positive rate {P_NULL:.3f}")
print(U.text("programme_briefs.md").split("## The data-sharing platform")[1])

# %% [markdown]
# ## 1 · Primary outcome and analysis (6')
#
# One primary outcome, defined so that two analysts would compute the same number. Secondary
# outcomes are listed, and labelled as such.
#
# ✏️ **Exercise** · Fill `design_part()` with `estimand`, `primary_outcome`, `secondary_outcomes`,
# `design` and `analysis`.

# %%
def design_part() -> dict:
    # BEGIN SOLUTION
    return {
        "estimand": "Mean difference in days from complete application to decision, with the data-sharing platform against without, for applications that need land registry or civil defence records, over the 48 weeks of the rollout, all 24 offices",
        "primary_outcome": "days from complete application to signed decision, per application, averaged per office-week; applications withdrawn are excluded and counted separately",
        "secondary_outcomes": ["officer handling minutes per decision", "returns for correction within 30 days, by applicant group",
                               "share of applications where the applicant was asked for a record"],
        "design": "stepped wedge: 4 baseline weeks, then 4 offices switch on in weeks 5, 13, 21, 29, 37 and 45; order drawn at random with seed 406 by the evaluation unit, published before week 1",
        "analysis": "office-week means regressed on the data-sharing platform flag with office and week effects; standard errors clustered by office; 95% interval with the t distribution on 23 degrees of freedom",
        "power": f"{P_SW:.2f} for a reduction of 0.7 days, by simulation with 1,000 trials (Lab 2.2)",
    }
    # END SOLUTION


# %%
try:
    DESIGN = design_part()
except NotImplementedError:
    DESIGN = U.reference("d2_4_design")
U.keep("d2_4_design", DESIGN)
for k, v in DESIGN.items():
    print(f"{k:>18}: {v}")
U.check({"estimand", "primary_outcome", "design", "analysis", "power"} <= set(DESIGN) and isinstance(DESIGN["primary_outcome"], str),
        "one primary outcome, a design, an analysis and the power")

# %% [markdown]
# ## 2 · Stopping and deciding (6')
#
# A stopping rule says when the trial ends early, and for what. The decision rule says, before the
# data, which result would change what the committee does: the result that would make you stop, the
# one that would make you continue, the one that would make you scale.
#
# ✏️ **Exercise** · Fill `decision_part()` with `stopping_rule` and `decision_rule` (a dict with
# `stop`, `continue`, `scale`, each stated in terms of the 95% interval). Every possible result must
# fall under exactly one of the three: check that no interval is left without a decision.

# %%
def decision_part() -> dict:
    # BEGIN SOLUTION
    return {
        "stopping_rule": "no stop for benefit; the order of offices is fixed. Stop the rollout for harm if, at the quarterly safety look, returns for correction in offices with the data-sharing platform are 3 points or more above the same weeks in offices without it, for any applicant group",
        "decision_rule": {
            "stop": "the whole interval lies above -0.7 days (its lower end is above -0.7): even the best case is smaller than the smallest effect worth acting on",
            "continue": "any other result, for example an interval that includes both 0 and -0.7 days: keep the data-sharing platform, fix the record feeds, measure another quarter",
            "scale": "the interval lies below 0 and its point estimate is at or below -0.7 days: extend the data-sharing platform to the next record sources",
        },
    }
    # END SOLUTION


# %%
try:
    DECIDE = decision_part()
except NotImplementedError:
    DECIDE = U.reference("d2_4_decide")
U.keep("d2_4_decide", DECIDE)
print(json.dumps(DECIDE, indent=1))
U.check(set(DECIDE["decision_rule"]) == {"stop", "continue", "scale"}, "a rule for each of the three decisions")

# %% [markdown]
# ## 3 · Data terms (6')
#
# Measuring officers' handling time and applicants' files is processing personal data. The
# data protection officer signs the plan only with these terms in it. Write them
# in your own words; the Personal Data Protection Law and its implementing regulation are the
# reference she will check them against.
#
# ✏️ **Exercise** · Fill `data_part()` with `purpose`, `minimisation` (a list), `retention`, `access`
# and `reporting`.

# %%
def data_part() -> dict:
    # BEGIN SOLUTION
    return {
        "purpose": "to evaluate whether the data-sharing platform shortens the time to a permit decision; not to assess or rank individual officers",
        "minimisation": ["office, week, applicant group and timestamps only; no applicant names, ID numbers or addresses",
                         "officer identifiers replaced by a key held by the data office; the evaluation team never sees names",
                         "no free text from applications"],
        "retention": "analysis extract deleted 12 months after the committee's decision; the published estimates keep aggregates only",
        "access": "the evaluation unit and the data protection officer; no access for office managers",
        "reporting": "aggregates only, by office-week or larger; no table with fewer than 10 decisions in a cell",
    }
    # END SOLUTION


# %%
try:
    DATA_TERMS = data_part()
except NotImplementedError:
    DATA_TERMS = U.reference("d2_4_data")
U.keep("d2_4_data", DATA_TERMS)
for k, v in DATA_TERMS.items():
    print(f"{k:>12}: {v}")
U.check({"purpose", "minimisation", "retention", "access", "reporting"} <= set(DATA_TERMS) and "aggregate" in DATA_TERMS["reporting"],
        "purpose, minimisation, retention, access, and aggregate-only reporting")

# %% [markdown]
# ## 4 · The notice to staff (4')
#
# Officers whose work is measured are told before it starts: what is measured, why, what it will
# not be used for, how long it is kept, and whom to ask.
#
# ✏️ **Exercise** · Write `NOTICE`, at most 120 words, in plain words.

# %%
def notice() -> str:
    # BEGIN SOLUTION
    return ("From the week the data-sharing platform starts in your office, the evaluation unit will measure how long permit files that need "
            "land registry or civil defence records take, from complete application to decision. The purpose is to learn "
            "whether the data-sharing platform helps. It will not be used to assess, rank or discipline anyone. We use the dates and times the "
            "case system already records, with officer names replaced by a code we cannot read. Results are reported for "
            "offices, never for individuals, and the data are deleted 12 months after the committee decides. Questions go to "
            "the data protection officer or to the evaluation unit.")
    # END SOLUTION


# %%
try:
    NOTICE = notice()
except NotImplementedError:
    NOTICE = U.reference("d2_4_notice")
U.keep("d2_4_notice", NOTICE)
words = len(NOTICE.split())
print(NOTICE, f"\n({words} words)")
U.check(words <= 120 and all(w in NOTICE.lower() for w in ["purpose", "not be used", "deleted"]), "short, with the purpose, the limit on use and the retention")

# %% [markdown]
# ## 5 · Fingerprint the plan (3')
#
# A SHA-256 fingerprint of the plan, recorded with the date in a place the evaluation team cannot
# edit (the committee's minutes, a signed email, a commit in a public repository), proves later that
# the plan was not changed.
#
# ✏️ **Exercise** · Assemble `PLAN` from the four parts, serialise it with
# `json.dumps(PLAN, sort_keys=True, ensure_ascii=False)` and fingerprint it with `U.fingerprint`.

# %%
def fingerprint_plan() -> tuple[dict, str]:
    # BEGIN SOLUTION
    plan = {"programme": "Data-sharing platform", "fixed_before": "week 1 of the rollout", **DESIGN, **DECIDE, "data": DATA_TERMS, "notice": NOTICE}
    return plan, U.fingerprint(json.dumps(plan, sort_keys=True, ensure_ascii=False))
    # END SOLUTION


# %%
try:
    PLAN, FP = fingerprint_plan()
except NotImplementedError:
    PLAN, FP = U.reference("d2_4_plan")
U.keep("d2_4_plan", [PLAN, FP])
tampered = dict(PLAN, primary_outcome=PLAN["primary_outcome"] + " (excluding developer files)")
print("fingerprint:", FP)
print("after one change:", U.fingerprint(json.dumps(tampered, sort_keys=True, ensure_ascii=False)))
U.save("platform_plan.json", json.dumps(PLAN, indent=1, sort_keys=True, ensure_ascii=False))
U.save("platform_plan.sha256", FP + "\n")
U.check(len(FP) == 64 and FP != U.fingerprint(json.dumps(tampered, sort_keys=True, ensure_ascii=False)), "any change gives a different fingerprint")

# %% [markdown]
# ## ✱ Stretch · The chatbot's next wave
#
# Write the same plan for a second encouragement wave of the chatbot: the primary outcome, the estimand
# (intention to treat or complier effect?), the decision rule and the notice to applicants.

# %% [markdown]
# ## Checkpoint
#
# 1. Why only one primary outcome? <details><summary>Answer</summary>With several, the team can
#    report whichever moved; the primary is the one the decision rests on.</details>
# 2. What makes a decision rule useful? <details><summary>Answer</summary>It is written in terms of
#    the interval before the data, so the result cannot be argued into a decision afterwards.</details>
# 3. What does the fingerprint prove, and what not? <details><summary>Answer</summary>That the plan
#    is unchanged since the fingerprint was recorded; not that it was recorded before the data, which
#    is why the date goes somewhere the team cannot edit.</details>
#
# **Carry forward.** `artifacts/platform_plan.json` and its fingerprint are LO2's evidence and the
# model for the capstone plan.
