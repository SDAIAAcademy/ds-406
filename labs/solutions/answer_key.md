# Answer key for trainers

All numbers come from the solution runs in full mode (seed 406). Quick mode gives slightly
different intervals. The planted truth is in `data/truth.json`; `prepare_data.py` documents what
was planted and why.

## What was planted

| Planted | Truth | Where participants find it |
|---|---|---|
| Selection: keen offices faster and first to adopt | pre-period minutes 53.8 (pilot) to 66.5 (not yet) | Labs 1.4, 3.1 |
| Drift in every office, and a summer bump | about -0.12 minutes a week | Lab 3.1 |
| The drafting assistant's effect on minutes per decision | -7.05 overall; -8.49 in weeks 0 to 7; -6.54 from week 8 | Labs 3.2, 3.4 |
| Training week slower | +1.5 minutes | Lab 3.2 |
| Effect by size and group | small 1.25×, large 0.85×; individual 0.6×, developer 1.2× | Lab 3.3 |
| Returns for correction | individual +3.0 points, business -1.2, developer -1.0 | Lab 3.3 |
| Spillover to untreated offices | -1.0 minute times the share of the region's other offices treated | Lab 3.4 |
| Survey over-reporting | reported 18.0 minutes (volunteers 20.1) against about 7.5 measured | Lab 1.4 |
| Lenient rater and unblinded manager | rater B +0.35 points; manager gap 0.8 against blind 0.5 | Lab 1.3 |
| Data-sharing platform ICC | 0.121 | Lab 2.1 |
| Chatbot | compliers 22%, always-takers 8%; complier effect -8 points | Lab 2.3 |

## Results by lab

| Lab | Key results |
|---|---|
| 1.1 | five claims C1 to C5; logic model with five levels; no activity count among outcomes |
| 1.2 | drafts tripled in the second half; individual applicants' returns 10.5% without the drafting assistant, 13.0% with it |
| 1.3 | percent agreement 0.72; Cohen's kappa 0.44; weighted kappa 0.52; blind gap +0.5 (permutation p about 0.05); manager +0.8 |
| 1.4 | reported 18.0 minutes saved; measured about 6 to 10 by office; the gap is larger in volunteer offices (13.1 against 9.4) |
| 2.1 | ICC 0.109 (0.055 to 0.143); design effect 105; 22,932 applications worth 219; MDE 2.38 days (0.23 ignoring clustering) |
| 2.2 | one trial -0.66 (se 0.19); power 0.90 for -0.7 days with six steps; false positives 0.056; parallel 12 and 12: power 0.32 |
| 2.3 | users minus non-users -15.5 points; ITT -1.39 (se 0.62); first stage 22.2 points; complier effect -6.3 (-11.7 to -0.8) |
| 2.4 | plan fingerprint 3fd0deaf…; one changed word gives e169db1e…; staff notice 106 words |
| 3.1 | adopters against non-adopters, weeks 27 to 30: -13.3 (truth -7.8); pilot before-after -9.5, untreated -1.3, difference -8.3 (truth -9.0) |
| 3.2 | training week +1.75; leads +0.27; cohort 18 by hand -8.278; overall -5.92 (-6.65 to -5.45), about -10%; TWFE -7.79 (se 0.43) |
| 3.3 | small -7.0, medium -5.5, large -5.9; East -7.6, others -5.5 to -5.8; individual -4.0, business -7.1, developer -8.7 minutes; returns individual +2.6 (0.05 to 5.2), all groups +0.4 (-0.9 to 1.5) |
| 3.4 | fade +1.82 (1.44 to 2.14); spillover -1.53 (se 0.62); spillover-corrected -7.15; sensitivity rows from -5.8 to -7.8 |
| 4.1 | 140,511 decisions; use 77%; fixed cost SAR 1.63 m; net median SAR +0.02 m (90%: -0.43 to +0.50 m); P(break even) 53%, 91% with templates fixed; use for 50%: 76%, for 80%: 87% |
| 4.2 | -10% against -40%; individual +2.6 points; 53%; 77%; weeks 49 to 52: observed 47.4, without the drafting assistant 51.8 |
| 4.3 | main flaws R1 before-after, R2 self-report, R3 activity, R4 unblinded, R5 self-report, R6 selection, R7 extrapolation; R1 and R4 partly, the rest unsupported; R1 re-run -16%; R4 blind +0.5. R6 is not "partly": it gives no figure from before the launch, 6.9 of its 15.2 minutes are the pilot offices' head start, and the 8.3 that remain are the R1 re-run again |
| 4.4 | recommendation: continue with conditions; three-minute script 306 words |

Why the main Day 3 interval misses the truth: the planted spillover improves the not-yet offices
used as controls. Lab 3.4's correction moves the estimate onto the truth. Two-way fixed effects
lands near the truth only because two biases offset; do not let participants conclude it is the
better estimator.

## Capstone

Each participant gets a seed. Print the planted parameters for a seed, from `labs/`:

```
uv run python capstone/starter.py --programme drafting --seed 1234 --truth
```

| Programme | Planted, varying with the seed | What a good analysis recovers |
|---|---|---|
| Drafting assistant | effect scale 0.6 to 1.2 of the labs' effect; returns for individual applicants +0, +2 or +3 points; spillover 0 to -1.5 | the staggered estimate with not-yet controls, a sensitivity table, the subgroup harm when planted and its absence when not |
| Chatbot | compliers 15% to 30%; always-takers 4% to 10%; complier effect -2 to -10 points | ITT, first stage and complier effect with an interval; the naive comparison for contrast |
| Data-sharing platform | effect -0.5 to -2.5 days; drift 0 to -0.04 days a week; office sd 2.3, residual 6.2 | a stepped-wedge analysis with week effects and cluster standard errors; the design effect in the plan |

Check in each repository that the commit adding `plan.md` precedes the commit adding
`data/RELEASE.md`, and that the fingerprint in `RELEASE.md` matches the committed plan
(`tr -d '\r' < plan.md | sha256sum`; the starter hashes the text with Unix line endings, so a plan
saved with Windows line endings fails a plain `sha256sum plan.md`). A changed plan is acceptable when the change log says what changed and why.
