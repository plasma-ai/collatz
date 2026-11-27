"""First tests on both sides of the homogeneous 35/59 carry ratio.

The 2/3 scale is above it, and 4/9 is below it. All cyclic residue
conditions are anchored at a power of 3, coprime to the source conductor.
"""

from audit import need, OUT
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path
from phase_rules import affines, carry, decode, word
from ternary_triples import clock_audit


def compare(w, t, j, p, q):
    ss = affines(w)
    tt = affines(tuple(t) + (1,), Q(p, q), Q(j, q))
    cuts = []
    indices = []
    for a, b in ss:
        options = [((bb - b) / (a - aa), i) for i, (aa, bb) in enumerate(tt) if aa < a]
        options += [(Q(0), i) for i, (aa, bb) in enumerate(tt) if aa == a and bb < b]
        if not options:
            return None
        cut, i = min(options)
        cuts.append(cut)
        indices.append(i)
    z = max([Q(0)] + cuts)
    threshold = max(55, z.numerator // z.denominator + 1)
    need(
        all(
            (
                tt[i][0] <= a and tt[i][0] * threshold + tt[i][1] < a * threshold + b
                for (a, b), i in zip(ss, indices)
            )
        ),
        'all((tt[i][0] <= a and tt[i][0] * threshold + tt[i][1] < a * threshold + b for (a, b), i in zip(ss, indices)))',
    )
    return dict(threshold=threshold, indices=indices)


def tail(j, p, q):
    N, S = (p * 1121 - 729 * j, 0)
    for i in range(5):
        M = N - q * 3 ** (5 - i)
        need(M % 3, 'M % 3')
        a = (abs(M) & -abs(M)).bit_length() - 1
        if a == 0:
            return S
        N = M // 2**a
        S += a
    R = q - N
    need(R % 3, 'R % 3')
    return S + (abs(R) & -abs(R)).bit_length() - 1


def panel(p, q):
    js = [j for j in range(-55 * p + 1, 47 * q - 55 * p, 2) if j % 3]
    lifts = defaultdict(list)
    for j in js:
        lifts[j % q].append(j)
    bounds = {j: tail(j, p, q) for j in js}
    max_b = max(bounds.values()) - 7
    words = [(b,) for b in range(1, max_b + 1)]
    words += list(product(range(1, 7), repeat=2))
    words += list(product(range(1, 7), repeat=3))
    edges = []
    count = 0
    for bs in words:
        w = word(bs)
        C, K, A = (carry(w), len(w), sum(w))
        jp_residue = -p * 1121 * pow(2, -bs[-1] - 7, q) % q
        for j in js:
            for jp in lifts[jp_residue]:
                count += 1
                num = p * C + 2**A * jp - 3**K * j
                need(num % q == 0, 'num % q == 0')
                t = decode(num // q, K, A)
                if t is None:
                    continue
                if len(bs) == 1:
                    need(A <= bounds[j], 'A <= bounds[j]')
                edges.append(
                    dict(
                        j=j,
                        jp=jp,
                        bs=bs,
                        target=t,
                        delta=sum((3 - b for b in bs)),
                        comparison=compare(w, t, j, p, q),
                    )
                )
    panels = []
    for label, ee in [
        ('decoded', edges),
        ('compared', [e for e in edges if e['comparison']]),
    ]:
        audit = clock_audit(js, ee)
        summary = dict(
            scale=[p, q],
            label=label,
            states=len(js),
            tested=count,
            edges=len(ee),
            max_single_b=max_b,
            clock_live_components=[a['vertices'] for a in audit if a['clock_live']],
            max_threshold=max(
                [e['comparison']['threshold'] for e in ee if e['comparison']],
                default=None,
            ),
        )
        panels.append(dict(summary=summary, components=audit))
        print(json.dumps(summary), flush=True)
    return dict(p=p, q=q, tail_bounds=bounds, edges=edges, panels=panels)


def main():
    out = [panel(2, 3), panel(4, 9)]
    (OUT / 'small_scales.json').write_text(json.dumps(out, indent=2) + '\n')
