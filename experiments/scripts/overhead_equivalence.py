#!/usr/bin/env python3
"""Between-configuration throughput comparisons used in Section VI-B and Table S6a.

Usage: python3 overhead_equivalence.py <raw_dir> [out.json]

For each workload, the ratio of mean throughput of configuration X to configuration B
(X in C, D, E) with a 95% Welch interval on the log scale, and the pooled estimate that
averages the log ratios of the six workloads with equal weight. The comparisons were made
after the experiment and are descriptive.
"""
import json, glob, sys, collections
import numpy as np
from scipy import stats

raw = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else None
R = [json.load(open(f)) for f in glob.glob(raw + '/*.json')]
T = collections.defaultdict(list)
for r in R:
    T[(r['config_id'], r['workload_id'])].append(r['resources']['ops_per_second'])
W = ['B2', 'B3', 'B4', 'A1', 'A2', 'A3']

def ratio(a, b):
    la, lb = np.log(a), np.log(b)
    d = la.mean() - lb.mean()
    se = np.sqrt(la.var(ddof=1) / len(a) + lb.var(ddof=1) / len(b))
    t = stats.t.ppf(.975, len(a) + len(b) - 2)
    return [100 * (np.exp(x) - 1) for x in (d, d - t * se, d + t * se)]

res = {}
for c in 'CDE':
    res[c] = {w: ratio(np.array(T[(c, w)]), np.array(T[('B', w)])) for w in W}
    d, v = [], []
    for w in W:
        la, lb = np.log(T[(c, w)]), np.log(T[('B', w)])
        d.append(la.mean() - lb.mean()); v.append(la.var(ddof=1) / len(la) + lb.var(ddof=1) / len(lb))
    dm, se = np.mean(d), np.sqrt(np.sum(v)) / len(W)
    res[c]['pooled'] = [100 * (np.exp(x) - 1) for x in (dm, dm - 1.96 * se, dm + 1.96 * se)]
for c in 'CDE':
    for k, (m, lo, hi) in res[c].items():
        print(f'{c} vs B  {k:7s} {m:+6.1f}%  [{lo:+6.1f}, {hi:+6.1f}]')
if out:
    json.dump(res, open(out, 'w'), indent=1)
