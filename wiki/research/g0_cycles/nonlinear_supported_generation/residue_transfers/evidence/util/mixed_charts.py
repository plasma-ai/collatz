"""Mixed boundary scales: local clocks vary while cyclic clock sums telescope.

Charts are H(n)=(2^s*n+j)/3^h for (s,h)=(1,1),(2,2),(4,3).
An original block (K,A) maps to (K+h_old-h_new,A+s_old-s_new).
One-tile rules have a complete finite tail bound; joint rules use 2 tiles
with exponents b,c in 1..6. This is a first test, not a coverage assertion.
"""

from audit import need, OUT
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path
from phase_rules import affines, carry, decode, word
from ternary_triples import clock_audit

CHARTS = [(1, 1), (2, 2), (4, 3)]


def tail(N, q, k):
    S = 0
    for i in range(k - 1):
        M = N - q * 3 ** (k - i - 1)
        need(M % 3, 'M % 3')
        a = (abs(M) & -abs(M)).bit_length() - 1
        if a == 0:
            return S
        N = M // 2**a
        S += a
    R = q - N
    need(R % 3, 'R % 3')
    return S + (abs(R) & -abs(R)).bit_length() - 1


def comparison(w, t, j, s, h):
    ss = affines(w)
    tt = affines(tuple(t) + (1,), Q(2**s, 3**h), Q(j, 3**h))
    cuts = []
    inds = []
    for a, b in ss:
        opts = [((bb - b) / (a - aa), i) for i, (aa, bb) in enumerate(tt) if aa < a]
        opts += [(Q(0), i) for i, (aa, bb) in enumerate(tt) if aa == a and bb < b]
        if not opts:
            return None
        cut, i = min(opts)
        cuts.append(cut)
        inds.append(i)
    z = max([Q(0)] + cuts)
    threshold = max(55, z.numerator // z.denominator + 1)
    need(
        all(
            (
                tt[i][0] <= a and tt[i][0] * threshold + tt[i][1] < a * threshold + b
                for (a, b), i in zip(ss, inds)
            )
        ),
        'all((tt[i][0] <= a and tt[i][0] * threshold + tt[i][1] < a * threshold + b for (a, b), i in zip(ss, inds)))',
    )
    return dict(threshold=threshold, indices=inds)


def main():
    vertices = []
    ids = {}
    lifts = []
    inverse_vertices = []
    for ci, (s, h) in enumerate(CHARTS):
        pp, qq = (2**s, 3**h)
        ls = defaultdict(list)
        for j in range(-55 * pp + 1, 47 * qq - 55 * pp, 2):
            if j % 3 == 0:
                continue
            vi = len(vertices)
            inverse = decode(-j, h, s) if j < 0 else None
            v = dict(chart=ci, s=s, h=h, j=j, predecessor_word=inverse)
            vertices.append(v)
            ids[ci, j] = vi
            ls[j % qq].append(vi)
            if inverse is not None:
                inverse_vertices.append(vi)
        lifts.append(ls)
    edges = []
    bounds = []
    for vi, v in enumerate(vertices):
        si, hi, ji = (v['s'], v['h'], v['j'])
        for cj, (sj, hj) in enumerate(CHARTS):
            kt = 6 + hi - hj
            bound = tail(2**si * 1121 - 729 * ji, 3**hj, kt)
            bmax = bound - 7 - si + sj
            bounds.append(
                dict(source_vertex=vi, end_chart=cj, target_A_bound=bound, max_b=bmax)
            )
            for b in range(1, bmax + 1):
                at = b + 7 + si - sj
                if at < kt:
                    continue
                residue = -(2**sj) * 1121 * pow(2, -b - 7, 3**hj) % 3**hj
                for vj in lifts[cj][residue]:
                    jj = vertices[vj]['j']
                    num = 2**si * 1121 + 2**at * jj - 729 * ji
                    need(num % 3**hj == 0, 'num % 3 ** hj == 0')
                    t = decode(num // 3**hj, kt, at)
                    if t is None:
                        continue
                    comp = comparison(word((b,)), t, ji, si, hi)
                    edges.append(
                        dict(
                            j=vi, jp=vj, bs=(b,), delta=3 - b, target=t, comparison=comp
                        )
                    )
    single_count = len(edges)
    for bs in product(range(1, 7), repeat=2):
        w = word(bs)
        C, K, A = (carry(w), len(w), sum(w))
        for vi, v in enumerate(vertices):
            si, hi, ji = (v['s'], v['h'], v['j'])
            for cj, (sj, hj) in enumerate(CHARTS):
                kt, at = (K + hi - hj, A + si - sj)
                if at < kt:
                    continue
                residue = -(2**sj) * 1121 * pow(2, -bs[-1] - 7, 3**hj) % 3**hj
                for vj in lifts[cj][residue]:
                    jj = vertices[vj]['j']
                    num = 2**si * C + 2**at * jj - 3**K * ji
                    need(num % 3**hj == 0, 'num % 3 ** hj == 0')
                    t = decode(num // 3**hj, kt, at)
                    if t is None:
                        continue
                    comp = comparison(w, t, ji, si, hi)
                    edges.append(
                        dict(
                            j=vi,
                            jp=vj,
                            bs=bs,
                            delta=sum((3 - b for b in bs)),
                            target=t,
                            comparison=comp,
                        )
                    )
    panels = []
    inv = set(inverse_vertices)
    for label, ee in [
        ('decoded', edges),
        ('compared', [e for e in edges if e['comparison'] is not None]),
        (
            'predecessor_free',
            [e for e in edges if e['j'] not in inv and e['jp'] not in inv],
        ),
        (
            'compared_predecessor_free',
            [
                e
                for e in edges
                if e['comparison'] is not None
                and e['j'] not in inv
                and (e['jp'] not in inv)
            ],
        ),
    ]:
        vv = sorted({e[k] for e in ee for k in ('j', 'jp')})
        audit = clock_audit(vv, ee)
        live = [r['vertices'] for r in audit if r['clock_live']]
        summary = dict(
            label=label,
            edges=len(ee),
            clock_live_components=[[vertices[i] for i in vs] for vs in live],
            max_threshold=max(
                [e['comparison']['threshold'] for e in ee if e['comparison']],
                default=None,
            ),
        )
        panels.append(dict(summary=summary, components=audit))
        print(json.dumps(summary), flush=True)
    out = dict(
        vertices=vertices,
        predecessor_vertices=inverse_vertices,
        tail_bounds=bounds,
        single_edges=single_count,
        edges=edges,
        panels=panels,
    )
    (OUT / 'mixed_charts.json').write_text(json.dumps(out, indent=2) + '\n')
    print(
        json.dumps(
            dict(
                vertices=len(vertices),
                single_edges=single_count,
                total_edges=len(edges),
            )
        ),
        flush=True,
    )


if __name__ == '__main__':
    main()
