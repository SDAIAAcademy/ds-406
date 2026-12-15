---
course: "Measuring the Impact of Data and AI Programmes"
code: "DS-406"
version: "2027.2.1"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-406/index.html"
---

# Measuring the Impact of Data and AI Programmes

قياس أثر برامج البيانات والذكاء الاصطناعي

Data Science Track · 4 teaching days + capstone day · 26 hours · Level 400

Show whether a data or AI programme worked, how sure you are, and what to do next

Participants evaluate three programmes of a fictional municipal services authority (the case organisation): a drafting assistant rolled out in phases to 24 permit offices, a citizen service chatbot and a data-sharing platform. They turn claims into outcome measures, design a trial for a rollout still to come, estimate the effect of one that has happened while correcting for the keenest offices adopting first, carry the uncertainty into a value case, and brief a panel playing the executive committee on whether to stop, continue or scale. DS-302 and DS-303 teach the methods; this course applies them to programmes.

**Who it is for:** Specialists. Data scientists who have completed the level 300 core and practicum, or can show equivalent work: an analysis they led from question to recommendation and defended.

**Format:** Intensive: 4 teaching days of four sessions and a capstone day, with guided pre-work and a tracked follow-up task

## The case study

**A municipal services authority.** The case organisation is a fictional municipal services authority (هيئة للخدمات البلدية) with 24 permit offices and three programmes: a permit-decision drafting assistant rolled out in phases with five volunteer offices first; a citizen service chatbot tested with a randomised text-message encouragement; and a data-sharing platform still to be rolled out. Participants work as its head of programme evaluation on a synthetic 52-week panel of 24 offices and three applicant groups, generated with a fixed seed, with planted selection into adoption, a fading effect, spillover to neighbouring offices and harm to one applicant group, so every estimate can be checked against the truth.

## The course

### Day 1: What would show it worked

Slides: https://sdaiaacademy.github.io/ds-406/slides/day1.md

- **Session 1: Claims, logic models and estimands**
  - Separate inputs, activities, outputs, outcomes and impact in a logic model
  - Write an estimand per claim: population, unit, outcome, contrast and horizon
  - Spot claims that no data could test
  - [Lab 1.1: Charter to logic model and estimands (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D1_1_logic_model.ipynb)
- **Session 2: Outcomes that matter**
  - Classify a measure as activity, speed, quality or value
  - Compute rework and its cost from case data
  - Write a measure table with source and owner
  - [Lab 1.2: From activity counts to outcome measures (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D1_2_outcome_measures.ipynb)
- **Session 3: Measuring quality by blind review**
  - Design a blind-rating plan: sample, rubric, raters, blinding
  - Compute percent agreement and Cohen's kappa
  - Show what an unblinded rating adds
  - [Lab 1.3: A blind-rating plan and rater agreement (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D1_3_blind_review.ipynb)
- **Session 4: Perceived versus measured gains**
  - Explain why self-reported savings exceed measured ones
  - Compute each office's measured change against offices not yet using the tool
  - Report both and say which one decides
  - [Lab 1.4: Self-reports against the logs (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D1_4_perceived_measured.ipynb)

### Day 2: Design before the rollout

Slides: https://sdaiaacademy.github.io/ds-406/slides/day2.md

- **Session 1: Choosing a design the rollout can run**
  - Choose a randomisation unit that contains spillover and matches the rollout
  - Match the rollout's rules to the designs they allow
  - Compute what a waitlist design can detect, given the design effect
  - [Lab 2.1: A design the data-sharing platform rollout can run (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D2_1_design_effect.ipynb)
- **Session 2: Stepped-wedge rollouts**
  - Lay out a stepped-wedge schedule that meets a rollout deadline
  - Simulate the power of a stepped-wedge plan with office and week effects
  - Compare it with a parallel cluster trial over the same weeks
  - [Lab 2.2: Power of a six-step stepped wedge (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D2_2_stepped_wedge.ipynb)
- **Session 3: When use cannot be forced**
  - Explain an encouragement design and who the compliers are
  - Estimate intention to treat, take-up and the complier effect
  - Say why comparing users with non-users misleads
  - [Lab 2.3: The chatbot's effect among compliers (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D2_3_encouragement.ipynb)
- **Session 4: The measurement plan**
  - Fix the primary outcome, analysis and stopping rule before data
  - State the result that would change the decision
  - Write data terms and the notice to measured staff
  - [Lab 2.4: The measurement plan for the data-sharing platform (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D2_4_measurement_plan.ipynb)

### Day 3: After the rollout

Slides: https://sdaiaacademy.github.io/ds-406/slides/day3.md

- **Session 1: Selection into adoption**
  - Explain how keen units adopting first bias a comparison
  - Show the bias of adopter against non-adopter and before-after comparisons
  - Name what an estimator must hold fixed
  - [Lab 3.1: How the naive comparison overstates (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D3_1_selection.ipynb)
- **Session 2: Reading a phased rollout for the committee**
  - Choose the controls, base window, horizon and weights for a phased rollout with a training week
  - Read an event study of a rollout for anticipation, peak and fade
  - Report the staggered estimate with its interval and limits, and the fixed-effects number only as contrast
  - [Lab 3.2: The drafting assistant's phased rollout, read for the committee (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D3_2_staggered_rollout.ipynb)
- **Session 3: Who gains and who loses**
  - Estimate effects by office size, region and applicant group
  - Find harm to one group hidden by the average
  - Report subgroup results without fishing
  - [Lab 3.3: Effects by office and citizen group (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D3_3_who_gains.ipynb)
- **Session 4: Effects that spill or fade**
  - Test whether an effect fades after the first weeks
  - Test for spillover to untreated neighbouring offices
  - Build a sensitivity table for the main estimate
  - [Lab 3.4: Fading, spillover and the sensitivity table (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D3_4_fade_spill.ipynb)

### Day 4: From estimate to decision

Slides: https://sdaiaacademy.github.io/ds-406/slides/day4.md

- **Session 1: Value with uncertainty**
  - Express a value case as a distribution, not a point
  - Propagate an effect interval through costs and benefits
  - Find the probability of breaking even and the break-even adoption rate
  - [Lab 4.1: A value case as a distribution (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D4_1_value_case.ipynb)
- **Session 2: A programme view for leadership**
  - Choose the few numbers a committee needs to decide
  - Show targets, intervals and a counterfactual line on one screen
  - Avoid views that present activity as success
  - [Lab 4.2: One screen for the committee (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D4_2_programme_view.ipynb)
- **Session 3: Reviewing an impact report**
  - Find the seeded flaws in an impact report
  - Grade each claim as supported, partly supported or unsupported
  - Re-run claims from the data and write the decision memo
  - [Lab 4.3: Review the vendor's report (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D4_3_report_review.ipynb)
- **Session 4: Stop, continue or scale**
  - Write a two-page brief with one recommendation
  - Say uncertainty in plain words
  - Rehearse a three-minute version
  - [Lab 4.4: The brief and its three-minute version (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D4_4_brief.ipynb)

### Capstone: Capstone: the impact briefing

Slides: https://sdaiaacademy.github.io/ds-406/slides/capstone.md

## Capstone

An impact evaluation and value case for one of three synthetic programmes, or an approved, anonymised employer programme, in a public repository whose README reports estimates with intervals, then a ten-minute briefing with questions

**What you submit:** A public GitHub repository link. Its README reports the estimates with 95% intervals, the value case with the probability of breaking even, and the recommendation; the repository holds the measurement plan with its fingerprint and the date it was fixed, before the data were released, the notebook, the sensitivity table and the two-page brief. Then a ten-minute briefing to a panel playing the executive committee, questions included, in which the participant re-runs one estimate the panel selects.

**Rubric:**

- Design: 25%
- Analysis: 25%
- Value case: 15%
- Communication: 25%
- Reproducibility: 10%

## Outcomes

- **LO1** Prepare an outcome framework that separates activity, speed, quality and value and links each measure to a programme claim, given the programme charter and the operational data available (Applied) Evidence: a logic model and a measure table with source and owner
- **LO2** Design an evaluation for a programme before rollout, choosing among randomised, stepped-wedge and encouragement designs and setting unit, duration and power, given the constraint that every office receives the tool within a year (Performance) Evidence: a measurement plan with a power simulation, fixed before the capstone data are released
- **LO3** Estimate the effect of a completed rollout while correcting for selection into adoption, and test the result's sensitivity, given a weekly panel of 24 offices in which the keenest adopted first (Performance) Evidence: a notebook with an event-study plot, the naive comparison for contrast, effects by office and citizen group, and a sensitivity table
- **LO4** Build a value case that carries the effect's uncertainty through costs, benefits and break-even, given an effect interval, licence and review costs and adoption rates (Performance) Evidence: a simulated return distribution with the probability of breaking even
- **LO5** Evaluate an impact report from a vendor or internal team and decide whether it supports scaling, given a report with seeded flaws such as a self-selected pilot and a survey-only outcome (Performance) Evidence: a graded review and a scaling decision memo
- **LO6** Present programme impact to leadership with uncertainty in plain words and one clear recommendation, given a panel playing the executive committee (Performance) Evidence: a two-page brief and a ten-minute briefing scored on a rubric

## Tools

- **Analysis language and notebooks:** Python with Jupyter or marimo, R with Quarto
- **Panel and difference-in-differences estimation:** linearmodels, statsmodels, did for R, fixest for R
- **Power and value simulation:** NumPy, R, a spreadsheet with scenario tables
- **Programme views and briefs:** Quarto, Apache Superset, Metabase

## Prerequisites

- DS-302 Online Experiments and A/B Testing
- DS-303 Causal Inference from Observational Data
- Estimates a difference-in-differences model and reads an event-study plot
- Runs a power calculation by simulation

## Sources

### Programme evaluation and measured gains

- [HM Treasury: The Magenta Book, central government guidance on evaluation](https://www.gov.uk/government/publications/the-magenta-book)
- [METR (2025): Measuring the impact of early-2025 AI on experienced open-source developer productivity](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)
- [Brynjolfsson, Li and Raymond: Generative AI at work (NBER working paper 31161)](https://www.nber.org/papers/w31161)

### Designs before the rollout

- [Hussey and Hughes (2007): Design and analysis of stepped wedge cluster randomized trials, Contemporary Clinical Trials](https://doi.org/10.1016/j.cct.2006.05.007)
- [Hemming, Haines, Chilton, Girling and Lilford (2015): The stepped wedge cluster randomised trial: rationale, design, analysis, and reporting, BMJ](https://doi.org/10.1136/bmj.h391)
- [Angrist, Imbens and Rubin (1996): Identification of causal effects using instrumental variables, JASA](https://doi.org/10.1080/01621459.1996.10476902)

### Estimating a rollout that happened

- [Callaway and Sant'Anna (2021): Difference-in-differences with multiple time periods, Journal of Econometrics](https://doi.org/10.1016/j.jeconom.2020.12.001)
- [Goodman-Bacon (2021): Difference-in-differences with variation in treatment timing, Journal of Econometrics](https://doi.org/10.1016/j.jeconom.2021.03.014)
- [Rambachan and Roth (2023): A more credible approach to parallel trends, Review of Economic Studies](https://doi.org/10.1093/restud/rdad018)

### Tools

- [linearmodels documentation](https://bashtage.github.io/linearmodels/)
- [statsmodels: cohens_kappa](https://www.statsmodels.org/stable/generated/statsmodels.stats.inter_rater.cohens_kappa.html)
- [did for R (CRAN)](https://cran.r-project.org/package=did)
- [fixest for R (CRAN)](https://cran.r-project.org/package=fixest)
- [marimo](https://marimo.io/)
- [Quarto](https://quarto.org/)
- [Apache Superset](https://superset.apache.org/)
- [Metabase](https://www.metabase.com/)

### National references

- [AI Adoption Framework (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Files/AIAdoptionFramework.pdf)
- [Data Management and Personal Data Protection Standards (National Data Management Office, SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/DataManagementPersonalDataProtectionStandards.pdf)
- [Personal Data Protection Law (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf)
- [Implementing Regulation of the Personal Data Protection Law (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/ImplementingRegulationPersonalDataProtectionLaw.pdf)
- [AI Ethics Principles (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/ai-principles.pdf)

---

SDAIA Academy · Data Science Track · Measuring the Impact of Data and AI Programmes

Course version 2027.2.1 · engine 1.0.4 · built 2026-12-15 · commit 435cfbe
