# Measuring the Impact of Data and AI Programmes: labs

Hands-on notebooks for the SDAIA Academy course **DS-406 Measuring the Impact of Data and AI Programmes (قياس أثر برامج البيانات والذكاء الاصطناعي)**. Every lab works on the synthetic data of **a fictional municipal services authority** (the case organisation) with 24 permit offices and three programmes: **the permit-decision drafting assistant**, rolled out in phases; **the citizen service chatbot**, tested with a randomised encouragement; and **the data-sharing platform**, still to be rolled out. Each lab starts from supplied data, so none depends on an earlier one.

No lab calls a language model and nothing downloads a model. A laptop processor or a Colab CPU runtime is enough; every solution runs in a minute or two.

## Quick start

**Google Colab**
1. Open a notebook from the [course page](https://sdaiaacademy.github.io/ds-406/), or directly: `https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/<notebook>.ipynb`.
2. Run the first cell. It clones this repository and installs `requirements-colab.txt`.

**Local**
```bash
git clone https://github.com/SDAIAAcademy/ds-406
cd ds-406/labs
uv sync                          # creates the environment from pyproject.toml (uv.lock pins every version)
uv run python prepare_data.py    # optional: rebuilds labs/data/ (committed), the same bytes every time
uv run jupyter lab
```
Run `00_setup_check.ipynb` once before Day 1. It imports every dependency and reads the data.

**Windows.** Keep the virtual environment in a short folder: set `UV_PROJECT_ENVIRONMENT` to a short path (for example a folder at the root of your drive) before `uv sync`. To run a notebook from the command line, set `PYTHONUTF8=1` first, so the notebook is read as UTF-8.

## Notebooks

| Day | Session | Notebook |
|---|---|---|
| 0 | Setup | [`00_setup_check.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/00_setup_check.ipynb) |
| 1 | Charter to logic model and estimands | [`D1_1_logic_model.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D1_1_logic_model.ipynb) |
| 1 | From activity counts to outcome measures | [`D1_2_outcome_measures.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D1_2_outcome_measures.ipynb) |
| 1 | A blind-rating plan and rater agreement | [`D1_3_blind_review.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D1_3_blind_review.ipynb) |
| 1 | Self-reports against the logs | [`D1_4_perceived_measured.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D1_4_perceived_measured.ipynb) |
| 2 | A design the data-sharing platform rollout can run | [`D2_1_design_effect.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D2_1_design_effect.ipynb) |
| 2 | Power of a six-step stepped wedge | [`D2_2_stepped_wedge.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D2_2_stepped_wedge.ipynb) |
| 2 | The chatbot's effect among compliers | [`D2_3_encouragement.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D2_3_encouragement.ipynb) |
| 2 | The measurement plan for the data-sharing platform | [`D2_4_measurement_plan.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D2_4_measurement_plan.ipynb) |
| 3 | How the naive comparison overstates | [`D3_1_selection.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D3_1_selection.ipynb) |
| 3 | The drafting assistant's phased rollout, read for the committee | [`D3_2_staggered_rollout.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D3_2_staggered_rollout.ipynb) |
| 3 | Effects by office and citizen group | [`D3_3_who_gains.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D3_3_who_gains.ipynb) |
| 3 | Fading, spillover and the sensitivity table | [`D3_4_fade_spill.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D3_4_fade_spill.ipynb) |
| 4 | A value case as a distribution | [`D4_1_value_case.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D4_1_value_case.ipynb) |
| 4 | One screen for the committee | [`D4_2_programme_view.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D4_2_programme_view.ipynb) |
| 4 | Review the vendor's report | [`D4_3_report_review.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D4_3_report_review.ipynb) |
| 4 | The brief and its three-minute version | [`D4_4_brief.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-406/blob/main/labs/D4_4_brief.ipynb) |

Exercises are marked **✏️ Exercise** and raise `NotImplementedError` until you fill them in. The cell after each exercise is a safety net: it loads the reference result from `data/reference/`, so the rest of the notebook runs even when you skip one. Complete reference versions are in `solutions/`. Cells marked **✱ Stretch** are optional. Self-checks print ✅ or ❌.

**Quick mode.** `DS406_QUICK=1` lowers the number of simulations and resamples. Numbers on the slides come from full mode; quick mode gives the same story with wider noise.

The notebooks are generated from the percent-format sources in `_src/` by `_tools/py2nb.py` (`uv run python _tools/py2nb.py` from `labs/`), which also writes the solutions. Edit the sources, not the notebooks. Labs that write files put them in `artifacts/`; delete that folder before running the course's `academy check`.

## The data

Synthetic and deterministic, generated by `prepare_data.py` with seed 406. No real personal data.

| File | Contents |
|---|---|
| `data/offices.csv` | 24 offices: region, size, officers, whether they volunteered for the pilot, drafting-assistant adoption week (empty: not yet) |
| `data/panel.csv` | 52 weeks x 24 offices x 3 applicant groups: decisions, officer handling minutes per decision, returns for correction within 30 days, days to decision |
| `data/activity.csv` | the vendor dashboard's counts per office and week: drafts, logins, templates, prompts, training hours |
| `data/survey.csv` | the officer survey six weeks after each office adopted: self-reported minutes saved, satisfaction |
| `data/ratings.csv` | 40 decisions rated 1 to 4 by two blind raters and by a manager who knew how each was drafted |
| `data/platform_pre.csv` | days to decision for applications that need other agencies' records, eight weeks before the data-sharing platform |
| `data/chatbot_trial.csv` | the encouragement trial: 20,000 applicants, encouraged or not, used the chatbot or not, returned as incomplete, calls |
| `data/drafting_charter.md`, `data/programme_briefs.md` | the charter of the drafting assistant with its claims and costs; one paragraph each on the chatbot and the data-sharing platform |
| `data/vendor_report.md` | the vendor's impact report, with seeded flaws (Lab 4.3) |
| `data/truth.json` | the true effects the generator planted, to check estimates against |
| `data/reference/` | reference results for the safety-net cells, written by the solution run |

`municipal.py` holds the helpers: loading the data, `office_week()`, the staggered estimator `att_gt()` and `aggregate()`, `bootstrap()` over offices, `twfe()`, `region_share()`, `fingerprint()` and `words_for()`.

## Capstone

`capstone/README.md` describes the three synthetic programmes and the rule that the measurement plan is fingerprinted before the data are released; `capstone/starter.py` releases the data for one programme only when it is given a plan file.
