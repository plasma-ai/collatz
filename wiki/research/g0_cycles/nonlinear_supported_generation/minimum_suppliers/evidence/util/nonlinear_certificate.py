"""Exact tests for rational-intertwining and nonlinear conductor lifts.

The rational-function and denominator arguments are in nonlinear_closure.md.  This producer checks a literal quadratic identity, a
formal quintic conductor lift whose target is nonliteral, and full native
minimum exclusions needed for the two finite degree-divisibility bounds.
"""

from storage import output_path
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import json
import sys
from finite_cover import carry, det, valuation2
from clock_minimum import census


def polynomial(a, q, r, e):
    f = [a * comb(e, j) * (-q) ** (e - j) for j in range(e + 1)]
    f[0] += r
    return f


def compose_input(f, alpha, beta):
    out = [Q(0)] * len(f)
    for k, c in enumerate(f):
        for j in range(k + 1):
            out[j] += c * comb(k, j) * alpha**j * beta ** (k - j)
    return out


def compose_output(gamma, delta, f):
    out = [gamma * c for c in f]
    out[0] += delta
    return out


def ordinary_affine(w):
    return (Q(3 ** len(w), 2 ** sum(w)), Q(carry(w), 2 ** sum(w)))


def literal_decode(n, A, C):
    prefix = []
    while n > 1:
        gap = C - 3 ** (n - 1)
        if gap <= 0:
            return dict(
                literal=False,
                reason='nonpositive_first_gap',
                prefix=prefix,
                n=n,
                A=A,
                C=C,
            )
        e = valuation2(gap)
        if e < 1 or A - e < n - 1:
            return dict(
                literal=False,
                reason='invalid_exponent_or_clock',
                prefix=prefix,
                next_exponent=e,
                n=n,
                A=A,
                C=C,
            )
        prefix.append(e)
        C = gap // 2**e
        A -= e
        n -= 1
    good = C == 1 and A >= 1
    return dict(
        literal=good,
        word=prefix + [A] if good else None,
        reason=None if good else 'last_carry',
        n=n,
        A=A,
        C=C,
        prefix=prefix,
    )


def native_orbit(x, d):
    seen = {}
    states = []
    word = []
    while x not in seen:
        if not (x > 0 and x % 2):
            raise RuntimeError('Requirement failed: x > 0 and x % 2')
        seen[x] = len(states)
        states.append(x)
        y = 3 * x + d
        e = valuation2(y)
        word.append(e)
        x = y // 2**e
        if not len(states) < 10000:
            raise RuntimeError('Requirement failed: len(states) < 10000')
    return dict(
        states=states, word=word, preperiod=seen[x], period=len(states) - seen[x]
    )


def run():
    binomial = [Q(1)]
    for j in range(5):
        out = [Q(0)] * (len(binomial) + 1)
        for k, c in enumerate(binomial):
            out[k] -= j * c
            out[k + 1] += c
        binomial = out
    binomial = [c / 120 for c in binomial]
    if not (binomial[4] == Q(-10, 120) and binomial[3] == Q(35, 120)):
        raise RuntimeError(
            'Requirement failed: binomial[4] == Q(-10, 120) and binomial[3] == Q(35, 120)'
        )
    if not polynomial(Q(1, 120), Q(2), Q(0), 5)[3] == Q(40, 120):
        raise RuntimeError(
            'Requirement failed: polynomial(Q(1, 120), Q(2), Q(0), 5)[3] == Q(40, 120)'
        )
    u = (1, 1, 1, 1, 4)
    v = (1, 1, 1, 3, 1, 1, 1, 1, 1, 2, 1, 2, 1, 2, 5)
    f = polynomial(Q(13, 4), Q(211, 13), Q(131, 13), 2)
    if not f == [Q(3465, 4), Q(-211, 2), Q(13, 4)]:
        raise RuntimeError(
            'Requirement failed: f == [Q(3465, 4), Q(-211, 2), Q(13, 4)]'
        )
    if not compose_input(f, *ordinary_affine(u * 3)) == compose_output(
        *ordinary_affine(v * 2), f
    ):
        raise RuntimeError(
            'Requirement failed: compose_input(f, *ordinary_affine(u * 3)) == compose_output(*ordinary_affine(v * 2), f)'
        )
    if not literal_decode(len(v * 2), sum(v * 2), carry(v * 2))['word'] == list(v * 2):
        raise RuntimeError(
            "Requirement failed: literal_decode(len(v * 2), sum(v * 2), carry(v * 2))['word'] == list(v * 2)"
        )
    qrow = dict(
        source=list(u * 3),
        target=list(v * 2),
        coefficients=list(map(str, f)),
        value_at_17=str(sum((c * 17**j for j, c in enumerate(f)))),
        dip_interval=['15', '231/13'],
    )
    source = (1, 1, 1, 1, 1, 2, 1, 1, 2, 1, 2, 3, 2, 1, 1, 1, 5)
    if not Q(carry(source), det(source)) == Q(187, 5):
        raise RuntimeError(
            'Requirement failed: Q(carry(source), det(source)) == Q(187, 5)'
        )
    degree = 5
    target_n = len(source) * degree
    target_A = sum(source) * degree
    target_D = 2**target_A - 3**target_n
    if not (target_D % 25 == 0 and target_D % 125 != 0):
        raise RuntimeError(
            'Requirement failed: target_D % 25 == 0 and target_D % 125 != 0'
        )
    Y = 501
    r = Q(Y, 25)
    b = Y * pow(pow(187, 5, 25), -1, 25) % 25
    a = 125 * b
    f = polynomial(Q(a), Q(187, 5), r, 5)
    if not all((c.denominator == 1 for c in f)):
        raise RuntimeError('Requirement failed: all((c.denominator == 1 for c in f))')
    gamma = Q(3**target_n, 2**target_A)
    delta = (1 - gamma) * r
    if not compose_input(f, *ordinary_affine(source)) == compose_output(
        gamma, delta, f
    ):
        raise RuntimeError(
            'Requirement failed: compose_input(f, *ordinary_affine(source)) == compose_output(gamma, delta, f)'
        )
    failed = literal_decode(target_n, target_A, Y * (target_D // 25))
    if not not failed['literal']:
        raise RuntimeError("Requirement failed: not failed['literal']")
    orbit = native_orbit(Y, 25)
    if not orbit['preperiod'] > 0:
        raise RuntimeError("Requirement failed: orbit['preperiod'] > 0")
    if not 17 < r < Q(187, 5):
        raise RuntimeError('Requirement failed: 17 < r < Q(187, 5)')
    quintic = dict(
        source=source,
        source_fixed_point='187/5',
        target_fixed_point=str(r),
        degree=5,
        leading_coefficient=a,
        coefficients=list(map(str, f)),
        target_n=target_n,
        target_A=target_A,
        target_carry=str(Y * (target_D // 25)),
        formal_identity=True,
        literal_decoding=failed,
        native_target_orbit=orbit,
    )
    certificates = []
    for d, bound, ratio, minimum in [
        (625, 23375, Q(27, 17), 23375),
        (28561, 287807, Q(8, 5), 287807),
    ]:
        row = census(d, bound)
        if not not row['unresolved']:
            raise RuntimeError("Requirement failed: not row['unresolved']")
        matches = [c for c in row['cycles'] if Q(c['ratio']) == ratio]
        if not (matches and min((c['minimum'] for c in matches)) == minimum):
            raise RuntimeError(
                "Requirement failed: matches and min((c['minimum'] for c in matches)) == minimum"
            )
        certificates.append(row)
    out = dict(
        quadratic_literal_example=qrow,
        quintic_nonliteral_example=quintic,
        integer_valued_test=dict(
            binomial_coefficients=list(map(str, binomial)),
            forced_center=2,
            actual_cubic='35/120',
            required_cubic='40/120',
        ),
        native_clock_minimum_certificates=certificates,
        conclusions=dict(
            native5_degree_must_be_divisible_by=625,
            native13_degree_must_be_divisible_by=2197,
        ),
    )
    output_path('nonlinear_certificate.json').write_text(
        json.dumps(out, indent=2) + '\n'
    )
    print('literal quadratic identity PASS', qrow['coefficients'], flush=True)
    print('quintic formal identity PASS; literalness FAIL', failed, flush=True)
    print('native target', orbit, flush=True)
    print('certified degree divisibilities', out['conclusions'], flush=True)
    return out


if __name__ == '__main__':
    run()
