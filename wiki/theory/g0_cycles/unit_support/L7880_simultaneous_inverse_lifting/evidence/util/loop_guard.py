"""First test: positive size guards do not imply integral loop normalization."""

from .guards import need
from fractions import Fraction
from itertools import permutations
from math import gcd, lcm, prod
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1] / 'output'


def normalize(word):
    A, C, k = (0, 0, len(word))
    for a in word:
        C = 3 * C + 2**A
        A += a
    D = 2**A - 3**k
    need(D > 0, 'exact obligation at source line 18')
    n, ns = (Fraction(C, D), [])
    for a in word:
        ns.append(n)
        n = (3 * n + 1) / 2**a
    need(n == ns[0], 'exact obligation at source line 23')
    return ns


def run():
    rows = [(143, 1, 215), (215, 1, 323), (323, 1, 485), (485, 4, 91), (7, 1, 11)]
    need(
        all((3 * u + 1 == 2**a * v for u, a, v in rows)),
        'exact obligation at source line 32',
    )
    need(
        prod((u for u, _, _ in rows)) == prod((v for _, _, v in rows)),
        'exact obligation at source line 33',
    )
    successes = []
    for order in permutations(range(5)):
        if order[0] != 0:
            continue
        ns, n = ([], Fraction(1))
        for i in order:
            ns.append(n)
            u, _, v = rows[i]
            n *= Fraction(v, u)
        need(n == 1, 'exact obligation at source line 44')
        M = lcm(*(v.denominator for v in ns))
        Ns = [int(M * v) for v in ns]
        g = gcd(*Ns)
        Ns = [v // g for v in Ns]
        gs = [gcd(Ns[i], Ns[(i + 1) % 5]) for i in range(5)]
        aa = [rows[i][1] for i in order]
        need(
            gcd(*Ns) == 1 and all((v % 2 for v in Ns)),
            'exact obligation at source line 51',
        )
        need(
            all((3 * Ns[i] + gs[i] == 2 ** aa[i] * Ns[(i + 1) % 5] for i in range(5))),
            'exact obligation at source line 52',
        )
        need(
            all((Ns[i] // gs[i] == rows[order[i]][0] for i in range(5))),
            'exact obligation at source line 53',
        )
        xs = normalize(aa)
        need(
            any((x.denominator != 1 for x in xs)), 'exact obligation at source line 55'
        )
        guards = []
        for i, gg in enumerate(gs):
            if gg == 1:
                continue
            B, j = (0, (i + 1) % 5)
            while gs[j] == 1:
                B += aa[j]
                j = (j + 1) % 5
            guards.append(
                dict(
                    edge=i,
                    target=Ns[(i + 1) % 5],
                    B=B,
                    passes=Ns[(i + 1) % 5] > 2 ** (B + 1),
                )
            )
        if all((row['passes'] for row in guards)):
            successes.append(
                dict(
                    order=order,
                    states=Ns,
                    gcds=gs,
                    word=aa,
                    normalized=list(map(str, xs)),
                    guards=guards,
                    defects=[str(n - x) for n, x in zip(Ns, xs)],
                )
            )
    successes.sort(key=lambda row: max(row['states']))
    out = dict(
        rows=rows,
        permutations_tested=24,
        primitive_guard_pass_nonintegral=len(successes),
        smallest=successes[0] if successes else None,
        all_proper=next(
            (r for r in successes if all((g > 1 for g in r['gcds']))), None
        ),
    )
    (ROOT / 'loop_guard.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    run()
