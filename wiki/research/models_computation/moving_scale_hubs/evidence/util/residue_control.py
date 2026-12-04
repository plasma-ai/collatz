"""Exact control and mean-mode tests for the finite Poisson repair."""

from __future__ import annotations

import bisect
import json
from collections import Counter, defaultdict
from fractions import Fraction as F
from pathlib import Path

from util import complete_pairs as cp

OUT = Path(__file__).resolve().parents[1] / 'output' / 'residue'
OUT.mkdir(parents=True, exist_ok=True)
A, B = 512, 1024


def need(value, why):
    if not value:
        raise ValueError(why)


def forcing(q, c, M, C, L, fine, beta):
    v = [2 * C[r] - 3 * L[r] for r in range(M)]
    E = lambda r: r * pow(2, -1, M) % M
    O = lambda r: (q * r + c) * pow(2, -1, M) % M
    s = lambda r: (q * r + c) * pow(2, -1, q * M) % (q * M)
    eta = [F(fine[s(r)]) - F(C[O(r)], q) for r in range(M)]
    rhs = [beta[r] + eta[r] - F(v[E(r)], 3) for r in range(M)]
    lhs = [C[r] - F(2 * C[E(r)], 3) - F(C[O(r)], q) for r in range(M)]
    need(lhs == rhs, ('full-box equation', q, c, M))
    need(sum(eta) == 0, 'unweighted refinement defect sum')
    return rhs


records, done, _, peak = cp.trajectories(5, 1)


def label(n, H):
    k = bisect.bisect_left(records[n], H)
    if k < len(records[n]):
        return records[n][k]
    need(done[n], 'quinary unresolved height')
    return 0


checked = 0
for j in range((cp.CEILING // B).bit_length()):
    H = B * 2**j
    atoms = defaultdict(list)
    for n in range(1, B):
        e = label(n, H)
        if e:
            atoms[e].append(n)
    for e, members in atoms.items():
        for M in [5, 25]:
            C = Counter(n % M for n in members)
            L = Counter(n % M for n in members if n < A)
            fine = Counter(n % (5 * M) for n in members)
            beta = Counter(n % M for n in members if n % 2 and (5 * n + 1) // 2 >= B)
            rhs = forcing(5, 1, M, C, L, fine, beta)
            need(
                max(C.values()) <= F(15, 2) * max(map(abs, rhs)),
                'substochastic inverse bound',
            )
            checked += 1

# This is a nonnegative integer VECTOR countermodel, not an actual source set.
countermodels = []
for c in [1, -1]:
    for M in [3, 9, 27]:
        for h in [1, 20]:
            C = Counter(dict.fromkeys(range(M), 3 * h))
            L = Counter(dict.fromkeys(range(M), h))
            fine = Counter(dict.fromkeys(range(3 * M), h))
            beta = Counter(dict.fromkeys(range(M), h))
            rhs = forcing(3, c, M, C, L, fine, beta)
            need(all(z == 0 for z in rhs), 'zero centered forcing')
            u = sum(2 * C[r] - 3 * L[r] for r in range(M))
            need(u == 3 * h * M and sum(beta.values()) == h * M, 'uncontrolled mean')
            countermodels.append(
                dict(c=c, M=M, h=h, u=u, root_mass=h * M, oscillation=0)
            )

report = dict(
    quinary_components_checked=checked,
    quinary_operator_row_sum='13/15',
    quinary_supnorm_inverse_bound='15/2',
    abstract_mean_countermodels=countermodels,
)
(OUT / 'residue_control.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(report), flush=True)
