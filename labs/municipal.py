"""Helpers for the DS-406 labs: the data of the case organisation (a municipal services authority) and shared tools.

    import municipal as U
    pan = U.panel()               # office x week x applicant group
    ow = U.office_week(pan)       # office x week, decision-weighted
    gt = U.att_gt(ow, U.offices())

Quick mode (DS406_QUICK=1) lowers the number of simulations and resamples, so every solution runs
in a minute or two on a laptop processor. Numbers on the slides come from full mode.
"""

from __future__ import annotations

import hashlib
import json
import os
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
import pandas as pd

LABS = Path(__file__).resolve().parent
DATA = LABS / "data"
REF = DATA / "reference"
ART = LABS / "artifacts"

QUICK = os.environ.get("DS406_QUICK", "0") == "1"
MODE = "quick" if QUICK else "full"
STRICT = os.environ.get("DS406_STRICT", "0") == "1"        # solution runs: a failed check stops the run
WRITE_REF = os.environ.get("DS406_WRITE_REF", "0") == "1"  # the trainer's run that writes data/reference/
NOT_YET = 10_000                                            # adoption week of an office outside the window

MINUTE_SAR = 2.6           # fully loaded cost of an officer minute (the charter)
GROUPS = ["individual", "business", "developer"]


def pick(full, quick):
    """The full value, or the small one in quick mode."""
    return quick if QUICK else full


def check(ok: bool, what: str) -> bool:
    """Print a self-check. In a solution run (DS406_STRICT=1) a failed check stops the run."""
    print(("✅ " if ok else "❌ ") + what)
    if STRICT and not ok:
        raise AssertionError(what)
    return bool(ok)


def _jsonable(v):
    if isinstance(v, pd.DataFrame):
        return {"__frame__": json.loads(v.to_json(orient="split"))}
    if isinstance(v, pd.Series):
        return {"__series__": json.loads(v.to_json(orient="split"))}
    if isinstance(v, dict):
        return {str(k): _jsonable(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [_jsonable(x) for x in v]
    if isinstance(v, np.ndarray):
        return [_jsonable(x) for x in v.tolist()]
    if isinstance(v, (np.integer,)):
        return int(v)
    if isinstance(v, (np.floating,)):
        return float(v)
    if isinstance(v, (np.bool_,)):
        return bool(v)
    return v


def _unjson(v):
    if isinstance(v, dict) and "__frame__" in v:
        f = v["__frame__"]
        return pd.DataFrame(f["data"], index=f["index"], columns=f["columns"])
    if isinstance(v, dict) and "__series__" in v:
        f = v["__series__"]
        return pd.Series(f["data"], index=f["index"], name=f.get("name"))
    if isinstance(v, dict):
        return {k: _unjson(x) for k, x in v.items()}
    if isinstance(v, list):
        return [_unjson(x) for x in v]
    return v


def keep(name: str, value):
    """Record a result of the solution run as the reference for the safety nets (trainer run only)."""
    if WRITE_REF:
        REF.mkdir(parents=True, exist_ok=True)
        path = REF / f"{name}.{MODE}.json"
        path.write_text(json.dumps(_jsonable(value), indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return value


def reference(name: str):
    """The reference result of an exercise, for a participant who skipped it."""
    path = REF / f"{name}.{MODE}.json"
    print(f"↪ using the reference result for {name} (data/reference/{path.name})")
    return _unjson(json.loads(path.read_text(encoding="utf-8")))


def save(name: str, text: str) -> Path:
    """Write a lab's output (a plan, a memo, a brief) to labs/artifacts/."""
    ART.mkdir(exist_ok=True)
    path = ART / name
    path.write_text(text, encoding="utf-8", newline="\n")
    print("wrote", path.relative_to(LABS).as_posix())
    return path


def fingerprint(text: str) -> str:
    """SHA-256 of a text: the time-stamped fingerprint of a measurement plan."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def style():
    import matplotlib
    if "ipykernel" not in sys.modules:
        matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"figure.figsize": (8, 4.2), "axes.spines.top": False, "axes.spines.right": False,
                         "axes.grid": True, "grid.alpha": 0.3, "font.size": 10})
    return plt


def show(fig, name: str | None = None):
    """Show a figure in a notebook; in a script, save it under artifacts/ instead."""
    import matplotlib.pyplot as plt
    if name:
        ART.mkdir(exist_ok=True)
        fig.savefig(ART / name, dpi=110, bbox_inches="tight")
    if "ipykernel" in sys.modules:
        plt.show()
    else:
        plt.close(fig)


# ---------------------------------------------------------------- data

@lru_cache(maxsize=None)
def _csv(name: str) -> pd.DataFrame:
    return pd.read_csv(DATA / name)


def offices() -> pd.DataFrame:
    """24 permit offices: region, size, officers, whether they volunteered, drafting-assistant adoption week (empty: not yet)."""
    d = _csv("offices.csv").copy()
    d["adopt_week"] = d["adopt_week"].astype("Int64")
    return d


def panel() -> pd.DataFrame:
    """Weekly outcomes per office and applicant group: decisions, handling minutes, returns for correction, days to decision."""
    return _csv("panel.csv").copy()


def activity() -> pd.DataFrame:
    return _csv("activity.csv").copy()


def survey() -> pd.DataFrame:
    return _csv("survey.csv").copy()


def ratings() -> pd.DataFrame:
    return _csv("ratings.csv").copy()


def platform_pre() -> pd.DataFrame:
    return _csv("platform_pre.csv").copy()


def chatbot_trial() -> pd.DataFrame:
    return _csv("chatbot_trial.csv").copy()


def truth() -> dict:
    return json.loads((DATA / "truth.json").read_text(encoding="utf-8"))


def text(name: str) -> str:
    return (DATA / name).read_text(encoding="utf-8")


def office_week(pan: pd.DataFrame | None = None, groups: list[str] | None = None) -> pd.DataFrame:
    """Office x week: decisions, decision-weighted handling minutes and days, rework rate."""
    pan = panel() if pan is None else pan
    if groups:
        pan = pan[pan.group.isin(groups)]
    pan = pan.assign(_m=pan.handling_min * pan.decisions, _w=pan.wait_days * pan.decisions)
    ow = pan.groupby(["office", "week"], as_index=False)[["decisions", "rework", "_m", "_w"]].sum()
    ow["handling_min"] = ow._m / ow.decisions
    ow["wait_days"] = ow._w / ow.decisions
    ow["rework_rate"] = ow.rework / ow.decisions
    out = ow.drop(columns=["_m", "_w"]).merge(offices(), on="office")
    out["adopt"] = out.adopt_week.astype("float").fillna(NOT_YET)
    out["treated"] = (out.week >= out.adopt).astype(int)
    out["event"] = out.week - out.adopt
    return out


# ---------------------------------------------------------------- staggered difference-in-differences

def _matrix(ow: pd.DataFrame, y: str):
    m = ow.pivot(index="office", columns="week", values=y)
    adopt = ow.drop_duplicates("office").set_index("office").adopt.reindex(m.index)
    return m.to_numpy(float), adopt.to_numpy(float), list(m.columns), list(m.index)


def att_gt(ow: pd.DataFrame, y: str = "handling_min", control: str = "notyet", anticipation: int = 1,
           base_weeks: int = 4, rows: np.ndarray | None = None, exclude_controls: set | None = None,
           horizon: int = 10) -> pd.DataFrame:
    """Group-time effects in the manner of Callaway and Sant'Anna (unconditional), with a base window.

    For each adoption cohort g and week t: the change in mean outcome of cohort g from its base window
    (the `base_weeks` weeks before week g - anticipation) to week t, minus the same change in the
    comparison offices. Comparison offices are those not yet treated in week max(t, g - 1) + anticipation
    ("notyet") or not treated in the window at all ("never"). Weeks before the base window, from `horizon`
    weeks before adoption, are kept as leads for the event study. `rows` resamples offices (the bootstrap);
    `exclude_controls` removes offices from every comparison group.
    """
    M, A, weeks, names = _matrix(ow, y)
    if rows is not None:
        M, A, names = M[rows], A[rows], [names[i] for i in rows]
    ex = np.array([n in (exclude_controls or set()) for n in names])
    W = np.array(weeks)
    out = []
    for g in sorted(set(A[A < NOT_YET])):
        coh = A == g
        b1 = int(g - anticipation - 1)
        b0 = b1 - base_weeks + 1
        if b0 < W[0]:
            continue
        bidx = [weeks.index(w) for w in range(b0, b1 + 1)]
        for ti, t in enumerate(W):
            if t < g - horizon or b0 <= t <= b1:
                continue
            ref = max(t, g - 1) + anticipation
            ctrl = (A >= NOT_YET) if control == "never" else ((A > ref) & ~coh)
            ctrl = ctrl & ~ex
            if ctrl.sum() == 0:
                continue
            d_t = np.nanmean(M[coh, ti] - M[coh][:, bidx].mean(axis=1))
            d_c = np.nanmean(M[ctrl, ti] - M[ctrl][:, bidx].mean(axis=1))
            out.append((int(g), int(t), int(t - g), d_t - d_c, int(coh.sum()), int(ctrl.sum())))
    return pd.DataFrame(out, columns=["cohort", "week", "event", "att", "n_treated", "n_control"])


def aggregate(gt: pd.DataFrame, by: str = "overall", max_event: int | None = None):
    """Aggregate group-time effects: 'overall' (post cells, weighted by cohort size), 'event' or 'cohort'."""
    d = gt if max_event is None else gt[gt.event <= max_event]
    if by == "event":
        if d.empty:
            return pd.Series(dtype=float)
        return d.groupby("event").apply(lambda x: np.average(x.att, weights=x.n_treated), include_groups=False)
    post = d[d.event >= 0]
    if by == "cohort":
        return post.groupby("cohort").att.mean()
    if post.empty:                      # a resample with no treated cohort or no comparison offices
        return float("nan")
    return float(np.average(post.att, weights=post.n_treated))


def bootstrap(stat, n_offices: int = 24, reps: int | None = None, seed: int = 4060) -> np.ndarray:
    """Resample offices with replacement (the cluster) and return `reps` draws of stat(rows)."""
    reps = reps or pick(400, 60)
    rng = np.random.default_rng(seed)
    return np.array([stat(rng.integers(0, n_offices, n_offices)) for _ in range(reps)])


def twfe(ow: pd.DataFrame, y: str = "handling_min") -> tuple[float, float]:
    """Two-way fixed effects: y on the treated flag with office and week effects, standard errors clustered by office."""
    from linearmodels.panel import PanelOLS
    p = ow.set_index(["office", "week"])
    fit = PanelOLS.from_formula(f"{y} ~ treated + EntityEffects + TimeEffects", p).fit(cov_type="clustered", cluster_entity=True)
    return float(fit.params["treated"]), float(fit.std_errors["treated"])


def interval(draws: np.ndarray, level: float = 0.95) -> tuple[float, float]:
    """Percentile interval of bootstrap draws; draws that could not be computed (NaN) are left out."""
    a = (1 - level) / 2
    d = np.asarray(draws, float)
    return float(np.nanquantile(d, a)), float(np.nanquantile(d, 1 - a))


def words_for(p: float) -> str:
    """Plain words for a probability, on the scale the course uses in briefs."""
    for cut, w in [(0.95, "almost certain"), (0.80, "very likely"), (0.60, "likely"), (0.40, "about as likely as not"),
                   (0.20, "unlikely"), (0.05, "very unlikely")]:
        if p >= cut:
            return w
    return "almost certainly not"


def region_share(ow: pd.DataFrame) -> pd.Series:
    """For each office-week row: the share of the other offices in the same region that use the drafting assistant that week."""
    t = ow[["office", "region", "week", "treated"]]
    tot = t.groupby(["region", "week"]).treated.transform("sum")
    n = t.groupby(["region", "week"]).office.transform("count")
    return (tot - t.treated) / (n - 1)
