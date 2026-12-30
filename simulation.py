"""Synthetic review-capacity model. No AI agents or real-world predictions."""
import argparse
import csv
from math import exp, log
from pathlib import Path

SCENARIOS = {
    "demand-leading": (100., 120., .15, .05),
    "matched-growth": (100., 120., .10, .10),
    "oversight-leading": (100., 120., .05, .15),
}

def metrics(demand, capacity):
    if demand <= 0 or capacity < 0:
        raise ValueError("demand must be positive and capacity nonnegative")
    reviewed = min(demand, capacity)
    return {
        "scheduled": demand,
        "review_capacity": capacity,
        "coverage_ceiling": reviewed / demand,
        "permissive_unreviewed_fraction": 1 - reviewed / demand,
        "fail_closed_executed_fraction": reviewed / demand,
        "fail_closed_executed_review_coverage": 1.0 if reviewed > 0 else None,
    }

def threshold(a0, h0, a, h, q):
    if a0 <= 0 or h0 <= 0 or not 0 < q < 1 or a <= h:
        raise ValueError("requires positive initial magnitudes, 0<q<1 and a>h")
    return log(h0 / (q * a0)) / (a - h)

def scenario(params, t):
    a0, h0, a, h = params
    return metrics(a0 * exp(a * t), h0 * exp(h * t))

def generate(out):
    rows=[]
    for label,params in SCENARIOS.items():
        for t in range(61):
            rows.append({"scenario": label, "time": t, **scenario(params,t)})
    with Path(out).open("w", newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} synthetic scenario rows to {out}")
    print(f"10% equality threshold (demand-leading): {threshold(*SCENARIOS['demand-leading'], .1):.6f} synthetic time units")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",default="results.csv")
    generate(p.parse_args().out)
