"""Exact finite scope tests for q-ary bounds, native rows and real coding."""

import importlib.util
import itertools
import json
import math
import random
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

from flint import fmpz_mat

ROOT = Path(__file__).resolve().parents[7]
BASE = ROOT / 'wiki/theory/models_computation'
UTIL = (
    ROOT
    / 'wiki/research/models_computation/source_arithmetic_tools/logarithms/evidence/util'
)
sys.path.insert(0, str(UTIL))
import ge
import forms


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


qd = load(
    'attack_quadratic',
    BASE / 'L11241_integral_quadratic_source_quotient/evidence/util/quadratic.py',
)
alg = qd.alg
P, Q, R = 243, 128, 115
BETA = F(Q, P)
ALPHA = 1 - BETA


def need(ok, message):
    if not ok:
        raise RuntimeError(message)


def qary(word, d, m):
    modulus = Q**m
    ys = alg.native(word)
    y = list(reversed(ys[: d + 1]))
    h = [[word[k - i] for i in range(d + 1)] for k in range(d, d + m)]
    # An exact saturated integer kernel, rather than a penalty embedding.
    block = fmpz_mat(
        [row + [-modulus if j == k else 0 for j in range(m)] for k, row in enumerate(h)]
    )
    whole = alg.kernel(block)
    basis = fmpz_mat(
        [[int(whole[i, j]) for j in range(d + 1)] for i in range(d + 1)]
    ).lll()
    values = [sum(int(a) * v for a, v in zip(row, y)) for row in basis.tolist()]
    need(all(v % modulus == 0 for v in values), 'q-ary precision')
    for row in basis.tolist():
        need(
            all(sum(int(a) * b for a, b in zip(row, r)) % modulus == 0 for r in h),
            'window congruences',
        )
    g = math.gcd(*(v // modulus for v in values))
    need(g > 0, 'positive functional content')
    for row, v in zip(basis.tolist(), values):
        if v:
            need(
                sum(abs(int(a)) for a in row) * max(y) >= modulus * g,
                'l1 transverse bound',
            )
            need(
                sum(int(a) ** 2 for a in row) * sum(t * t for t in y)
                >= (modulus * g) ** 2,
                'l2 transverse bound',
            )
    det = abs(int(basis.det()))
    # Record exact determinant, without treating rational rank as F_2 rank.
    c = -R * pow(P**m, -1, modulus) % modulus
    for i in range(d + 1):
        rhs = c * sum(P ** (m - 1 - t) * Q**t * word[d + t - i] for t in range(m))
        need((y[i] - rhs) % modulus == 0, 'dual identity')
    return dict(
        word=word,
        d=d,
        M=m,
        source=str(ys[0]),
        content=g,
        determinant=str(det),
        basis=[[int(a) for a in row] for row in basis.tolist()],
        values=[str(v) for v in values],
    )


def linear_fixtures():
    data = json.loads(
        (BASE / 'L11234_recurrence_jump_source_survival/evidence/rows.json').read_text()
    )
    count = useful = 0
    rows = []
    for case in data:
        h, k = case['h'], case['K']
        e = [(x + 1) // 2 for x in h]
        ys = alg.native(e)
        bs = [2 * y + 1 for y in ys]
        original = 36 * ((ys[0] + 9) // 115) - 5
        nrows = 0
        for w in [case['w']] + case['basis']:
            need(
                all(sum(a * h[i + j] for i, a in enumerate(w)) == 0 for j in range(k)),
                'linear contact',
            )
            val = F(sum(a * b for a, b in zip(w, bs)), 2)
            need(val.denominator == 1 and val % (Q**k) == 0, 'linear conductor')
            height = sum(abs(a) * F(P, Q) ** i for i, a in enumerate(w))
            upper = F(bs[0] + 1, 2) * height - F(sum(map(abs, w)), 2)
            need(abs(val) <= upper, 'linear full value upper bound')
            if val:
                need(upper >= Q**k, 'useful row lower bound')
                useful += 1
            # Clear the full n chart, then divide the whole affine content.
            aa = cc = F(0)
            for i, a in enumerate(w):
                toll = R * sum(e[t] * Q**t * P ** (i - 1 - t) for t in range(i))
                aa += a * F(115 * P**i, 36 * Q**i)
                cc += a * (F(251 * P**i + 36 * toll, 36 * Q**i) + F(1, 2))
            den = math.lcm(aa.denominator, cc.denominator)
            ai, ci = int(aa * den), int(cc * den)
            content = math.gcd(ai, ci)
            need(content > 0, 'nonzero affine source image')
            pv = (ai // content) * original + ci // content
            precision = 7 * k + ge.v2(den) - ge.v2(content)
            need(
                F(content, den) * pv == val and pv != 0 and ge.v2(pv) >= precision,
                'same original full primitive precision',
            )
            need(
                F(den, content) * upper >= F(2) ** precision,
                'full primitive size price',
            )
            # Ordinary/complementary inverse lift at this same source.
            u = [115 * sum(w) - 230 * w[0]] + [
                230 * sum(w[i + 1 :]) for i in range(1, len(w) - 1)
            ]
            v = sum(w)
            ordinary = [(bs[i] + h[i]) // 2 for i in range(len(u))]
            complement = Q * (bs[0] + bs[1]) // 2
            joint = sum(x * y for x, y in zip(u, ordinary)) + v * complement
            joint_norm = sum(
                abs(x) * F(P, Q) ** i for i, x in enumerate(u)
            ) + 371 * abs(v)
            need(
                joint == 2 * Q * val and joint % (Q ** (k + 1)) == 0,
                'complete ordinary/complementary lift',
            )
            need(joint_norm <= F(P, R) * 230 * height, 'paid inverse-lift norm')
            count += 1
            nrows += 1
        rows.append(dict(family=case['family'], K=k, checked=nrows, source=str(ys[0])))
    need(count == 66, 'six selected plus sixty spanning rows')
    return dict(checked=count, useful=useful, fixtures=rows)


def quadratic_fixtures():
    cases = json.loads(
        (
            BASE
            / 'L11241_integral_quadratic_source_quotient/evidence/assets/reduced_rows.json'
        ).read_text()
    )
    result = Counter()
    first_failure = None
    for case in cases:
        control = case['name'] == 'control'
        p, q, r = (3, 2, 1) if control else (P, Q, R)
        j = case['J']
        d = j + 1
        k = 2 * j
        word = case['word']
        ys = [case['source']]
        for bit in word:
            num = p * ys[-1] + r * bit
            need(num % q == 0 and num > 0, 'complete quadratic source')
            ys.append(num // q)
        monos = list(itertools.combinations_with_replacement(range(d + 1), 2))
        for price in case['prices']:
            row = price['row']
            linear = qd.lowering(row, monos, word, d, p, q)
            need(linear == price['linear_row'], 'retained quadratic lowering')
            val = sum(a * y for a, y in zip(linear, ys))
            quad = sum(a * ys[i] * ys[h] for a, (i, h) in zip(row, monos))
            need(quad == r * val and val % q**k == 0, 'complete quadratic conductor')
            height = sum(abs(a) * F(p, q) ** i for i, a in enumerate(linear))
            if val:
                need((ys[0] + 1) * height >= q**k, 'quadratic necessary price')
                result['useful'] += 1
            else:
                result['zero_at_actual_source'] += 1
            residuals = [
                sum(a * word[t + i] for i, a in enumerate(linear)) for t in range(k)
            ]
            inside = all(v % q**k == 0 for v in residuals)
            result['inside_linear_qary' if inside else 'outside_linear_qary'] += 1
            result['control_rows' if control else 'native_rows'] += 1
            if not inside and not control and first_failure is None:
                first_failure = dict(
                    J=j,
                    word=word,
                    source=str(ys[0]),
                    quadratic=row,
                    linear=linear,
                    linear_windows=residuals,
                    value=str(val),
                    modulus=str(q**k),
                )
    return dict(counts=dict(result), first_nonmembership=first_failure)


def overlap_intervals(word):
    # All possible infinite binary continuations, not a chosen zero extension.
    lo = F(0)
    width = F(1)
    out = []
    for bit in reversed(word):
        lo = ALPHA * bit + BETA * lo
        width *= BETA
        hi = lo + width
        tag = (
            'inside'
            if ALPHA <= lo and hi <= BETA
            else ('outside' if hi < ALPHA or lo > BETA else 'undetermined')
        )
        out.append((tag, lo, hi))
    return list(reversed(out))


def overlap_tests():
    count = Counter()
    example = None
    for source, ys, word, back in forms.word_inputs():
        stats = Counter(x[0] for x in overlap_intervals(word))
        count.update(stats)
        count['histories'] += 1
        if example is None and stats['inside']:
            example = dict(source=str(source), word=word, stats=dict(stats))
    need(count['histories'] == 8190, 'all short histories')
    rng = random.Random(1124207)
    tm = [i.bit_count() % 2 for i in range(512)]
    words = [('thue_morse', tm), ('four_zero_four_one', ([0] * 4 + [1] * 4) * 64)]
    for t in range(8):
        words.append((f'random_{t}', [rng.randrange(2) for _ in range(512)]))
    long = []
    for name, word in words:
        ys = alg.native(word)
        stats = Counter(x[0] for x in overlap_intervals(word))
        long.append(
            dict(
                name=name,
                length=len(word),
                source=str(ys[0]),
                word=word,
                stats=dict(stats),
            )
        )
    margin = ALPHA * (1 + BETA**3) - BETA
    need(margin > 0, 'no-triples overlap separation')
    need(
        all(not (tm[i] == tm[i + 1] == tm[i + 2]) for i in range(len(tm) - 2)),
        'Thue-Morse prefix avoids triples',
    )
    need(
        long[0]['stats'].get('inside', 0) == 0, 'no forced overlap in Thue-Morse prefix'
    )
    need(
        long[1]['stats'].get('inside', 0) >= 127,
        'positive forced overlap in periodic finite prefix',
    )
    # This periodic prefix has a negative rational infinite source; it is
    # not promoted to an ordinary positive infinite fixture.
    period = [0] * 4 + [1] * 4
    d0 = (
        ALPHA
        * sum(e * BETA**i for i, e in enumerate(period))
        / (1 - BETA ** len(period))
    )
    return dict(
        short=dict(count),
        short_witness=example,
        no_triples_margin=str(margin),
        periodic_forced_source=str(-d0),
        long=long,
    )


def valuation(n, p):
    n = abs(n)
    v = 0
    while n and n % p == 0:
        n //= p
        v += 1
    return v


def mobius_tests():
    out = []
    for a in range(-128, 129):
        if not a:
            continue
        b = P * (a - 1)
        real = F(1, Q * abs(a) + abs(b))
        two = Q * 2 ** valuation(a, 2)
        if b:
            two = min(two, 2 ** valuation(b, 2))
        g = math.gcd(a, b)
        oddg = g // 2 ** valuation(g, 2)
        product = real * two * oddg
        need(product <= 1 and (product == 1) == (a == 1), 'centered-disk product')
        out.append(
            dict(
                a=a,
                b=b,
                real=str(real),
                two=two,
                odd_factors=oddg,
                product=str(product),
            )
        )
    # z -> z^k replaces log-radii by 1/k multiples; no floats needed.
    return dict(mobius=out, power_degrees=list(range(1, 17)), power_product=1)
