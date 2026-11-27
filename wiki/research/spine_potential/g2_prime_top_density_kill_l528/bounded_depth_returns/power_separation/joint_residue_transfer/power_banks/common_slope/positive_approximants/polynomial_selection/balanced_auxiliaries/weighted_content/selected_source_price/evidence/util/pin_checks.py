"""Exact author checks of finite-window pins, transport, and arc encodings.

All original fixtures are reconstructed with their existing guards.  This
checks finite algebra, not an infinite source supplier or an LLL optimum.
"""

from checks import require
import json
import random
import sys
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import pair_tools as pt
from arithmetic import Case, kernel_lattice, orbit, trace_word
from flint import fmpz_mat


def emit(obj):
    print(json.dumps(obj), flush=True)


def full_record(name, y, a, b, M, guard, cuts):
    ys, es = orbit(y, a, b, M, guard)
    require('original guard', len(es) == guard)
    x = F(b, a)
    c = F(M, a - b)
    xi = y + F(M, a) * sum((v * x**j for j, v in enumerate(es))) + c * x**guard
    C = Case(name, es, ys, a, b, M, xi)
    for h, K in cuts:
        ell = h + K + 1
        require('no formal extension', ell <= guard)
        L = kernel_lattice(C.contact(h, K), h + 1)
        rows = C.weighted(L, h, K)
        image = []
        nonzero = []
        cheap = []
        common = []
        xi_w = y + F(M, a) * sum((es[j] * x**j for j in range(ell)))
        for beta in pt.candidates(rows):
            if not any(beta):
                continue
            g = gcd(*beta)
            require('complete content', g > 0)
            primitive = [v // g for v in beta]
            q, p = pt.qp(primitive, es, h, a, b)
            J = a * y * q + M * p
            S = sum((z * ys[h + 1 - i] for i, z in enumerate(primitive)))
            require('integer pin identity', J == b ** (h + 1) * S and J % b**ell == 0)
            P = pt.price(primitive, q, xi, a, b, M, h, K)
            PW = pt.price(primitive, q, xi_w, a, b, M, h, K)
            require('finite-window price', abs(F(S, b**K)) <= PW <= P)
            if P < 1:
                require('finite-window flatness', J == 0)
                cheap.append([q, p])
            if J:
                nonzero.append((P, primitive, q, p, S // b**K))
            common.append((q, p))
        for beta in rows:
            require('primitive full lattice row', gcd(*beta) == 1)
            image.append(list(pt.qp(beta, es, h, a, b)))
        H = fmpz_mat(image).hnf()
        nz = [
            [int(H[i, j]) for j in range(2)]
            for i in range(H.nrows())
            if any((H[i, j] for j in range(2)))
        ]
        idx = abs(nz[0][0] * nz[1][1] - nz[1][0] * nz[0][1]) if len(nz) == 2 else 0
        if idx:
            require('image index congruence', idx % b**ell == 0)
        require(
            'two cheap pins',
            all((q * pp == p * qq for q, p in cheap for qq, pp in cheap)),
        )
        best = min(nonzero) if nonzero else None
        rec = dict(
            name=name,
            h=h,
            K=K,
            ell=ell,
            lattice_rank=len(L),
            image_rank=len(nz),
            index_over_bell=str(F(idx, b**ell)) if idx else None,
            cheap_count=len(cheap),
            cheap_image_zero=all((q == p == 0 for q, p in cheap)),
            tested_minimum_price=str(best[0]) if best else None,
            tested_charge=best[-1] if best else None,
            minimum_is_only_search_upper_bound=True,
        )
        if best:
            rec.update(best_beta=best[1], best_q=str(best[2]), best_p=str(best[3]))
        yield rec


def fixtures():
    specs = [
        (
            'GE_original',
            2608289966896035103518189240573311,
            243,
            128,
            115,
            18,
            [(8, 4), (8, 7), (9, 7), (10, 7), (11, 6), (12, 5)],
        ),
        (
            'T1_original',
            1,
            3,
            2,
            1,
            250,
            [(120, K) for K in (70, 80, 90, 100, 110, 115, 118)],
        ),
        ('literal_110_101', 61132856, 9, 8, 1, 8, [(4, 3)]),
        ('literal_eleven', 1701280529502199655554463744, 2187, 2048, 1, 8, [(4, 3)]),
    ]
    base = trace_word()
    target = [0, 1, 1] * 2 + [1]
    phase = next(
        (i for i in range(127) if [base[(i + j) % 127] for j in range(7)] == target)
    )
    w = [base[(phase + j) % 127] for j in range(254)]
    a, b, M = (243, 128, 115)
    mod = b ** len(w)
    forcing = sum((d * a ** (len(w) - 1 - j) * b**j for j, d in enumerate(w)))
    residue = -M * forcing * pow(a, -len(w), mod) % mod
    y = residue + mod * ((106 - residue) * pow(mod, -1, 115) % 115)
    require('same nested trace source', orbit(y, a, b, M, 254)[1] == w)
    specs.append(
        ('nested_trace', y, a, b, M, 254, [(2, 1), (126, 100), (126, 120), (127, 120)])
    )
    for spec in specs:
        for row in full_record(*spec):
            emit(row)


def small_pins():
    rng = random.Random(20261029)
    count = 0
    for a, b, M in ((9, 8, 1), (243, 128, 115), (2187, 2048, 1), (3, 2, 1), (5, 2, 1)):
        for ell in range(3, 11):
            words = [[0] * ell, [1] * ell, [i % 2 for i in range(ell)]]
            words += [[rng.randrange(2) for _ in range(ell)] for _ in range(10)]
            for w in words:
                y, ys = pt.realizer(w, a, b, M)
                x = F(b, a)
                xi = y + F(M, a) * sum((v * x**j for j, v in enumerate(w)))
                for h in sorted(set((0, ell // 2, ell - 2, ell - 1))):
                    K = ell - h - 1
                    A = [[w[k - i] for i in range(h + 1)] for k in range(h + 1, ell)]
                    L = kernel_lattice(A, h + 1)
                    for beta in L:
                        q, p = pt.qp(beta, w, h, a, b)
                        J = a * y * q + M * p
                        require('small-word contact', J % b**ell == 0)
                        require(
                            'small finite price',
                            abs(F(J, b**ell)) <= pt.price(beta, q, xi, a, b, M, h, K),
                        )
                        count += 1
    emit(dict(test='small_words_singular_rank_and_content', rows=count, passed=True))


def arcs():
    rng = random.Random(2468)
    count = 0
    for a, b, M in ((9, 8, 1), (243, 128, 115), (2187, 2048, 1), (3, 2, 1)):
        scale = F(a - b, M)
        require('integral canonical scaling', scale.denominator == 1)
        d = int(scale)
        x, r = (F(b, a), F(a, b))
        for ell in (5, 9, 14):
            for _ in range(30):
                w = [rng.randrange(2) for _ in range(ell)]
                y, ys = pt.realizer(w, a, b, M)
                f = F(1, 3)
                fs = [f]
                for e in reversed(w):
                    f = (1 - x) * e + x * f
                    fs.append(f)
                fs.reverse()
                eta = F(d * y + fs[0], b)
                for n, e in enumerate(w):
                    t = eta * r**n
                    theta = t - t.numerator // t.denominator
                    require('canonical arc', theta < F(1, a) or theta > 1 - F(1, a))
                    z = (b * t).numerator // (b * t).denominator
                    require('same scaled original', z == d * ys[n])
                    m = (z + e) // b
                    if n + 1 < len(w):
                        mm = (d * ys[n + 1] + w[n + 1]) // b
                        require(
                            'nearest carry transport', b * mm == a * m + w[n + 1] - e
                        )
                    count += 1
                require(
                    'initial coset',
                    (b * eta).numerator // (b * eta).denominator == d * y,
                )
    endpoints = 0
    for a, b in ((9, 8), (243, 128), (2187, 2048)):
        for integer in range(4):
            for t in (
                F(integer),
                F(integer) + F(1, 2 * a),
                F(integer + 1) - F(1, a),
                F(integer + 1) - F(1, 2 * a),
            ):
                t1 = F(a, b) * t
                v = t1 - t1.numerator // t1.denominator
                if not (v < F(1, a) or v >= 1 - F(1, a)):
                    continue
                g = (b * t).numerator // (b * t).denominator
                gg = (b * t1).numerator // (b * t1).denominator
                e = int(t - t.numerator // t.denominator >= 1 - F(1, a))
                require('arc reverse floor identity', b * gg - a * g == (a - b) * e)
                endpoints += 1
    emit(
        dict(
            test='canonical_arcs_all_three_languages_and_T1',
            exact_steps=count,
            endpoint_pairs=endpoints,
            passed=True,
        )
    )


def finite_balance():
    checked = 0
    examples = []
    for N in (2, 3, 4, 5):
        for w in product((0, 1), repeat=14):
            balanced = True
            for m in range(1, N + 1):
                sums = [sum(w[i : i + m]) for i in range(len(w) - m + 1)]
                if max(sums) - min(sums) > 1:
                    balanced = False
                    break
            if not balanced:
                continue
            checked += 1
            for m in range(1, N + 1):
                factors = {w[i : i + m] for i in range(len(w) - m + 1)}
                if len(factors) > m + 1:
                    examples.append(
                        dict(
                            N=N, m=m, word=''.join(map(str, w)), complexity=len(factors)
                        )
                    )
                    break
        if examples:
            break
    emit(
        dict(
            test='finite_balance_complexity',
            balanced_finite_words=checked,
            counterexamples=examples[:3],
        )
    )


def positive_pin_counterexample():
    beta = [1, -3, 3, -1]
    h, K, a, b, M = (3, 1, 3, 2, 1)
    old, word = orbit(1, a, b, M, 5)
    new, same = orbit(2049, a, b, M, 5)
    require('unchanged finite word', same == word == [1, 0, 1, 1, 0])
    require('one contact', sum((beta[i] * word[4 - i] for i in range(4))) == 0)
    q, p = pt.qp(beta, word, h, a, b)
    require('positive integer pin', (q, p) == (1, -3) and F(-M * p, a * q) == 1)
    S0 = sum((beta[i] * old[4 - i] for i in range(4)))
    S1 = sum((beta[i] * new[4 - i] for i in range(4)))
    require('actual source eligibility changes', S0 == 0 and S1 == 384)
    emit(
        dict(
            test='positive_face_does_not_force_noninteger_pin',
            beta=beta,
            word=word,
            h=h,
            K=K,
            pin=1,
            sources=[1, 2049],
            pairings=[S0, S1],
            eligible_face_at_2049=True,
        )
    )


if __name__ == '__main__':
    part = sys.argv[1] if len(sys.argv) > 1 else 'small'
    if part == 'fixtures':
        fixtures()
    elif part == 'small':
        small_pins()
        arcs()
        finite_balance()
        positive_pin_counterexample()
