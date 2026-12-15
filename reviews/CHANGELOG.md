# Changes

## 2027.2.0 (2026-12-15)

Source: the alignment of the Data Science learning path (one owner per concept, exam-style practice, a common pace).

- Re-aimed: Day 2, session 1 is now "Choosing a design the rollout can run". `icc-idea` (the estimator of the intraclass correlation) is replaced by `rollout-rules` (which designs the one-year rule allows); `design-effect` is a recall of DS-205; new `waitlist-half-year` (a half-year waitlist detects almost what a year-long parallel trial would). Lab 2.1 is now "A design the data-sharing platform rollout can run": the estimator is given, the design effect is a recall, and a new step compares parallel and waitlist designs (new reference `d2_1_designs`).
- Re-aimed: Day 3, session 2 is now "Reading a phased rollout for the committee": `group-time` and `twfe-contrast` recall DS-303; new `rollout-choices` (controls, base window, horizon, weights) and `committee-sentence` (the result in three sentences). Lab 3.2 is now "the drafting assistant's phased rollout, read for the committee", with a closing three-sentence write-up.
- Recalls: `itt-first-stage` (analysis as assigned and take-up, DS-205) and `why-fix-plan` (pre-registration, DS-205).
- Pace: on-slide explanation added on day 4 (terms defined, acronyms spelled out, what each number means) and two lines on day 3.
- Questions: 20 exam-style practice questions added (`q-d*-x-*`); the earlier short questions moved to the checkpoint pool.
- Case names: the case organisation, its three programmes and the vendor are described instead of named (a municipal services authority; the permit-decision drafting assistant, the citizen service chatbot and the data-sharing platform; an analytics vendor). The helper module is now `labs/municipal.py`, quick mode is `DS406_QUICK=1`, the data-sharing platform slide is `platform-brief`, the capstone options are `drafting`, `chatbot` and `platform`, and the data files `drafting_charter.md`, `vendor_report.md`, `platform_pre.csv` and `chatbot_trial.csv`, the columns `drafted_with_assistant` and `used_chatbot` and the figures `assets/drafting_*.png` have descriptive names. Data regenerated with the same seed: no number changed.
