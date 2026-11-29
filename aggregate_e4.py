"""E4: combine the timing runs of results/e4_runs/ into the values of Table VIII.

Each run (python exp_overhead.py) reports, per primitive, the median of seven repetition means.
Table VIII gives the median of the three run values; the spread is (max - min) / min over the runs.
"""
import glob, json, statistics

runs = [json.load(open(f)) for f in sorted(glob.glob("results/e4_runs/e4_run*.json"))]
keys = [k for k, v in runs[0].items() if k.endswith("_us")]
out = {"runs": len(runs)}
for k in keys:
    v = [r[k] for r in runs]
    out[k] = {"median_of_runs": statistics.median(v), "spread_pct": 100 * (max(v) - min(v)) / min(v)}
json.dump(out, open("results/e4_aggregate.json", "w"), indent=1)
for k in keys:
    print(f"{k:34s} {out[k]['median_of_runs']:9.2f} us   spread {out[k]['spread_pct']:.1f}%")
