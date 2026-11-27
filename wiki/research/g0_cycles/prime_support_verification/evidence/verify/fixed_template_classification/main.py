"""Independent L7858 checks by coefficient arithmetic and integer divisibility.

From the repository root:
  uv run --no-sync python wiki/research/g0_cycles/prime_support_verification/evidence/verify/fixed_template_classification/main.py

Exact fractions and integers, without SymPy or any author routine. Full domain:
ordinary words of length 1..4 with letters 1..3 (weights -2..2 through length
3, -1..1 at length 4), native signed/multiplier-five controls, eight Bezout
certificates, and the entire divisibility family of the seven-row example.
Typically under a minute. These finite challenges supplement the report's
universal proof; they do not establish uniformity by sampling. Output is
disposable and written to output/independent.json beside this program.
"""

from __future__ import annotations

import itertools
import json
from fractions import Fraction as F
from math import isqrt, lcm, prod
from pathlib import Path

from tools import Checker, evidence_parser


def require(ok, detail):
    if not ok:
        raise ValueError(str(detail))


def trim(a):
    a = list(map(F, a))
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def add(a, b):
    out = [F(0)] * max(len(a), len(b))
    for i, c in enumerate(a):
        out[i] += c
    for i, c in enumerate(b):
        out[i] += c
    return trim(out)


def scale(a, c):
    return trim([c * x for x in a])


def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, c in enumerate(a):
        for j, d in enumerate(b):
            out[i + j] += c * d
    return trim(out)


def divrem(a, b):
    a, b = trim(a), trim(b)
    require(b != [0], 'polynomial division by zero')
    q = [F(0)] * max(1, len(a) - len(b) + 1)
    while a != [0] and len(a) >= len(b):
        degree, coefficient = len(a) - len(b), a[-1] / b[-1]
        q[degree] += coefficient
        a = add(a, [F(0)] * degree + scale(b, -coefficient))
    return trim(q), a


def evaluate(a, x):
    value = F(0)
    for c in reversed(a):
        value = value * x + c
    return value


def bezout(p, q):
    r0, r1, s0, s1, t0, t1 = p, q, [F(1)], [F(0)], [F(0)], [F(1)]
    while r1 != [0]:
        quotient, remainder = divrem(r0, r1)
        r0, r1 = r1, remainder
        s0, s1 = s1, add(s0, scale(mul(quotient, s1), -1))
        t0, t1 = t1, add(t0, scale(mul(quotient, t1), -1))
    require(len(r0) == 1 and r0[0] != 0, ('coprime completion', p, q))
    s0, t0 = scale(s0, 1 / r0[0]), scale(t0, 1 / r0[0])
    c = lcm(*(x.denominator for x in s0 + t0))
    u, v = scale(s0, c), scale(t0, c)
    require(all(x.denominator == 1 for x in u + v), 'integral Bezout multipliers')
    require(add(mul(u, p), mul(v, q)) == [c], 'exact Bezout identity')
    return u, v, c


def branch(word, m=3, c=1):
    """Build affine state functions directly from the actual branch equations."""
    states = [[F(0), F(1)]]
    for a in word:
        constant, slope = states[-1]
        states.append([F(m * constant + c, 2**a), F(m * slope, 2**a)])
    return states


def roots_of(states):
    return [constant / slope for constant, slope in states]


def completion(roots, h):
    require(any(h) and len(roots) == len(h) + 1, 'nonzero fixed weight vector')
    powers = [-h[0]] + [h[i - 1] - h[i] for i in range(1, len(h))] + [h[-1]]
    numerator, denominator = [F(1)], [F(1)]
    for root, power in zip(roots, powers):
        for _ in range(abs(power)):
            if power > 0:
                numerator = mul(numerator, [root, 1])
            else:
                denominator = mul(denominator, [root, 1])
    gap = add(numerator, scale(denominator, -1))
    require(gap != [0], 'divisor injectivity')
    return denominator, gap


def interval(h):
    nonzero = [i for i, x in enumerate(h) if x]
    if not nonzero:
        return False
    left, right = min(nonzero), max(nonzero)
    sign = h[left]
    return abs(sign) == 1 and all(h[i] == sign for i in range(left, right + 1))


def valuation(x, p):
    if x == 0:
        return None
    x = F(x)
    result = 0
    n, d = abs(x.numerator), x.denominator
    while n % p == 0:
        n //= p
        result += 1
    while d % p == 0:
        d //= p
        result -= 1
    return result


def challenge_word(word, weights, m=3, c=1):
    roots = roots_of(branch(word, m, c))
    require([valuation(x, m) for x in roots] == [None] + [-i for i in range(1, len(roots))],
            ('distinct prime valuations', word, m, c))
    tested, polynomial = 0, 0
    for h in itertools.product(weights, repeat=len(word)):
        if not any(h):
            continue
        p, q = completion(roots, h)
        is_polynomial = len(q) == 1
        require(is_polynomial == interval(h), ('classification', word, h, p, q))
        if is_polynomial:
            require(len(p) == 2, ('degree one', word, h))
            polynomial += 1
        if sum(h) == 1:
            coordinate = sorted(h) == [0] * (len(h) - 1) + [1]
            require(is_polynomial == coordinate, ('weight one', word, h))
        tested += 1
    return tested, polynomial


def odd_row(n, m=3, c=1):
    value, exponent = m * n + c, 0
    require(value != 0, 'zero is not an odd shortcut row')
    while value % 2 == 0:
        value //= 2
        exponent += 1
    return value, exponent


def follow(n, word):
    states = [n]
    for expected in word:
        n, exponent = odd_row(n)
        if exponent != expected:
            return None
        states.append(n)
    return states


def ratio_value(states, h, m=3, c=1):
    ratio = prod(F(m * n + c, m * n) ** e for n, e in zip(states, h))
    require(ratio != 1, 'nonzero completion gap')
    return 1 / (ratio - 1)


def divisors(n):
    result = set()
    for a in range(1, isqrt(n) + 1):
        if n % a == 0:
            result.update((a, n // a))
    return sorted(result)


def prime_support(n):
    answer = set()
    d = 2
    while d * d <= n:
        if n % d == 0:
            answer.add(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        answer.add(n)
    return answer


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    tested, polynomial = 0, 0
    for length in range(1, 5):
        weights = range(-2, 3) if length <= 3 else range(-1, 2)
        for word in itertools.product(range(1, 4), repeat=length):
            count, hits = challenge_word(word, weights)
            tested += count
            polynomial += hits
    check.check('coefficient classification over 120 ordinary words', tested == 10056)

    # These deliberately violate exactly one lemma hypothesis each.
    for roots, prime in [([F(0), F(1), F(2)], 3), ([F(2), F(3), F(4)], 2)]:
        p, q = completion(roots, (1, -1))
        require(len(q) == 1 and len(p) == 3, ('quadratic negative control', roots))
        if prime == 2:
            require(len(set(valuation(b, prime) for b in roots)) == 3, '2-adic control')
        else:
            require(len(set(valuation(b, prime) for b in roots)) < 3, 'repeated valuation control')
    check.check('odd prime and distinct valuations are both necessary', True)

    certificates = [((1, 1), (2, -1)), ((1, 2), (-1, 2)),
                    ((2, 3), (3, -2)), ((1, 1, 1), (1, -1, 1)),
                    ((1, 2, 1), (2, -2, 1)), ((2, 1, 3), (-2, 1, 2)),
                    ((3, 3, 3), (4, -5, 2)),
                    ((1, 1, 2, 2, 1, 1, 1), (-1, -1, 0, 0, 1, 1, 1))]
    for word, h in certificates:
        p, q = completion(roots_of(branch(word)), h)
        common = lcm(*(x.denominator for x in p + q))
        p, q = scale(p, common), scale(q, common)
        _, _, c = bezout(p, q)
        require(len(q) > 1 and c > 0, ('nonconstant denominator', word, h))
        for n in range(-30, 31):
            denominator, numerator = evaluate(q, n), evaluate(p, n)
            if denominator and (numerator / denominator).denominator == 1:
                require(c % int(denominator) == 0, ('Bezout divisibility', word, h, n))
    check.check('eight exact polynomial Bezout identities', len(certificates) == 8)

    controls = [(3, 1, [1]), (3, -1, [5, 7]),
                (3, -1, [17, 25, 37, 55, 41, 61, 91]),
                (5, 1, [1, 3]), (5, 1, [13, 33, 83]), (5, 1, [17, 43, 27])]
    control_tests = 0
    for m, c, states in controls:
        word = []
        for n, following in zip(states, states[1:] + states[:1]):
            odd, exponent = odd_row(n, m, c)
            require(odd == following and exponent > 0, ('native cycle', m, c, n))
            word.append(exponent)
        # All weight vectors on short control words; sparse weights on M17.
        if len(word) <= 3:
            count, _ = challenge_word(word, range(-2, 3), m, c)
            control_tests += count
        else:
            roots = roots_of(branch(word, m, c))
            require([valuation(b, m) for b in roots] == [None] + [-i for i in range(1, 8)],
                    'signed seven-row valuation ladder')
            for j in range(len(word)):
                for sign in (-1, 1):
                    h = [0] * len(word)
                    h[j] = sign
                    p, q = completion(roots, h)
                    require(len(q) == 1 and len(p) == 2, 'signed interval control')
                    control_tests += 1
        first = [1] + [0] * (len(states) - 1)
        value = ratio_value(states, first, m, c)
        require(value == F(m * states[0], c), 'native signed ratio orientation')
        oriented = value if c == 1 else -1 - value
        require(oriented == min(m * states[0], m * states[0] + c), 'positive unit pair')
    check.check('native controls preserve rather than exclude cycles', control_tests == 314)

    word, h = (1, 1, 2, 2, 1, 1, 1), (-1, -1, 0, 0, 1, 1, 1)
    residues = [n for n in range(1, 1024, 2) if follow(n, word) is not None]
    require(residues == [327], ('entire valuation word class', residues))
    affine = branch(word)
    k_states = [add([constant], scale([1095, 256], slope)) for constant, slope in affine]
    raw_gap = add(scale(mul(k_states[7], k_states[0]), 2),
                  scale(mul(k_states[4], k_states[2]), -3))
    require(raw_gap == [0, 1], ('raw gap equals K', raw_gap))
    input_numerator = mul(k_states[4], k_states[2])
    constant = 1387 * 2465
    require(input_numerator[0] == constant, 'constant divisor obstruction')
    eligible = [k for k in divisors(constant) if k % 4 == 1]
    unit_pairs = [k for k in divisors(3 * constant) if k % 4 == 1]
    ineligible = sorted(set(unit_pairs) - set(eligible))
    require(eligible == divisors(5 * 17 * 29 * 73), '16 eligible divisors')
    require(ineligible == [3 * 19 * d for d in eligible], '16 ineligible divisors')
    records = []
    for k in unit_pairs:
        n = 256 * k + 1095
        states = follow(n, word)
        require(states is not None, ('exact word', k))
        t = ratio_value(states, h)
        require(t == 3 * evaluate(input_numerator, k) / k and t.denominator == 1,
                ('exact completion', k))
        if k in eligible:
            new = t / 3
            require(new.denominator == 1 and int(new) % 2 == 1 and int(new) % 3 != 0,
                    ('eligible new input', k))
            y, exponent = odd_row(int(new))
            require(exponent == 1 and y == F(states[7] * states[0], k), ('new row', k))
        else:
            require(t % 3 != 0 and n % 3 == 0, ('ineligible unit pair', k))
        records.append(dict(K=k, N=n, T=int(t), eligible=k in eligible))
    signed_ks = [sign * d for d in divisors(3 * constant) for sign in (-1, 1)
                 if sign * d % 4 == 1]
    for k in signed_ks:
        states = follow(256 * k + 1095, word)
        require(states is not None and ratio_value(states, h).denominator == 1,
                ('all signed divisor specializations', k))
    require(len(signed_ks) == 64, '64 signed integral unit-pair specializations')
    require(ratio_value(follow(327, word), h) == -305855, 'negative smallest-class output')
    check.check('complete seven-row divisibility and word-class reproduction',
                len(eligible) == 16 and len(ineligible) == 16)

    states = follow(2375, word)
    require(states == [2375, 3563, 5345, 4009, 3007, 4511, 6767, 10151], 'seven-row states')
    values = {3 * n for n in states[:-1]}
    support = set().union(*(prime_support(t * (t + 1)) for t in values))
    new_t = ratio_value(states, h)
    require(new_t == 9643449 and new_t not in values, 'new five-factor row')
    require(prime_support(int(new_t * (new_t + 1))) <= support, 'source-fixed support')
    # Enumerate ordered index triples through their literal ratios, not Xi's formula.
    triple_tests = 0
    for a, b, c in itertools.product(values, repeat=3):
        ratio = F(a + 1, a) * F(b + 1, b) / F(c + 1, c)
        if ratio > 1:
            t = 1 / (ratio - 1)
            if t.denominator == 1 and t % 6 == 3 and t % 9 != 0:
                require(t in values, ('eligible Xi closure', a, b, c, t))
        triple_tests += 1
    check.check('ordered-ratio reproduction of the seven-row Xi fixed point', triple_tests == 343)
    require(len(support) == 15 and 2 * 3 ** (len(support) - 2) == 3188646,
            'quoted source-support ceiling')
    output = dict(polynomial_tests=tested, polynomial_hits=polynomial,
                  control_tests=control_tests, integer_family=records,
                  signed_integral_K=sorted(signed_ks), support=sorted(support))
    output_dir = Path(__file__).resolve().parent / 'output'
    output_dir.mkdir(exist_ok=True)
    (output_dir / 'independent.json').write_text(json.dumps(output, indent=2) + '\n')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
