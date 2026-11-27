"""Exact first test for Padé cancellation in the rational common parameter.

9 f(h) = sum_k 6^k (9 h^(k*k+2*k) + 8 h^(k*k+3*k+1)).
This file makes no asymptotic or nonvanishing claim from the finite table.
"""

from __future__ import annotations

import importlib.util
import sys
from fractions import Fraction as F
from math import gcd
from pathlib import Path

from flint import fmpz_mat

ROOT = Path(__file__).resolve().parents[6]
HERE = Path(__file__).parent
SPEC = importlib.util.spec_from_file_location(
    'gaussian_claim',
    ROOT / 'wiki/theory/g1_tower/L3442_gaussian_pencil_height/evidence/main.py',
)
pc = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(pc)
sys.path.insert(
    0,
    str(
        ROOT
        / 'wiki/research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/evidence'
    ),
)
from util.released import gauss

CHECKER = None


def check(label, value):
    if not CHECKER.check(label, bool(value)):
        raise ArithmeticError(label)


def coefficients(length):
    cs = [0] * (length + 1)
    k = 0
    while k * k + 2 * k <= length:
        cs[k * k + 2 * k] += 9 * 6**k
        if k * k + 3 * k + 1 <= length:
            cs[k * k + 3 * k + 1] += 8 * 6**k
        k += 1
    return cs


def evaluate(poly, degree):
    # 6561**degree times the evaluation at 256/6561.
    return sum(c * 256**j * 6561 ** (degree - j) for j, c in enumerate(poly))


def carry_coefficients(length):
    # A positive bounded-digit power series whose Q_2 value is -2187.
    # Every u_n is an integer, and h^n u_n tends to zero dyadically.
    value = -2187
    cs = []
    for _ in range(length + 1):
        digit = value % 256
        cs.append(digit)
        value = 6561 * ((value - digit) // 256)
    return cs


def case(degree, numerator=9, denominator=5, carry_control=False):
    order = degree * numerator // denominator
    cs = (carry_coefficients if carry_control else coefficients)(order + 100)
    transposed = fmpz_mat(
        [[cs[n - j] for n in range(degree + 1, order + 1)] for j in range(degree + 1)]
    )
    hh, tt = transposed.hnf(transform=True)
    check(
        'full integral-kernel HNF witness',
        tt * transposed == hh and abs(int(tt.det())) == 1,
    )
    keep = [
        i for i in range(degree + 1) if all(hh[i, j] == 0 for j in range(hh.ncols()))
    ]
    qrows = [[int(tt[i, j]) for j in range(degree + 1)] for i in keep]
    prows = [
        [sum(q[j] * cs[k - j] for j in range(k + 1)) for k in range(degree + 1)]
        for q in qrows
    ]
    joined = fmpz_mat([p + q for p, q in zip(prows, qrows)])
    reduced, uu = joined.lll(transform=True)
    check(
        'coefficient LLL exact witness',
        uu * joined == reduced and abs(int(uu.det())) == 1,
    )
    rows = []
    eval_rows = []
    short_evaluations = []
    for i in range(reduced.nrows()):
        p = [int(reduced[i, j]) for j in range(degree + 1)]
        q = [int(reduced[i, degree + 1 + j]) for j in range(degree + 1)]
        check(
            'formal cancellation',
            all(
                sum(q[j] * cs[n - j] for j in range(min(n, degree) + 1))
                - (p[n] if n <= degree else 0)
                == 0
                for n in range(order + 1)
            ),
        )
        # Pair for f, not for 9f: a=eval(P), b=9 eval(Q).
        a, b = evaluate(p, degree), 9 * evaluate(q, degree)
        eval_rows.append([a, 243 * b])
        content = gcd(a, b)
        if not content:
            rows.append({'zero_evaluation': True})
            continue
        aa, bb = a // content, b // content
        if bb < 0:
            aa, bb = -aa, -bb
        precision = 8 * (order + 1) + 128
        f = (-243) % 2**precision if carry_control else pc.bank_mod(precision)
        residue = (aa - bb * f) % 2**precision
        exact = (residue & -residue).bit_length() - 1 if residue else None
        if carry_control:
            exact_integer = aa + 243 * bb
            exact = (
                (abs(exact_integer) & -abs(exact_integer)).bit_length() - 1
                if exact_integer
                else None
            )
        guaranteed = 8 * (order + 1) - ((content & -content).bit_length() - 1)
        check(
            'primitive formal error bound', (aa - bb * f) % 2 ** max(0, guaranteed) == 0
        )
        height = abs(aa) + 243 * abs(bb)
        if guaranteed > height.bit_length():
            short_evaluations.append([aa, bb])
            if carry_control:
                check('every genuinely short control row vanishes', aa + 243 * bb == 0)
        root = F(-aa, 243 * bb) if bb else None
        dominant = 6305 * abs(p[0]) > 256 * max(
            map(abs, p[1:]), default=0
        ) and 6305 * abs(q[0]) > 256 * max(map(abs, q[1:]), default=0)
        if dominant:
            check('constant dominance gives positive ratio', aa * bb > 0)
        if not carry_control:
            check('finite original-bank error on this input', exact is not None)
        if not carry_control and numerator == 9 and denominator == 5:
            check('released pair has positive evaluation ratio', aa * bb > 0)
            check(
                'released pair has positive guaranteed margin',
                guaranteed > height.bit_length(),
            )
            check('constant dominance fails on this released pair', not dominant)
            if degree >= 48:
                check(
                    'released pair lies in the stated coefficient body',
                    max(map(abs, p + q)) <= 2**degree,
                )
        rows.append(
            {
                'coefficient_bits': max(abs(x).bit_length() for x in p + q),
                'zero_evaluation': False,
                'content_bits': content.bit_length(),
                'guaranteed_error': guaranteed,
                'exact_error': exact,
                'error_infinite': carry_control and aa + 243 * bb == 0,
                'height_bits': height.bit_length(),
                'margin': (exact if exact is not None else guaranteed)
                - height.bit_length(),
                'guaranteed_margin': guaranteed - height.bit_length(),
                'primitive_character': aa % 3,
                'primitive_b_bits': abs(bb).bit_length(),
                'positive_integer_root': root is not None
                and root > 0
                and root.denominator == 1,
                'positive_ratio': aa * bb > 0,
                'constant_dominance': dominant,
            }
        )
    eh, et = fmpz_mat(eval_rows).hnf(transform=True)
    nonzero = [
        [int(eh[i, j]) for j in range(2)]
        for i in range(eh.nrows())
        if eh[i, 0] or eh[i, 1]
    ]
    check(
        'evaluated image HNF witness',
        et * fmpz_mat(eval_rows) == eh and abs(int(et.det())) == 1,
    )
    out = {
        'degree': degree,
        'carry_control': carry_control,
        'formal_order': order + 1,
        'dimension': len(keep),
        'evaluation_rank': len(nonzero),
        'rows': rows,
    }
    short_rank = fmpz_mat(short_evaluations).rank() if short_evaluations else 0
    out['short_basis_row_rank'] = short_rank
    if carry_control or (numerator == 9 and denominator == 5):
        check('full released evaluation image has rank two', len(nonzero) == 2)
    if not carry_control and numerator == 9 and denominator == 5:
        check('two independent short specializations on this input', short_rank == 2)
    if carry_control:
        check('control short rank at most one', short_rank <= 1)
    if len(nonzero) == 2:
        rr, witness = gauss(nonzero, check)
        a, bw = rr[0]
        check('bank weight retained', bw % 243 == 0)
        b = bw // 243
        cc = gcd(a, b)
        hgt = abs(a) + abs(bw)
        loss = (cc & -cc).bit_length() - 1
        root = F(-a, 243 * b) if b else None
        out['image_first_row'] = {
            'guaranteed_margin': 8 * (order + 1) - loss - (hgt // cc).bit_length(),
            'primitive_b_bits': abs(b // cc).bit_length(),
            'positive_integer_root': root is not None
            and root > 0
            and root.denominator == 1,
        }
    return out
