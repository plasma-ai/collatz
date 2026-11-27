"""Finite tests of binary kernel selection and its ordinary controls.
uv run --no-sync python wiki/research/cofactor_approximation/kernel_selection/evidence/main.py
Python integers, Fraction and python-flint; under one minute, under 4 GiB.
Recomputes alphabet controls, trap recovery, neighboring scales and two-marker
noncollision fixtures. Every returned kernel has exact membership and full
rank checked. LLL heights are upper bounds only; alternative correct LLL
bases need not reproduce old norms. No infinite selection theorem is tested.
"""

from __future__ import annotations

import json
import math
import random
from fractions import Fraction as F
from pathlib import Path

import flint

from tools import Checker, evidence_parser


def kernel(eps, m):
    d = 2 * m + 1
    n = d + 1
    M = flint.fmpz_mat([[eps[i + j] - eps[i] for i in range(n)] for j in range(1, m)])
    scale = 2 ** max(200, 4 * m * math.ceil(math.log2(m + 1)))
    rows = [
        [int(i == j) for j in range(n)] + [scale * int(M[j, i]) for j in range(m - 1)]
        for i in range(n)
    ]
    B = flint.fmpz_mat(rows).lll()
    K = [
        [int(B[i, j]) for j in range(n)]
        for i in range(n)
        if all(B[i, n + j] == 0 for j in range(m - 1))
    ]
    if not len(K) == n - M.rank():
        raise AssertionError('exact obligation failed')
    if not flint.fmpz_mat(K).rank() == len(K):
        raise AssertionError('exact obligation failed')
    if not all(
        M * flint.fmpz_mat([[x] for x in g]) == flint.fmpz_mat(m - 1, 1) for g in K
    ):
        raise AssertionError('exact obligation failed')
    return K


def evaluation(g, p, q):
    d = len(g) - 1
    a = sum((x * p**i * q ** (d - i) for i, x in enumerate(g)))
    return F(a, q**d)


def useful(g, m, p=243, q=128, floor=106, amplitude=1):
    H = sum(map(abs, g))
    G = evaluation(g, p, q)
    return floor * abs(G) * p**m > amplitude * H * q**m


def neighboring_scales():
    period = 61
    rng = random.Random(773 + period)
    a = [rng.randrange(2) for _ in range(period)]
    result = []
    for tail in ('zero', 'random'):
        eps = [a[i % period] for i in range(3 * period)]
        eps.append(1 - a[0])
        eps += [0] * 60 if tail == 'zero' else [rng.randrange(2) for _ in range(60)]
        for m in range(period - 4, period + 6):
            K = kernel(eps, m)
            good = [g for g in K if useful(g, m)]
            if not good:
                raise AssertionError('exact obligation failed')
            H = sorted(sum(map(abs, g)) for g in K)
            row = {
                'tail': tail,
                'period': period,
                'm': m,
                'max_spanning_l1_upper': H[-1],
                'second_largest_l1_upper': H[-2],
                'min_useful_l1_upper': min(sum(map(abs, g)) for g in good),
                'kernel_rank': len(K),
                'polynomial_short_rank': sum(h <= (2 * m + 2) ** 2 for h in H),
            }
            result.append(row)
            print(json.dumps(row), flush=True)
    return {'period_bits': ''.join(map(str, a)), 'rows': result}


def trapped_shift_control():
    p, q, amplitude = (4, 3, 2)
    b = [106]
    eps = []
    for _ in range(170):
        e = -p * b[-1] % q
        eps.append(e)
        b.append((p * b[-1] + e) // q)
    rows = []
    for m in (20, 28, 36, 44):
        K = kernel(eps, m)
        rho = F(p, q)
        budget = F(q**m, 1) / ((b[0] + amplitude) * rho ** (2 * m + 1) + amplitude)
        trapped = [g for g in K if sum(map(abs, g)) < budget]
        if not trapped:
            raise AssertionError('exact obligation failed')
        max_signal = F(0)
        for g in trapped:
            H = sum(map(abs, g))
            G = evaluation(g, p, q)
            N = sum(g[i] * (b[i] + eps[i]) for i in range(len(g)))
            if not N == 0:
                raise AssertionError('exact obligation failed')
            if useful(g, m, p, q, b[0], amplitude):
                raise AssertionError('exact obligation failed')
            signal = abs(G) * rho**m / H
            max_signal = max(max_signal, signal)
            s = 3
            shifted = [0] * s + g
            if not evaluation(shifted, p, q) * rho ** (m - s) / H == G * rho**m / H:
                raise AssertionError('exact obligation failed')
            if not all(
                sum(shifted[i] * (eps[i + j] - eps[i]) for i in range(len(shifted)))
                == 0
                for j in range(1, m - s)
            ):
                raise AssertionError('exact obligation failed')
            if useful(shifted, m - s, p, q, b[0], amplitude):
                raise AssertionError('exact obligation failed')
        rows.append(
            {
                'm': m,
                'short_rank': len(trapped),
                'kernel_rank': len(K),
                'max_signal_over_l1_exact': str(max_signal),
                'required_signal_lower': str(F(amplitude, b[0])),
                'shift': 3,
            }
        )
    return rows


def no_collision_stress():
    result = []
    for m, k in ((31, 1), (31, 15), (61, 1), (61, 30), (62, 31), (96, 48)):
        rng = random.Random(9100 + m)
        a = [rng.randrange(2) for _ in range(m)]
        eps = [a[i % m] for i in range(3 * m + 1)]
        eps[m] ^= 1
        eps[2 * m + k] ^= 1
        windows = [tuple(eps[i : i + m]) for i in range(2 * m + 2)]
        canonical = [min(w, tuple(1 - x for x in w)) for w in windows]
        if not len(set(canonical)) == len(windows):
            raise AssertionError('exact obligation failed')
        if not all(
            any(eps[i + j] != eps[i] for j in range(1, m)) for i in range(2 * m + 2)
        ):
            raise AssertionError('exact obligation failed')
        K = kernel(eps, m)
        good = [g for g in K if useful(g, m)]
        if not good:
            raise AssertionError('exact obligation failed')
        g = min(good, key=lambda g: sum(map(abs, g)))
        row = {
            'm': m,
            'second_phase': k,
            'period_bits': ''.join(map(str, a)),
            'distinct_complement_classes': len(set(canonical)),
            'max_spanning_l1_upper': max(sum(map(abs, h)) for h in K),
            'selector_l1': sum(map(abs, g)),
            'selector_sparse': [[i, x] for i, x in enumerate(g) if x],
        }
        result.append(row)
        print(json.dumps(row), flush=True)
    return result


def alphabet_test():
    rows = []
    for D in (2, 3, 4):
        for mode in ('random', 'ceiling_chain'):
            eps = []
            if mode == 'random':
                rng = random.Random(887 + D)
                eps = [rng.randrange(D) for _ in range(125)]
            else:
                b = 1
                for _ in range(125):
                    e = -(D + 1) * b % D
                    eps.append(e)
                    b = ((D + 1) * b + e) // D
            for m in (12, 20, 32):
                K = kernel(eps, m)
                norms = sorted(sum(map(abs, g)) for g in K)
                rows.append(
                    {
                        'alphabet': D,
                        'mode': mode,
                        'm': m,
                        'max_l1': norms[-1],
                        'rate': math.log(norms[-1]) / m,
                        'control_threshold_rate': math.log(D**3 / (D + 1) ** 2),
                    }
                )
    return rows


def recovery_test():
    p, q = (4, 3)
    b = [1]
    eps = []
    for _ in range(100):
        e = -p * b[-1] % q
        eps.append(e)
        b.append((p * b[-1] + e) // q)
    out = []
    for m in (12, 20, 28):
        K = kernel(eps, m)
        n = 2 * m + 2
        rho = F(p, q)
        budget = F(q**m, 1) / (3 * rho ** (n - 1) + 2)
        short = [g for g in K if sum(map(abs, g)) < budget]
        rank = flint.fmpz_mat(short).rank() if short else 0
        for g in short:
            if sum(g[i] * (b[i] + eps[i]) for i in range(n)) != 0:
                raise AssertionError('ordinary control trap failed')
        candidates = []
        for qq in range(2, 7):
            for pp in range(qq + 1, 2 * qq + 2):
                if math.gcd(pp, qq) > 1:
                    continue
                rr = F(pp, qq)
                R = pp - qq
                c = [F(0)]
                for e in eps[: n - 1]:
                    c.append(rr * c[-1] + F(R * e, qq))
                seed = None
                okay = True
                for g in short:
                    G = sum(g[i] * rr**i for i in range(n))
                    C = sum(g[i] * (c[i] + eps[i]) for i in range(n))
                    if G:
                        now = -C / G
                        if seed is None:
                            seed = now
                        elif seed != now:
                            okay = False
                            break
                    elif C:
                        okay = False
                        break
                if okay and seed is not None:
                    candidates.append([pp, qq, str(seed)])
        if [4, 3, '1'] not in candidates:
            raise AssertionError('planted ternary chain was not recovered')
        out.append(
            {
                'm': m,
                'kernel_rank': len(K),
                'short_rank': rank,
                'annihilator_dimension': n - rank,
                'candidate_bases': candidates,
            }
        )
    return out


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    c = Checker()
    c.check('18 alphabet diagnostics', len(alphabet_test()) == 18)
    recoveries = recovery_test()
    c.check(
        'three unique planted trap recoveries',
        len(recoveries) == 3
        and all(row['candidate_bases'] == [[4, 3, '1']] for row in recoveries),
    )
    c.check(
        'twenty neighboring-scale diagnostics', len(neighboring_scales()['rows']) == 20
    )
    c.check('four trapped shift controls', len(trapped_shift_control()) == 4)
    c.check('six noncollision fixtures', len(no_collision_stress()) == 6)
    data = json.loads(
        (Path(__file__).parent / 'assets/selection_fixtures.json').read_text()
    )
    for row in data['no_collision_stress']:
        m = row['m']
        k = row['second_phase']
        a = list(map(int, row['period_bits']))
        e = [a[i % m] for i in range(3 * m + 1)]
        e[m] ^= 1
        e[2 * m + k] ^= 1
        windows = [tuple(e[i : i + m]) for i in range(2 * m + 2)]
        canonical = [min(w, tuple(1 - x for x in w)) for w in windows]
        g = [0] * (2 * m + 2)
        for i, x in row['selector_sparse']:
            g[i] = x
        c.check(
            f'retained noncollision m={m},k={k}',
            len(set(canonical)) == 2 * m + 2 and all(len(set(w)) == 2 for w in windows),
        )
        c.check(
            f'retained signed selector m={m},k={k}',
            sum(map(abs, g)) == row['selector_l1']
            and all(
                sum(g[i] * (e[i + j] - e[i]) for i in range(len(g))) == 0
                for j in range(1, m)
            )
            and useful(g, m),
        )
    return c.finish()


if __name__ == '__main__':
    raise SystemExit(main())
