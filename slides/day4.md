---
course: "Measuring the Impact of Data and AI Programmes"
code: "DS-406"
version: "2027.1.0"
deck: "day4"
day: 4
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-406/slides/day4.html"
---

# Measuring the Impact of Data and AI Programmes

## Day 4: From estimate to decision

#### [day4#title] From estimate to decision

*SDAIA Academy · Measuring the Impact of Data and AI Programmes*

Day 4

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-406

#### [day4#agenda] From estimate to decision

*Today*

- **Session 1 · Value with uncertainty**: A value case as a distribution of outcomes, with the chance of breaking even
- **Session 2 · A programme view for leadership**: One screen with targets, intervals and what would have happened without the tool
- **Session 3 · Reviewing an impact report**: Grade a vendor's claims against the evidence and decide whether they support scaling
- **Session 4 · Stop, continue or scale**: One recommendation, its conditions, and uncertainty in plain words

#### [day4#review-day3] Which number goes into next year's value case?

*Review of Day 3*

**Question:** Sayigh saved about 7.8 minutes a decision in its first eight weeks and about 6 afterwards. The vendor measured the pilot's first six weeks. Which effect should a value case for next year use?

- A. 7.8 minutes, what Sayigh can do
- B. About 6 minutes, the effect after the first weeks
- C. 6.9 minutes, the midpoint
- D. 9.5 minutes, the pilot's own change

### Session 1: Value with uncertainty

#### [day4#s1] Value with uncertainty

*Session 1*

- Express a value case as a distribution, not a point
- Propagate an effect interval through costs and benefits
- Find the probability of breaking even and the break-even adoption rate

#### [day4#three-promises] Three numbers for Sayigh's yearly value, and only one has a range

*What Sayigh is worth*

- **SAR 6.0 m** the charter's promise, C5
- **SAR 3.4 m** the vendor's report, R7: 18% of officer time at 24 offices
- **SAR 0.0 m** net, typical year; -0.4 to +0.5 m in 90% of simulated years, Lab 4.1

#### [day4#value-inputs] Each input has a source, and the uncertain ones have a range

*Lab 4.1, step 1*

| Input | Value | Source |
| --- | --- | --- |
| Decisions a year, 24 offices | 140,511 | case system |
| Effect, minutes per decision | 400 bootstrap draws, around -5.9 | Lab 3.2 |
| Decisions drafted with Sayigh | 77%, weeks 8+ after go-live | Sayigh logs |
| Saved minutes that go to other work | 60% to 100%, most likely 80% | owner's judgement |
| Returns by applicant group | estimate and interval | Lab 3.3 |
| Officer minute; a return | SAR 2.6; SAR 180 | charter |
| Licence, integration, blind review | SAR 1.63 m a year | charter |

#### [day4#value-formula] Draw every uncertain input together, and compute the year many times

*Lab 4.1, step 2*

```python
# file: Lab 4.1
eff = rng.choice(EFFECT_DRAWS, n)              # minutes, from the bootstrap
red = rng.triangular(0.6, 0.8, 1.0, n)         # share of time redeployed
use = rng.normal(0.77, 0.04, n).clip(0, 1)     # share drafted with Sayigh
benefit = decisions * -eff * (use / 0.77) * red * 2.6
returns = sum(d_g * rng.normal(est_g, sd_g, n) * 180 for each group g)
net = benefit - returns - 1_630_000
```

#### [day4#value-distribution] As it is, a year pays back about half the time; fixing one harm makes it very likely

*Lab 4.1, steps 2 and 3*

Figure: 20,000 simulated years. As is: median SAR +0.02 m, P(break even) 53%. Templates fixed: 91%.

#### [day4#break-even-use] At 87% use, a year pays back four times in five

*Lab 4.1, step 4*

- **77%** decisions drafted with Sayigh now
- **76%** use at which a year pays back half the time
- **87%** use for four years in five

> **A lever, not a forecast.** The committee can set a use target and buy a known chance of paying back.

#### [day4#dvr] National standards ask for payback and return on investment; give them as distributions

*National references*

- **NDMO Data Value Realization.** Each data use case documented with its projected payback period and return on investment.
- **SDAIA AI Adoption Framework.** Link each initiative to measurable outputs such as work hours saved, and evaluate its return on investment.

#### [day4#check-value] What should you tell the committee?

*Checkpoint*

**Question:** Mujib's value case gives a median net value of SAR 0.4 million a year, with 30% of simulated years below zero. The deputy chief executive asks whether Mujib pays for itself. What is the best answer?

- A. Yes, it earns SAR 0.4 million a year
- B. No, it can lose money
- C. Probably: about seven years in ten, at a typical SAR 0.4 million
- D. We cannot say until the interval excludes zero

#### [day4#lab-4-1] A value case as a distribution

Lab 4.1 · 25 min

Propagate the effect interval through costs and benefits, find the probability of breaking even and the break-even adoption rate.

[D4_1_value_case.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D4_1_value_case.ipynb)

- [ ] Inputs and their uncertainty (5 min)
- [ ] One year's net value, simulated (8 min)
- [ ] The probability of breaking even (5 min)
- [ ] The break-even adoption rate (7 min)
- [ ] ✱ Stretch: Which input matters most? A one-at-a-time table

### Session 2: A programme view for leadership

#### [day4#s2] A programme view for leadership

*Session 2*

- Choose the few numbers a committee needs to decide
- Show targets, intervals and a counterfactual line on one screen
- Avoid views that present activity as success

#### [day4#vendor-dashboard] The vendor's dashboard showed activity; none of it answers the decision

*What the committee saw before*

- Drafts generated: rises whatever happens to decisions.
- Logins and satisfaction: from volunteers.
- Minutes saved, self-reported: more than twice what the logs show.

- **The committee's question.** Keep Sayigh as it is, keep it with conditions, or stop it?

#### [day4#four-numbers] Four numbers bear on the decision

*Lab 4.2, step 1*

- **-10%** officer time per decision; target -40%
- **+2.6** points of returns, individual applicants
- **53%** chance a year pays back
- **77%** decisions drafted with Sayigh; promised 90%

#### [day4#programme-view] One screen: the counterfactual line, the target, who pays, and the odds

*Lab 4.2, the screen*

Figure: Dashboard of four panels under four headline numbers: observed minutes per decision falling below a dashed line of estimated minutes without Sayigh from week 10 on; the effect at -10% with a short interval far from the -40% target and the -18% vendor claim; returns by group with individual applicants above zero in red; a histogram of net value centred on zero

#### [day4#counterfactual] Draw what would have happened, or the drift is credited to the programme

*Lab 4.2, step 2*

- All offices fell from 58.7 to 47.4 minutes over the year.
- Without Sayigh: 51.8 by weeks 49 to 52.
- Sayigh's part: **4.5 minutes**; the rest is the case system maturing.

- **A line, not a sentence.** A trend chart without the counterfactual line invites the before-after reading the committee will make anyway.

#### [day4#view-rules] Four rules for the screen

*Lab 4.2, steps 3 and 4*

- **Intervals next to targets.** The gap between promise and result is seen, not argued.
- **Harm in a colour of its own.** A group whose interval lies entirely on the wrong side stands out.
- **Value as a distribution.** The chance of paying back in the title.
- **No activity counts.** Except use, when the decision depends on it.

#### [day4#check-view] What should Manhal's screen show first?

*Checkpoint*

**Question:** Manhal's first quarterly view must help the committee decide whether to continue its rollout. Which headline belongs at the top?

- A. Records pulled through Manhal this quarter
- B. Change in days to decision for files needing other agencies' records, with its interval
- C. Share of officers who say Manhal saves them time
- D. Days to decision this quarter against last

#### [day4#lab-4-2] One screen for the committee

Lab 4.2 · 25 min

Design a one-screen view with targets, intervals and a counterfactual line for the executive committee.

[D4_2_programme_view.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D4_2_programme_view.ipynb)

- [ ] What the committee decides, and the four numbers (5 min)
- [ ] Observed against the counterfactual line (8 min)
- [ ] Intervals and the target (6 min)
- [ ] Quality by group and the value case (6 min)
- [ ] ✱ Stretch: The same view as a Quarto page

### Session 3: Reviewing an impact report

#### [day4#s3] Reviewing an impact report

*Session 3*

- Find the seeded flaws in an impact report
- Grade each claim as supported, partly supported or unsupported
- Re-run claims from the data and write the decision memo

#### [day4#flaw-catalogue] Seven flaws cover most impact reports, and you have met all of them

*Lab 4.3, step 1*

| Flaw | What it does | Met on |
| --- | --- | --- |
| Before and after, no comparison | counts shared drift as effect | Day 3 |
| Self-selected comparison | credits the units' own advantage | Day 3 |
| Novelty window | measures only the best weeks | Day 3 |
| Self-report as measurement | perceived gains, more than twice the logs | Day 1 |
| Activity as outcome | use rises whatever happens | Day 1 |
| Unblinded rating | expectation enters the score | Day 1 |
| Extrapolation | scales a biased point, no costs | Day 4 |

#### [day4#grades] Two claims partly hold; none holds as stated

*Lab 4.3, step 2*

| Claim | Main flaw | Grade |
| --- | --- | --- |
| R1 · 18% faster decisions in the pilot | before-after; novelty | partly |
| R2 · officers save 21 minutes | self-report | unsupported |
| R3 · 10,284 drafts | activity | unsupported |
| R4 · quality +0.8 points | unblinded rater | partly |
| R5 · satisfaction 4.0 of 5 | self-report; activity | unsupported |
| R6 · 43.5 against 58.7 minutes | selection | unsupported |
| R7 · SAR 3.4 million a year | extrapolation | unsupported |

#### [day4#rerun] Re-run from the data, both partly supported claims shrink

*Lab 4.3, step 3*

- **R1 · speed.** Before-after in the pilot: -18%. Minus the change in offices without Sayigh: **-16%**, still in the pilot's first weeks. All offices over the year: about -10%.
- **R4 · quality.** Manager, who knew: +0.8 points. Blind raters: **+0.5**, on 40 decisions, at the edge of chance.

#### [day4#memo] The memo answers the question in its first sentence

*Lab 4.3, step 4*

1. The answer: the report does not support scaling immediately.
2. The two re-run claims, with numbers.
3. What the report cannot show, and why, in one paragraph.
4. What to do instead.

At most 200 words; the lab's model memo has 177.

#### [day4#check-report] How would you grade this claim?

*Checkpoint*

**Question:** An internal report on Mujib says: "Applicants who used Mujib had 40% fewer incomplete applications than those who did not." Mujib's use was voluntary. What is the main flaw?

- A. Before and after with no comparison
- B. Self-report as measurement
- C. Novelty window
- D. Self-selected comparison

#### [day4#lab-4-3] Review the vendor's report

Lab 4.3 · 25 min

Mark the seeded flaws in a vendor impact report, grade each claim, re-run two claims from the data and write the scaling decision memo.

[D4_3_report_review.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D4_3_report_review.ipynb)

- [ ] Read the report and mark the flaws (7 min)
- [ ] Grade each claim (6 min)
- [ ] Re-run two claims from the data (7 min)
- [ ] The scaling decision memo (5 min)
- [ ] ✱ Stretch: What evidence would have made R1 sound?

### Session 4: Stop, continue or scale

#### [day4#s4] Stop, continue or scale

*Session 4*

- Write a two-page brief with one recommendation
- Say uncertainty in plain words
- Rehearse a three-minute version

#### [day4#one-recommendation] One recommendation, with conditions the committee can check on a date

*Lab 4.4, step 1*

1. Rewrite the templates for individual applicants within 8 weeks; confirm in the next blind review.
2. Raise decisions drafted with Sayigh from 77% to 87% by the end of next quarter.
3. Decide on the last three offices at the next quarterly review, against both targets.

**Continue** in the 21 offices, with three conditions

#### [day4#numbers-intervals] Every number in the brief carries its interval, and traces to a cell

*Lab 4.4, step 2*

- 5.9 minutes saved per decision (95% interval 5.4 to 6.7), about 10%.
- 5.8 to 7.2 minutes across six reasonable specifications.
- 1.8 minutes smaller after the first eight weeks.
- 2.6 points more returns for individual applicants (0.1 to 5.2).
- Net value next year: SAR -0.43 m to +0.50 m in 90% of years.

#### [day4#words-scale] Say probabilities in words from one fixed scale

*Lab 4.4, step 3*

| Statement | Probability | In words |
| --- | --- | --- |
| Sayigh saves officer time | 100% | almost certain |
| Individual applicants get more returns | 98% | almost certain |
| A year pays back once the templates are fixed | 91% | very likely |
| A year pays back as it is | 53% | about as likely as not |
| Sayigh saves 40% of officer time | 0% | almost certainly not |

Scale: almost certain 95%+, very likely 80%+, likely 60%+, about as likely as not 40%+, unlikely 20%+, very unlikely 5%+.

#### [day4#three-minutes] Three minutes: recommendation, three numbers, how sure, conditions, the ask

*Lab 4.4, steps 4 and 5*

1. **Recommend** first sentence
2. **Three numbers** time, harm, money
3. **How sure** in words
4. **Conditions** with dates
5. **The ask** what to decide today

About 130 words a minute: at most 390 words. The model script has 297.

#### [day4#capstone-brief] Pick one programme, fix the plan, then receive the data

*The capstone*

- **Sayigh.** A new seed of the phased rollout: estimate, sensitivity, value case.
- **Mujib.** A new encouragement trial: complier effect and its value.
- **Manhal.** Design the rollout, then analyse its first year.

The starter releases the data only after it finds your plan file, and prints its fingerprint. An anonymised programme from your employer is possible with the trainer's approval.

#### [day4#check-words] Which sentence goes in the brief?

*Checkpoint*

**Question:** The simulation gives Manhal a 72% chance of paying back in its first year. Which sentence should the brief use?

- A. It is likely (72%) that Manhal pays back in its first year
- B. Manhal will pay back in its first year
- C. The payback is significant at the 72% level
- D. There is a 0.72 probability of payback, other things equal

#### [day4#lab-4-4] The brief and its three-minute version

Lab 4.4 · 25 min

Draft the two-page brief and rehearse a three-minute version with a partner.

[D4_4_brief.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D4_4_brief.ipynb)

- [ ] The recommendation and its conditions (5 min)
- [ ] What we know, in numbers with intervals (7 min)
- [ ] Uncertainty in plain words (5 min)
- [ ] The three-minute version (5 min)
- [ ] Rehearse with a partner (3 min)
- [ ] ✱ Stretch: Answer the committee's hardest question in two sentences

#### [day4#wrap-up] From estimate to decision

*Day 4 in three lines*

- **Value as odds.** A distribution of net value, and the chance it pays back.
- **Read reports by flaw.** Code each claim, re-run the ones the decision depends on.
- **One recommendation.** With conditions on dates, and uncertainty in words.

#### [day4#next] Capstone: the impact briefing

*Next*

- Choose your programme and write the measurement plan before running the starter.
- Push the repository with the plan, notebook, sensitivity table and brief.
- Prepare a ten-minute briefing, questions included, and be ready to re-run one estimate.
