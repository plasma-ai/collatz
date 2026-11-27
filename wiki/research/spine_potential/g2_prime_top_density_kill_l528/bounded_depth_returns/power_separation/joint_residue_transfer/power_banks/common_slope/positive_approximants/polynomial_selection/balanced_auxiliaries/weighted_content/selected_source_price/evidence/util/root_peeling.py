"""Exact real-root peeling, gained contact, primitive content and full price.

Pigeonhole proves a polynomial-height starting vector at h=2K. LLL is
only a way to propose such vectors in these tests; returned rows are
checked, not asserted to attain a lattice minimum.
"""

from checks import require
import json
import random
import sys
from fractions import Fraction as F
from math import gcd, log
import pair_tools as pt
from arithmetic import Case, kernel_lattice, orbit, rows
from flint import fmpz_mat


def contact(beta, e, h, K):
    return all(
        (
            sum((beta[i] * e[k - i] for i in range(h + 1))) == 0
            for k in range(h + 1, h + K + 1)
        )
    )


def primitive(beta):
    g = gcd(*beta)
    require('root_peeling: g > 0', g > 0)
    return ([v // g for v in beta], g)


def peel(beta, e, h, K, a, b):
    beta, g = primitive(beta)
    require('root_peeling: contact(beta, e, h, K)', contact(beta, e, h, K))
    steps = []
    while sum((v * a ** (h - i) * b**i for i, v in enumerate(beta))) == 0:
        require('root_peeling: h >= 1', h >= 1)
        quotient = [0] * h
        following = 0
        for i in range(h, 0, -1):
            numerator = beta[i] + b * following
            require('root_peeling: numerator % a == 0', numerator % a == 0)
            quotient[i - 1] = numerator // a
            following = quotient[i - 1]
        require(
            'root_peeling: beta[0] == -b * quotient[0]', beta[0] == -b * quotient[0]
        )
        require('root_peeling: gcd(*quotient) == 1', gcd(*quotient) == 1)
        require(
            'root_peeling: (a - b) * sum(map(abs, quotient)) <= sum(map(abs, beta))',
            (a - b) * sum(map(abs, quotient)) <= sum(map(abs, beta)),
        )
        defects = [
            sum((quotient[i] * e[k - i] for i in range(h))) for k in range(h, h + K + 1)
        ]
        require(
            'root_peeling: all((b * defects[j + 1] == a * defects[j] for j in range(K)))',
            all((b * defects[j + 1] == a * defects[j] for j in range(K))),
        )
        require('root_peeling: defects[0] % b ** K == 0', defects[0] % b**K == 0)
        steps.append(
            dict(
                h=h,
                K=K,
                quotient_Q=pt.Qcost(quotient),
                first_defect=defects[0],
                contact_gain=defects[0] == 0,
            )
        )
        if defects[0]:
            require(
                'root_peeling: pt.Qcost(quotient) >= b ** K', pt.Qcost(quotient) >= b**K
            )
            break
        beta = quotient
        h -= 1
        K += 1
        require('root_peeling: contact(beta, e, h, K)', contact(beta, e, h, K))
    return (beta, h, K, g, steps)


def run(name, e, h, K, a, b, M, C=None, Xi=F(2)):
    L = kernel_lattice(
        [[e[k - i] for i in range(h + 1)] for k in range(h + 1, h + K + 1)], h + 1
    )
    red = rows(fmpz_mat(L).lll())
    beta = min(pt.candidates(red), key=lambda v: sum(map(abs, v)))
    beta, g0 = primitive(beta)
    initial = beta[:]
    initial_l1 = sum(map(abs, beta))
    beta, hh, KK, g, steps = peel(beta, e, h, K, a, b)
    q, p = pt.qp(beta, e, hh, a, b)
    xi = C.xi if C else Xi
    P = pt.price(beta, q, xi, a, b, M, hh, KK)
    envelope = F(initial_l1) * (xi * F(a, b) ** (h + 1) / b**K + F(M, a - b) / a**K)
    if q:
        require(
            'root_peeling: P <= envelope / F(a * (a - b)) ** (h - hh)',
            P <= envelope / F(a * (a - b)) ** (h - hh),
        )
    out = dict(
        name=name,
        a=a,
        b=b,
        M=M,
        initial_h=h,
        initial_K=K,
        h=hh,
        K=KK,
        initial_l1=initial_l1,
        initial_linf=max(map(abs, initial)),
        initial_content=g0,
        peels=steps,
        primitive_beta=beta,
        q=str(q),
        p=str(p),
        initial_beta=initial,
        full_price=str(P),
        price_log=log(P.numerator) - log(P.denominator),
        norm_envelope=str(envelope),
        pin=str(F(-M * p, a * q)) if q else None,
        pin_positive_integer=bool(q)
        and -M * p % (a * q) == 0
        and (F(-M * p, a * q) > 0),
    )
    if h == 2 * K:
        n = h + 1
        require(
            'root_peeling: (n + 1) ** n > (n * n + 1) ** K',
            (n + 1) ** n > (n * n + 1) ** K,
        )
        out.update(
            pigeonhole_linf_bound=n,
            found_within_pigeonhole_box=max(map(abs, initial)) <= n,
        )
    if C:
        S = sum((beta[i] * C.ys[hh + 1 - i] for i in range(hh + 1)))
        J = a * C.ys[0] * q + M * p
        require(
            'root_peeling: J == b ** (hh + 1) * S and S % b ** KK == 0',
            J == b ** (hh + 1) * S and S % b**KK == 0,
        )
        require('root_peeling: P >= F(abs(S), b ** KK)', P >= F(abs(S), b**KK))
        if P < 1:
            require('root_peeling: S == 0', S == 0)
            if q:
                require(
                    'root_peeling: F(-M * p, a * q) == C.ys[0]',
                    F(-M * p, a * q) == C.ys[0],
                )
        out.update(charge=str(S // b**KK), source=str(C.ys[0]))
    return out


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'formal'
    if mode == 'formal':
        rng = random.Random(11085)
        for K in (10, 20, 40, 80):
            for name, e in [
                ('TM', [n.bit_count() % 2 for n in range(3 * K + 1)]),
                ('LCG', None),
                ('random', [rng.randrange(2) for _ in range(3 * K + 1)]),
            ]:
                if e is None:
                    state = 1
                    e = []
                    for _ in range(3 * K + 1):
                        state = (1664525 * state + 1013904223) % 2**32
                        e.append(state >> 31)
                for a, b, M in ((243, 128, 115), (9, 8, 1), (2187, 2048, 1)):
                    print(json.dumps(run(name, e, 2 * K, K, a, b, M)), flush=True)
    elif mode == 'actual':
        specs = [
            (
                'GE',
                2608289966896035103518189240573311,
                243,
                128,
                115,
                18,
                [(8, 4), (8, 7), (9, 7), (10, 7), (11, 6), (12, 5)],
            ),
            (
                'T1',
                1,
                3,
                2,
                1,
                250,
                [(120, K) for K in (70, 80, 90, 100, 110, 115, 118)],
            ),
            ('literal9', 61132856, 9, 8, 1, 8, [(4, 3)]),
            ('literal2187', 1701280529502199655554463744, 2187, 2048, 1, 8, [(4, 3)]),
        ]
        for name, y, a, b, M, guard, cuts in specs:
            ys, e = orbit(y, a, b, M, guard)
            require('root_peeling: len(e) == guard', len(e) == guard)
            x = F(b, a)
            xi = (
                y
                + F(M, a) * sum((v * x**j for j, v in enumerate(e)))
                + F(M, a - b) * x**guard
            )
            C = Case(name, e, ys, a, b, M, xi)
            for h, K in cuts:
                print(json.dumps(run(name, e, h, K, a, b, M, C)), flush=True)
    elif mode == 'held_ge':
        y = 2608289966896035103518189240573311
        a, b, M = (243, 128, 115)
        ys, e = orbit(y, a, b, M, 18)
        require('root_peeling: len(e) == 18', len(e) == 18)
        B = [0, 0, 128, -243, -128, 243, 0, 0, 0]
        h, K = (8, 4)
        q, p = pt.qp(B, e, h, a, b)
        P = pt.price(B, q, F(y + 1), a, b, M, h, K)
        require('root_peeling: q == p == 0', q == p == 0)
        C, hh, KK, g, steps = peel(B, e, h, K, a, b)
        qq, pp = pt.qp(C, e, hh, a, b)
        PP = pt.price(C, qq, F(y + 1), a, b, M, hh, KK)
        S = sum((C[i] * ys[hh + 1 - i] for i in range(hh + 1)))
        require(
            'root_peeling: S and S % b ** KK == 0 and (PP >= F(abs(S), b ** KK))',
            S and S % b**KK == 0 and (PP >= F(abs(S), b**KK)),
        )
        require(
            'root_peeling: a * y * qq + M * pp == b ** (hh + 1) * S',
            a * y * qq + M * pp == b ** (hh + 1) * S,
        )
        print(
            json.dumps(
                dict(
                    before=dict(h=h, K=K, B=B, q=q, p=p, price=str(P)),
                    after=dict(
                        h=hh,
                        K=KK,
                        B=C,
                        q=str(qq),
                        p=str(pp),
                        price=str(PP),
                        price_log=log(PP.numerator) - log(PP.denominator),
                        charge=str(S // b**KK),
                    ),
                    steps=steps,
                )
            ),
            flush=True,
        )
    elif mode == 'manufactured':
        count = 0
        for a, b, M in ((3, 2, 1), (9, 8, 1), (243, 128, 115)):
            for K in (2, 4, 8):
                h = 2 * K
                for e in ([0] * (h + K + 1), [1] * (h + K + 1)):
                    base = [1] + [0] * h if not any(e) else [1, -1] + [0] * (h - 1)
                    for t in (1, 2):
                        bb = base[: h - t + 1]
                        for _ in range(t):
                            nb = [0] * (len(bb) + 1)
                            for i, z in enumerate(bb):
                                nb[i] -= b * z
                                nb[i + 1] += a * z
                            bb = nb
                        out, hh, KK, gg, steps = peel(bb, e, h, K, a, b)
                        require(
                            'root_peeling: len(steps) == t and hh == h - t and (KK == K + t)',
                            len(steps) == t and hh == h - t and (KK == K + t),
                        )
                        require(
                            "root_peeling: all((s['contact_gain'] for s in steps))",
                            all((s['contact_gain'] for s in steps)),
                        )
                        count += 1
        ys, e = orbit(1, 3, 2, 1, 20)
        checked = 0
        for h in range(2, 9):
            for K in range(1, min(5, 19 - h)):
                A = [
                    [3 * e[k - 1 - i] - 2 * e[k - i] for i in range(h)]
                    for k in range(h + 1, h + K + 1)
                ]
                for c in kernel_lattice(A, h):
                    bb = [0] * (h + 1)
                    for i, z in enumerate(c):
                        bb[i] -= 2 * z
                        bb[i + 1] += 3 * z
                    out, hh, KK, gg, steps = peel(bb, e, h, K, 3, 2)
                    if steps and (not steps[-1]['contact_gain']):
                        require(
                            "root_peeling: steps[-1]['quotient_Q'] >= 2 ** steps[-1]['K']",
                            steps[-1]['quotient_Q'] >= 2 ** steps[-1]['K'],
                        )
                        checked += 1
        require('root_peeling: checked', checked)
        print(
            json.dumps(
                dict(repeated_peeling_cases=count, paid_nonzero_defect_branches=checked)
            ),
            flush=True,
        )


if __name__ == '__main__':
    main()
