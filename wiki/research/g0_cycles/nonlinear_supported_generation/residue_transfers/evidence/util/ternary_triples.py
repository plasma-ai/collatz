"""A three-tile first test beyond the two-tile predecessor-only component."""

from audit import need, OUT
from collections import defaultdict
from itertools import product
import json
from pathlib import Path
from phase_rules import carry, decode, word
from uniform_shifts import scc
from ternary_shifts import comparison, positive_cycle


def clock_audit(js, edges):
    out = []
    components = scc(js, edges)
    for vs in components:
        ee = [e for e in edges if e['j'] in vs and e['jp'] in vs]
        if not ee:
            continue
        upper = positive_cycle(vs, ee, lambda e: 5 * e['delta'] - 2 * len(e['bs']))
        lower = positive_cycle(vs, ee, lambda e: len(e['bs']) - 2 * e['delta'])
        out.append(
            dict(
                vertices=vs,
                edges=len(ee),
                upper_bound_2_5=upper,
                lower_bound_1_2=lower,
                clock_live=upper['positive_cycle'] is not None
                and lower['positive_cycle'] is not None,
            )
        )
    return out


def main():
    old = json.loads((OUT / 'ternary_shifts.json').read_text())
    js = [j for j in range(-879, 389, 2) if j % 3]
    lifts = defaultdict(list)
    for j in js:
        lifts[j % 27].append(j)
    edges = old['edges']
    count = dict(tested=0, decoded=0, compared=0)
    for bs in product(range(1, 7), repeat=3):
        w = word(bs)
        C, K, A = (carry(w), len(w), sum(w))
        jp_residue = -16 * 1121 * pow(2, -bs[-1] - 7, 27) % 27
        for j in js:
            for jp in lifts[jp_residue]:
                count['tested'] += 1
                num = 16 * C + 2**A * jp - 3**K * j
                need(num % 27 == 0, 'num % 27 == 0')
                t = decode(num // 27, K, A)
                if t is None:
                    continue
                count['decoded'] += 1
                comp = comparison(w, t, j)
                count['compared'] += comp is not None
                edges.append(
                    dict(
                        j=j,
                        jp=jp,
                        bs=bs,
                        target=t,
                        delta=sum((3 - b for b in bs)),
                        comparison=comp,
                    )
                )
    good = [e for e in edges if e['comparison'] is not None]
    panels = []
    for label, ee in [('decoded', edges), ('compared', good)]:
        audit = clock_audit(js, ee)
        summary = dict(
            label=label,
            edges=len(ee),
            cyclic_components=len(audit),
            clock_live_components=[r['vertices'] for r in audit if r['clock_live']],
            max_threshold=max(
                [
                    e['comparison']['threshold']
                    for e in ee
                    if e['comparison'] is not None
                ],
                default=None,
            ),
        )
        panels.append(dict(summary=summary, components=audit))
        print(json.dumps(summary), flush=True)
    (OUT / 'ternary_triples.json').write_text(
        json.dumps(dict(counts=count, edges=edges, panels=panels), indent=2) + '\n'
    )
    print(json.dumps(count), flush=True)


if __name__ == '__main__':
    main()
