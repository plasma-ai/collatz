"""Keep signed whole-component credits before taking a dyadic rank deficit."""
from .common import require
from array import array
from collections import Counter
from pathlib import Path
import json
from .forest import forest, native

def profile(hist):
    H = max(hist, default=-1) + 1
    ranks = [0] * (H + 1)
    for m in range(H - 1, -1, -1):
        ranks[m] = ranks[m + 1] + hist[m]
    return ranks

def val(a, m):
    return a[m] if m < len(a) else 0

def run(q, lower=None, upper=None):
    Y = 1 << q - 1
    st, h, _, _, old = lower if lower is not None else forest(3, 1, Y)
    fs, fh, _, queue, new = upper if upper is not None else forest(3, 1, 2 * Y)
    root = array('I', [0]) * (2 * Y)
    for v in reversed(queue):
        z = native(3, 1, v)
        root[v] = v if z >= 2 * Y else root[z]
    hs = {}
    for v in queue:
        r = root[v]
        if r not in hs:
            hs[r] = (Counter(), Counter())
        hs[r][0][fh[v]] += 1
        if v < Y:
            require(st[v] == 3, 'certificate obligation')
            hs[r][1][h[v]] += 1
    absorbed = profile(Counter((h[v] for v in range(1, Y) if st[v] == 3 and fs[v] != 3)))
    profiles = [(profile(a), profile(b)) for a, b in hs.values()]
    rows = []
    for b in (8, 16, 24, 32):
        signed = [0] * len(new)
        positive = [0] * len(new)
        local_maximum_sum = 0
        for nr, orr in profiles:
            local = []
            for m in range(len(nr)):
                d = val(nr, m + b) - val(orr, m)
                signed[m] += d
                positive[m] += max(0, d)
                local.append(d)
            local_maximum_sum += max(0, max(local))
        for m in range(len(new)):
            require(signed[m] - val(absorbed, m) == val(new, m + b) - val(old, m), 'certificate obligation')
        global_values = [signed[m] - val(absorbed, m) for m in range(len(new))]
        m = max(range(len(new)), key=lambda j: global_values[j])
        pm = max(range(len(new)), key=lambda j: positive[j])
        rows.append(dict(b=b, delta=max(0, global_values[m]), time=m, positive_sum_at_global_time=positive[m], negative_sum_at_global_time=positive[m] - signed[m], absorbed_at_global_time=val(absorbed, m), maximum_component_positive_sum=positive[pm], positive_sum_time=pm, signed_sum_at_positive_peak=signed[pm], absorbed_at_positive_peak=val(absorbed, pm), separate_component_maximum_sum=local_maximum_sum))
    out = dict(q=q, large_components=len(hs), checks=rows)
    print(json.dumps(out), flush=True)
    return out
