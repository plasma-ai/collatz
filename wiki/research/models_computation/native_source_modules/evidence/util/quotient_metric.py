"""Exact quotient overlap, full native controls and source-paid grouping.

Finite controls never supply an infinite fixed ordinary survivor.
The large implicit polynomial norms use exact constant intervals.
"""

from __future__ import annotations

import json
import math
from fractions import Fraction as F
from itertools import pairwise, product
from pathlib import Path

from flint import fmpq_poly

from .block_lift import (
    ALPHABETS,
    Poly,
    coefficient,
    correction,
    norm,
    original,
    rat,
    substitute,
)
from .checks import require
from .joint_lift import FIXED_SOURCE, FIXED_WORD, data, price

BASE = Path(__file__).resolve().parents[1]
COUNT = 0


def ck(ok: bool, label: str) -> None:
    """Count exact obligations and keep them active under Python optimization."""
    global COUNT
    COUNT += 1
    require(label, ok)


def weighted(poly: fmpq_poly) -> fmpq_poly:
    """Pass to coefficients weighted at the literal evaluation point two."""
    return Poly([rat(v) * 2**i for i, v in enumerate(poly.coeffs())])


def slow_norm(delta: fmpq_poly, length: int, eps: F) -> F:
    """Exact sparse filter norm by its finitely many constant intervals."""
    sparse = [(j, rat(v)) for j, v in enumerate(delta.coeffs()) if v]
    breaks = sorted({j + h * length for j, _ in sparse for h in range(3)})
    out = F(0)
    for left, right in pairwise(breaks):
        value = (
            sum(
                v
                * (
                    1
                    if j <= left < j + length
                    else -eps
                    if j + length <= left < j + 2 * length
                    else 0
                )
                for j, v in sparse
            )
            / length
        )
        out += (right - left) * abs(value)
    return out


def filter_tests() -> list:
    """Check every fixed divisor on the complete implicit slow-sign domain."""
    out = []
    for al in ALPHABETS:
        label, w0, w1, _, _, _ = al
        ell, p = len(w0), 3 ** w0.count('1')
        z = substitute(Poly([0, 1]), ell, p)
        V = correction(list(map(int, w1))) - correction(list(map(int, w0)))
        div = (1 - z) ** 2 * V
        delta = weighted(div) / div(2)
        ck(delta(1) == 1, 'normalized divisor preserves sum')
        moment = sum(j * abs(rat(v)) for j, v in enumerate(delta.coeffs()))
        rows = []
        for length in (16, 64, 256, 1024, 4096, 65536, 1048576, 2**40):
            eps = F(1, math.isqrt(length))
            old = 1 + eps
            new = slow_norm(delta, length, eps)
            tv = 2 * (1 + eps) / length
            ck(0 <= new - old <= tv * moment, 'uniform total-variation loss')
            if length <= 64:
                f = Poly([F(1, length)] * length + [-eps / length] * length)
                ck(
                    new == norm(delta * f, 1),
                    'interval norm matches direct convolution',
                )
            ratio = (old - (1 - eps)) / (new - (1 - eps))
            ck(0 < ratio <= 1, 'exact excess contraction ratio')
            rows.append(
                {
                    'L': length,
                    'excess': str(2 * eps / (1 - eps)),
                    'ratio': str(ratio),
                    'ratio_float': float(ratio),
                }
            )
        ck(
            F(rows[-1]['ratio']) > F(99, 100),
            'large implicit polynomial retains over 99 percent',
        )
        out.append({'alphabet': label, 'moment': str(moment), 'rows': rows})
    return out


def retained_overlap_tests() -> list:
    """Compute whole source-weighted overlaps for the three retained contacts."""
    out = []
    al = ALPHABETS[1]
    ell, p = 7, 243
    z = substitute(Poly([0, 1]), ell, p)
    V = correction(list(map(int, al[2]))) - correction(list(map(int, al[1])))
    div = (1 - z) ** 2 * V
    for row in json.loads((BASE / 'assets/joint_contacts.json').read_text()):
        n = int(row['source'])
        word = FIXED_WORD[: row['M'] // 7]
        dat = data(n, word, al)
        head = Poly([F(c) / 2**j for j, c in enumerate(row['weighted_head'])])
        product = head * dat[-1]
        low = Poly([product[j] for j in range(row['M'])])
        pair = (head, low)
        record = price(n, word, al, pair, dat)
        value = n * rat(head(2)) + rat(low(2))
        ck(value > 0, 'oriented complete fixed-source value')
        source_bill = n * norm(head, 2) + norm(low, 2)
        numerator_bill = (n * norm(div * head, 2) + norm(div * low, 2)) / rat(div(2))
        input_negative = (numerator_bill - value) / 2
        output_negative = (source_bill - value) / 2
        ck(
            0 < output_negative <= input_negative,
            'exact source-weighted overlap defect',
        )
        index = len(out)
        lower = [F(882, 100000), F(838, 1000000), F(1100, 1000000)][index]
        upper = [F(883, 100000), F(839, 1000000), F(1101, 1000000)][index]
        ck(
            lower < output_negative / input_negative < upper,
            'exact displayed surviving-mass interval',
        )
        bounds = [(40802, 40804), (30989, 30991), (16500, 16502)][index]
        ck(
            F(bounds[0], 1000) < numerator_bill / value - 1 < F(bounds[1], 1000),
            'exact displayed normalized numerator interval',
        )
        out.append(
            {
                'M': row['M'],
                'D': row['D'],
                'quotient_excess': str(source_bill / value - 1),
                'numerator_excess': str(numerator_bill / value - 1),
                'surviving_fraction': str(output_negative / input_negative),
                'surviving_float': float(output_negative / input_negative),
                'overlap': str(input_negative - output_negative),
                'primitive_pair': record['pair'],
                'primitive_odd': record['odd'],
            }
        )
    return out


def zero_state_tests() -> list:
    """Retain the whole terminal bank in the source-zero state conversion."""
    p, q, c = 243, 128, 115
    Z = Poly([0, 1])
    gamma = [
        -21884509439,
        -10950369203,
        -1940841847,
        12838803096,
        46344884148,
        8292690286,
        26805459550,
        9230180655,
        -39356694626,
        -23297673840,
        103093708,
        36239570644,
        -14015085231,
    ]
    diff = Poly(gamma) * (1 - Z)
    A = Poly(list(reversed(diff.coeffs())))
    P = Poly([(A * Poly(FIXED_WORD))[j] for j in range(14)])
    y = (115 * FIXED_SOURCE + 251) // 36
    rows = [
        ('universal-pole', 173654016, [0, 0], q - p * Z, Poly([0])),
        ('full-positive-zero', y, FIXED_WORD, A, P),
    ]
    out = []
    for name, y, word, A, P in rows:
        K = len(word)
        ck((36 * y - 251) % 115 == 0, 'full positive physical chart denominator')
        physical = (36 * y - 251) // 115
        data(physical, word, ALPHABETS[1])
        T = p * y * A + c * P
        B, rem = divmod(T, q - p * Z)
        ck(
            rem == 0 and all(rat(v).denominator == 1 for v in B.coeffs()),
            'integral source-zero quotient by primitive linear factor',
        )
        state = y
        states = []
        for e in word:
            ck(
                (p * state + c * e) % q == 0,
                'one integer source throughout state contact',
            )
            state = (p * state + c * e) // q
            states.append(state)
        series = Poly(states)
        digits = Poly(word)
        ck(
            (q - p * Z) * series == p * y + c * digits - p * states[-1] * Z**K,
            'complete finite state identity including terminal bank',
        )
        ck(
            all(
                (A * digits - P)[j] == 0 and (A * series - B)[j] == 0 for j in range(K)
            ),
            'full contact precision preserved',
        )
        ck(
            (q - p * Z) * (A * series - B)
            == c * (A * digits - P) - p * states[-1] * A * Z**K,
            'complete source-zero state quotient remainder',
        )
        ck(
            norm(B, 1) <= norm(T, 1) / c <= F(p * y, c) * norm(A, 1) + norm(P, 1),
            'source-paid whole coefficient bound',
        )
        back = ((q - p * Z) * B - p * y * A) / c
        ck(
            back == P and all(int(v) % c == 0 for v in ((1 - Z) * B - y * A).coeffs()),
            'integral inverse and exact coefficient congruence',
        )
        ck(
            T(coefficient(F(q, p))) == 0 and B != 0,
            'nonzero state polynomial still comes from zero original value',
        )
        out.append(
            {
                'name': name,
                'source': str(y),
                'K': K,
                'head_degree': A.degree(),
                'state_degree': B.degree(),
                'state_norm': str(norm(B, 1)),
                'source_paid_bound': str(F(p * y, c) * norm(A, 1) + norm(P, 1)),
                'endpoint': str(states[-1]),
            }
        )
    return out


def native_filter_tests() -> list:
    """Reconstruct nine odd-normal native controls at positive ordinary sources."""
    out = []
    for al in ALPHABETS:
        label, w0, w1, c0, inc, _ = al
        ell, p, q = len(w0), 3 ** w0.count('1'), 2 ** len(w0)
        U = correction(list(map(int, w0)))
        V = correction(list(map(int, w1))) - U
        z = substitute(Poly([0, 1]), ell, p)
        Q = 1 - z
        delta = Q**2 * V
        rows = []
        for length in (4, 8, 16):
            d = 8 * length
            word = ([0] * (d - 1) + [1]) * 2
            # The displayed macro rows have determinant -Z^(2d), exactly.
            Z = Poly([0, 1])
            A0, P0 = 1 - Z**d, Z ** (d - 1)
            A1, P1 = Z, Z**d
            ck(A0 * P1 - A1 * P0 + Z ** (2 * d) == 0, 'explicit odd-normal determinant')
            a0, pp0 = substitute(A0, ell, p), substitute(P0, ell, p)
            pair = (Q * a0, U * a0 + Q * V * pp0)
            eps = F(1, math.isqrt(length))
            smooth = Poly(
                [
                    F(1, length * 2**j) if j < length else -eps / F(length * 2**j)
                    for j in range(2 * length)
                ]
            )
            n, _ = original(word, p, q, c0, inc)
            dat = data(n, word, al)
            pair = tuple(smooth * f for f in pair)
            row = price(n, word, al, pair, dat)
            denpair = tuple(delta * f for f in pair)
            w = n * norm(pair[0], 2) + norm(pair[1], 2)
            v = abs(n * rat(pair[0](2)) + rat(pair[1](2)))
            nw = (n * norm(denpair[0], 2) + norm(denpair[1], 2)) / rat(delta(2))
            ck(
                row['guarded'] and row['value'] != '0',
                'whole native guarded source row',
            )
            ck(w <= nw and w > v, 'exact full source bill comparison')
            ratio = (w - v) / (nw - v)
            rows.append(
                {
                    'L': length,
                    'M': row['M'],
                    'D': row['D'],
                    'source_bits': n.bit_length(),
                    'ratio': str(ratio),
                    'ratio_float': float(ratio),
                    'real_price': row['real_price'],
                    'primitive_K': row['K'],
                    'endpoint_bits': int(row['odd']).bit_length(),
                }
            )
        out.append({'alphabet': label, 'rows': rows})
    return out


def primitive_group(P: int, Q: int, C: int, n: int, end: int) -> dict:
    """Refund all content and pay the complete primitive return at its source."""
    ck(P * n + C == Q * end, 'complete original affine identity')
    ck(P > Q and C > 0 and n > 0 and end > n, 'strict positive expanding block')
    g = math.gcd(P - Q, C)
    h, e = (P - Q) // g, C // g
    ck(math.gcd(h, e) == 1 and math.gcd(g, Q) == 1, 'full primitive content')
    v = h * n + e
    ck(
        v == Q * (end - n) // g and v % Q == 0 and v >= Q,
        'same-source primitive return and nonunit endpoint',
    )
    ck(F(Q, h) <= n + F(C, P - Q), 'source-paid amplification bound')
    valuation = (v & -v).bit_length() - 1
    odd = v // 2**valuation
    ck(
        odd > 0 and odd % 2 == 1 and F(h * n + e, 2**valuation) == odd,
        'full primitive valuation and positive original divisor price',
    )
    return {
        'h': h,
        'e': e,
        'g': g,
        'paid_ratio': F(Q, h),
        'primitive_endpoint': (end - n) // g,
        'primitive_valuation': valuation,
        'primitive_odd': odd,
    }


def group_tests() -> list:
    """Pay grouping at every word in the three declared finite alphabets."""
    out = []
    for al in ALPHABETS:
        label, w0, _w1, c0, inc, _ = al
        p, q = 3 ** w0.count('1'), 2 ** len(w0)
        count = 0
        max_fraction = F(0)
        for length in range(1, 13 if label == '243/128' else 7):
            for tup in product((0, 1), repeat=length):
                word = list(tup)
                n, _ = original(word, p, q, c0, inc)
                P = Q = 1
                C = 0
                x = n
                for e in word:
                    C = p * C + (c0 + inc * e) * Q
                    P *= p
                    Q *= q
                    ck(
                        (p * x + c0 + inc * e) % q == 0,
                        'all grouped native endpoints integral',
                    )
                    endpoint = (p * x + c0 + inc * e) // q
                    for bit in al[2] if e else al[1]:
                        literal = int(bit)
                        ck(x % 2 == literal, 'every fixed-alphabet literal prefix')
                        x = (3 * x + 1) // 2 if literal else x // 2
                    ck(x == endpoint, 'complete literal and grouped endpoint agreement')
                row = primitive_group(P, Q, C, n, x)
                ck(F(C, P - Q) <= F(c0 + inc, p - q), 'complete positive carry ratio')
                ck(
                    row['paid_ratio'] <= n + F(c0 + inc, p - q),
                    'unchanged original bound',
                )
                max_fraction = max(
                    max_fraction, row['paid_ratio'] / (n + F(c0 + inc, p - q))
                )
                count += 1
        ck(
            count == (8190 if label == '243/128' else 126),
            'entire fixed-alphabet domain',
        )
        out.append(
            {'alphabet': label, 'cases': count, 'max_relative': str(max_fraction)}
        )
    return out


def reset_tests() -> dict:
    """Check all forty reset summands at the retained original."""
    size = 40
    d = [6 + j + j.bit_count() % 2 for j in range(size + 1)]
    S = [0]
    E = [0]
    for j in range(size):
        S.append(S[-1] + d[j])
    T = [S[i] + i + d[i] - 6 for i in range(size + 1)]
    for j in range(size):
        E.append(3 ** d[j] * E[-1] + 2 ** T[j])
    Q = 2 ** T[size]
    n = -E[size] * pow(3 ** S[size], -1, Q) % Q or Q
    rows = []
    for i in range(1, size + 1):
        P, Q = 3 ** S[i], 2 ** T[i]
        terms = [2 ** T[j] * 3 ** (S[i] - S[j + 1]) for j in range(i)]
        weights = [(3 ** d[j] - 2 ** (d[j + 1] + 1)) * terms[j] for j in range(i)]
        ck(
            sum(terms) == E[i] and sum(weights) == P - Q,
            'all reset summands and telescoping gap',
        )
        ck(
            all(3 ** d[j] - 2 ** (d[j + 1] + 1) >= 217 for j in range(i)),
            'exact reset gap floor',
        )
        ck(E[i] * 217 <= P - Q, 'entire reset normalized carry bounded by 1/217')
        ck((P * n + E[i]) % Q == 0, 'same retained reset original')
        endpoint = (P * n + E[i]) // Q
        ck(
            endpoint % 2 == 1 and endpoint % 3 != 0,
            'actual positive odd 3-free reset endpoint',
        )
        row = primitive_group(P, Q, E[i], n, endpoint)
        ck(row['paid_ratio'] <= n + F(1, 217), 'reset source-paid denominator bound')
        rows.append(
            {
                'i': i,
                'S': S[i],
                'T': T[i],
                'source_bits': n.bit_length(),
                'endpoint_bits': endpoint.bit_length(),
                'endpoint_odd': bool(endpoint % 2),
                'endpoint_mod3': endpoint % 3,
                'g_bits': row['g'].bit_length(),
                'h_bits': row['h'].bit_length(),
                'normalized_carry': str(F(E[i], P - Q)),
                'primitive_endpoint_bits': row['primitive_endpoint'].bit_length(),
                'primitive_valuation': row['primitive_valuation'],
                'primitive_odd_bits': row['primitive_odd'].bit_length(),
            }
        )
    ck((S[size], T[size]) == (1040, 1120), 'complete stated forty-term calibration')
    ck(
        rows[-1]['endpoint_bits'] == 1648
        and rows[-1]['primitive_endpoint_bits'] == 1646,
        'complete nonunit endpoint sizes after entire refund',
    )
    return {'source': str(n), 'rows': rows}


def mixed_group_tests() -> dict:
    """Reconstruct every mixed word of one through four literal blocks."""
    symbols = []
    for label, w0, w1, c0, inc, _ in ALPHABETS:
        p, q = 3 ** w0.count('1'), 2 ** len(w0)
        symbols.extend((p, q, c0 + inc * e, w, label) for e, w in enumerate((w0, w1)))
    count = 0
    for length in range(1, 5):
        for letters in product(symbols, repeat=length):
            P = Q = 1
            C = 0
            for p, q, c, _, _ in letters:
                C = p * C + c * Q
                P *= p
                Q *= q
            n = (-C * pow(P, -1, Q)) % Q or Q
            state = n
            for _, _, _, word, _ in letters:
                for bit in word:
                    e = int(bit)
                    ck(
                        state % 2 == e,
                        'actual mixed-block parity at the original source',
                    )
                    state = (3 * state + 1) // 2 if e else state // 2
            row = primitive_group(P, Q, C, n, state)
            ck(
                F(C, P - Q) <= F(2491, 139),
                'whole mixed carry bound uniform in switches',
            )
            ck(row['paid_ratio'] <= n + F(2491, 139), 'whole mixed original paid bound')
            count += 1
    ck(count == 1554, 'all stated mixed-block words')
    return {'cases': count, 'carry_bound': '2491/139'}


def cycle_tests() -> list:
    """Keep the full sign and ratio failures of all four cycle controls."""
    out = []
    for m, b, n in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        x = n
        P = Q = 1
        C = 0
        length = 0
        while True:
            e = x % 2
            C = (m if e else 1) * C + (b if e else 0) * Q
            P *= m if e else 1
            Q *= 2
            x = (m * x + b) // 2 if e else x // 2
            length += 1
            if x == n:
                break
            ck(length < 100, 'finite complete cycle closes')
        ck(P * n + C == Q * n, 'complete control endpoint unchanged')
        ck(
            (m == 3 and C < 0 and P > Q) or (m == 5 and C > 0 and P < Q),
            'control fails the sign or expanding-ratio hypothesis',
        )
        out.append(
            {
                'multiplier': m,
                'increment': b,
                'source': n,
                'P': P,
                'Q': Q,
                'C': C,
                'length': length,
            }
        )
    return out


def run() -> dict:
    """Reconstruct every stated finite domain and every entire source price."""
    result = {}
    for name, fun in [
        ('filter', filter_tests),
        ('overlap', retained_overlap_tests),
        ('zero_state', zero_state_tests),
        ('native', native_filter_tests),
        ('group', group_tests),
        ('mixed_group', mixed_group_tests),
        ('reset', reset_tests),
        ('cycles', cycle_tests),
    ]:
        result[name] = fun()
        print(name, 'complete', flush=True)
    result['checks'] = COUNT
    return result
