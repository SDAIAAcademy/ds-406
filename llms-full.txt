---
course: "Measuring the Impact of Data and AI Programmes"
code: "DS-406"
version: "2027.2.2"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-406/"
---

# Measuring the Impact of Data and AI Programmes

Show whether a data or AI programme worked, how sure you are, and what to do next

Participants evaluate three programmes of a fictional municipal services authority (the case organisation): a drafting assistant rolled out in phases to 24 permit offices, a citizen service chatbot and a data-sharing platform. They turn claims into outcome measures, design a trial for a rollout still to come, estimate the effect of one that has happened while correcting for the keenest offices adopting first, carry the uncertainty into a value case, and brief a panel playing the executive committee on whether to stop, continue or scale. DS-302 and DS-303 teach the methods; this course applies them to programmes.

- **Audience:** Specialists. Data scientists who have completed the level 300 core and practicum, or can show equivalent work: an analysis they led from question to recommendation and defended.
- **Prerequisites:** DS-302 Online Experiments and A/B Testing; DS-303 Causal Inference from Observational Data; Estimates a difference-in-differences model and reads an event-study plot; Runs a power calculation by simulation
- **Case study:** A municipal services authority: The case organisation is a fictional municipal services authority (هيئة للخدمات البلدية) with 24 permit offices and three programmes: a permit-decision drafting assistant rolled out in phases with five volunteer offices first; a citizen service chatbot tested with a randomised text-message encouragement; and a data-sharing platform still to be rolled out. Participants work as its head of programme evaluation on a synthetic 52-week panel of 24 offices and three applicant groups, generated with a fixed seed, with planted selection into adoption, a fading effect, spillover to neighbouring offices and harm to one applicant group, so every estimate can be checked against the truth.

## Outcomes

- LO1 (Applied): Prepare an outcome framework that separates activity, speed, quality and value and links each measure to a programme claim, given the programme charter and the operational data available
- LO2 (Performance): Design an evaluation for a programme before rollout, choosing among randomised, stepped-wedge and encouragement designs and setting unit, duration and power, given the constraint that every office receives the tool within a year
- LO3 (Performance): Estimate the effect of a completed rollout while correcting for selection into adoption, and test the result's sensitivity, given a weekly panel of 24 offices in which the keenest adopted first
- LO4 (Performance): Build a value case that carries the effect's uncertainty through costs, benefits and break-even, given an effect interval, licence and review costs and adoption rates
- LO5 (Performance): Evaluate an impact report from a vendor or internal team and decide whether it supports scaling, given a report with seeded flaws such as a self-selected pilot and a survey-only outcome
- LO6 (Performance): Present programme impact to leadership with uncertainty in plain words and one clear recommendation, given a panel playing the executive committee

## Day 1: What would show it worked

#### [day1#title] What would show it worked

*SDAIA Academy · Measuring the Impact of Data and AI Programmes*

Day 1

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-406

#### [day1#agenda] What would show it worked

*Today*

- **Session 1 · Claims, logic models and estimands**: From a charter's claims to a logic model and one estimand per claim
- **Session 2 · Outcomes that matter**: Activity, speed, quality and value, and the rework that activity counts hide
- **Session 3 · Measuring quality by blind review**: Sampled decisions rated without knowing how they were drafted, and how far raters agree
- **Session 4 · Perceived versus measured gains**: What officers say they saved against what the logs show, office by office

#### [day1#three-programmes] A municipal services authority runs three programmes and must decide what to scale

*The case for four days*

- **Permit-decision drafting assistant.** Drafts permit decision letters. Rolled out in phases: five volunteer offices in week 10, then weeks 18, 26 and 40. Three offices start next year.
- **Citizen service chatbot.** Applicants cannot be made to use it; a trial texted a link to a random half of 20,000 applicants.
- **Data-sharing platform.** Pulls land and civil defence records. Every office must have it within a year. Not started.

24 permit offices in four regions. A synthetic 52-week panel, three applicant groups: individuals, businesses, developers. The generator knows the truth, so every estimate can be checked.

### Session 1: Claims, logic models and estimands

#### [day1#s1] Claims, logic models and estimands

*Session 1*

- Separate inputs, activities, outputs, outcomes and impact in a logic model
- Write an estimand per claim: population, unit, outcome, contrast and horizon
- Spot claims that no data could test

Course map: Day 1 of 4, session 1 of 4

#### [day1#charter-claims] The charter makes five claims; only three are about effects

*Lab 1.1, step 1*

| Claim | As written | What kind of claim |
| --- | --- | --- |
| C1 | Cut officer time per decision by 40% | an effect on speed |
| C2 | Citizens receive decisions sooner | an effect on speed, for someone else |
| C3 | More consistent, higher quality, fewer returned | an effect on quality |
| C4 | 90% of officers use it every week | an output: use, not change |
| C5 | Save SAR 6 million a year | a value case built on C1 and C3 |

#### [day1#logic-model] A logic model runs from what is spent to what changes

*The logic model*

1. **Inputs** licences, hosting, training, review
2. **Activities** The drafting assistant drafts; officers edit and sign
3. **Outputs** drafts, active officers, templates
4. **Outcomes** minutes per decision, days to decision, returns
5. **Impact** correct decisions sooner, time for inspections

> **The test.** An outcome is visible without the tool's own logs. If only the drafting assistant can count it, it is an output.

#### [day1#adoption-framework] The national framework asks for indicators; you turn them into estimands

*SDAIA AI Adoption Framework*

- Link each AI initiative to **measurable outputs**; its examples include work hours saved, beneficiary satisfaction and model accuracy.
- Measure **internal adoption** from usage data and employee surveys.
- Evaluate **economic impact**, including return on investment.
- Review initiatives **quarterly**.

- **What this course adds.** "Hours saved" is a number only once you say compared with what, for whom and over how long. That sentence is the estimand.

#### [day1#estimand-parts] An estimand names the number that would settle the claim

*Recap from DS-303, applied to a claim*

| Part | C1, written as an estimand |
| --- | --- |
| Population | permit decisions in offices that adopted the drafting assistant |
| Unit | a decision |
| Outcome | officer handling minutes |
| Contrast | with the drafting assistant against without, same offices and weeks |
| Horizon | weeks 0 to 26 after adoption |
| Summary | mean difference in minutes, and as a percentage |

#### [day1#vague-claim] "40% faster" has at least three readings, with different answers

*Reading a claim as an evaluator*

- **Officer minutes.** Time an officer spends on one decision. The drafting assistant acts here first.
- **Citizen days.** Days from complete application to decision. Mostly queue and inspections.
- **Drafting only.** Minutes spent writing the letter, not reviewing it. Not logged anywhere.

> **What goes wrong.** The vendor picks the reading with the biggest number after the data arrive.

#### [day1#testable] Three claims can be tested now, two only partly

*Lab 1.1, step 4*

| Claim | Testable? | From |
| --- | --- | --- |
| C1 minutes | yes | case management system, by office and week |
| C2 days | yes | case management system |
| C3 quality | partly | returns are logged; quality needs a blind review |
| C4 use | yes, but an output | Drafting-assistant logs |
| C5 money | partly | a value case built on C1 and C3 (Day 4) |

#### [day1#check-logic] Where does it go in the logic model?

*Checkpoint*

**Question:** The monthly report of the director of permit offices says "officers used the drafting assistant in 31,000 decisions this quarter". Where does that number belong in the drafting assistant's logic model?

- A. An outcome: decisions got faster
- B. An output: what the programme produced
- C. Impact: citizens are better served
- D. An input: the licences at work

#### [day1#lab-1-1] Charter to logic model and estimands

Lab 1.1 · 25 min

Turn the programme charter into a logic model with one estimand per claim, then mark which claims the available data can test.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D1_1_logic_model.ipynb)

- [ ] Read the charter and list the claims (4 min)
- [ ] The logic model, five levels (7 min)
- [ ] One estimand per claim (9 min)
- [ ] Which claims can the data test? (5 min)
- [ ] ✱ Stretch: A logic model for the citizen service chatbot from its charter paragraph

### Session 2: Outcomes that matter

#### [day1#s2] Outcomes that matter

*Session 2*

- Classify a measure as activity, speed, quality or value
- Compute rework and its cost from case data
- Write a measure table with source and owner

Course map: Day 1 of 4, session 2 of 4

#### [day1#dashboard-counts] Every count on the vendor dashboard tripled; none says anything got better

*Lab 1.2, step 1*

| Count, whole authority | Weeks 1 to 26 | Weeks 27 to 52 |
| --- | --- | --- |
| Drafts generated | 12,434 | 40,396 |
| Logins | 7,108 | 22,692 |
| Templates used | 7,456 | 24,195 |
| Chat prompts | 29,898 | 96,985 |

#### [day1#four-kinds] Separate activity, speed, quality and value

*The framework*

- **Activity.** Is it used? Drafts, logins, prompts.
- **Speed.** Is it faster? Minutes per decision, days to decision.
- **Quality.** Is it right? Returns within 30 days, blind-rated quality.
- **Value.** Is it worth it? Riyals per 100 decisions, net of costs.

> **What goes wrong.** Speed without quality rewards fast wrong decisions. Report the two together, always.

#### [day1#per-decision] Average per decision, not per row: the unweighted mean is three minutes off

*Lab 1.2, step 2*

- **58.7** minutes per decision, week 1, weighted by decisions
- **61.7** the same week, a plain mean of office-group rows

A row of the panel is an office, a week and an applicant group. Small offices and developer files would count far beyond their share.

#### [day1#returns-by-group] Returns fell for businesses and rose for individual applicants

*Lab 1.2, step 3*

| Returned within 30 days | Office-weeks without the drafting assistant | With the drafting assistant |
| --- | --- | --- |
| Business | 6.4% | 4.3% |
| Developer | 9.2% | 7.6% |
| Individual | 10.5% | 13.0% |

> **Not yet an effect.** Offices with the drafting assistant differ from offices without it. Day 3 estimates the effect properly.

#### [day1#rework-cost] A returned decision costs money: price it, and quality enters the value case

*Lab 1.2, step 4*

```python
# file: Lab 1.2
cost_per_100 = 100 * (
    minutes_per_decision * 2.6   # SAR per officer minute
    + return_rate * 180          # SAR per return
)
```

- **16,813** SAR per 100 decisions, week 1
- **10%** of the cost is rework, over the year

#### [day1#measure-table] Every measure has a claim, a definition, a source and an owner

*Lab 1.2, step 5: LO1's evidence*

| Measure | Kind | Claim | Source | Owner |
| --- | --- | --- | --- | --- |
| Minutes per decision | speed | C1 | case management | director of permit offices |
| Days to decision | speed | C2 | case management | director of permit offices |
| Return rate, by group | quality | C3 | case management | quality unit |
| Blind-rated quality | quality | C3 | blind review | programme evaluation |
| Cost per 100 decisions | value | C5 | case management, finance | finance directorate |
| Weekly active officers | activity | C4 | Drafting-assistant logs | vendor, to the data office |

#### [day1#goodhart] Target minutes alone and you will get faster wrong decisions

*When a measure becomes a target*

- Pair every speed target with a quality floor: returns by group must not rise.
- Prefer measures the programme's own staff cannot move without doing the work.
- Keep the activity count off the target sheet; report it beside the outcomes.

#### [day1#check-measures] Which pair of measures should C1 report?

*Checkpoint*

**Question:** The deputy chief executive asks for two numbers on the drafting assistant's claim C1, faster decisions, for the quarterly review. Which pair gives him the claim without rewarding careless speed?

- A. Drafts generated and minutes per decision
- B. Survey minutes saved and satisfaction
- C. Days to decision and minutes per decision
- D. Minutes per decision and the return rate by group

#### [day1#lab-1-2] From activity counts to outcome measures

Lab 1.2 · 25 min

Replace five activity counts with outcome measures, including rework and error cost, and write the measure table with source and owner.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D1_2_outcome_measures.ipynb)

- [ ] The five activity counts on the vendor dashboard (4 min)
- [ ] Speed: minutes per decision and days to decision (6 min)
- [ ] Quality: returns for correction within 30 days (5 min)
- [ ] Value: the cost of rework in riyals (5 min)
- [ ] The measure table with source and owner (5 min)
- [ ] ✱ Stretch: Find an office whose drafts rose while its returns rose too

### Session 3: Measuring quality by blind review

#### [day1#s3] Measuring quality by blind review

*Session 3*

- Design a blind-rating plan: sample, rubric, raters, blinding
- Compute percent agreement and Cohen's kappa
- Show what an unblinded rating adds

Course map: Day 1 of 4, session 3 of 4

#### [day1#why-blind] Returns catch only the errors someone noticed; a blind review finds the rest

*Measuring quality*

- Sample signed decisions at random every quarter.
- Two trained raters score each letter on a four-point rubric.
- Raters never see how a letter was drafted, or which office wrote it.

- **Why blind.** A rater who knows a letter came from the drafting assistant rates their expectation of the drafting assistant along with the letter.

#### [day1#rating-plan] Write the plan before anyone rates a letter

*Lab 1.3, step 1*

| Part | In the solution |
| --- | --- |
| Sample | 120 decisions a quarter, at random, drawn by the quality unit |
| Strata | office, applicant group, drafted by the assistant or by hand |
| Rubric | 1 wrong or no legal basis; 2 reasons incomplete; 3 complete, minor wording; 4 right, complete, clear |
| Blinding | office, officer, template footer and draft identifiers removed; one letter style |
| Agreement | weighted kappa every batch; below 0.6 triggers calibration |
| Adjudication | a third rater when the two differ by two points |

#### [day1#kappa-idea] Kappa removes the agreement two raters would reach by chance

*Agreement beyond chance*

```python
# file: Lab 1.3
po = mean(a == b)                    # observed
pe = pa*pb + (1-pa)*(1-pb)           # by chance
kappa = (po - pe) / (1 - pe)
```

- Two raters who pass almost everything agree often by chance.
- Kappa 0 is chance; 1 is perfect agreement.
- On an ordered scale, weight disagreements by their size.

#### [day1#kappa-result] 72.5% agreement is only a kappa of 0.44

*Lab 1.3, full mode*

- **72.5%** agree on pass or fail, 29 of 40 letters
- **0.44** Cohen's kappa, pass or fail
- **0.52** quadratic-weighted kappa, four levels

Rater A passes 52.5% of letters, rater B 70%. Rater B scores 0.35 points higher on average.

#### [day1#unblinded] The manager who knew rated assistant-drafted letters higher than the blind raters did

*Lab 1.3, step 4*

| Item | Value |
| --- | --- |
| Blind raters, assistant-drafted minus by hand | +0.50 points |
| Manager, unblinded | +0.80 points |

The same 40 letters. The vendor's report quotes the manager's number.

#### [day1#sample-size-kappa] Forty cases give a wide interval: plan the sample for the precision you need

*Planning the next quarter*

- The interval around kappa narrows with the square root of the number of cases.
- Resample the pilot's cases to see how wide it is now, then size the next batch.
- Stratify so each applicant group has enough letters of its own.

#### [day1#check-blind] What does a low kappa tell you first?

*Checkpoint*

**Question:** Your next batch of 120 letters has 78% agreement and a weighted kappa of 0.41. Rater B's mean is 0.4 points above rater A's. What should you do before using the scores?

- A. Run a calibration session on anchor letters, then rate again
- B. Use the scores: 78% agreement is high enough
- C. Add a third rater and average all three
- D. Drop the blind review and use returns only

#### [day1#lab-1-3] A blind-rating plan and rater agreement

Lab 1.3 · 25 min

Design a blind-rating plan for permit decisions and compute rater agreement on 40 rated cases, then compare the blind ratings with a manager's unblinded ones.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D1_3_blind_review.ipynb)

- [ ] The plan: sample, rubric, blinding (6 min)
- [ ] Percent agreement and kappa on 40 cases (7 min)
- [ ] Weighted kappa and the lenient rater (6 min)
- [ ] Blind against unblinded (6 min)
- [ ] ✱ Stretch: How many rated cases for a kappa interval no wider than 0.2?

### Session 4: Perceived versus measured gains

#### [day1#s4] Perceived versus measured gains

*Session 4*

- Explain why self-reported savings exceed measured ones
- Compute each office's measured change against offices not yet using the tool
- Report both and say which one decides

Course map: Day 1 of 4, session 4 of 4

#### [day1#metr-study] Developers took 19% longer with AI tools and believed they were 20% faster

*A published trial*

- **+24%** speed-up they expected before
- **+20%** speed-up they believed afterwards
- **19%** longer to finish, as measured

METR, 2025: 16 experienced open-source developers, 246 real issues, randomised to allow or disallow AI tools.

#### [day1#why-overreport] People remember the work they stopped doing, not the work they started

*Why self-reports run high*

- **Salience.** Drafting disappeared; reviewing and editing the draft did not feel like work.
- **Investment.** Volunteer offices chose the tool and want it to work.
- **Who answers.** The keenest officers answer surveys most often.

#### [day1#measured-change] Measure each office against the offices not yet using the tool

*Lab 1.4, step 2*

1. **Office's change** weeks g to g+5 minus weeks g-5 to g-2
2. **Not-yet offices' change** the same weeks
3. **Measured** minutes per decision

> **Week g-1 is left out.** It is the training week: officers are slower while they learn.

#### [day1#gap-result] Officers reported 18 minutes saved; the logs show 7.5

*Lab 1.4, full mode*

| Item | Value |
| --- | --- |
| Reported, volunteer offices | 20.1 min |
| Reported, all 21 offices | 18.0 min |
| Measured, all 21 offices | 7.5 min |

The mean gap is 13.1 minutes in volunteer offices and 9.4 in the others.

#### [day1#report-both] Report both numbers; let the logs decide the claim

*What to do with the survey*

- **The logs.** Decide C1 and feed the value case.
- **The survey.** Says how officers experience the drafting assistant, which predicts whether they keep using it.

> **Never multiply survey minutes by officer cost.** The vendor's value claim on Day 4 does exactly that.

#### [day1#check-perceived] Which number goes into the value case?

*Checkpoint*

**Question:** The citizen channels manager's team surveyed the chatbot's users: they say the chatbot saves them a 20-minute call. The contact centre logs show fewer calls from applicants randomly encouraged to use it than from the others. Which belongs in the value case?

- A. 20 minutes per user, from the survey
- B. The mean of the survey and the logs
- C. The fall in logged calls, priced per call
- D. Neither, until a new survey is run

#### [day1#lab-1-4] Self-reports against the logs

Lab 1.4 · 25 min

Compare self-reported time savings with logged handling times for the same offices, and find where the gap is largest.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D1_4_perceived_measured.ipynb)

- [ ] The survey: minutes saved as reported (4 min)
- [ ] Measured: each office against not-yet offices (9 min)
- [ ] The gap, office by office (6 min)
- [ ] Who over-reports, and why (6 min)
- [ ] ✱ Stretch: Who answered the survey? Response rates by office

#### [day1#wrap-up] What would show it worked

*Day 1 in three lines*

- **Claims to estimands.** One estimand per claim, written before any method.
- **Four kinds of measure.** Activity, speed, quality, value. Speed always travels with quality.
- **Measured over felt.** Blind ratings and logs decide; surveys describe experience.

#### [day1#next] Design before the rollout: the data-sharing platform has not started yet

*Tomorrow*

- Read the paragraph on the data-sharing platform in `labs/data/programme_briefs.md`.
- Refresh power by simulation (DS-302): Day 2 simulates a stepped-wedge trial.
- Bring one question: what would you want fixed before a rollout starts?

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

- **The constraint.** No office may wait more than a year. A design that keeps half the offices without the data-sharing platform all year is ruled out before it is drawn.

#### [day2#three-units] Randomise the unit the tool is installed in, and that contains its spillover

*Lab 2.1, step 1*

| Unit | What leaks between treated and untreated | Possible? |
| --- | --- | --- |
| Application | the same officer learns to fetch records for every file | no: installed per office |
| Officer | colleagues share the records clerk and the queue | barely |
| Office | little: own queue, own clerk | yes |

> **What goes wrong.** A smaller unit gives more units and a contaminated comparison: the estimate shrinks towards zero.

#### [day2#rollout-rules] The one-year rule leaves four designs, and rules out the classic trial

*The rollout decides first*

| Design | Who waits, and how long | Meets the rule? |
| --- | --- | --- |
| Parallel trial for a year | 12 offices, 48 weeks | no |
| Waitlist: half now, half after 24 weeks | 12 offices, 24 weeks | yes: this session |
| Stepped wedge | offices in turn, until their step | yes: session 2 |
| Encouragement | nobody: use is invited, not forced | yes: session 3 |

> **In plain words.** Ask what the rollout allows before you ask what is most powerful.

#### [day2#icc-result] About a tenth of the variance lies between offices

*Lab 2.1, full mode*

- **0.11** ICC of days to decision, eight weeks before the data-sharing platform
- **0.06 to 0.14** 95% interval, resampling offices
- **0.12** the generator's truth

#### [day2#design-effect] 23,000 applications in 24 offices are worth about 220 independent ones

*Recall from DS-205 · Lab 2.1, step 3*

- **105** design effect: 1 + (956 - 1) x 0.109
- **219** effective applications out of 22,932

- **Why more files do not help.** With many applications per office, the effective sample is close to the number of offices over the ICC: 24 / 0.11. More offices help; more files per office barely do.

#### [day2#mde-means] Compared on means alone, 12 offices against 12 detect only an effect above two days

*Lab 2.1, step 4*

| Item | Value |
| --- | --- |
| Ignoring clustering | 0.23 days |
| With the design effect | 2.38 days |

Minimum detectable effect at 80% power and a two-sided 5% test, sigma 6.3 days.

#### [day2#waitlist-half-year] Half a year of waiting detects almost what a full year would

*Lab 2.1, step 4*

| Item | Value |
| --- | --- |
| Parallel, 48 weeks | 2.38 days |
| Waitlist, 24 weeks | 2.39 days |
| Waitlist, 12 weeks | 2.41 days |

Minimum detectable effect, 12 offices against 12, comparing means.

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

*Lab 2.2, step 1*

| Step | Starts in week | Offices on the data-sharing platform | Weeks on the data-sharing platform by week 52 |
| --- | --- | --- | --- |
| Baseline | 1 | 0 | - |
| 1 | 5 | 4 | 48 |
| 2 | 13 | 8 | 40 |
| 3 | 21 | 12 | 32 |
| 4 | 29 | 16 | 24 |
| 5 | 37 | 20 | 16 |
| 6 | 45 | 24 | 8 |

#### [day2#time-entangled] Treated weeks are later weeks, so week effects are not optional

*Lab 2.2, step 2*

- **-0.66** days, with office and week effects (true -0.7, standard error 0.19)
- **-0.46** days, treated weeks minus untreated weeks

One simulated trial. The summer season falls in the middle of the rollout and inflates waits in treated and untreated weeks unevenly.

#### [day2#wedge-code] Demean by office and by week, take one slope, cluster by office

*The estimator, in a balanced panel*

```python
# file: Lab 2.2
yd, xd = demean2(y), demean2(X)          # office and week effects
b = (xd * yd).sum() / (xd ** 2).sum()
score = (xd * (yd - b * xd)).sum(axis=1)  # one score per office
se = sqrt(k / (k - 1) * (score ** 2).sum()) / (xd ** 2).sum()
```

> **Few clusters.** Use the t distribution with 23 degrees of freedom, not the normal.

#### [day2#wedge-power] The wedge has 90% power for 0.7 days; the parallel trial has 32%

*Lab 2.2, full mode, 1,000 simulated trials each*

| Item | Value |
| --- | --- |
| Stepped wedge, six steps | 0.90 |
| Parallel, 12 against 12 | 0.32 |
| Wedge, no effect: false positives | 0.056 |

#### [day2#wedge-risk] The effect is identified partly through time: an unplanned trend can bias it

*The price of the wedge*

- A trend that differs by step (the first offices also got a new manager) looks like the treatment.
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

> **Two numbers come out.** The effect of the invitation, and the effect of using the chatbot on those the invitation moved.

#### [day2#users-nonusers] Users look 15.5 points better than non-users; most of that is who they are

*Lab 2.3, step 1*

**-15.5** points, incomplete rate of users minus non-users

- Applicants who open a chatbot before applying also read the requirements.
- That difference exists without the chatbot.
- The comparison is the one Day 3 calls selection into adoption.

#### [day2#itt-first-stage] The message cut incomplete applications by 1.4 points by moving 22% to use the chatbot

*Recall from DS-205 · Lab 2.3, steps 2 and 3*

|  | Not texted | Texted | Difference |
| --- | --- | --- | --- |
| Used the chatbot | 8.1% | 30.3% | +22.2 points |
| Returned as incomplete | - | - | -1.39 points (se 0.62) |

DS-205 analysed as assigned and divided by take-up. Here take-up is far from complete, so the next slides ask about whom that ratio speaks.

#### [day2#wald] Divide the effect of the invitation by the take-up it caused

*Lab 2.3, step 4*

```python
# file: Lab 2.3
cace = itt / first_stage        # -0.0139 / 0.222
IV2SLS.from_formula(
  "incomplete ~ 1 + [used_chatbot ~ encouraged]", T
).fit(cov_type="robust")
```

- **-6.3** points among compliers, 95% interval -11.7 to -0.8
- **-8.0** the generator's truth

#### [day2#who-compliers] The estimate is about the 22% the message moved, not about everyone

*Lab 2.3, step 5*

| Item | Value |
| --- | --- |
| Always-takers | 8% |
| Compliers | 22% |
| Never-takers | 70% |

> **Do not extrapolate.** Making the chatbot the default channel would reach never-takers, about whom this trial says nothing.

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

*The measurement plan*

- **One primary outcome.** Otherwise the team reports whichever moved.
- **The analysis.** Otherwise the model is chosen for its answer.
- **The decision rule.** Otherwise the result is argued into a decision.

Recall from DS-205: this is a pre-registration, written for a programme and its committee.

#### [day2#plan-design] The primary outcome is defined so two analysts compute the same number

*Lab 2.4, step 1*

| Part | Data-sharing platform |
| --- | --- |
| Primary outcome | days from complete application to signed decision, averaged per office-week; withdrawals counted separately |
| Secondary | handling minutes; returns by group; share of applicants asked for a record |
| Design | stepped wedge, order drawn with a published seed before week 1 |
| Analysis | office and week effects, clustered by office, t on 23 degrees of freedom |
| Power | 0.90 for 0.7 days, 1,000 simulated trials |

#### [day2#plan-decision] Write the result that would change the decision, in terms of the interval

*Lab 2.4, step 2*

| Decision | If the 95% interval of the effect on days |
| --- | --- |
| Stop | lies wholly above -0.7: even the best case is too small to act on |
| Continue | any other result: fix the record feeds, measure another quarter |
| Scale | lies below 0 with the estimate at or below -0.7: add record sources |

> **Stopping rule.** No stop for benefit. Stop for harm if returns rise by 3 points or more for any applicant group.

#### [day2#plan-data] Measuring officers and applicants is processing personal data: write the terms

*Lab 2.4, step 3: responsible use*

- **Purpose:** evaluate the data-sharing platform; never to rank or assess officers.
- **Minimisation:** office, week, group, timestamps; officer codes, no names; no free text.
- **Retention:** the extract is deleted 12 months after the decision.
- **Reporting:** aggregates only; no cell under 10 decisions.

- **Checked by the data protection officer.** She signs the plan against the Personal Data Protection Law and its implementing regulation.

#### [day2#plan-notice] Tell officers what is measured, why, and what it will not be used for

*Lab 2.4, step 4*

- "From the week the data-sharing platform starts in your office, the evaluation unit will measure how long permit files that need land registry or civil defence records take. The purpose is to learn whether the data-sharing platform helps. It will not be used to assess, rank or discipline anyone. Results are reported for offices, never for individuals, and the data are deleted 12 months after the committee decides."

From the solution's notice, 106 words in full, with the contact for questions.

#### [day2#plan-fingerprint] Fingerprint the plan, and record the fingerprint where nobody can edit it

*Lab 2.4, step 5*

```python
# file: Lab 2.4
text = json.dumps(PLAN, sort_keys=True, ensure_ascii=False)
U.fingerprint(text)     # SHA-256
# 3fd0deaffffda276dbfc0cc06f4ef488265fd2d116370e6c5ce9acc91c384f5a
# one changed word: e169db1ea43b1e4f6ec4d255ad13151ee84060f6f9cbc6765cebc65e92eb9f54
```

> **The capstone rule.** Your plan is fingerprinted and dated before the starter releases your data.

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

- **Unit and clusters.** Randomise offices; power comes from the number of offices and their own baselines.
- **Wedge or encouragement.** Randomise the order when all must get it; the invitation when use cannot be forced.
- **Fixed in advance.** Outcome, analysis, decision rule, data terms and notice, fingerprinted.

#### [day2#next] After the rollout: the drafting assistant happened without a plan

*Tomorrow*

- Refresh the staggered difference-in-differences estimator and the event study (DS-303, staggered adoption).
- Look at `labs/data/offices.csv`: who volunteered, and when each office adopted.
- Guess: did the keenest offices gain more or less than the others?

## Day 3: After the rollout

#### [day3#title] After the rollout

*SDAIA Academy · Measuring the Impact of Data and AI Programmes*

Day 3

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-406

#### [day3#agenda] After the rollout

*Today*

- **Session 1 · Selection into adoption**: The keenest offices adopted first, so simple comparisons flatter the tool
- **Session 2 · Reading a phased rollout for the committee**: DS-303's staggered estimator applied to a rollout: controls, base window, horizon and weights, and the result in three sentences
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

#### [day3#rollout-waves] The drafting assistant reached the offices in four waves, the keenest first

*What happened*

| Wave | Go-live week | Offices | How chosen |
| --- | --- | --- | --- |
| Pilot | 10 | 5 | volunteered |
| Second | 18 | 6 | keen, chosen by the director |
| Third | 26 | 6 | by the director |
| Fourth | 40 | 4 | by the director |
| Not yet | - | 3 | next year |

#### [day3#faster-before] The earlier a wave adopted, the faster it already was before the drafting assistant

*Lab 3.1, step 1*

| Item | Value |
| --- | --- |
| Pilot, week 10 | 53.8 min |
| Week 18 | 59.1 min |
| Week 26 | 59.3 min |
| Week 40 | 62.4 min |
| Not yet | 66.5 min |

Mean handling minutes per decision in weeks 1 to 9, before any office had the drafting assistant.

#### [day3#naive-cross] Adopters against non-adopters says 13 minutes; the truth is under 8

*Lab 3.1, step 2*

- **-13.3** minutes: office-weeks with the drafting assistant minus without, weeks 27 to 30
- **-7.8** the truth for those office-weeks
- **-5.6** minutes of bias, all selection

#### [day3#before-after] Before and after counts every shared change as the drafting assistant's

*Lab 3.1, step 3*

- Pilot offices, weeks 12 to 17 against 1 to 9: **-9.5** minutes.
- Offices without the drafting assistant, the same weeks: **-1.3**.
- The difference of the two: **-8.3**; the truth: **-9.0**.

- **The drift.** Offices never on the drafting assistant went from 66.7 minutes in weeks 1 to 4 to 59.6 in weeks 49 to 52: the case system matures for everyone.

#### [day3#two-biases] Hold each office's level and each week's shared change fixed

*Lab 3.1, step 4*

| Comparison | Estimate | Truth | Bias | Source |
| --- | --- | --- | --- | --- |
| Adopters against non-adopters, weeks 27-30 | -13.3 | -7.8 | -5.6 | selection |
| Pilot before-after, weeks 12-17 | -9.5 | -9.0 | -0.6 | shared drift |
| Before-after minus the untreated offices' change | -8.3 | -9.0 | +0.7 | noise |

#### [day3#what-hold-fixed] Correcting for levels does not prove the paths would have stayed parallel

*What remains assumed*

- Differences in differences assume adopters would have moved like not-yet offices without the drafting assistant.
- Flat leads in the event study support it before go-live; nothing tests it after.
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

*Recall from DS-303*

1. **Wave g, week t** change from its base window to week t
2. **Not-yet offices** the same change, same weeks
3. **Effect (g, t)** one group-time effect

Average the post-adoption effects, weighting waves by size, for one number; by weeks since go-live for the event study.

DS-303 taught the estimator. Today makes the choices a real rollout forces, and reports them.

#### [day3#training-week] Leave the training week out of the base, or every later week looks faster

*Lab 3.2, step 1*

- **+1.75** minutes in the training week, against the base
- **+0.27** minutes, average of the leads, weeks -10 to -6

The activity log shows 1,326 training hours, all in the week before go-live.

#### [day3#one-cohort] One wave by hand matches the helper to the third decimal

*Lab 3.2, step 2: audit the tool*

```python
# file: Lab 3.2
base = range(g - 5, g - 1)                    # 4 weeks before training
coh  = adopt == g
ctrl = (adopt > max(t, g - 1) + 1) & (adopt != g)
d_t = (m.loc[coh, t] - m.loc[coh, base].mean(axis=1)).mean()
d_c = (m.loc[ctrl, t] - m.loc[ctrl, base].mean(axis=1)).mean()
effect_gt = d_t - d_c       # wave 18, weeks 18-25: -8.28 minutes
```

#### [day3#att-result] The drafting assistant saves about 6 minutes a decision, a tenth, not the 40% claimed

*Lab 3.2, full mode*

- **-5.9** minutes per decision, all waves
- **-6.7 to -5.4** 95% interval, 400 resamples of offices
- **-7.1** the truth: just outside the interval

The interval comes from resampling whole offices, the unit that adopted. The truth lies just outside it, because some comparison offices were already touched by their neighbours: Session 4 measures that.

#### [day3#event-study] Flat before go-live, a peak in the first weeks, then a fade

*Lab 3.2, step 4*

Figure: Minutes per decision by weeks since go-live, 95% band from resampling offices; dashed: the truth.

#### [day3#twfe-contrast] Two-way fixed effects gives another number for reasons you did not choose

*Recall from DS-303 · Lab 3.2, step 5*

**-7.8** minutes, two-way fixed effects (standard error 0.43)

- It uses earlier adopters as controls for later ones.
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
| Weights | waves by their size | the committee decides for all offices |

> **Write them down before you run it.** Each one changes the number.

#### [day3#committee-sentence] A number, its interval and its limits, and the fixed-effects figure left out

*The result, in three sentences*

- "The drafting assistant saves about 6 minutes per decision, between 5.4 and 6.7, a tenth of the time, not the 40% claimed. The saving peaks in the first weeks after go-live and then fades. Comparison offices were partly exposed to their neighbours, so the saving may be somewhat larger."

> **What goes wrong.** Quoting -7.8 because it is closer to the claim. It is closer by luck.

#### [day3#check-staggered] Which offices may serve as controls?

*Checkpoint*

**Question:** To estimate the week-26 wave's effect in week 30, which offices belong in the comparison group?

- A. Every office not in the week-26 wave
- B. Every office that adopted before week 30
- C. Offices not yet treated, nor training, in week 30
- D. Only the three offices never treated in the year

#### [day3#lab-3-2] The drafting assistant's phased rollout, read for the committee

Lab 3.2 · 25 min

Apply DS-303's staggered estimator to the drafting assistant's four waves: audit one wave by hand, aggregate by wave size with a bootstrap interval, read the event study, and write the result in three sentences.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D3_2_staggered_rollout.ipynb)

- [ ] The training week and the base window (4 min)
- [ ] One wave by hand, to audit the helper (6 min)
- [ ] All waves, weighted by size, with a bootstrap interval (6 min)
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

#### [day3#published-heterogeneity] An assistant for 5,179 support agents raised output 14% on average, 34% for novices

*A published staggered rollout*

- The average hid a large spread by experience.
- The most experienced agents gained little.
- Who gains is a finding, not a footnote.

- **Brynjolfsson, Li and Raymond.** Generative AI at Work, NBER working paper 31161: a conversational assistant introduced in stages to customer support agents.

#### [day3#by-size] Small offices gain more minutes; regions differ within the noise

*Lab 3.3, step 1*

| Subgroup | Offices | Minutes | 95% interval |
| --- | --- | --- | --- |
| Small offices | 8 | -7.0 | -9.5 to -6.4 |
| Medium offices | 10 | -5.5 | -7.3 to -5.0 |
| Large offices | 6 | -5.9 | -6.9 to -5.7 |
| East region | 6 | -7.6 | -10.1 to -6.4 |
| Other regions | 5 to 7 | -5.5 to -5.8 | overlapping |

#### [day3#by-group-minutes] Developers' files gain twice the minutes of individual applicants' files

*Lab 3.3, step 2*

| Item | Value |
| --- | --- |
| Developer | -8.7 min |
| Business | -7.1 min |
| Individual | -4.0 min |

Staggered estimates on each group's office-weeks; all 24 offices in each.

#### [day3#hidden-harm] No change in returns on average; more returns for individual applicants

*Lab 3.3, step 3*

| Returned within 30 days | Effect, points | 95% interval |
| --- | --- | --- |
| All applicants | +0.4 | -0.9 to +1.5 |
| Business | -2.0 | -3.4 to -0.7 |
| Developer | -0.8 | -3.8 to +2.1 |
| Individual | +2.6 | +0.1 to +5.2 |

> **One more return in every 40 decisions** for citizens who are neither businesses nor developers.

#### [day3#honest-subgroups] Say how many subgroups you looked at, and which you planned

*Lab 3.3, step 4*

- 13 estimates: 3 sizes, 4 regions, 3 groups for minutes, 3 groups for returns.
- At 95%, about one interval in 20 misses by chance.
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

#### [day3#novelty] The effect shrinks by about 1.8 minutes after eight weeks

*Lab 3.4, step 1*

- **-7.8** minutes, weeks 0 to 7
- **-6.0** minutes, weeks 8 to 20
- **+1.4 to +2.1** 95% interval of the change

#### [day3#spillover-idea] When neighbours adopt, untreated offices improve too, and the estimate shrinks

*Spillover*

- Offices of a region share templates and a coordinator.
- The drafting assistant's letter templates travel to offices without it.
- The comparison offices get faster: treated minus control is too small.

- **The test.** On untreated office-weeks only, regress minutes on the share of the region's other offices that have the drafting assistant, with office and week effects.

#### [day3#spillover-result] Correcting the controls for spillover moves the estimate onto the truth

*Lab 3.4, steps 2 and 3*

| Item | Value |
| --- | --- |
| Main estimate | -5.9 min |
| Spillover-corrected | -7.2 min |
| Truth | -7.1 min |

Spillover: -1.5 minutes when all neighbours have the drafting assistant (standard error 0.6; planted: -1.0).

#### [day3#sensitivity-table] Every reasonable specification saves 5 to 8 minutes, never 40%

*Lab 3.4, step 4: LO3's evidence*

| Specification | Minutes | 95% interval |
| --- | --- | --- |
| Main: not-yet controls, training week excluded, 4-week base | -5.9 | -6.7 to -5.4 |
| Never-treated offices only as controls | -5.8 | -6.5 to -5.3 |
| Training week left in the base | -6.4 | -7.2 to -5.8 |
| 2-week base window | -6.0 | -6.8 to -5.5 |
| Without the five volunteer offices | -6.3 | -7.3 to -5.5 |
| Spillover-corrected controls | -7.2 | -7.8 to -6.7 |
| Two-way fixed effects, for contrast | -7.8 | -8.6 to -7.0 |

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

**Question:** The drafting assistant saved about 7.8 minutes a decision in its first eight weeks and about 6 afterwards. The vendor measured the pilot's first six weeks. Which effect should a value case for next year use?

- A. 7.8 minutes, what the drafting assistant can do
- B. About 6 minutes, the effect after the first weeks
- C. 6.9 minutes, the midpoint
- D. 9.5 minutes, the pilot's own change

### Session 1: Value with uncertainty

#### [day4#s1] Value with uncertainty

*Session 1*

- Express a value case as a distribution, not a point
- Propagate an effect interval through costs and benefits
- Find the probability of breaking even and the break-even adoption rate

Course map: Day 4 of 4, session 1 of 4

#### [day4#three-promises] Three numbers for the drafting assistant's yearly value, and only one has a range

*What the drafting assistant is worth*

- **SAR 6.0 m** the charter's promise, claim C5
- **SAR 3.4 m** the vendor's report, claim R7: 18% of officer time at 24 offices
- **SAR 0.0 m** net, typical year; -0.4 to +0.5 m in 90% of simulated years, Lab 4.1

> **In plain words.** SAR m means millions of Saudi riyals. The first two count benefits only, with no costs and no range. Net value subtracts the costs.

#### [day4#value-inputs] Each input has a source, and the uncertain ones have a range

*Lab 4.1, step 1*

| Input | Value | Source |
| --- | --- | --- |
| Decisions a year, 24 offices | 140,511 | case system |
| Effect, minutes per decision | 400 bootstrap draws, around -5.9 | Lab 3.2 |
| Decisions drafted by the assistant | 77%, weeks 8+ after go-live | Drafting-assistant logs |
| Saved minutes that go to other work | 60% to 100%, most likely 80% | owner's judgement |
| Returns by applicant group | estimate and interval | Lab 3.3 |
| Officer minute; a return | SAR 2.6; SAR 180 | charter |
| Licence, integration, blind review | SAR 1.63 m a year | charter |

> **Why it matters.** A saved minute is worth SAR 2.6 only if it goes to other work.

#### [day4#value-formula] Draw every uncertain input together, and compute the year many times

*Lab 4.1, step 2*

```python
# file: Lab 4.1
eff = rng.choice(EFFECT_DRAWS, n)              # minutes, from the bootstrap
red = rng.triangular(0.6, 0.8, 1.0, n)         # share of time redeployed
use = rng.normal(0.77, 0.04, n).clip(0, 1)     # share drafted by the assistant
benefit = decisions * -eff * (use / 0.77) * red * 2.6
returns = sum(d_g * rng.normal(est_g, sd_g, n) * 180 for each group g)
net = benefit - returns - 1_630_000
```

> **In plain words.** Each run draws one value for every uncertain input and computes one possible year. Together, the runs form a distribution: the values a year can take, and how often each occurs.

#### [day4#value-distribution] As it is, a year pays back about half the time; fixing one harm makes it very likely

*Lab 4.1, steps 2 and 3*

Figure: 20,000 simulated years. As is: median SAR +0.02 m, P(break even) 53%. Templates fixed: 91%.

**P(break even)**, the probability of breaking even: the share of simulated years whose net value is zero or more.

#### [day4#break-even-use] At 87% use, a year pays back four times in five

*Lab 4.1, step 4*

- **77%** decisions drafted by the assistant now
- **76%** use at which a year pays back half the time
- **87%** use for four years in five

> **A lever, not a forecast.** The committee can set a use target and buy a known chance of paying back.

#### [day4#dvr] National standards ask for payback and return on investment; give them as distributions

*National references*

- **NDMO Data Value Realization.** By the National Data Management Office (NDMO). Each data use case documented with its projected payback period and return on investment.
- **SDAIA AI Adoption Framework.** By the Saudi Data and Artificial Intelligence Authority (SDAIA). Link each initiative to measurable outputs such as work hours saved, and evaluate its return on investment.

> **Two terms.** The payback period is the time until benefits cover the costs. Return on investment is net value divided by costs.

#### [day4#check-value] What should you tell the committee?

*Checkpoint*

**Question:** The citizen service chatbot's value case gives a median net value of SAR 0.4 million a year, with 30% of simulated years below zero. The deputy chief executive asks whether the chatbot pays for itself. What is the best answer?

- A. Yes, it earns SAR 0.4 million a year
- B. No, it can lose money
- C. Probably: about seven years in ten, at a typical SAR 0.4 million
- D. We cannot say until the interval excludes zero

#### [day4#lab-4-1] A value case as a distribution

Lab 4.1 · 25 min

Propagate the effect interval through costs and benefits, find the probability of breaking even and the break-even adoption rate.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D4_1_value_case.ipynb)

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

Course map: Day 4 of 4, session 2 of 4

#### [day4#vendor-dashboard] The vendor's dashboard showed activity; none of it answers the decision

*What the committee saw before*

- Drafts generated: rises whatever happens to decisions.
- Logins and satisfaction: from volunteers.
- Minutes saved, as officers reported them: more than twice what the logs show.

- **The committee's question.** Keep the drafting assistant as it is, keep it with conditions, or stop it?

> **In plain words.** Activity counts how much the tool is used. It can rise while decisions get no faster and no better.

#### [day4#four-numbers] Four numbers bear on the decision

*Lab 4.2, step 1*

- **-10%** officer time per decision; target -40%
- **+2.6** points of returns, individual applicants
- **53%** chance a year pays back
- **77%** decisions drafted by the assistant; 87% needed

> **One number each** for speed, quality, value and use. A point is one percentage point of the return rate.

#### [day4#programme-view] One screen: the counterfactual line, the target, who pays, and the odds

*Lab 4.2, the screen*

Figure: Dashboard of four panels under four headline numbers: observed minutes per decision falling below a dashed line of estimated minutes without the drafting assistant from week 10 on; the effect at -10% with a short interval far from the -40% target and the -18% vendor claim; returns by group with individual applicants above zero in red; a histogram of net value centred on zero

**Counterfactual:** what would have happened without the drafting assistant. The dashed line estimates it.

#### [day4#counterfactual] Draw what would have happened, or the drift is credited to the programme

*Lab 4.2, step 2*

- All offices fell from 58.7 to 47.4 minutes over the year.
- Without the drafting assistant: 51.8 by weeks 49 to 52.
- The drafting assistant's part: **4.5 minutes**; the rest is the case system maturing.

- **A line, not a sentence.** A trend chart without the counterfactual line invites the before-after reading the committee will make anyway.

**Drift** is the change that every office shared, with or without the drafting assistant.

#### [day4#view-rules] Four rules for the screen

*Lab 4.2, steps 3 and 4*

- **Intervals next to targets.** The gap between promise and result is seen, not argued.
- **Harm in a colour of its own.** A group whose interval lies entirely on the wrong side stands out.
- **Value as a distribution.** The chance of paying back in the title.
- **No activity counts.** Except use, when the decision depends on it.

#### [day4#check-view] What should the data-sharing platform's screen show first?

*Checkpoint*

**Question:** The data-sharing platform's first quarterly view must help the committee decide whether to continue its rollout. Which headline belongs at the top?

- A. Records pulled through the data-sharing platform this quarter
- B. Change in days to decision for files needing other agencies' records, with its interval
- C. Share of officers who say the data-sharing platform saves them time
- D. Days to decision this quarter against last

#### [day4#lab-4-2] One screen for the committee

Lab 4.2 · 25 min

Design a one-screen view with targets, intervals and a counterfactual line for the executive committee.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D4_2_programme_view.ipynb)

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

Course map: Day 4 of 4, session 3 of 4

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

Use it to read a report: tag each claim with one or two flaws from this list.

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

**Partly:** the direction holds, but not the size or scope. **Unsupported:** the evidence cannot show the claim.

#### [day4#rerun] Re-run from the data, both partly supported claims shrink

*Lab 4.3, step 3*

- **R1 · speed.** Before-after in the pilot: -18%. Minus the change in offices without the drafting assistant: **-16%**, still in the pilot's first weeks. All offices over the year: about -10%.
- **R4 · quality.** Manager, who knew: +0.8 points. Blind raters, who did not know: **+0.5**, on 40 decisions, at the edge of chance.

> **Why it matters.** A re-run replaces an argument with a number.

#### [day4#memo] The memo answers the question in its first sentence

*Lab 4.3, step 4*

1. The answer: the report does not support scaling immediately.
2. The two re-run claims, with numbers.
3. What the report cannot show, and why, in one paragraph.
4. What to do instead.

At most 200 words; the lab's model memo has 192.

#### [day4#check-report] How would you grade this claim?

*Checkpoint*

**Question:** An internal report on the chatbot says: "Applicants who used the chatbot had 40% fewer incomplete applications than those who did not." The chatbot's use was voluntary. What is the main flaw?

- A. Before and after with no comparison
- B. Self-report as measurement
- C. Novelty window
- D. Self-selected comparison

#### [day4#lab-4-3] Review the vendor's report

Lab 4.3 · 25 min

Mark the seeded flaws in a vendor impact report, grade each claim, re-run two claims from the data and write the scaling decision memo.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D4_3_report_review.ipynb)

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

Course map: Day 4 of 4, session 4 of 4

#### [day4#one-recommendation] One recommendation, with conditions the committee can check on a date

*Lab 4.4, step 1*

1. Rewrite the templates for individual applicants within 8 weeks; confirm in the next blind review.
2. Raise decisions drafted by the assistant from 77% to 87% by the end of next quarter.
3. Decide on the last three offices at the next quarterly review, against both targets.

**Continue** in the 21 offices, with three conditions

> **In plain words.** One decision now, plus the dates and targets on which it is checked again.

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
| The drafting assistant saves officer time | 100% | almost certain |
| Individual applicants get more returns | 98% | almost certain |
| A year pays back once the templates are fixed | 91% | very likely |
| A year pays back as it is | 53% | about as likely as not |
| The drafting assistant saves 40% of officer time | 0% | almost certainly not |

Scale: almost certain 95%+, very likely 80%+, likely 60%+, about as likely as not 40%+, unlikely 20%+, very unlikely 5%+.

> **Why it matters.** A fixed scale stops "likely" from meaning 55% in one paragraph and 90% in the next.

#### [day4#three-minutes] Three minutes: recommendation, three numbers, how sure, conditions, the ask

*Lab 4.4, steps 4 and 5*

1. **Recommend** first sentence
2. **Three numbers** time, harm, money
3. **How sure** in words
4. **Conditions** with dates
5. **The ask** what to decide today

About 130 words a minute: at most 390 words. The model script has 307.

#### [day4#capstone-brief] Pick one programme, fix the plan, then receive the data

*The capstone*

- **Drafting assistant.** A new seed of the phased rollout: estimate, sensitivity, value case.
- **Chatbot.** A new encouragement trial: complier effect and its value.
- **Data-sharing platform.** Design the rollout, then analyse its first year.

The starter releases the data only after it finds your plan file, and prints its fingerprint. The fingerprint changes if the plan changes. An anonymised programme from your employer is possible with the trainer's approval.

#### [day4#check-words] Which sentence goes in the brief?

*Checkpoint*

**Question:** The simulation gives the data-sharing platform a 72% chance of paying back in its first year. Which sentence should the brief use?

- A. It is likely (72%) that the data-sharing platform pays back in its first year
- B. The data-sharing platform will pay back in its first year
- C. The payback is significant at the 72% level
- D. There is a 0.72 probability of payback, other things equal

#### [day4#lab-4-4] The brief and its three-minute version

Lab 4.4 · 25 min

Draft the two-page brief and rehearse a three-minute version with a partner.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D4_4_brief.ipynb)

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

## Capstone: Capstone: the impact briefing

A seven-minute briefing to the executive committee, three minutes of questions, one estimate re-run live

#### [capstone#title] Capstone: the impact briefing

*SDAIA Academy · Measuring the Impact of Data and AI Programmes*

Capstone: A seven-minute briefing to the executive committee, three minutes of questions, one estimate re-run live

Data Science Track · 4 teaching days + capstone day · 7 min talk and demo · 3 min Q&A · DS-406

#### [capstone#agenda] How the briefings run

*Capstone*

- **Expectations and final prep**: the rubric, the panel's role, a last rehearsal
- **Briefings**: seven minutes each, then three minutes of questions and one live re-run
- **Review and closing**: peer feedback, the trainer's review, what next

#### [capstone#rubric] The rubric

*How briefings are scored*

| Item | Value |
| --- | --- |
| Design | 25% |
| Analysis | 25% |
| Value case | 15% |
| Communication | 25% |
| Reproducibility | 10% |

> **Every number with its interval.** The plan's fingerprint and commit date come before the release in the repository.

#### [capstone#format] Seven minutes of briefing, three minutes of questions

*Format*

- **1 · The recommendation.** Stop, continue or scale, and its conditions. First sentence.
- **2 · The evidence.** The design and plan, the estimate with its interval, the sensitivity table, who gains and who loses.
- **3 · The value and the ask.** The chance of paying back, what the committee decides today.

> **The live re-run.** During the questions the panel names one estimate; re-run it from the repository and compare it with the brief.

#### [capstone#panel-questions] Questions the committee will ask

*The panel*

- Why should we believe your number rather than the vendor's?
- Who does this programme harm, and what does fixing it cost?
- What would change your recommendation?

- Was your plan fixed before you saw the data? Show us.
- What did you tell the staff whose work you measured?
- Re-run your main estimate now.

#### [capstone#running-order] Who presents when

*Running order*

| # | Presenter | Programme |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |
| 7 |  |  |
| 8 |  |  |

#### [capstone#final-prep] Final prep · 20 minutes

*Before the first briefing*

Rehearse once aloud, open your repository on this screen, run your main estimate once.

#### [capstone#now-presenting] Briefing

*Now presenting*

##### Questions and re-run

#### [capstone#review] What the briefings showed

*Trainer review*

- **Strongest patterns.** What several briefings got right.
- **Common gaps.** What most briefings would fix next.
- **One surprise.** Something nobody expected.

#### [capstone#what-next] Keep going

*After the course*

- **Your next real programme:** write its measurement plan before its rollout starts, and fingerprint it
- **Your repository stays yours:** it is the template for the quarterly review
- **The follow-up task:** one evaluation plan for a programme at your organisation, reviewed by the trainer

#### [capstone#thanks] Thank you

*SDAIA Academy*

Measuring the Impact of Data and AI Programmes
