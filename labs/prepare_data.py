# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2"]
# ///
"""Write the synthetic data of the case organisation, a municipal services authority, into labs/data/.

    uv run prepare_data.py            # from labs/: rewrites every file, the same bytes each time

Everything is synthetic and generated with a fixed seed (406). Nothing describes a real office,
officer or citizen. The generator knows every office's outcome with and without the drafting
assistant, so data/truth.json holds the true effects the labs' estimates are checked against.

Planted, for the trainer (labs/solutions/answer_key.md has the numbers):
- selection: the keenest offices handle decisions faster and adopted the drafting assistant first (Labs 1.4, 3.1);
- a seasonal workload bump and a slow drift down in handling time for every office (Lab 3.1);
- a novelty effect that fades after eight weeks (Lab 3.4);
- spillover: untreated offices improve a little when offices in their region adopt (Lab 3.4);
- harm hidden in the average: rework rises for individual applicants (Lab 3.3);
- survey over-reporting, strongest in keen offices (Lab 1.4);
- a lenient second rater and a manager who rated unblinded (Lab 1.3);
- the seeded flaws of the vendor's impact report (Lab 4.3).
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
import pandas as pd

LABS = Path(__file__).resolve().parent
DATA = LABS / "data"
SEED = 406
WEEKS = 52
GROUPS = ["individual", "business", "developer"]
GROUP_SHARE = {"individual": 0.45, "business": 0.35, "developer": 0.20}
GROUP_MULT = {"individual": 0.6, "business": 1.0, "developer": 1.2}       # effect on handling time
GROUP_REWORK = {"individual": 0.100, "business": 0.060, "developer": 0.090}
GROUP_REWORK_EFFECT = {"individual": 0.030, "business": -0.012, "developer": -0.010}
GROUP_MINUTES = {"individual": -4.0, "business": 0.0, "developer": 9.0}
SIZE_MULT = {"small": 1.25, "medium": 1.0, "large": 0.85}
SIZE_MINUTES = {"small": 3.0, "medium": 0.0, "large": -2.0}
REGIONS = ["North"] * 6 + ["Centre"] * 7 + ["South"] * 5 + ["East"] * 6
COHORTS = [(10, 5), (18, 6), (26, 6), (40, 4)]   # adoption week, number of offices; 3 offices not yet
SPILL = -1.0                                      # minutes, times the share of the region's other offices treated


def season(t: np.ndarray) -> np.ndarray:
    """Workload index by week: a summer building season around week 24 and a holiday dip in weeks 35 and 36."""
    t = np.asarray(t, float)
    s = 1 + 0.18 * np.exp(-((t - 24) / 4.0) ** 2)
    return s - 0.25 * ((t >= 35) & (t <= 36))


def tau_minutes(e: np.ndarray) -> np.ndarray:
    """The base effect of the drafting assistant on officer minutes per decision, by weeks since adoption (e)."""
    e = np.asarray(e, float)
    out = np.zeros_like(e)
    out = np.where(e == -1, 1.5, out)                       # training week: a little slower
    out = np.where(e == 0, -5.0, out)
    out = np.where(e == 1, -8.0, out)
    out = np.where((e >= 2) & (e <= 7), -10.5, out)
    fade = -10.5 + 4.0 * (1 - np.exp(-np.clip(e - 8, 0, None) / 4.0))   # fades towards -6.5
    return np.where(e >= 8, fade, out)


def offices(rng: np.random.Generator) -> pd.DataFrame:
    n = 24
    size = np.array(["small"] * 8 + ["medium"] * 10 + ["large"] * 6)
    rng.shuffle(size)
    lo = {"small": 4, "medium": 8, "large": 13}
    hi = {"small": 7, "medium": 12, "large": 18}
    officers = np.array([rng.integers(lo[s], hi[s] + 1) for s in size])
    keen = rng.normal(0, 1, n)
    order = np.argsort(-keen)                                   # the five keenest volunteered
    rest = order[5:][np.argsort(-(keen[order[5:]] + rng.normal(0, 0.6, n - 5)))]
    ranked = np.concatenate([order[:5], rest])
    adopt = np.full(n, np.nan)
    i = 0
    for week, k in COHORTS:
        adopt[ranked[i:i + k]] = week
        i += k
    df = pd.DataFrame({
        "office": [f"PO-{j + 1:02d}" for j in range(n)],
        "region": REGIONS,
        "size": size,
        "officers": officers,
        "volunteered": False,
        "adopt_week": adopt,
        "_keen": keen,
        "_noise": rng.normal(0, 2.0, n),
    })
    df.loc[order[:5], "volunteered"] = True
    df["adopt_week"] = df["adopt_week"].astype("Int64")
    return df


def spill_share(off: pd.DataFrame, t: int) -> np.ndarray:
    """For each office, the share of the other offices in its region that use the drafting assistant in week t."""
    treated = (off.adopt_week.fillna(999).to_numpy() <= t).astype(float)
    out = np.zeros(len(off))
    for r, idx in off.groupby("region").indices.items():
        tot = treated[idx].sum()
        out[idx] = (tot - treated[idx]) / (len(idx) - 1)
    return out


def panel(off: pd.DataFrame, rng: np.random.Generator):
    rows, truth_rows = [], []
    adopt = off.adopt_week.fillna(10_000).to_numpy(float)
    for t in range(1, WEEKS + 1):
        s = float(season([t])[0])
        share = spill_share(off, t)
        for i, o in off.iterrows():
            e = t - adopt[i]
            treated = e >= 0
            base_apps = o.officers * 11.0 * s
            for g in GROUPS:
                lam = base_apps * GROUP_SHARE[g] * math.exp(rng.normal(0, 0.08))
                n = max(int(rng.poisson(lam)), 3)
                mu = (60 - 3.5 * o._keen + SIZE_MINUTES[o["size"]] + GROUP_MINUTES[g] + 6 * (s - 1)
                      - 0.12 * (t - 1) + o._noise)
                eff = float(tau_minutes([e])[0]) * SIZE_MULT[o["size"]] * GROUP_MULT[g]
                spill = 0.0 if treated else SPILL * share[i]
                minutes = mu + eff + spill + rng.normal(0, 6.0 / math.sqrt(n))
                p0 = GROUP_REWORK[g] - 0.008 * o._keen
                p = p0 + (GROUP_REWORK_EFFECT[g] if treated else 0.0)
                rework = int(rng.binomial(n, min(max(p, 0.01), 0.5)))
                w0 = 11 + 4 * (s - 1) - 0.4 * o._keen + (1.5 if g == "developer" else 0.0)
                weff = (-1.2 * SIZE_MULT[o["size"]]) if treated else 0.0
                wait = w0 + weff + rng.normal(0, 3.0 / math.sqrt(n))
                rows.append((o.office, t, g, n, round(minutes, 2), rework, round(wait, 2)))
                truth_rows.append((o.office, t, g, n, eff, (p - p0), weff, spill))
    cols = ["office", "week", "group", "decisions", "handling_min", "rework", "wait_days"]
    p = pd.DataFrame(rows, columns=cols)
    tr = pd.DataFrame(truth_rows, columns=["office", "week", "group", "decisions", "eff_min", "eff_rework", "eff_wait", "spill_min"])
    return p, tr


def activity(off: pd.DataFrame, pan: pd.DataFrame, rng: np.random.Generator) -> pd.DataFrame:
    """Weekly activity counts per office: what the vendor dashboard shows."""
    dec = pan.groupby(["office", "week"], as_index=False).decisions.sum()
    dec = dec.merge(off[["office", "officers", "adopt_week", "_keen"]], on="office")
    e = dec.week - dec.adopt_week.astype(float).fillna(10_000)
    use = np.clip(0.35 + 0.07 * e.clip(lower=0) + 0.05 * dec._keen, 0, 0.8)
    use = np.where(e >= 0, np.minimum(use, 0.55 + 0.05 * dec._keen + 0.2), 0.0)
    dec["drafts_generated"] = rng.binomial(dec.decisions, np.clip(use, 0, 0.95))
    dec["logins"] = np.where(e >= 0, rng.poisson(dec.officers * 4.5), 0)
    dec["templates_used"] = rng.binomial(dec.drafts_generated, 0.6)
    dec["training_hours"] = np.where(e == -1, dec.officers * 6, 0)
    dec["chat_prompts"] = np.where(e >= 0, rng.poisson(dec.drafts_generated * 2.4), 0)
    return dec[["office", "week", "decisions", "drafts_generated", "logins", "templates_used", "chat_prompts", "training_hours"]]


def survey(off: pd.DataFrame, tr: pd.DataFrame, rng: np.random.Generator) -> pd.DataFrame:
    """The officer survey, six weeks after each office adopted: self-reported minutes saved per decision."""
    rows = []
    for _, o in off.dropna(subset=["adopt_week"]).iterrows():
        resp_rate = float(np.clip(0.45 + 0.12 * o._keen + rng.normal(0, 0.05), 0.15, 0.9))
        n = max(int(round(o.officers * resp_rate)), 2)
        saved = 17 + 3.0 * o._keen + rng.normal(0, 2.0)
        rows.append((o.office, int(o.adopt_week) + 6, n, o.officers, round(saved, 1),
                     round(float(np.clip(3.6 + 0.3 * o._keen + rng.normal(0, 0.2), 1, 5)), 2)))
    return pd.DataFrame(rows, columns=["office", "survey_week", "respondents", "officers", "self_reported_min_saved", "satisfaction_1to5"])


def ratings(rng: np.random.Generator) -> pd.DataFrame:
    """40 permit decisions rated on a 1 to 4 rubric by two blind raters, and earlier by a manager who knew which were drafted with the drafting assistant."""
    drafted = np.array([1] * 20 + [0] * 20)
    rng.shuffle(drafted)
    q = np.clip(np.round(rng.normal(2.7, 0.85, 40)), 1, 4)
    a = np.clip(np.round(q + rng.normal(0, 0.45, 40)), 1, 4)
    b = np.clip(np.round(q + 0.45 + rng.normal(0, 0.5, 40)), 1, 4)
    m = np.clip(np.round(q + 0.65 * drafted + rng.normal(0, 0.4, 40)), 1, 4)
    return pd.DataFrame({
        "case": [f"D-{1001 + i}" for i in range(40)],
        "drafted_with_assistant": drafted,
        "rater_a": a.astype(int), "rater_b": b.astype(int), "manager_unblinded": m.astype(int),
        "_true_quality": q.astype(int),
    })


def platform_pre(off: pd.DataFrame, rng: np.random.Generator) -> pd.DataFrame:
    """Applications that need records from other agencies, eight weeks before the data-sharing platform: days to decision."""
    rows = []
    for _, o in off.iterrows():
        u = rng.normal(0, 2.3)
        for w in range(1, 9):
            for _ in range(int(rng.poisson(o.officers * 2.0))):
                rows.append((o.office, w, round(max(1.0, 14 + u - 0.3 * o._keen + rng.normal(0, 6.2)), 1)))
    return pd.DataFrame(rows, columns=["office", "week", "days_to_decision"])


def chatbot_trial(rng: np.random.Generator, n: int = 20_000) -> pd.DataFrame:
    """The chatbot encouragement trial: half the applicants got an SMS with a link to the chatbot."""
    z = rng.permutation(np.repeat([0, 1], n // 2))
    kind = rng.choice(["always", "complier", "never"], n, p=[0.08, 0.22, 0.70])
    d = np.where(kind == "always", 1, np.where(kind == "complier", z, 0))
    base = np.select([kind == "always", kind == "complier"], [0.15, 0.26], 0.30)
    p = base - 0.08 * d
    y = rng.random(n) < p
    calls = rng.poisson(np.select([kind == "always"], [0.5], 1.1) - 0.35 * d)
    grp = rng.choice(GROUPS, n, p=[0.55, 0.30, 0.15])
    return pd.DataFrame({"applicant": np.arange(500001, 500001 + n), "group": grp, "encouraged": z,
                         "used_chatbot": d, "incomplete": y.astype(int), "calls": calls, "_kind": kind})


CHARTER = """# Programme charter: the permit-decision drafting assistant

A municipal services authority (the case organisation). Owner: director of permit offices.
Sponsor: deputy chief executive. Status: rolled out to 21 of 24 offices.

## The problem

Permit officers write each decision letter by hand from the application, the zoning rules and the
inspection notes. Officers say drafting takes most of their time on a file, letters vary from
office to office, and citizens wait.

## What the drafting assistant does

The drafting assistant drafts the decision letter from the application and the inspection notes. The officer
reviews, edits and signs it. Nothing is sent without an officer's signature.

## Claims

- C1 · The drafting assistant will cut officer time per decision by 40%.
- C2 · Citizens will receive decisions sooner.
- C3 · Decisions will be more consistent and of higher quality, with fewer returned for correction.
- C4 · At least 90% of officers will use the drafting assistant every week within three months.
- C5 · The drafting assistant will save the authority SAR 6 million a year.

## Inputs and costs

- Licence: SAR 4,500 per officer seat per year (240 seats).
- Integration and hosting: SAR 300,000 per year.
- Training: one day per officer at go-live (SAR 900 per officer, once).
- Quality review: a blind review of sampled decisions, SAR 250,000 per year.
- An officer minute costs the authority SAR 2.6, fully loaded.
- A decision returned for correction costs about SAR 180 to put right (officer time and a second visit by the applicant).

## Rollout

Five offices volunteered for the pilot and started in week 10. The other offices followed in
weeks 18, 26 and 40; three offices start next year.

## Data available

Case management system: decisions, officer handling minutes, returns for correction within 30
days, days from application to decision, by office, week and applicant group. Drafting-assistant logs:
drafts, logins, templates, prompts. Officer survey six weeks after go-live. Training records.
"""

BRIEFS = """# Two more programmes

## The citizen service chatbot

Owner: citizen channels manager. The chatbot answers applicants' questions about
which documents a permit needs and checks an application for missing items before it is
submitted. Applicants cannot be made to use it. Claim: fewer applications returned as
incomplete, and fewer calls to the contact centre. A trial sent a text message with a link to
the chatbot to a random half of 20,000 applicants.

Costs and prices for a value case (from the citizen channels budget): licence and hosting
SAR 380,000 a year; a text message SAR 0.08; about 140,000 applicants a year. An application
returned as incomplete costs about SAR 180 (officer time and the applicant's second visit, as in
the drafting assistant's charter); a call to the contact centre costs about SAR 15.

## The data-sharing platform

Owner: the authority's chief data office. The data-sharing platform lets a permit officer pull land registry and
civil defence records directly, instead of asking the applicant to bring them. It is installed
office by office, and every office must have it within a year. Claim: decisions on applications
that need records from other agencies arrive sooner. Officers' handling of these files will be
measured during the rollout.

Costs and prices for a value case (from the chief data office): licence, hosting and record
feeds SAR 900,000 a year; installation SAR 25,000 an office, once. About 23,000 applications a
year need records from other agencies. The authority values a day sooner on such an application
at SAR 40 (the applicant's cost of waiting); this price is a judgement, so state it as one.
"""


def vendor_report(n: dict) -> str:
    return f"""# Impact report on the drafting assistant

Prepared by an analytics vendor for the municipal services authority, week 30.

## Summary

The drafting assistant is a proven success and should be scaled to every office immediately.

## Findings

- R1 · **{n['r1_pct']:.0f}% faster decisions.** In the five pilot offices, officer minutes per
  decision fell from {n['r1_pre']:.1f} in weeks 1 to 9 to {n['r1_post']:.1f} in weeks 12 to 17,
  the first six weeks after go-live.
- R2 · **Officers save {n['r2']:.0f} minutes per decision.** In our survey, officers in the pilot
  offices reported saving {n['r2']:.0f} minutes per decision on average.
- R3 · **Strong adoption.** Officers in the pilot offices generated {n['r3']:,} drafts in their
  first 20 weeks.
- R4 · **Higher quality.** Office managers rated assistant-drafted decisions {n['r4']:.1f} points higher on
  the four-point quality rubric than decisions written by hand.
- R5 · **Happier staff.** Satisfaction with the drafting assistant averaged {n['r5']:.1f} out of 5 in the pilot
  offices.
- R6 · **Pilot offices outperform.** In weeks 12 to 17, pilot offices handled a decision in
  {n['r1_post']:.1f} minutes against {n['r6']:.1f} in offices without the drafting assistant.
- R7 · **SAR {n['r7']:.1f} million a year** if scaled: {n['r1_pct']:.0f}% of officer time across
  all 24 offices.

## Method

Before-and-after comparison of the pilot offices, an officer survey and manager ratings.
"""


def main() -> None:
    rng = np.random.default_rng(SEED)
    DATA.mkdir(exist_ok=True)
    off = offices(rng)
    pan, tr = panel(off, rng)
    act = activity(off, pan, rng)
    sur = survey(off, tr, rng)
    rat = ratings(rng)
    man = platform_pre(off, rng)
    muj = chatbot_trial(rng)

    def write(df: pd.DataFrame, name: str):
        df.loc[:, [c for c in df.columns if not c.startswith("_")]].to_csv(DATA / name, index=False, lineterminator="\n")

    write(off, "offices.csv")
    write(pan, "panel.csv")
    write(act, "activity.csv")
    write(sur, "survey.csv")
    write(rat, "ratings.csv")
    write(man, "platform_pre.csv")
    write(muj, "chatbot_trial.csv")
    (DATA / "drafting_charter.md").write_text(CHARTER, encoding="utf-8", newline="\n")
    (DATA / "programme_briefs.md").write_text(BRIEFS, encoding="utf-8", newline="\n")

    # The vendor's numbers, computed from the same data the participants have
    p2 = pan.merge(off[["office", "adopt_week"]], on="office")

    def wmean(d):
        return float(np.average(d.handling_min, weights=d.decisions))

    pilot = p2[p2.adopt_week == 10]
    pilot_ids = set(pilot.office)
    nums = {"r1_pre": wmean(pilot[pilot.week <= 9]), "r1_post": wmean(pilot[pilot.week.between(12, 17)])}
    nums["r1_pct"] = 100 * (1 - nums["r1_post"] / nums["r1_pre"])
    nums["r2"] = float(sur[sur.office.isin(pilot_ids)].self_reported_min_saved.mean())
    nums["r3"] = int(act[act.office.isin(pilot_ids) & act.week.between(10, 29)].drafts_generated.sum())
    nums["r4"] = float(rat[rat.drafted_with_assistant == 1].manager_unblinded.mean() - rat[rat.drafted_with_assistant == 0].manager_unblinded.mean())
    nums["r5"] = float(sur[sur.office.isin(pilot_ids)].satisfaction_1to5.mean())
    nums["r6"] = wmean(p2[(p2.adopt_week.astype(float).fillna(999) > 17) & p2.week.between(12, 17)])
    year_minutes = float((pan.handling_min * pan.decisions).sum())
    nums["r7"] = nums["r1_pct"] / 100 * year_minutes * 2.6 / 1e6
    (DATA / "vendor_report.md").write_text(vendor_report(nums), encoding="utf-8", newline="\n")

    # The truth, for checking estimates
    trw = tr.merge(off[["office", "adopt_week", "size", "region"]], on="office")
    trw["e"] = trw.week - trw.adopt_week.astype(float)
    ow = trw.groupby(["office", "week"]).apply(
        lambda d: pd.Series({"eff": np.average(d.eff_min, weights=d.decisions),
                             "spill": np.average(d.spill_min, weights=d.decisions),
                             "e": d.e.iloc[0]}), include_groups=False).reset_index()
    post = ow[ow.e >= 0]
    by_e = post.groupby("e").eff.mean()
    truth = {
        "seed": SEED,
        "att_minutes_overall": round(float(post.eff.mean()), 3),
        "att_minutes_by_event_week": {str(int(k)): round(float(v), 3) for k, v in by_e.items() if k <= 26},
        "att_minutes_weeks_0_7": round(float(post[post.e <= 7].eff.mean()), 3),
        "att_minutes_weeks_8_plus": round(float(post[post.e >= 8].eff.mean()), 3),
        "att_minutes_pilot_weeks_12_17": round(float(ow[(ow.office.isin(off[off.adopt_week == 10].office)) & ow.week.between(12, 17)].eff.mean()), 3),
        "att_minutes_treated_weeks_27_30": round(float(ow[(ow.e >= 0) & ow.week.between(27, 30)].eff.mean()), 3),
        "rework_effect_by_group": GROUP_REWORK_EFFECT,
        "minutes_multiplier_by_group": GROUP_MULT,
        "minutes_multiplier_by_size": SIZE_MULT,
        "wait_days_effect_medium_office": -1.2,
        "spillover_minutes_per_share_treated": SPILL,
        "keenest_offices": off.sort_values("_keen", ascending=False).office.head(5).tolist(),
        "chatbot_complier_share": 0.22, "chatbot_effect_compliers": -0.08,
        "platform_office_sd": 2.3, "platform_residual_sd": 6.2,
        "platform_icc": round(2.3 ** 2 / (2.3 ** 2 + 6.2 ** 2), 4),
        "vendor_numbers": {k: round(v, 3) for k, v in nums.items()},
    }
    (DATA / "truth.json").write_text(json.dumps(truth, indent=1) + "\n", encoding="utf-8", newline="\n")
    print("wrote", ", ".join(sorted(p.name for p in DATA.glob("*.*"))))
    print(f"panel: {len(pan):,} office-week-group rows; true ATT {truth['att_minutes_overall']} minutes per decision")


if __name__ == "__main__":
    main()
