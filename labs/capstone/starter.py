# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2"]
# ///
"""Release the capstone data for one programme, but only after the measurement plan is fixed.

    uv run python capstone/starter.py --programme drafting --seed 1234 --plan ../my-capstone/plan.md --out ../my-capstone/data

Run from labs/. The trainer gives each participant a seed. The script refuses to write any data until
it finds a plan file with the required sections; it then prints the plan's SHA-256 fingerprint and
writes it, with the date and the seed, to RELEASE.md next to the data. Commit plan.md before running:
the fingerprint and the commit date show the plan came first.

Programmes:
  drafting  a new phased rollout of the drafting assistant to 24 offices (same structure as the labs,
            different offices and effect sizes)
  chatbot   a new SMS encouragement trial of the chatbot
  platform  the data-sharing platform, rolled out as a randomised stepped wedge in six steps; one year
            of days to decision for applications that need other agencies' records

Trainers: add --truth to print the planted effects for a seed instead of releasing data.
Everything is synthetic.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

LABS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LABS))
import prepare_data as G  # noqa: E402  the labs' generator, reused with new parameters

REQUIRED = ["primary outcome", "estimand", "analysis", "smallest effect", "decision rule", "data terms"]


def check_plan(path: Path) -> str:
    if not path.exists():
        sys.exit(f"No plan at {path}. Write and commit your measurement plan first (see capstone/README.md).")
    text = path.read_text(encoding="utf-8")
    low = text.lower()
    missing = [s for s in REQUIRED if s not in low]
    if missing:
        sys.exit("The plan is missing these sections: " + ", ".join(missing))
    if len(text.split()) < 150:
        sys.exit(f"The plan has {len(text.split())} words; a plan that fixes the analysis needs at least 150.")
    return text


def params(programme: str, seed: int) -> dict:
    r = np.random.default_rng(seed + 7)
    if programme == "drafting":
        return {"effect_scale": round(float(r.uniform(0.6, 1.2)), 3),
                "rework_individual": round(float(r.choice([0.0, 0.02, 0.03])), 3),
                "spill": round(float(r.uniform(-1.5, 0.0)), 2)}
    if programme == "chatbot":
        return {"complier_share": round(float(r.uniform(0.15, 0.3)), 3),
                "always_share": round(float(r.uniform(0.04, 0.1)), 3),
                "effect": round(float(r.uniform(-0.1, -0.02)), 3)}
    return {"effect_days": round(float(r.uniform(-2.5, -0.5)), 2), "office_sd": 2.3, "residual_sd": 6.2,
            "drift_per_week": round(float(r.uniform(-0.04, 0.0)), 3)}


def drafting(seed: int, p: dict, out: Path):
    G.SIZE_MULT = {k: v * p["effect_scale"] for k, v in {"small": 1.25, "medium": 1.0, "large": 0.85}.items()}
    G.GROUP_REWORK_EFFECT = {"individual": p["rework_individual"], "business": -0.012, "developer": -0.010}
    G.SPILL = p["spill"]
    rng = np.random.default_rng(seed)
    off = G.offices(rng)
    pan, _ = G.panel(off, rng)
    act = G.activity(off, pan, rng)
    return {"offices.csv": off, "panel.csv": pan, "activity.csv": act}


def chatbot(seed: int, p: dict, out: Path, n: int = 20_000):
    rng = np.random.default_rng(seed)
    z = rng.permutation(np.repeat([0, 1], n // 2))
    never = 1 - p["complier_share"] - p["always_share"]
    kind = rng.choice(["always", "complier", "never"], n, p=[p["always_share"], p["complier_share"], never])
    d = np.where(kind == "always", 1, np.where(kind == "complier", z, 0))
    base = np.select([kind == "always", kind == "complier"], [0.15, 0.26], 0.30)
    y = rng.random(n) < base + p["effect"] * d
    calls = rng.poisson(np.select([kind == "always"], [0.5], 1.1) - 0.35 * d)
    grp = rng.choice(G.GROUPS, n, p=[0.55, 0.30, 0.15])
    trial = pd.DataFrame({"applicant": np.arange(600001, 600001 + n), "group": grp, "encouraged": z,
                          "used_chatbot": d, "incomplete": y.astype(int), "calls": calls})
    return {"chatbot_trial.csv": trial}


def platform(seed: int, p: dict, out: Path):
    rng = np.random.default_rng(seed)
    off = G.offices(rng)[["office", "region", "size", "officers"]]
    steps = np.repeat([9, 17, 25, 33, 41, 49], 4)          # six steps of four offices, order drawn at random
    off = off.assign(platform_week=rng.permutation(steps))
    rows = []
    for _, o in off.iterrows():
        u = rng.normal(0, p["office_sd"])
        for w in range(1, 53):
            n = int(rng.poisson(o.officers * 2.0))
            if n == 0:
                continue
            on = w >= o.platform_week
            mu = 14 + u + p["drift_per_week"] * (w - 1) + (p["effect_days"] if on else 0.0)
            days = np.maximum(1.0, mu + rng.normal(0, p["residual_sd"], n))
            rows.append((o.office, w, n, round(float(days.mean()), 2)))
    pan = pd.DataFrame(rows, columns=["office", "week", "applications", "mean_days_to_decision"])
    return {"platform_offices.csv": off, "platform_panel.csv": pan}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--programme", required=True, choices=["drafting", "chatbot", "platform"])
    ap.add_argument("--seed", required=True, type=int, help="the seed your trainer gave you")
    ap.add_argument("--plan", type=Path, help="your measurement plan (Markdown)")
    ap.add_argument("--out", type=Path, help="folder for the data")
    ap.add_argument("--truth", action="store_true", help="trainers: print the planted parameters and stop")
    a = ap.parse_args()

    p = params(a.programme, a.seed)
    if a.truth:
        print(json.dumps({"programme": a.programme, "seed": a.seed, **p}, indent=1))
        return
    if a.plan is None or a.out is None:
        sys.exit("--plan and --out are required to release data.")
    text = check_plan(a.plan)
    fp = hashlib.sha256(text.encode("utf-8")).hexdigest()
    a.out.mkdir(parents=True, exist_ok=True)
    files = {"drafting": drafting, "chatbot": chatbot, "platform": platform}[a.programme](a.seed, p, a.out)
    for name, df in files.items():
        df.loc[:, [c for c in df.columns if not c.startswith("_")]].to_csv(a.out / name, index=False, lineterminator="\n")
    release = (f"# Data release\n\nProgramme: {a.programme}\nSeed: {a.seed}\nReleased: {dt.date.today().isoformat()}\n"
               f"Plan: {a.plan.name}\nPlan SHA-256: {fp}\nFiles: {', '.join(files)}\n")
    (a.out / "RELEASE.md").write_text(release, encoding="utf-8", newline="\n")
    print(f"plan fingerprint {fp}")
    print(f"wrote {', '.join(files)} and RELEASE.md to {a.out}")


if __name__ == "__main__":
    main()
