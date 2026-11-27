"""All-place price identity for every chronological prefix center."""
from __future__ import annotations
import json
import math
import sys
from pathlib import Path
from common import records, v
from common import require
from paths import OUT, WORD_ASSET
HERE = OUT
ASSET = WORD_ASSET

def lg(n):
    k = max(0, n.bit_length() - 53)
    return k + math.log2(n >> k)

def run():
    ans = []
    for name, original, es in records():
        ns = [0]
        ss = [0]
        ms = [es[0]['m']]
        for e in es:
            ns.append(ns[-1] + e['K'])
            ss.append(ss[-1] + e['D'])
            ms.append(e['m2'])
        count = 0
        final = []
        for j in range(1, len(ns)):
            x0 = (1 << ns[j]) * ms[j]
            x1 = 3 ** ss[j]
            require(math.gcd(x0, x1) == 1 and x0 >= x1, 'math.gcd(x0, x1) == 1 and x0 >= x1')
            h = lg(x0)
            log_uj = lg(x0) - lg(x1)
            for p in range(j):
                a0 = 3 ** ss[p]
                a1 = (1 << ns[p]) * ms[p]
                require(math.gcd(a0, a1) == 1 and a1 >= a0, 'math.gcd(a0, a1) == 1 and a1 >= a0')
                ev = a0 * x0 - a1 * x1
                require(ev > 0 and v(ev, 2) == ns[p] and (v(ev, 3) == ss[p]), 'ev > 0 and v(ev, 2) == ns[p] and (v(ev, 3) == ss[p])')
                require(ev >= (1 << ns[p]) * 3 ** (ss[j] - es[p]['D']) * es[p]['C'], "ev >= (1 << ns[p]) * 3 ** (ss[j] - es[p]['D']) * es[p]['C']")
                target_height = lg(a1)
                lambda_arch = h + target_height - lg(ev)
                proximity_target = lambda_arch + ns[p] + math.log2(3) * ss[p]
                log_up = lg(a1) - lg(a0)
                log_difference = lg(ev) - lg(a0) - lg(x1)
                formula = ns[p] + math.log2(3) * ss[p] + log_uj + log_up - log_difference
                require(abs(formula - proximity_target) < 1e-08, 'abs(formula - proximity_target) < 1e-08')
                coordinates = 2 * h - lg(ms[j])
                surplus = proximity_target - lg(ms[j])
                require(abs(coordinates + proximity_target - 2 * h - surplus) < 1e-08, 'abs(coordinates + proximity_target - 2 * h - surplus) < 1e-08')
                count += 1
                if j == len(es):
                    final.append(dict(p=p, target_height=target_height, point_height=h, height_ratio=target_height / h, all_place_target_price=proximity_target, surplus_over_2h=surplus, relative_surplus=surplus / h))
        row = dict(name=name, checked_pairs=count, final_centers=final)
        ans.append(row)
        eligible = [x for x in final if x['height_ratio'] <= 0.25]
        best = max(eligible, key=lambda x: x['surplus_over_2h']) if eligible else None
        print(name, 'pairs', count, 'best_at_height_ratio_le_1/4', best, flush=True)
    (HERE / 'prefix_centers.json').write_text(json.dumps(ans, indent=2) + '\n')
