"""What to try next (`hive suggest`, plan section 3, item 8). The user chooses; nothing is chosen here.

For each catalog method and parameter value: the node's eligibility metric over the last 28 days, the
replay estimate where the method has a replay, and the hive's results from the records shipped with the
release (results/records/ next to this package) of the method with that parameter value and the catalog
entry's version: records by verdict and the median cost ratio. A node whose newest session ran on a client
older than catalog.min_client is not eligible, and a closing line names both versions.
"""
import json
import statistics
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

from . import catalog, profile, record, replay

PERIOD_DAYS = 28
RECORDS_DIR = Path(__file__).resolve().parent.parent / "results" / "records"


def recent(rows, today, days=PERIOD_DAYS):
    lo = (today - timedelta(days=days)).isoformat()
    return [r for r in rows if (r.get("start") or "")[:10] >= lo]


def metrics(rows, today):
    rs = recent(rows, today)
    s = {}
    for w in profile.WINDOWS:
        sum_c = sum(r["s_sums"][str(w)][0] for r in rs)
        added = sum(r["s_sums"][str(w)][1] for r in rs)
        s[str(w)] = profile.s_value(sum_c, added) if sum_c else None
    cost = sum(r["cost"] for r in rs)
    bash = sum(r["bash"]["cost"] for r in rs)
    latest = max((r for r in rs if version_tuple(r.get("client_version"))), key=lambda r: r.get("start") or "",
                 default=None)
    return {"sessions": len(rs), "s_window": s, "bash_cost_share": bash / cost if cost else None, "cost": cost,
            "client_version": latest["client_version"] if latest else None}


version_tuple = catalog.version_tuple


def client_problem(m, met):
    """None when the newest session's client is recent enough for the method (catalog.min_client), else
    one line that names both versions."""
    need, why = catalog.min_client(m)
    have = met.get("client_version")
    have_t, need_t = version_tuple(have), version_tuple(need)
    if have_t is not None and need_t is not None and have_t >= need_t:
        return None
    reason = ("the version in which the setting exists" if why == "setting" else
              "the minimum for every method of kind {} (an earlier client can undo the trial's edit of the "
              "settings file)".format(m["kind"]))
    return "Claude Code {} is older than {}, {}; update Claude Code".format(
        have or "(no version logged)", need, reason)


def eligibility(m, met, value):
    """(metric value, minimum) for one parameter value of a method. The metric value is None, so the
    method is not eligible, when client_problem finds the newest session's client too old."""
    e = m["eligibility"]
    if client_problem(m, met):
        return None, e["min"]
    if e["metric"] == "s_window":
        return met["s_window"].get(str(value)), e["min"]
    if e["metric"] == "bash_cost_share":
        return met["bash_cost_share"], e["min"]
    raise ValueError(e["metric"])


def hive_results(m, value, records_dir=RECORDS_DIR):
    """Shipped records of catalog entry m with this parameter value and the entry's version: counts by
    verdict and the median cost ratio."""
    verdicts, ratios = Counter(), []
    name, _values = catalog.param(m)
    for f in sorted(Path(records_dir).glob("*.json")) if Path(records_dir).is_dir() else []:
        try:
            rec = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            continue
        if record.validate(rec):
            continue
        rm = rec["method"]
        if rm["id"] != m["id"] or rm["version"] != m["version"] or rm["params"].get(name) != value:
            continue
        verdicts[rec["verdict"]] += 1
        if rec["cost_ratio"]["estimate"] is not None:
            ratios.append(rec["cost_ratio"]["estimate"])
    return {"records": sum(verdicts.values()), "by_verdict": dict(verdicts),
            "median_cost_ratio": statistics.median(ratios) if ratios else None}


def suggest(rows, dirs, today=None, run_replay=True, records_dir=RECORDS_DIR):
    today = today or date.today()
    met = metrics(rows, today)
    out = []
    for mid in catalog.all_ids():
        m = catalog.load(mid)
        name, values = catalog.param(m)
        rp = replay.run(dirs, values, today) if (run_replay and m["replay"] == "bash_output_limit") else None
        client = client_problem(m, met)
        for v in values:
            val, lo = eligibility(m, met, v)
            out.append({"method": mid, "param": name, "value": v, "metric": m["eligibility"]["metric"],
                        "metric_value": val, "min": lo, "eligible": val is not None and val >= lo,
                        "client": client,
                        "replay": replay.summary(rp, v) if rp else None,
                        "proposed_by_replay": rp is not None and rp["proposed"] == v,
                        "hive": hive_results(m, v, records_dir)})
    return met, out


def render(met, out):
    lines = ["Sessions in the last {} days: {}; weighted cost ${:,.2f}".format(PERIOD_DAYS, met["sessions"], met["cost"])]
    for o in out:
        val = "-" if o["metric_value"] is None else "{:.1%}".format(o["metric_value"])
        rp = o["replay"]
        rtext = "no replay" if rp is None else "replay net {:.2%}, needed {:.0%}, {}".format(
            rp["net_saving_share"], rp["needed_rate"], "passes" if rp["passes"] else "does not pass")
        h = o["hive"]
        htext = "hive: no records" if not h["records"] else "hive: {} records ({}), median cost ratio {}".format(
            h["records"], ", ".join("{} {}".format(k, n) for k, n in sorted(h["by_verdict"].items())),
            "-" if h["median_cost_ratio"] is None else "{:.3g}".format(h["median_cost_ratio"]))
        lines.append("{} {}={}: {} {} (min {:.0%}) -> {}; {}{}; {}".format(
            o["method"], o["param"], o["value"], o["metric"], val, o["min"],
            "eligible" if o["eligible"] else "not eligible", rtext,
            " (proposed)" if o["proposed_by_replay"] else "", htext))
    for text in dict.fromkeys(o["client"] for o in out if o["client"]):
        lines.append("Not eligible: " + text + ".")
    return "\n".join(lines)
