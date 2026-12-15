# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 1.1 · Charter to logic model and estimands
#
# Day 1 · Session 1 (Claims, logic models and estimands) · 25 min.
#
# The charter for the permit-decision drafting assistant, written by the director of permit offices, makes five claims. Before anyone
# measures anything, you turn the charter into a logic model and write one estimand per claim: who,
# which unit, which outcome, compared with what, over how long. Then you mark which claims the data
# the authority (the case organisation) already holds can test.
#
# **AI policy: AI-off.** The logic model is assessed without AI assistance; write it yourself.
#
# **Reference state.** `data/drafting_charter.md` and the list of available data at its end. Nothing
# from another lab.
#
# **Tasks**
# - [ ] 1 · Read the charter and list the claims (4')
# - [ ] 2 · The logic model, five levels (7')
# - [ ] 3 · One estimand per claim (9')
# - [ ] 4 · Which claims can the data test? (5')
# - [ ] ✱ Stretch · A logic model for the citizen service chatbot from its charter paragraph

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
import pandas as pd
import municipal as U

charter = U.text("drafting_charter.md")
print(charter)

# %% [markdown]
# ## 1 · The claims (4')
#
# ✏️ **Exercise** · Write `claims(text)`: return a dict from claim id (`"C1"`) to the claim's
# sentence, read from the lines that start with `- C<n> · `.

# %%
def claims(text: str) -> dict:
    # BEGIN SOLUTION
    return {m.group(1): m.group(2).strip() for m in re.finditer(r"^- (C\d) · (.+)$", text, flags=re.M)}
    # END SOLUTION


# %%
try:
    CLAIMS = claims(charter)
except NotImplementedError:
    CLAIMS = U.reference("d1_1_claims")
U.keep("d1_1_claims", CLAIMS)
for k, v in CLAIMS.items():
    print(k, v)
U.check(len(CLAIMS) == 5 and CLAIMS["C1"].startswith("The drafting assistant will cut"), "five claims, C1 first")

# %% [markdown]
# Read them again as an evaluator. C1 says "40%" without saying of what, for whom or when. C4 is
# about use, not about what use changes. C5 is a sum of money that depends on all the others.
#
# ## 2 · The logic model (7')
#
# A logic model runs from what the programme spends to what it changes:
# **inputs** (money, people, data) → **activities** (what the programme does) → **outputs** (what it
# produces, countable the day after) → **outcomes** (changes for officers and citizens) →
# **impact** (the change the authority exists for).
#
# ✏️ **Exercise** · Fill `LOGIC` with at least two entries per level, in your own words, from the
# charter. Outputs are things the drafting assistant produces or people do with it; outcomes are changes in time,
# quality or cost that would also be visible without the drafting assistant's logs.

# %%
def logic_model() -> dict:
    # BEGIN SOLUTION
    return {
        "inputs": ["240 licence seats at SAR 4,500 a year", "integration and hosting", "one training day per officer",
                   "a blind quality review of sampled decisions"],
        "activities": ["The drafting assistant drafts decision letters from the application and inspection notes",
                       "officers review, edit and sign each draft", "training at go-live"],
        "outputs": ["drafts generated", "officers using the drafting assistant each week", "templates used"],
        "outcomes": ["officer minutes per decision", "days from application to decision",
                     "share of decisions returned for correction within 30 days"],
        "impact": ["citizens get correct permit decisions sooner", "officer time freed for inspections",
                   "net cost per decision to the authority"],
    }
    # END SOLUTION


# %%
try:
    LOGIC = logic_model()
except NotImplementedError:
    LOGIC = U.reference("d1_1_logic")
U.keep("d1_1_logic", LOGIC)
for level, items in LOGIC.items():
    print(f"{level:>10}: " + "; ".join(items))
levels_ok = list(LOGIC) == ["inputs", "activities", "outputs", "outcomes", "impact"] and all(len(v) >= 2 for v in LOGIC.values())
counts_in_outcomes = [x for x in LOGIC["outcomes"] if re.search(r"draft|login|template|trained|prompt", x, re.I)]
U.check(levels_ok, "five levels in order, at least two entries each")
U.check(not counts_in_outcomes, "no activity count among the outcomes")

# %% [markdown]
# ## 3 · One estimand per claim (9')
#
# An estimand says exactly what number would settle a claim, before any method is chosen:
#
# | Part | Question |
# |---|---|
# | population | whose outcomes? (offices, officers, applications, applicant groups) |
# | unit | the unit the number is about (a decision, an office-week, an application) |
# | outcome | the measured variable, with its definition |
# | contrast | with the drafting assistant against without the drafting assistant, for the same units and period |
# | horizon | over which weeks after adoption |
# | summary | mean difference, ratio, share |
#
# ✏️ **Exercise** · Write one estimand per claim in `ESTIMANDS`, a list of dicts with the six keys
# and `claim`. For C4 and C5, write what would have to be measured even if it is not an effect.

# %%
def estimands() -> list[dict]:
    # BEGIN SOLUTION
    contrast = "with the drafting assistant against without the drafting assistant, same offices and weeks"
    return [
        {"claim": "C1", "population": "permit decisions in offices that adopted the drafting assistant", "unit": "decision",
         "outcome": "officer handling minutes per decision", "contrast": contrast,
         "horizon": "weeks 0 to 26 after adoption", "summary": "mean difference in minutes, and as a percentage"},
        {"claim": "C2", "population": "applications decided in adopting offices", "unit": "application",
         "outcome": "days from application to decision", "contrast": contrast,
         "horizon": "weeks 0 to 26 after adoption", "summary": "mean difference in days"},
        {"claim": "C3", "population": "decisions, by applicant group", "unit": "decision",
         "outcome": "returned for correction within 30 days (0 or 1); blind-rated quality score", "contrast": contrast,
         "horizon": "weeks 0 to 26 after adoption", "summary": "difference in percentage points, per group"},
        {"claim": "C4", "population": "officers in adopting offices", "unit": "officer-week",
         "outcome": "used the drafting assistant at least once in the week (an output, not an effect)", "contrast": "none: a level, not a difference",
         "horizon": "week 12 after adoption", "summary": "share of officers"},
        {"claim": "C5", "population": "the authority", "unit": "year",
         "outcome": "value of officer time freed and returns avoided, minus licence, review, hosting and training costs",
         "contrast": contrast, "horizon": "the first full year", "summary": "distribution of net riyals and the chance it is above zero"},
    ]
    # END SOLUTION


# %%
try:
    ESTIMANDS = estimands()
except NotImplementedError:
    ESTIMANDS = U.reference("d1_1_estimands")
U.keep("d1_1_estimands", ESTIMANDS)
E = pd.DataFrame(ESTIMANDS).set_index("claim")
print(E[["unit", "outcome", "horizon", "summary"]].to_string())
keys = {"population", "unit", "outcome", "contrast", "horizon", "summary"}
U.check(set(E.index) == set(CLAIMS) and all(keys <= set(d) and all(str(d[k]).strip() for k in keys) for d in ESTIMANDS),
        "an estimand for every claim, every part filled")
U.check(all("without" in E.loc[c, "contrast"] for c in ["C1", "C2", "C3"]), "C1 to C3 compare with and without the drafting assistant")

# %% [markdown]
# 🔍 **Look at** C1 again. "40%" of what: officer minutes per decision, or citizen days? The charter
# does not say, and the two can move in opposite directions.
#
# ## 4 · Which claims can the data test? (5')
#
# The charter's last section lists the data the authority already holds.
#
# ✏️ **Exercise** · Fill `TESTABLE`: claim id → `(yes/partly/no, source)`.

# %%
def testable() -> dict:
    # BEGIN SOLUTION
    return {
        "C1": ("yes", "case management system: officer handling minutes by office and week"),
        "C2": ("yes", "case management system: days from application to decision"),
        "C3": ("partly", "returns within 30 days are logged; quality needs the blind review (Lab 1.3)"),
        "C4": ("yes", "Drafting-assistant logs: logins and drafts; but it is an output, not an effect"),
        "C5": ("partly", "needs the effect estimates of C1 and C3 and the costs: the value case (Lab 4.1)"),
    }
    # END SOLUTION


# %%
try:
    TESTABLE = testable()
except NotImplementedError:
    TESTABLE = U.reference("d1_1_testable")
U.keep("d1_1_testable", TESTABLE)
for k, (verdict, src) in TESTABLE.items():
    print(f"{k}: {verdict:<7} {src}")
U.check(TESTABLE["C1"][0] == "yes" and TESTABLE["C5"][0] != "yes", "C1 testable now; C5 only through a value case")
U.save("logic_model.json", pd.Series({"logic": LOGIC, "estimands": ESTIMANDS, "testable": TESTABLE}).to_json(indent=1))

# %% [markdown]
# ## ✱ Stretch · The citizen service chatbot
#
# `data/programme_briefs.md` has one paragraph on the citizen service chatbot. Write its logic
# model and one estimand for "fewer applications returned as incomplete". Who is the population when
# applicants cannot be made to use it? (Day 2, Session 3 answers this.)

# %%
print(U.text("programme_briefs.md").split("## The data-sharing platform")[0])

# %% [markdown]
# ## Checkpoint
#
# 1. Why is "drafts generated" an output and not an outcome? <details><summary>Answer</summary>It
#    counts use of the tool. It rises when officers use the drafting assistant, whether or not anything got faster
#    or better.</details>
# 2. What is missing from "The drafting assistant will cut officer time by 40%"? <details><summary>Answer</summary>
#    The unit (per decision?), the comparison (against what?), and the horizon (when?).</details>
# 3. Why write the estimand before choosing a method? <details><summary>Answer</summary>The method
#    has to estimate something; deciding it afterwards lets the method decide the question.</details>
#
# **Carry forward.** Lab 1.2 builds the measure table for C1 to C3; the estimands are saved to
# `artifacts/logic_model.json`.
