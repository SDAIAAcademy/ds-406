---
course: "Measuring the Impact of Data and AI Programmes"
code: "DS-406"
version: "2027.5.1"
deck: "day2"
day: 2
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-406/slides/day2.html"
---

# Measuring the Impact of Data and AI Programmes

## Day 2: Design before the rollout

#### [day2#title] Design before the rollout

*SDAIA Academy · Measuring the Impact of Data and AI Programmes*

Day 2

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-406

#### [day2#agenda] Design before the rollout

*Today*

- **Session 1 · Choosing a design the rollout can run**: Which unit to randomise, which designs the one-year rollout rule allows, and what a waitlist can detect
- **Session 2 · Stepped-wedge rollouts**: When every office gets the tool within a year, randomise the order
- **Session 3 · When use cannot be forced**: Randomise the invitation, not the use, and estimate the effect among compliers
- **Session 4 · The measurement plan**: Fix the outcome, the analysis and the decision rule before any data arrive

#### [day2#review-day1] Which measure belongs next to minutes per decision?

*Review of Day 1*

**Question:** The data-sharing platform's owner proposes one success measure: days to decision. You want a second measure beside it, as you did for the permit-decision drafting assistant. Which one?

- A. Records pulled through the data-sharing platform each week
- B. Officers' rating of the data-sharing platform in a survey
- C. Returns for correction within 30 days, by applicant group
- D. Officer handling minutes per decision

### Session 1: Choosing a design the rollout can run

#### [day2#s1] Choosing a design the rollout can run

*Session 1*

- Choose a randomisation unit that contains spillover and matches the rollout
- Match the rollout's rules to the designs they allow
- Compute what a waitlist design can detect, given the design effect

Course map: Day 2 of 4, session 1 of 4

#### [day2#platform-brief] The data-sharing platform is installed office by office, and every office must have it within a year

*The programme still to come*

- Officers pull land registry and civil defence records directly.
- Applicants no longer bring those records themselves.
- Claim: decisions on these files arrive sooner.

- **What the rule forbids.** No office may wait more than a year. A design that keeps half the offices without the data-sharing platform all year is ruled out before it is drawn.

#### [day2#three-units] Randomise applications, officers or offices: what would leak in each case?

*Choosing what to randomise*

| Unit | What leaks between treated and untreated | Possible? |
| --- | --- | --- |
| Application | the same officer learns to fetch records for every file | no: installed per office |
| Officer | colleagues share the records clerk and the queue | barely |
| Office | little: own queue, own clerk | yes |

> **The leak has a name: spillover,** treatment that reaches the untreated. The comparison is contaminated, and the estimate shrinks towards zero. Randomise the unit that the tool is installed in and that contains its spillover.

#### [day2#rollout-rules] Which designs does the one-year rule leave?

*The rollout decides first*

| Design | Who waits, and how long | Meets the rule? |
| --- | --- | --- |
| Parallel trial: half with the tool, half without, for a year | 12 offices, 48 weeks | no |
| Waitlist: half now, half later | 12 offices, 24 weeks | yes: this session |
| Stepped wedge: offices switch on in turn, in random order | each office, until its step | yes: session 2 |
| Invitation: applicants are invited at random | nobody: use is invited, not forced | yes: session 3 |

> **In plain words.** Ask what the rollout allows before you ask which design is most sensitive.

#### [day2#icc-result] How alike are the files of one office?

*Days to decision, eight weeks before the platform*

> **Recap.** The intraclass correlation (ICC) is the share of all variation that lies between groups, here offices: 0 is none, 1 is all.

- **0.11** ICC of days to decision, about a tenth
- **0.06 to 0.14** 95% interval, resampling offices
- **0.12** the truth planted in the data

#### [day2#design-effect] 22,932 applications from 24 offices: worth how many independent ones?

*Files from the same office*

> **Recap.** The design effect, 1 + (files per office - 1) x ICC, divides the sample size, because files of one office resemble each other.

- **105** design effect: 1 + (956 - 1) x 0.109
- **219** effective applications out of 22,932

- **More offices, not more files.** With many applications per office, the effective sample is close to the number of offices over the ICC: 24 / 0.11. More files per office barely help.

#### [day2#mde-means] What is the smallest effect that 12 offices against 12 can find?

*Comparing the means of two groups of offices*

> **Recap.** Power is the chance that a trial finds an effect that is there. The minimum detectable effect is the smallest effect found with 80% power.

| Item | Value |
| --- | --- |
| Ignoring the design effect | 0.23 days |
| With the design effect | 2.38 days |

Two-sided 5% test, standard deviation 6.3 days.

#### [day2#waitlist-half-year] The waitlist compares for half a year. How much sensitivity does that cost?

*Minimum detectable effect, 12 offices against 12, comparing means*

| Item | Value |
| --- | --- |
| Parallel, 48 weeks | 2.38 days |
| Waitlist, 24 weeks | 2.39 days |
| Waitlist, 12 weeks | 2.41 days |

> **Why.** The effective sample is close to offices over the ICC, whatever the period. The waitlist meets the rule at no real cost, but two days is still too coarse.

#### [day2#check-units] How do you make this trial more sensitive?

*Checkpoint*

**Question:** Your power simulation for a site-randomised trial of 24 offices falls short. The ICC is 0.11 and each office handles about 950 relevant files a year. Which change helps most?

- A. Run it for two years to double the files
- B. Randomise applications instead of offices
- C. Use a one-sided test at 5%
- D. Compare each office with its own weeks before the tool

#### [day2#lab-2-1] A design the data-sharing platform rollout can run

Lab 2.1 · 25 min

Choose the randomisation unit for the data-sharing platform, apply the design effect to eight weeks of applications, and compare what a year-long parallel trial and a half-year waitlist can detect.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D2_1_design_effect.ipynb)

- [ ] Three candidate units, and what leaks between them (5 min)
- [ ] The intraclass correlation from eight weeks, with the estimator given (5 min)
- [ ] Recall: the design effect and what 12 offices against 12 detect (7 min)
- [ ] Which designs the rollout rule allows, and what a waitlist detects (8 min)
- [ ] ✱ Stretch: The intraclass correlation from a mixed model

### Session 2: Stepped-wedge rollouts

#### [day2#s2] Stepped-wedge rollouts

*Session 2*

- Lay out a stepped-wedge schedule that meets a rollout deadline
- Simulate the power of a stepped-wedge plan with office and week effects
- Compare it with a parallel cluster trial over the same weeks

Course map: Day 2 of 4, session 2 of 4

#### [day2#wedge-idea] Randomise the order, not whether: every office crosses over

*Stepped wedge*

- Four baseline weeks: no office has the data-sharing platform.
- Every eight weeks, four more offices switch on.
- By week 45 all 24 have it; the order is drawn at random.

- **Why it fits.** It meets the one-year rule, matches how installation teams work anyway, and gives each office its own before and after.

#### [day2#wedge-schedule] Six steps of four offices, after four baseline weeks

*The wedge, week by week*

| Step | Starts in week | Offices on the data-sharing platform | Weeks on it by week 52 |
| --- | --- | --- | --- |
| Baseline | 1 | 0 | - |
| 1 | 5 | 4 | 48 |
| 2 | 13 | 8 | 40 |
| 3 | 21 | 12 | 32 |
| 4 | 29 | 16 | 24 |
| 5 | 37 | 20 | 16 |
| 6 | 45 | 24 | 8 |

#### [day2#time-entangled] The simple comparison says -0.46 days. What went wrong?

*One simulated trial, with a true effect of -0.7 days*

**-0.46** days, office-weeks with the data-sharing platform minus office-weeks without

**Slower offices have more weeks with the data-sharing platform.** The draw fell that way, and that alone hides about 0.25 days of the effect.

**Office effects** remove each office's usual level. **Week effects** remove what each week did to every office: treated weeks are later weeks.

**-0.66** days, with office and week effects (standard error 0.19)

#### [day2#wedge-code] Subtract office and week means, then take one slope

*The estimator, in a balanced panel*

```python
# file: Lab 2.2
yd, xd = demean2(y), demean2(X)          # office and week effects
b = (xd * yd).sum() / (xd ** 2).sum()
score = (xd * (yd - b * xd)).sum(axis=1)  # one score per office
se = sqrt(k / (k - 1) * (score ** 2).sum()) / (xd ** 2).sum()
```

> **Standard errors clustered by office.** The weeks of one office resemble each other, so each office counts once.

> **Only 24 offices.** With so few, make the intervals slightly wider: use the t distribution with 23 degrees of freedom, one fewer than the offices.

#### [day2#wedge-power] The true effect is 0.7 days. How often does each design find it?

*1,000 simulated trials of each design*

| Item | Value |
| --- | --- |
| Parallel, 12 against 12 | 0.32 |
| Stepped wedge, six steps | 0.90 |
| Wedge with no true effect: false positives | 0.056 |

0.7 days is the smallest effect the platform's owner would act on.

#### [day2#wedge-risk] Part of the comparison runs through time, so it has weak points

*The price of the wedge*

- A trend that differs by step looks like the treatment: say, the first offices also got a new manager.
- An effect that grows with time on the data-sharing platform is averaged with short exposures.
- Late steps carry little information; dropping out of the order breaks the randomisation.

#### [day2#check-wedge] What must the analysis of a stepped wedge include?

*Checkpoint*

**Question:** Halfway through the data-sharing platform's wedge, an analyst compares all office-weeks with the data-sharing platform against all without and finds a large reduction. What is wrong with that comparison?

- A. Treated weeks are later weeks, so anything that changed over time is mixed in
- B. It uses too few office-weeks to be precise
- C. Nothing: the order was randomised, so the comparison is fair
- D. It should compare applications, not office-weeks

#### [day2#lab-2-2] Power of a six-step stepped wedge

Lab 2.2 · 25 min

Simulate the power of a six-step stepped-wedge plan across 24 offices for the data-sharing platform, and compare it with a parallel trial of 12 offices against 12.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D2_2_stepped_wedge.ipynb)

- [ ] The schedule: 24 offices, six steps (5 min)
- [ ] Simulate one trial and estimate the effect (7 min)
- [ ] Power over many simulated trials (8 min)
- [ ] Against a parallel trial of 12 and 12 (5 min)
- [ ] ✱ Stretch: A time trend nobody planned for

### Session 3: When use cannot be forced

#### [day2#s3] When use cannot be forced

*Session 3*

- Explain an encouragement design and who the compliers are
- Estimate intention to treat, take-up and the complier effect
- Say why comparing users with non-users misleads

Course map: Day 2 of 4, session 3 of 4

#### [day2#cannot-force] Applicants cannot be made to use the citizen service chatbot, so randomise the invitation

*When use cannot be forced*

1. **Randomised** a text message with a link, to half of 20,000 applicants
2. **Chosen** using the chatbot
3. **Outcome** application returned as incomplete

> **This is an encouragement design.** Two numbers come out: the effect of the invitation, and the effect of using the chatbot on those the invitation moved.

#### [day2#users-nonusers] Users send 15.5 points fewer incomplete applications. Who are the users?

*The quick comparison*

**-15.5** points, incomplete rate of users minus non-users

- Applicants who open a chatbot before applying also read the requirements.
- That difference exists without the chatbot.
- About half of the 15.5 points is who they are, not what the chatbot did.

#### [day2#itt-first-stage] What did the text message change?

*Everyone texted against everyone not texted*

|  | Not texted | Texted | Difference |
| --- | --- | --- | --- |
| Used the chatbot | 8.1% | 30.3% | +22.2 points |
| Returned as incomplete | - | - | -1.39 points (standard error 0.62) |

> **Two names.** The take-up that the message caused is the first stage. The effect on everyone texted, whether they used the chatbot or not, is the intention to treat effect (ITT).

#### [day2#wald] 1.4 points, spread over everyone texted. How much is it for the 22% who were moved?

*From everyone texted to those the text moved*

```python
# file: Lab 2.3
cace = itt / first_stage        # -0.0139 / 0.222
IV2SLS.from_formula(
  "incomplete ~ 1 + [used_chatbot ~ encouraged]", T
).fit(cov_type="robust")
```

- **-6.3** points among compliers, who use the chatbot because they were texted; 95% interval -11.7 to -0.8
- **-8.0** the truth planted in the data

It holds if the message acts only through the chatbot, and puts nobody off using it.

#### [day2#who-compliers] The -6.3 is about the 22% who were moved. How do the others split?

*Reading the estimate*

| Item | Value |
| --- | --- |
| Always-takers: use it anyway | 8% |
| Compliers: use it when texted | 22% |
| Never-takers: do not use it | 70% |

> **Do not extrapolate.** The estimate is about the 22% the message moved. Making the chatbot the default channel would reach never-takers, about whom this trial says nothing.

#### [day2#check-encourage] Which number answers the committee?

*Checkpoint*

**Question:** The deputy chief executive asks: "If we text every applicant the chatbot link from next month, how much will incomplete applications fall?" Which estimate answers him?

- A. The complier effect, -6.3 points
- B. The intention-to-treat effect, -1.4 points
- C. Users against non-users, -15.5 points
- D. The first stage, +22 points of take-up

#### [day2#lab-2-3] The chatbot's effect among compliers

Lab 2.3 · 25 min

Estimate the chatbot's effect among compliers from a randomised encouragement of 20,000 applicants, and compare it with users against non-users.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D2_3_encouragement.ipynb)

- [ ] Users against non-users (4 min)
- [ ] Intention to treat (5 min)
- [ ] Take-up: the first stage (5 min)
- [ ] The complier effect and its interval (7 min)
- [ ] Who the estimate is about (4 min)
- [ ] ✱ Stretch: Calls to the contact centre as a second outcome

### Session 4: The measurement plan

#### [day2#s4] The measurement plan

*Session 4*

- Fix the primary outcome, analysis and stopping rule before data
- State the result that would change the decision
- Write data terms and the notice to measured staff

Course map: Day 2 of 4, session 4 of 4

#### [day2#why-fix-plan] Decide what counts as success before anyone sees a result

*Before week 1*

- **One primary outcome.** The single result that decides. Otherwise the team reports whichever moved.
- **The analysis.** The model and its options. Otherwise the model is chosen for its answer.
- **The decision rule.** Which result leads to which decision. Otherwise the result is argued into a decision.

Together they are the measurement plan: a pre-registration, choices recorded before the data, written for a programme and its committee.

#### [day2#plan-design] The primary outcome is defined so two analysts compute the same number

*The plan, part 1*

| Part | Data-sharing platform |
| --- | --- |
| Primary outcome | days from complete application to signed decision, averaged per office-week; withdrawals counted separately |
| Secondary | handling minutes; returns by group; share of applicants asked for a record |
| Design | stepped wedge, order drawn with a published seed before week 1 |
| Analysis | office and week effects, clustered by office, t distribution (23 degrees of freedom) |
| Power | 0.90 for 0.7 days, 1,000 simulated trials |

#### [day2#plan-decision] Write the result that would change the decision, in terms of the interval

*The plan, part 2*

| Decision | If the 95% interval of the effect on days |
| --- | --- |
| Stop | lies wholly above -0.7: even the best case is too small to act on |
| Scale | lies below 0 with the estimate at or below -0.7: add record sources |
| Continue | any other result: fix the record feeds, measure another quarter |

> **Stopping rule: when the trial may end early.** Never for benefit. For harm, if returns rise by 3 points or more for any applicant group.

#### [day2#plan-data] Measuring officers and applicants is processing personal data: write the terms

*Responsible use*

- **Purpose:** evaluate the data-sharing platform; never to rank or assess officers.
- **Minimisation:** office, week, group, timestamps; officer codes, no names; no free text.
- **Retention:** the extract is deleted 12 months after the decision.
- **Reporting:** aggregates only; no cell under 10 decisions.

- **Checked by the data protection officer.** She signs the plan against the Personal Data Protection Law and its implementing regulation.

#### [day2#plan-notice] Tell officers what is measured, why, and what it will not be used for

*The people being measured*

- "From the week the data-sharing platform starts in your office, the evaluation unit will measure how long permit files that need land registry or civil defence records take. The purpose is to learn whether the data-sharing platform helps. It will not be used to assess, rank or discipline anyone. Results are reported for offices, never for individuals, and the data are deleted 12 months after the committee decides."

From the solution's notice, 106 words in full, with the contact for questions.

#### [day2#plan-fingerprint] How will you prove, a year from now, that nobody changed the plan?

*Proof for later*

Record its fingerprint: a short code computed from the whole text.

```python
# file: Lab 2.4
text = json.dumps(PLAN, sort_keys=True, ensure_ascii=False)
U.fingerprint(text)     # SHA-256
# 3fd0deaffffda276dbfc0cc06f4ef488265fd2d116370e6c5ce9acc91c384f5a
```

One word of the plan changed:

```python
# file: Lab 2.4
# e169db1ea43b1e4f6ec4d255ad13151ee84060f6f9cbc6765cebc65e92eb9f54
```

> **Record it where nobody can edit it.** In the capstone, your plan is fingerprinted and dated before the starter releases your data.

#### [day2#check-plan] What should the plan have said?

*Checkpoint*

**Question:** Six months into the data-sharing platform, days to decision show nothing, but officer minutes fell. The owner wants to report minutes as the main result. What protects you?

- A. The fingerprint, which shows the plan is genuine
- B. Reporting whichever outcome moved, with an honest note
- C. The plan's single primary outcome, fixed before the rollout
- D. A correction for multiple outcomes

#### [day2#lab-2-4] The measurement plan for the data-sharing platform

Lab 2.4 · 25 min

Write the primary outcome, analysis, stopping rule, the result that would change the decision and the notice to measured staff, then fingerprint the plan.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D2_4_measurement_plan.ipynb)

- [ ] Primary outcome and analysis (6 min)
- [ ] Stopping rule and the result that changes the decision (6 min)
- [ ] Data terms: purpose, minimisation, retention (6 min)
- [ ] The notice to staff (4 min)
- [ ] Fingerprint the plan (3 min)
- [ ] ✱ Stretch: A plan for the chatbot's next encouragement wave

#### [day2#wrap-up] Design before the rollout

*Day 2 in three lines*

- **Unit and sample.** Randomise offices; power comes from the number of offices and their own baselines.
- **Wedge or encouragement.** Randomise the order when all must get it; the invitation when use cannot be forced.
- **Fixed in advance.** Outcome, analysis, decision rule, data terms and notice, fingerprinted.

#### [day2#next] After the rollout: the drafting assistant happened without a plan

*Tomorrow*

- Refresh difference in differences: one group's change, minus the change of a group without the tool.
- Look at `labs/data/offices.csv`: who volunteered, and when each office adopted.
- Guess: did the keenest offices gain more or less than the others?
