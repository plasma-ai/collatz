"""Discover literal targets from one source; finite failures are not universal.

Writes proposed witnesses only to the ignored output/ directory. Use main.py
to verify accepted inputs. The search uses exact Z3 integer/rational constraints.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q
from math import gcd, lcm
from pathlib import Path
from time import monotonic

import z3
from sympy import Matrix
from util.arithmetic import literal
from util.common import CASES, need, prefix
from util.construct import verify


def choose(var, pairs):
    ans = z3.IntVal(0)
    for v, x in reversed(pairs):
        ans = z3.If(var == v, x, ans)
    return ans


def solve(
    name,
    span,
    order,
    seconds,
    folded=False,
    calibration=False,
    correction_bound=None,
    labels_override=None,
    target_override=None,
    local_mode='coefficient',
):
    start = monotonic()
    w, m, b = CASES[name]
    K, A = (len(w), sum(w))
    d = gcd(K, A) if folded else 1
    k, a = (K // d, A // d)
    S = prefix(w)
    X = literal(w, m, b)
    F = Matrix(
        k, k, lambda j, r: sum(Q(2) ** (a * l + S(j - r - l * k)) for l in range(d))
    )
    if not F.det():
        return dict(name=name, verdict='singular; full equations required')
    inv = F.inv()
    den = lcm(*(int(v.q) for v in inv))
    R = [[int(inv[t, j] * den) for j in range(k)] for t in range(k)]
    D = 2**A - m**K
    rem = den
    qD = 1
    while (g := gcd(rem, abs(D))) > 1:
        rem //= g
        qD *= g
    heights = [
        sum(Q(2) ** (a * l + S(j - l * k)) * abs(X[(j - l * k) % K]) for l in range(d))
        / Q(F[j, 0])
        for j in range(k)
    ]
    labels = sorted(range(k), key=lambda j: (heights[j], j), reverse=order == 'down')
    p = [labels.index(j) for j in range(k)]
    if labels_override is not None:
        p = list(labels_override)
        need(sorted(p) == list(range(k)), 'sorted(p) == list(range(k))')
    maxc = k + span - 1
    shift = ((maxc + k - 1) // k + 1) * a
    solver = z3.Solver()
    solver.set(timeout=1000 * seconds, random_seed=3)
    H = [z3.Int(f'H{j}') for j in range(k + 1)]
    P = [z3.Int(f'P{j}') for j in range(k + 1)]
    C = [z3.Int(f'C{j}') for j in range(k)]
    U = [z3.Int(f'U{j}') for j in range(k)]
    low = z3.Int('low')
    solver.add(H[0] == 0, H[k] == a, low >= 0, low < k)
    solver.add(*[H[j + 1] > H[j] for j in range(k)])
    for j in range(k + 1):
        solver.add(P[j] == choose(H[j], [(h, 2**h) for h in range(a + 1)]))
    for j in range(k):
        allowed = [c for c in range(maxc + 1) if (j - c) % k == p[j]]
        solver.add(
            z3.Or(*[C[j] == c for c in allowed]), C[j] >= low, C[j] <= low + span
        )
        solver.add(
            U[j]
            == choose(
                C[j],
                [
                    (c, m**c * 2 ** (shift + (j - c) // k * a) * P[p[j]])
                    for c in allowed
                ],
            )
        )
    coeff = [sum(R[t][j] * U[j] for j in range(k)) for t in range(k)]
    solver.add(*[u >= 0 for u in coeff])
    solver.add(z3.Sum(*[z3.If(u > 0, 1, 0) for u in coeff]) >= min(k, 4))
    need(
        local_mode in ('coefficient', 'actual'),
        "local_mode in ('coefficient', 'actual')",
    )
    if local_mode == 'coefficient' and qD > 1:
        solver.add(*[u % qD == 0 for u in coeff])
    if local_mode == 'actual':
        Nw = sum(m ** (K - 1 - j) * 2 ** S(j) for j in range(K))
        admission_modulus = gcd(Nw, abs(D) // gcd(abs(b), abs(D)))
        N0 = sum(m ** (k - 1 - j) * P[j] for j in range(k))
        factor = D // (2**a - m**k)
        solver.add(factor * N0 % admission_modulus == 0)
    if correction_bound is not None:
        D0 = 2**a - m**k
        N0 = sum(m ** (k - 1 - j) * P[j] for j in range(k))
        W = Matrix(
            k,
            k,
            lambda j, t: sum(
                Q(2) ** (a * l + S(j - t - l * k)) * X[(j - t - l * k) % K] / b
                for l in range(d)
            ),
        )
        for j in range(k):
            pj = p[j]
            carry_num = sum(m ** (pj - 1 - i) * P[i] for i in range(pj))
            target_num = z3.RealVal(str(Q(m**pj, D0))) * N0 + carry_num
            allowed = [c for c in range(maxc + 1) if (j - c) % k == pj]
            target_piece = choose(
                C[j],
                [
                    (c, m**c * 2 ** (shift + (j - c) // k * a) * target_num)
                    for c in allowed
                ],
            )
            mean_piece = sum(
                z3.RealVal(str(Q(W[j, t]) / den)) * coeff[t] for t in range(k)
            )
            solver.add(target_piece - mean_piece < correction_bound * U[j])
    if d == 1:
        for r in range(K):
            solver.add(z3.Or(*[H[j + 1] - H[j] != w[(j + r) % K] for j in range(K)]))
        N = sum(m ** (k - 1 - j) * P[j] for j in range(k))
        Mt = max(map(abs, X))
        for j in range(k):
            Ct = sum(m ** (j - 1 - i) * P[i] for i in range(j))
            num = abs(b) * (m**j * N + D * Ct)
            solver.add(num > 0, Mt.denominator * num < Mt.numerator * abs(D) * P[j])
    if calibration:
        base = (1, 2, 1, 2, 1, 2, 2, 2) if name == 'eight' else (1, 2, 1, 2, 2)
        need(len(base) == k and sum(base) == a, 'len(base) == k and sum(base) == a')
        choices = []
        for r in range(k):
            v = base[r:] + base[:r]
            choices.append(z3.And(*[H[j + 1] - H[j] == v[j] for j in range(k)]))
        solver.add(z3.Or(*choices))
    if target_override is not None:
        need(
            len(target_override) == k and sum(target_override) == a,
            'len(target_override) == k and sum(target_override) == a',
        )
        solver.add(*[H[j + 1] - H[j] == target_override[j] for j in range(k)])
    verdict = solver.check()
    out = dict(
        name=name,
        span=span,
        order=order,
        folded=folded,
        calibration=calibration,
        correction_bound=correction_bound,
        local_mode=local_mode,
        source=w,
        labels=p,
        source_label_heights=list(map(str, heights)),
        inverse_D_part=qD,
        verdict=str(verdict),
        seconds=monotonic() - start,
    )
    if verdict == z3.sat:
        model = solver.model()
        hh = [model.eval(h).as_long() for h in H]
        cc = [model.eval(c).as_long() for c in C]
        uu = [model.eval(u).as_long() for u in U]
        bb = [
            Q(sum(R[t][j] * uu[j] for j in range(k)), den * 2**shift) for t in range(k)
        ]
        B = [bb[t % k] * 2 ** (a * (t // k)) for t in range(K)]
        v = tuple(hh[j + 1] - hh[j] for j in range(k)) * d
        if local_mode == 'actual':
            from util.lifts import verify_actual

            cert = verify_actual(w, v, m, b, B, cc * d)
        else:
            cert = verify(w, v, m, b, B, cc * d)
        need(cert['rank_down'], "cert['rank_down']")
        need(max(cc) - min(cc) <= span, 'max(cc) - min(cc) <= span')
        if correction_bound is not None:
            need(
                max(Q(e) for e in cert['E']) < correction_bound,
                "max((Q(e) for e in cert['E'])) < correction_bound",
            )
        out['certificate'] = cert
    elif verdict == z3.unknown:
        out['reason'] = solver.reason_unknown()
    return out


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('name', choices=CASES)
    parser.add_argument('--span', type=int, default=18)
    parser.add_argument('--seconds', type=int, default=20)
    parser.add_argument('--fold', action='store_true')
    parser.add_argument(
        '--local-mode', choices=('coefficient', 'actual'), default='actual'
    )
    parser.add_argument('--correction-bound', type=int)
    args = parser.parse_args()
    result = [
        solve(
            args.name,
            args.span,
            order,
            args.seconds,
            folded=args.fold,
            correction_bound=args.correction_bound,
            local_mode=args.local_mode,
        )
        for order in ('up', 'down')
    ]
    out = Path(__file__).parent / 'output'
    out.mkdir(exist_ok=True)
    (out / 'proposed_lifts.json').write_text(json.dumps(result, indent=2) + '\n')
    for row in result:
        print(row['name'], row['order'], row['verdict'])
