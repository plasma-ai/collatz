"""Joint-block test after exhaustive one-tile boundary-shift classification."""

from audit import need, OUT
from collections import defaultdict
from itertools import product
import json
from pathlib import Path
from phase_rules import carry, decode, word, comparison
from uniform_shifts import analyse


def summarize(rr):
    return dict(
        cyclic_components=len(rr),
        component_sizes=sorted([len(r['vertices']) for r in rr], reverse=True),
        nonzero_winding_components=sum((bool(r['discrepant_edges']) for r in rr)),
    )


def main():
    base = json.loads((OUT / 'uniform_shifts.json').read_text())
    js = [j for j in range(-1924, 848, 2) if j % 59]
    lifts = defaultdict(list)
    for j in js:
        lifts[j % 59].append(j)
    edges = [dict(e, bs=[e['b']], comparison=True) for e in base['edges']]
    counts = dict(test_cases=0, decoded=0, comparison=0)
    for bs in product(range(1, 7), repeat=2):
        w = word(bs)
        C, K, A = (carry(w), len(w), sum(w))
        delta = sum((3 - b for b in bs))
        for j in js:
            for jp in lifts[j * pow(2, delta, 59) % 59]:
                counts['test_cases'] += 1
                num = 35 * C + 2**A * jp - 3**K * j
                need(num % 59 == 0, 'num % 59 == 0')
                t = decode(num // 59, K, A)
                if t is None:
                    continue
                counts['decoded'] += 1
                comp = comparison(w, t, j, bound=55)
                counts['comparison'] += comp is not None
                edges.append(
                    dict(j=j, jp=jp, bs=bs, delta=delta, target=t, comparison=comp)
                )
    good = [e for e in edges if e['comparison'] is not None]
    records = analyse(js, edges)
    comp_records = analyse(js, good)
    summary = dict(
        joint_counts=counts,
        decoded=summarize(records),
        compared=summarize(comp_records),
    )
    (OUT / 'joint_shifts.json').write_text(
        json.dumps(
            dict(
                summary=summary,
                edges=edges,
                components=records,
                compared_components=comp_records,
            ),
            indent=2,
        )
        + '\n'
    )
    print(json.dumps(summary, indent=2), flush=True)
