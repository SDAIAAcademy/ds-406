---
course: "Measuring the Impact of Data and AI Programmes"
code: "DS-406"
version: "2027.4.0"
deck: "day1"
day: 1
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-406/slides/day1.html"
---

# Measuring the Impact of Data and AI Programmes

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

#### [day1#course-map] The course at a glance

*Measuring the Impact of Data and AI Programmes*

#### [day1#course-assumes] What this course assumes

*Before we start*

- The causal effect of a tool is the result with it, minus the result the same cases would have had without it.
- Estimates miss by chance. The standard error is the typical miss; about two of them either side give a 95% interval.
- A panel records the same units again and again: here, every office in every week.
- A difference in differences is one group's change minus the change of a group without the tool.

More depth: DS-205 (standard errors, intervals), DS-303 (effects, panels).

#### [day1#three-programmes] A municipal services authority runs three programmes and must decide what to scale

*The case for four days*

- **Permit-decision drafting assistant.** Drafts permit decision letters. Rolled out in phases: five volunteer offices in week 10, then weeks 18, 26 and 40. Three offices start next year.
- **Citizen service chatbot.** Applicants cannot be made to use it; a trial texted a link to a random half of 20,000 applicants.
- **Data-sharing platform.** Pulls land and civil defence records. Every office must have it within a year. Not started.

The data: a synthetic 52-week panel of 24 permit offices in four regions, with three applicant groups: individuals, businesses, developers. The true effects were planted, so every estimate can be checked.

### Session 1: Claims, logic models and estimands

#### [day1#s1] Claims, logic models and estimands

*Session 1*

- Separate inputs, activities, outputs, outcomes and impact in a logic model
- Write an estimand per claim: population, unit, outcome, contrast and horizon
- Spot claims that no data could test

Course map: Day 1 of 4, session 1 of 4

#### [day1#charter-claims] Which of these claims could be true while nobody is better off?

*The drafting assistant's charter*

| Claim | As written | What kind of claim |
| --- | --- | --- |
| C1 | Cut officer time per decision by 40% | an effect on speed |
| C2 | Citizens receive decisions sooner | an effect on speed, for citizens |
| C3 | More consistent, higher quality, fewer returned | an effect on quality |
| C4 | 90% of officers use it every week | use, not an effect |
| C5 | Save SAR 6 million a year | a value case: benefits set against costs, built on C1 and C3 |

#### [day1#logic-model] A logic model runs from what is spent to what changes

*From spending to change*

1. **Inputs** licences, hosting, training, review
2. **Activities** The drafting assistant drafts; officers edit and sign
3. **Outputs** drafts, active officers, templates
4. **Outcomes** minutes per decision, days to decision, returns
5. **Impact** correct decisions sooner, time for inspections

> **The test.** An outcome is visible without the tool's own logs. If only the drafting assistant can count it, it is an output.

#### [day1#vague-claim] "40% faster" has at least three readings, with different answers

*Reading a claim as an evaluator*

- **Officer minutes.** Time an officer spends on one decision. The drafting assistant acts here first.
- **Citizen days.** Days from complete application to decision. Mostly queue and inspections.
- **Drafting only.** Minutes spent writing the letter, not reviewing it. Not logged anywhere.

> **What goes wrong.** The vendor picks the reading with the biggest number after the data arrive.

#### [day1#estimand-parts] An estimand names the number that would settle the claim

*Pinning a claim to one reading*

| Part | C1, written as an estimand |
| --- | --- |
| Population | permit decisions in offices that adopted the drafting assistant |
| Unit | a decision |
| Outcome | officer handling minutes |
| Contrast | with the drafting assistant against without, same offices and weeks |
| Horizon | weeks 0 to 26 after adoption |
| Summary | mean difference in minutes, and as a percentage |

#### [day1#adoption-framework] The national framework asks for indicators; you turn them into estimands

*AI Adoption Framework, Saudi Data and Artificial Intelligence Authority (SDAIA)*

- Link each AI initiative to **measurable outputs**; its examples include work hours saved, beneficiary satisfaction and model accuracy.
- Measure **internal adoption** from usage data and employee surveys.
- Evaluate **economic impact**, including what the money spent brings back.
- Review initiatives **quarterly**.

- **What this course adds.** "Hours saved" is a number only once you say compared with what, for whom and over how long. That sentence is the estimand.

#### [day1#testable] Which of the five claims can our data test?

*Claims against data*

| Claim | Testable? | From |
| --- | --- | --- |
| C1 minutes | yes | case management system, by office and week |
| C2 days | yes | case management system |
| C3 quality | partly | returns are logged; quality needs people to judge letters |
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

#### [day1#dashboard-counts] These four counts tripled. Would any of them fall if decisions got worse?

*The vendor's dashboard*

| Count, whole authority | Weeks 1 to 26 | Weeks 27 to 52 |
| --- | --- | --- |
| Drafts generated | 12,434 | 40,396 |
| Logins | 7,108 | 22,692 |
| Templates used | 7,456 | 24,195 |
| Chat prompts | 29,898 | 96,985 |

> **None would.** They grew because more offices adopted. They say the tool is used, not that anything got better.

#### [day1#four-kinds] Separate activity, speed, quality and value

*The framework*

- **Activity.** Is it used? Drafts, logins, prompts.
- **Speed.** Is it faster? Minutes per decision, days to decision.
- **Quality.** Is it right? Returns within 30 days, and letters scored by trained raters.
- **Value.** Is it worth it? Riyals per 100 decisions, net of costs.

> **What goes wrong.** Speed without quality rewards fast wrong decisions. Report the two together, always.

#### [day1#per-decision] Same week, same data, two averages: which one do you report?

*Officer handling time, week 1*

- **58.7** minutes, weighted by the number of decisions
- **61.7** minutes, a plain mean of the panel's rows

A row of the panel is one office, one week and one applicant group.

> **58.7: average per decision, not per row.** In the plain mean, small offices and developer files count far beyond their share.

#### [day1#returns-by-group] What happens to returns when the drafting assistant writes the letter?

*Returned within 30 days*

| Applicant group | Office-weeks without the drafting assistant | With the drafting assistant |
| --- | --- | --- |
| Business | 6.4% | 4.3% |
| Developer | 9.2% | 7.6% |
| Individual | 10.5% | **13.0%** |

> **Not yet an effect.** Offices with the drafting assistant differ from offices without it. Day 3 estimates the effect properly.

#### [day1#rework-cost] A returned decision is done twice: that is rework, and it costs money

*Putting a price on quality*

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

*One table for the whole framework*

| Measure | Kind | Claim | Source | Owner |
| --- | --- | --- | --- | --- |
| Minutes per decision | speed | C1 | case management | director of permit offices |
| Days to decision | speed | C2 | case management | director of permit offices |
| Return rate, by group | quality | C3 | case management | quality unit |
| Rated quality | quality | C3 | trained raters | programme evaluation |
| Cost per 100 decisions | value | C5 | case management, finance | finance directorate |
| Weekly active officers | activity | C4 | Drafting-assistant logs | vendor, to the data office |

#### [day1#goodhart] Target minutes alone and you will get faster wrong decisions

*When a measure becomes a target*

This is Goodhart's law: once a measure becomes a target, people work on the measure, and it stops measuring well.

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

#### [day1#why-blind] Returns catch only the errors that someone noticed

*Measuring quality*

- Sample signed decisions at random every quarter.
- Two trained raters score each letter on a four-point rubric.
- Raters never see how a letter was drafted, or which office wrote it: a blind review.

- **Expectation enters the score.** A rater who knows a letter came from the drafting assistant also rates what they expect of the drafting assistant.

#### [day1#rating-plan] Write the plan before anyone rates a letter

*Before the first letter*

| Part | In the solution |
| --- | --- |
| Sample | 120 decisions a quarter, at random, drawn by the quality unit |
| Strata | groups sampled separately: office, applicant group, drafted by the assistant or by hand |
| Rubric | 1 wrong or no legal basis; 2 reasons incomplete; 3 complete, minor wording; 4 right, complete, clear |
| Blinding | office, officer, template footer and draft identifiers removed; one letter style |
| Agreement | checked every batch; too low triggers calibration: raters score anchor letters, whose right score is agreed, and compare |
| Adjudication | a third rater when the two differ by two points |

#### [day1#kappa-idea] Two raters agree on most letters. How much of that is luck?

*Two raters, one letter*

- Two raters who pass almost everything agree often by chance.
- Kappa removes that chance agreement: 0 is chance, 1 is perfect.
- On an ordered scale, weighted kappa counts a disagreement by its size.

```python
# file: Lab 1.3
po = mean(a == b)                    # observed
pe = pa*pb + (1-pa)*(1-pb)           # by chance
kappa = (po - pe) / (1 - pe)
```

#### [day1#kappa-result] Is 72.5% agreement good enough?

*Forty letters, two blind raters*

- **72.5%** agree on pass or fail, 29 of 40 letters
- **0.44** Cohen's kappa, pass or fail
- **0.52** quadratic-weighted kappa, four levels

The plan's floor is 0.6: this batch triggers calibration.

Rater A passes 52.5% of letters, rater B 70%. Rater B scores 0.35 points higher on average.

#### [day1#unblinded] The manager knew how each letter was drafted. What gap did the manager find?

*Assistant-drafted letters minus letters by hand*

| Item | Value |
| --- | --- |
| Blind raters | +0.50 points |
| Manager, unblinded | +0.80 points |

The same 40 letters.

> **Which number was published?** The vendor's report quotes the manager's.

#### [day1#sample-size-kappa] Forty cases give a wide interval: plan the sample for the precision you need

*Planning the next quarter*

- The interval around kappa narrows with the square root of the number of cases: half the width takes four times the letters.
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

#### [day1#metr-study] Developers expected AI tools to make them 24% faster. What did the clock say?

*A published trial*

- **+24%** speed-up they expected before
- **+20%** speed-up they believed afterwards
- **19%** longer to finish, as measured

METR, 2025: 16 experienced open-source developers, 246 real issues, randomised to allow or disallow AI tools.

#### [day1#why-overreport] Nobody lied. So why do self-reports run high?

*Belief against the clock*

- **Memory.** People remember the work they stopped doing, not the work they started. Reviewing the draft did not feel like work.
- **Investment.** Volunteer offices chose the tool and want it to work.
- **Who answers.** The keenest officers answer surveys most often.

#### [day1#measured-change] Measure each office against the offices not yet using the tool

*A difference in differences for one office*

1. **Office's change** weeks g to g+5 minus weeks g-5 to g-2
2. **Not-yet offices' change** the same weeks
3. **Measured** minutes per decision

Week g is the week the office goes live.

> **Week g-1 is the training week.** Officers are slower while they learn, so it would be an unfair starting point.

#### [day1#gap-result] Officers reported 18 minutes saved. What do the logs show?

*Survey and logs, the same offices*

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

> **Never multiply survey minutes by officer cost.** That turns a belief into riyals.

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
- Refresh simulation in Python: draw a small sample 1,000 times and count how often its mean passes a limit. Day 2 does this for a whole rollout.
- Bring one question: what would you want fixed before a rollout starts?
