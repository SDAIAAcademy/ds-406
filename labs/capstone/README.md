# Capstone: the impact briefing

You evaluate one programme of the case organisation, a municipal services authority, as its head of programme evaluation would:
plan first, then data, then estimate, value case and a brief, and finally a ten-minute briefing to
a panel playing the executive committee.

## Choose a programme

| Programme | What you receive | What the committee decides |
|---|---|---|
| Drafting assistant | a new phased rollout to 24 offices: offices, weekly panel by applicant group, activity logs | keep, change or stop the drafting assistant |
| Chatbot | a new SMS encouragement trial of 20,000 applicants | whether to promote the chatbot to every applicant |
| Data-sharing platform | a randomised stepped-wedge rollout in six steps of four offices, one year of days to decision | whether to keep the data-sharing platform and what it is worth |

An approved, anonymised programme from your employer can replace these. Ask the trainer before Day 4
ends; you need data with a comparison and a written agreement that the data may be used.

## Order of work

1. **Write the measurement plan** in `plan.md`, with these sections: Primary outcome, Estimand,
   Analysis (the design, the estimator and how the interval is computed), Smallest effect worth
   acting on, Decision rule (every possible result leads to exactly one of stop, continue or
   scale), and Data terms (purpose, minimisation, retention, aggregate reporting and the notice to
   staff whose work is measured). Lab 2.4 is the model. Commit it.
2. **Release the data** from `labs/` with the seed your trainer gives you:

   ```
   uv run python capstone/starter.py --programme platform --seed 1234 --plan ../my-capstone/plan.md --out ../my-capstone/data
   ```

   The starter refuses to write data until the plan has every section, then prints the plan's
   fingerprint and writes it to `data/RELEASE.md`. Commit `RELEASE.md` straight away. If you change
   the plan afterwards, keep the original and record each change and its reason in the plan's
   change log.
3. **Estimate** in one notebook: the main estimate with a 95% interval from resampling the cluster,
   the naive comparison for contrast, and a sensitivity table of at least four rows.
4. **Value case**: one year's net value as a distribution, with the probability of breaking even
   and the input that matters most. Costs and prices come from `labs/data/drafting_charter.md`
   (the drafting assistant) or `labs/data/programme_briefs.md` (the chatbot, the data-sharing platform); state any further assumption as
   yours.
5. **Brief**: at most two pages, opening with one recommendation and its conditions, every number
   with its interval, probabilities in the course's words.
6. **README** of your repository: the estimates with 95% intervals, the value case with the
   probability of breaking even, the recommendation, and how to re-run everything.

## What to submit

A link to a public GitHub repository holding `plan.md` (with the commit that fixed it before the
release), `data/RELEASE.md`, the notebook, the sensitivity table, the two-page brief and the
README. Do not commit the released data files if your trainer asks you not to; `RELEASE.md` and the
seed are enough to regenerate them.

## The briefing

Ten minutes in all: about seven for the briefing and three for the panel's questions. During the
questions the panel names one estimate, and you re-run it live from the repository.

## How it is scored

| Criterion | Weight | Full marks look like |
|---|---:|---|
| Design | 25 | the plan was fixed before the data, names the estimand, and the analysis follows it |
| Analysis | 25 | a correct estimator for the design, a cluster interval, a sensitivity table that tests the assumptions that matter |
| Value case | 15 | a distribution with stated inputs and their sources, the chance of breaking even, and the input that matters most |
| Communication | 25 | one recommendation first, intervals and words for uncertainty, harm to any group reported |
| Reproducibility | 10 | the panel's estimate re-runs live from the repository and matches the brief |

## AI policy

AI-full: you may use an assistant for any part of the work, which you present and defend live. Every number in the brief must come from
a cell of your notebook, and you must be able to explain each estimator during the questions.
