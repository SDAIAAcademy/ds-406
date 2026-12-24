---
course: "Measuring the Impact of Data and AI Programmes"
code: "DS-406"
version: "2027.5.1"
deck: "day3"
day: 3
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-406/slides/day3.html"
---

# Measuring the Impact of Data and AI Programmes

## Day 3: After the rollout

#### [day3#title] After the rollout

*SDAIA Academy · Measuring the Impact of Data and AI Programmes*

Day 3

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-406

#### [day3#agenda] After the rollout

*Today*

- **Session 1 · Selection into adoption**: The keenest offices adopted first, so simple comparisons flatter the tool
- **Session 2 · Reading a phased rollout for the committee**: The staggered estimator applied to a rollout: controls, base window, horizon and weights, and the result in three sentences
- **Session 3 · Who gains and who loses**: Effects by office and applicant group, and the harm an average can hide
- **Session 4 · Effects that spill or fade**: Novelty that wears off, neighbours that benefit, and the sensitivity table

#### [day3#review-day2] Which design would have avoided today's problem?

*Review of Day 2*

**Question:** Had the director of permit offices asked you before the drafting assistant's rollout, with every office to be equipped within a year, which design would you have proposed?

- A. Twelve offices now, twelve never
- B. Volunteers first, the rest when ready
- C. A randomised text-message encouragement
- D. A stepped wedge with the order of offices drawn at random

### Session 1: Selection into adoption

#### [day3#s1] Selection into adoption

*Session 1*

- Explain how keen units adopting first bias a comparison
- Show the bias of adopter against non-adopter and before-after comparisons
- Name what an estimator must hold fixed

Course map: Day 3 of 4, session 1 of 4

#### [day3#rollout-waves] The drafting assistant reached the offices in four waves

*What happened*

| Wave | Go-live week | Offices | How chosen |
| --- | --- | --- | --- |
| Pilot | 10 | 5 | volunteered |
| Second | 18 | 6 | keen, chosen by the director |
| Third | 26 | 6 | by the director |
| Fourth | 40 | 4 | by the director |
| Not yet | - | 3 | next year |

#### [day3#faster-before] How fast was each wave in weeks 1 to 9, before any office had the tool?

*Handling minutes per decision*

| Item | Value |
| --- | --- |
| Pilot, week 10 | 53.8 min |
| Week 18 | 59.1 min |
| Week 26 | 59.3 min |
| Week 40 | 62.4 min |
| Not yet | 66.5 min |

> **Selection into adoption:** the units that take up a programme first differ from the others before it does anything.

#### [day3#naive-cross] Adopters are 13.3 minutes faster than the others. How much of that is the tool?

*Weeks 27 to 30*

- **-13.3** minutes: office-weeks with the drafting assistant minus without
- **-7.8** the truth for those office-weeks
- **-5.6** minutes of bias, all selection

#### [day3#before-after] The pilot offices got 9.5 minutes faster. What else could have done that?

*The same offices, weeks 12 to 17 against weeks 1 to 9*

- Pilot offices: **-9.5** minutes.
- Offices without the drafting assistant, the same weeks: **-1.3**.
- The difference of the two: **-8.3**; the truth: **-9.0**.

- **Shared drift.** A change that every office shares. Offices never on the drafting assistant went from 66.7 minutes in weeks 1 to 4 to 59.6 in weeks 49 to 52: the case system matures for everyone.

#### [day3#two-biases] Three comparisons, one truth

*Side by side*

| Comparison | Estimate | Truth | Bias | Source |
| --- | --- | --- | --- | --- |
| Adopters against non-adopters, weeks 27-30 | -13.3 | -7.8 | -5.6 | selection |
| Pilot before-after, weeks 12-17 | -9.5 | -9.0 | -0.6 | shared drift |
| Before-after minus the untreated offices' change | -8.3 | -9.0 | +0.7 | mostly weighting |

> **Hold two things fixed:** each office's own level, and each week's shared change.

#### [day3#what-hold-fixed] What does even the corrected comparison take on trust?

*After the correction*

- Without the drafting assistant, adopters would have moved like the not-yet offices: parallel trends.
- The weeks before go-live can support it; nothing tests it after.
- Keen offices that also improve faster would bias even the best estimator: say so in the brief.

#### [day3#check-selection] Why is the dashboard's comparison too good?

*Checkpoint*

**Question:** The deputy chief executive's dashboard shows that offices using a new inspection-scheduling tool handle files 12 minutes faster than offices without it. The tool reached volunteer offices first. What is the main reason to doubt the 12 minutes?

- A. Too few offices have adopted to be sure
- B. The volunteer offices were faster before the tool
- C. The first weeks after adoption are always the best
- D. Officers over-report their savings

#### [day3#lab-3-1] How the naive comparison overstates

Lab 3.1 · 25 min

Show how comparing adopters with non-adopters, and pilot offices before and after, overstates the drafting assistant's effect against the known truth.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D3_1_selection.ipynb)

- [ ] Who adopted first (5 min)
- [ ] Adopters against non-adopters (6 min)
- [ ] Before and after in the pilot offices (7 min)
- [ ] The two biases side by side (7 min)
- [ ] ✱ Stretch: Match on minutes before the rollout: does it fix it?

### Session 2: Reading a phased rollout for the committee

#### [day3#s2] Reading a phased rollout for the committee

*Session 2*

- Choose the controls, base window, horizon and weights for a phased rollout with a training week
- Read an event study of a rollout for anticipation, peak and fade
- Report the staggered estimate with its interval and limits, and the fixed-effects number only as contrast

Course map: Day 3 of 4, session 2 of 4

#### [day3#group-time] Compare each wave with the offices not yet treated, week by week

*One estimator for all the waves*

1. **Wave g, week t** change from its base window to week t
2. **Not-yet offices** the same change, same weeks
3. **Effect (g, t)** one group-time effect

> **Recap.** Average the effects after go-live and you have the staggered estimate, for units that start at different times.

#### [day3#training-week] If the training week stays in the base, does the tool look better or worse?

*The week before go-live*

- **+0.27** minutes, average of weeks -10 to -6 before go-live
- **+1.75** minutes in the training week, against the base

The activity log shows 1,326 training hours, all in the week before go-live.

> **Anticipation:** a programme acts before it starts. Training slows officers down, so with that week in the base every later week looks faster. Leave it out.

#### [day3#one-cohort] One wave by hand matches the helper to the third decimal

*Audit the tool*

```python
# file: Lab 3.2
base = range(g - 5, g - 1)                    # 4 weeks before training
coh  = adopt == g
ctrl = (adopt > max(t, g - 1) + 1) & (adopt != g)
d_t = (m.loc[coh, t] - m.loc[coh, base].mean(axis=1)).mean()
d_c = (m.loc[ctrl, t] - m.loc[ctrl, base].mean(axis=1)).mean()
effect_gt = d_t - d_c       # wave 18, weeks 18-25: -8.28 minutes
```

> **The control set changes with the week.** An office serves as a control until its own training week begins.

#### [day3#att-result] The charter promised 40%. What did the drafting assistant save?

*All four waves together*

- **-5.9** minutes per decision: about a tenth, not 40%
- **-6.7 to -5.4** 95% interval from a bootstrap: 400 resamples of whole offices
- **-7.1** the truth: just outside the interval

Some comparison offices were already touched by their neighbours: Session 4 measures that.

#### [day3#event-study] An event study shows the effect for each week since go-live

*The shape over time*

Figure: Minutes per decision by weeks since go-live, 95% band from resampling offices; dashed: the truth.

**Before:** flat, so the comparison was fair. **Weeks 2 to 8:** the peak. **Later:** a fade.

#### [day3#twfe-contrast] Two-way fixed effects, one regression with office and week effects, says something else

*The other common estimator*

**-7.8** minutes, two-way fixed effects (standard error 0.43)

- It also uses earlier adopters as controls for later ones.
- With a fading effect, those comparisons distort the average.
- Closer to the truth here by luck: two biases offset.

> **For the report.** Give the staggered estimate as the result; put this number in an appendix, with one line on why it is not used.

#### [day3#rollout-choices] Four choices sit behind the one number the committee hears

*What the rollout forces you to decide*

| Choice | Answer for the drafting assistant | Why |
| --- | --- | --- |
| Controls | offices not yet treated, nor training | more offices than never-treated alone |
| Base window | four weeks before the training week | training slowed officers down |
| Horizon | only weeks with untreated controls left | from week 39, only the three not-yet offices remain |
| Weights | each office-week after go-live once | the average over the rollout so far |

> **Write them down before you run it.** Each one changes the number.

#### [day3#committee-sentence] Give the committee a number, its interval and its limits

*The result, in three sentences*

- "The drafting assistant saves about 6 minutes per decision, between 5.4 and 6.7, a tenth of the time, not the 40% claimed. The saving peaks in the first weeks after go-live and then fades. Comparison offices were partly exposed to their neighbours, so the saving may be somewhat larger."

> **What goes wrong.** Quoting -7.8 because it is closer to the claim. It is closer by luck.

#### [day3#check-staggered] Which offices may serve as controls?

*Checkpoint*

**Question:** To estimate the week-26 wave's effect in week 30, which offices belong in the comparison group?

- A. Every office not in the week-26 wave
- B. Every office that adopted before week 30
- C. The week-40 wave and the three not-yet offices
- D. Only the three offices never treated in the year

#### [day3#lab-3-2] The drafting assistant's phased rollout, read for the committee

Lab 3.2 · 25 min

Apply the staggered estimator to the drafting assistant's four waves: audit one wave by hand, aggregate all waves with a bootstrap interval, read the event study, and write the result in three sentences.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D3_2_staggered_rollout.ipynb)

- [ ] The training week and the base window (4 min)
- [ ] One wave by hand, to audit the helper (6 min)
- [ ] All waves, each office-week counted once, with a bootstrap interval (6 min)
- [ ] The event study: anticipation, peak and fade (6 min)
- [ ] Fixed effects for contrast, and the result in three sentences (3 min)
- [ ] ✱ Stretch: Offices never treated in the window as the only controls

### Session 3: Who gains and who loses

#### [day3#s3] Who gains and who loses

*Session 3*

- Estimate effects by office size, region and applicant group
- Find harm to one group hidden by the average
- Report subgroup results without fishing

Course map: Day 3 of 4, session 3 of 4

#### [day3#published-heterogeneity] An assistant raised support agents' output by 14% on average. For whom did it do most?

*A published staggered rollout*

- Novices gained most: 34%.
- The most experienced agents gained little.
- The average hid that spread. Who gains is a finding, not a footnote.

- **Brynjolfsson, Li and Raymond.** Generative AI at Work, NBER working paper 31161: a conversational assistant introduced in stages to 5,179 customer support agents.

#### [day3#by-size] Does the saving depend on the office's size or region?

*Minutes saved, by kind of office*

| Subgroup | Offices | Minutes | 95% interval |
| --- | --- | --- | --- |
| Small offices | 8 | -7.0 | -9.5 to -6.4 |
| Medium offices | 10 | -5.5 | -7.3 to -5.0 |
| Large offices | 6 | -5.9 | -6.9 to -5.7 |
| East region | 6 | -7.6 | -10.1 to -6.4 |
| Other regions | 5 to 7 | -5.5 to -5.8 | overlapping |

> **Description, not a finding.** Small offices gain somewhat more; regions differ within the noise.

#### [day3#by-group-minutes] Whose files gain the most minutes?

*Minutes saved, by applicant group*

| Item | Value |
| --- | --- |
| Business | -7.1 min |
| Developer | -8.7 min |
| Individual | -4.0 min |

Staggered estimates on each group's office-weeks; all 24 offices in each.

The templates were written from long, standard business and developer files. Individual applicants' files vary.

#### [day3#hidden-harm] Day 1's raw table showed a gap in returns for every group. Which gaps are effects?

*Returned within 30 days*

| Applicant group | Effect, points | 95% interval |
| --- | --- | --- |
| All applicants | +0.4 | -0.9 to +1.5 |
| Business | -2.0 | -3.4 to -0.7 |
| Developer | -0.8 | -3.8 to +2.1 |
| Individual | **+2.6** | **+0.1 to +5.2** |

> **One more return in every 40 decisions** for citizens who are neither businesses nor developers, behind an average that shows no change.

#### [day3#honest-subgroups] Say how many subgroups you looked at, and which you planned

*Reporting subgroups*

- 13 estimates: 3 sizes, 4 regions, 3 groups for minutes, 3 groups for returns.
- At 95%, about one interval in 20 misses by chance: the problem of multiple comparisons.
- Applicant groups were planned: Day 1 already showed the raw return gap.

- **In the brief.** Planned subgroups as findings; the others as description, with the count.

#### [day3#check-subgroups] What goes in the brief?

*Checkpoint*

**Question:** Your table shows the East region gaining the most minutes, and individual applicants getting more returns. Neither result changes the average much. What should the brief say?

- A. Scale fastest in the East, where the drafting assistant works best
- B. Only the average, since subgroups are uncertain
- C. Neither, after a correction for 13 comparisons
- D. The harm to individual applicants as a finding; regions as description

#### [day3#lab-3-3] Effects by office and citizen group

Lab 3.3 · 25 min

Estimate effects by office size, region and citizen group (individual, business and developer applicants) and check whether the average hides harm to one group.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D3_3_who_gains.ipynb)

- [ ] Minutes by office size and region (6 min)
- [ ] Minutes and returns by applicant group (7 min)
- [ ] The harm the average hides (6 min)
- [ ] A subgroup table that is honest about chance (6 min)
- [ ] ✱ Stretch: Days to decision by applicant group

### Session 4: Effects that spill or fade

#### [day3#s4] Effects that spill or fade

*Session 4*

- Test whether an effect fades after the first weeks
- Test for spillover to untreated neighbouring offices
- Build a sensitivity table for the main estimate

Course map: Day 3 of 4, session 4 of 4

#### [day3#novelty] The first eight weeks save 7.8 minutes. How much of that lasts?

*Early weeks against later weeks*

- **-7.8** minutes, weeks 0 to 7
- **-6.0** minutes, weeks 8 to 20
- **+1.4 to +2.1** 95% interval of the change, about 1.8 minutes

> **Recap.** A gain that comes from being new, and fades, is a novelty effect.

#### [day3#spillover-idea] When neighbours adopt, untreated offices improve too, and the estimate shrinks

*Spillover between offices*

- Offices of a region share templates and a coordinator.
- The drafting assistant's letter templates travel to offices without it.
- The comparison offices get faster: treated minus control is too small.

- **The test.** On untreated office-weeks only, regress minutes on the share of the region's other offices that have the drafting assistant, with office and week effects.

#### [day3#spillover-result] Take the spillover out of the controls: what does the estimate become?

*Correcting the controls*

| Item | Value |
| --- | --- |
| Main estimate | -5.9 min |
| Spillover-corrected | -7.2 min |
| Truth | -7.1 min |

Spillover: -1.5 minutes when all neighbours have the drafting assistant (standard error 0.6; planted: -1.0).

#### [day3#sensitivity-table] Change one choice at a time: does the answer survive?

*Other reasonable choices*

| What changes | Minutes | 95% interval |
| --- | --- | --- |
| Main: not-yet controls, training week excluded, 4-week base | -5.9 | -6.7 to -5.4 |
| Never-treated offices only as controls | -5.8 | -6.5 to -5.3 |
| Training week left in the base | -6.4 | -7.2 to -5.8 |
| 2-week base window | -6.0 | -6.8 to -5.5 |
| Without the five volunteer offices | -6.3 | -7.3 to -5.5 |
| Spillover-corrected controls | -7.2 | -7.8 to -6.7 |
| Two-way fixed effects, for contrast | -7.8 | -8.6 to -7.0 |

A sensitivity table: every reasonable version saves 5 to 8 minutes, never 40%.

#### [day3#what-to-report] The answer for the committee, in four lines

*Putting Day 3 together*

1. The drafting assistant saves about 6 to 7 minutes a decision, a tenth of officer time on a file.
2. The saving is largest in the first weeks and settles near 6 minutes.
3. Individual applicants' decisions are returned more often, and we can fix it.
4. The vendor's comparisons overstate it: selection and the novelty window.

#### [day3#check-spill] Which way does spillover push the estimate?

*Checkpoint*

**Question:** Offices not yet on the drafting assistant copied its letter templates from neighbouring offices and got faster. What does that do to the staggered estimate that uses them as controls?

- A. Makes the effect look larger than it is
- B. Nothing: the estimator removes it
- C. Makes the effect look smaller than it is
- D. Widens the interval but leaves the estimate unbiased

#### [day3#lab-3-4] Fading, spillover and the sensitivity table

Lab 3.4 · 25 min

Test whether the effect decays after eight weeks or spills to neighbouring offices, correct the controls, and build the sensitivity table.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D3_4_fade_spill.ipynb)

- [ ] Early against late weeks (6 min)
- [ ] Spillover to untreated offices in the same region (7 min)
- [ ] Correct the controls and estimate again (5 min)
- [ ] The sensitivity table (7 min)
- [ ] ✱ Stretch: A novelty test on the last cohort alone

#### [day3#wrap-up] After the rollout

*Day 3 in three lines*

- **Selection first.** Keen units adopt first; compare each wave with the not-yet treated.
- **Who, and when.** Averages hide harm and novelty; split by planned groups and by weeks.
- **Sensitivity.** Report the range across reasonable choices, and check the controls are clean.

#### [day3#next] From estimate to decision: money, a view, a vendor's report, a brief

*Tomorrow*

- Read `labs/data/vendor_report.md`, the vendor's impact report, once.
- Choose your capstone programme: the drafting assistant, the citizen service chatbot or the data-sharing platform.
- Bring your lift sentence.
