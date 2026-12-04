"""Check integral Thue rows, fixed shifts, native morphisms and full source prices.

Exact domain: dyadic inverse recursion through 1024, direct Hankel checks
through 128; five common-ratio carry families; six fixed 300-block morphic
fixtures at shifts 5 and 17, with an actual prefix at shift 17; both signs;
contracting, 3x-1, 5x+1, translated all-odd and fixed 27/31 controls.
Integer/Fraction arithmetic and python-flint only. Normally under one minute.
Generated JSON is diagnostic output, never an input or proof of infinity.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction as F
from functools import reduce
from math import gcd
from pathlib import Path

from flint import fmpz_mat

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
HERE = Path(__file__).resolve().parent / 'output'
FAMILIES = [(9, 8, (5, 7)), (243, 128, (287, 251)), (2187, 2048, (2363, 2491))]


def check(name, condition):
    if not CHECKER.check(name, condition):
        raise ValueError(name)


def endpoint_coeffs(P, Q, cs):
    bs = [0]
    for i, c in enumerate(cs):
        bs.append(P * bs[-1] + Q**i * c)
    return bs


def realize(P, Q, cs):
    B = len(cs)
    bs = endpoint_coeffs(P, Q, cs)
    mod = Q**B
    m = -bs[-1] * pow(P**B, -1, mod) % mod or mod
    xs = [m]
    for c in cs:
        v, r = divmod(P * xs[-1] + c, Q)
        check('r == 0 and v > 0', r == 0 and v > 0)
        xs.append(v)
    return (m, xs, bs)


def primitive(a):
    g = reduce(gcd, a, 0)
    if not g:
        return a
    if next(v for v in a if v) < 0:
        g = -g
    return [v // g for v in a]


def orbit(m, H, p=3, c=1):
    xs = [m]
    os = [0]
    bs = [0]
    for i in range(H):
        e = xs[-1] % 2
        xs.append((p * xs[-1] + c) // 2 if e else xs[-1] // 2)
        os.append(os[-1] + e)
        bs.append(2 ** (i + 1) * xs[-1] - p ** os[-1] * m)
    return (xs, os, bs)


def lift(u):
    s = len(u)
    sigma = sum(u)
    w = []
    for j in range(s):
        w.append((w[-1] if j else 0) - 2 * u[j] + (sigma if j == 0 else 0))
    check('w[-1] == -sigma', w[-1] == -sigma)
    return [v for j in range(s) for v in (u[j] + w[j], w[j])]


def check_inverse():
    u = [1]
    out = []
    previous_odd_sigma = 0
    for n in range(11):
        s = len(u)
        t = [(-1) ** (i.bit_count() % 2) for i in range(2 * s)]
        if s <= 128:
            for i in range(s):
                check(
                    'sum((t[i + j] * u[j] for j in range(s))) == 1',
                    sum(t[i + j] * u[j] for j in range(s)) == 1,
                )
            check(
                'fmpz_mat([t[i:i + s] for i in range(s)]).det() != 0',
                fmpz_mat([t[i : i + s] for i in range(s)]).det() != 0,
            )
        upper = 3**n * 2 ** (n * (n - 1) // 2)
        check('sum(map(abs, u)) <= upper', sum(map(abs, u)) <= upper)
        print('u', s, 'sigma', sum(u), 'l1', sum(map(abs, u)), flush=True)
        if n % 2:
            sig = sum(u)
            check(
                'u[0] == 0 and all((v * sig >= 0 for v in u))',
                u[0] == 0 and all(v * sig >= 0 for v in u),
            )
            check(
                'all((u[j] == u[s - j] for j in range(1, s)))',
                all(u[j] == u[s - j] for j in range(1, s)),
            )
            if n >= 3:
                check(
                    'abs(sig) > abs(previous_odd_sigma)',
                    abs(sig) > abs(previous_odd_sigma),
                )
            previous_odd_sigma = sig
        for P, Q, cs in FAMILIES + [(3, 2, (1, 3)), (9, 4, (1, 3))]:
            a = (cs[0] + cs[1]) // 2
            b = (cs[0] - cs[1]) // 2
            d = b + a * sum(u)
            check('d != 0', d != 0)
            f = [-2 * a * v for v in u] + [d]
            f[0] += d
            f = primitive(f)
            if s <= 128:
                C = [a + b * v for v in t]
                check(
                    'all((sum((f[j] * C[i + j] for j in range(s + 1))) == 0 for i in range(s)))',
                    all(
                        sum(f[j] * C[i + j] for j in range(s + 1)) == 0
                        for i in range(s)
                    ),
                )
            check(
                'sum(map(abs, f)) <= 2 * abs(b) + 4 * abs(a) * upper',
                sum(map(abs, f)) <= 2 * abs(b) + 4 * abs(a) * upper,
            )
            C = [a + b * v for v in t]
            B = endpoint_coeffs(P, Q, C[:s])
            aa = sum(f[j] * P**j * Q ** (s - j) for j in range(s + 1))
            bb = sum(f[j] * B[j] * Q ** (s - j) for j in range(s + 1))
            g = gcd(aa, bb)
            record = {
                's': s,
                'P': P,
                'Q': Q,
                'sigma': sum(u),
                'u_l1': sum(map(abs, u)),
                'f_l1': sum(map(abs, f)),
                'head_sign': (aa > 0) - (aa < 0),
                'carry_sign': (bb > 0) - (bb < 0),
                'same_sign': aa * bb > 0,
                'primitive_root': [-bb // g, aa // g],
            }
            if n % 2:
                A = F(P, Q)
                S = F(max(cs), P - Q)
                Smin = F(min(cs), P - Q)
                R = 1 + A**s
                eta = 1 - (A + A ** (s - 1)) / R
                L = abs(sum(u))
                lower = R * (a * L * eta - abs(b))
                upper = 2 * abs(b) + 4 * a * L
                certified = a * L * eta > abs(b) and (1 + Smin) * lower > S * upper
                record['nonvanishing_certified'] = certified
                record['row_norm_bound'] = upper
                if certified:
                    check(
                        'aa * bb > 0 or (aa and (aa + bb) * aa > 0)',
                        aa * bb > 0 or (aa and (aa + bb) * aa > 0),
                    )
                    record['source_lower_bound'] = str(F(Q * Q, P) ** s / upper - S)
                    record['Q2_gt_P'] = Q * Q > P
                    record['old_Q3_gt_P2'] = Q**3 > P * P
            if s <= 32:
                record['f'] = f
            out.append(record)
        u = lift(u)
    (HERE / 'thue_hankel.json').write_text(json.dumps(out, indent=2))
    print(
        'opposite source signs',
        [(r['s'], r['P']) for r in out if not r['same_sign']],
        flush=True,
    )
    words = ('1' * 19 + '0', '1' * 18 + '01')
    P, Q = (3**19, 2**20)
    carries = (P - 2**19, P - 2**18)
    check('Q ** 2 > P and Q ** 3 < P ** 2', Q**2 > P and Q**3 < P**2)
    bits = [i.bit_count() % 2 for i in range(16)]
    m, xs, _ = realize(P, Q, [carries[b] for b in bits])
    x = m
    for i, b in enumerate(bits):
        for e in words[b]:
            check('x % 2 == int(e)', x % 2 == int(e))
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        check('x == xs[i + 1]', x == xs[i + 1])
    native = {
        'words': words,
        'P': P,
        'Q': Q,
        'carries': carries,
        'source': m,
        'endpoints': xs,
        'thue_prefix': bits,
        'Q2_gt_P': True,
        'Q3_gt_P2': False,
    }
    (HERE / 'thue_native_range.json').write_text(json.dumps(native, indent=2))
    print(
        'native wider-range test', P, Q, 'blocks', len(bits), 'guards exact', flush=True
    )


def affine(word, p=3, c=1):
    P, Q, C = (1, 1, 0)
    for e in map(int, word):
        if e:
            P, C = (p * P, p * C + c * Q)
        Q *= 2
    return (P, Q, C)


def run_word(x, word, p=3, c=1):
    for e in map(int, word):
        check('x % 2 == e', x % 2 == e)
        x = (p * x + c) // 2 if e else x // 2
        check('x > 0', x > 0)
    return x


def row(u, cs):
    alpha, beta = (sum(cs), cs[0] - cs[1])
    d = beta + alpha * sum(u)
    raw = [-2 * alpha * v for v in u] + [d]
    raw[0] += d
    return (raw, primitive(raw))


def shifted_case(words, q, orientation=0, p=3):
    U, V = (words[0] + words[1], words[1] + words[0])
    P, Q, c0 = affine(U, p)
    p1, q1, c1 = affine(V, p)
    check(
        '(P, Q) == (p1, q1) and c0 != c1 and (P > Q) and (Q * Q > P)',
        (p1, q1) == (P, Q) and c0 != c1 and (P > Q) and (Q * Q > P),
    )
    cs = (c0, c1) if not orientation else (c1, c0)
    tau = [i.bit_count() % 2 for i in range(q + 301)]
    C = [cs[e] for e in tau]
    m, xs, tail_B = realize(P, Q, C[q : q + 300])
    prefix = '' if q == 5 else '11010'
    P0, Q0, C0 = affine(prefix, p)
    original = m
    if prefix:
        modulus = Q0 * Q**300
        total_P = P0 * P**300
        total_C = P**300 * C0 + Q0 * tail_B[-1]
        original = -total_C * pow(total_P, -1, modulus) % modulus or modulus
        m = run_word(original, prefix, p)
        check('Q0 * m == P0 * original + C0', Q0 * m == P0 * original + C0)
        xs = [m]
        for carry in C[q : q + 300]:
            value, rem = divmod(P * xs[-1] + carry, Q)
            check('not rem and value > 0', not rem and value > 0)
            xs.append(value)
    for n, e in enumerate(tau[q : q + 300]):
        word = (U, V)[e ^ orientation]
        check(
            'run_word(xs[n], word, p) == xs[n + 1]',
            run_word(xs[n], word, p) == xs[n + 1],
        )
    B = endpoint_coeffs(P, Q, C)
    D = P**q
    Y0 = Q**q * m - B[q]
    Y = []
    for j in range(q + 301):
        value, rem = divmod(P**j * Y0 + D * B[j], Q**j)
        check('not rem', not rem)
        Y.append(value)
        if j >= q:
            check('value == D * xs[j - q]', value == D * xs[j - q])
    check(
        'all((Q * Y[j + 1] == P * Y[j] + D * C[j] for j in range(q + 300)))',
        all(Q * Y[j + 1] == P * Y[j] + D * C[j] for j in range(q + 300)),
    )
    A = F(P, Q)
    S = F(max(cs), P - Q)
    K = Q**q * m + B[q] + D * S
    check('abs(Y0) + D * S <= K', abs(Y0) + D * S <= K)
    u = [1]
    records = []
    for n in range(8):
        s = len(u)
        if n % 2:
            raw, f = row(u, cs)
            check(
                'all((sum((f[j] * C[i + j] for j in range(s + 1))) == 0 for i in range(s)))',
                all(sum(f[j] * C[i + j] for j in range(s + 1)) == 0 for i in range(s)),
            )
            W = [sum(f[j] * Y[i + j] for j in range(s + 1)) for i in range(s + 1)]
            check(
                'all((Q * W[i + 1] == P * W[i] for i in range(s)))',
                all(Q * W[i + 1] == P * W[i] for i in range(s)),
            )
            check('W[0] % Q ** s == 0', W[0] % Q**s == 0)
            aa = sum(f[j] * P**j * Q ** (s - j) for j in range(s + 1))
            bb = sum(f[j] * B[j] * Q ** (s - j) for j in range(s + 1))
            source_a = Q**q * aa
            source_b = D * bb - B[q] * aa
            check(
                'source_a * m + source_b == Q ** s * W[0]',
                source_a * m + source_b == Q**s * W[0],
            )
            original_a = source_a * P0
            original_b = source_a * C0 + Q0 * source_b
            check(
                'original_a * original + original_b == Q0 * Q ** s * W[0]',
                original_a * original + original_b == Q0 * Q**s * W[0],
            )
            check(
                'abs(W[0]) <= K * A ** s * sum(map(abs, f))',
                abs(W[0]) <= K * A**s * sum(map(abs, f)),
            )
            alpha, beta = (sum(cs), cs[0] - cs[1])
            L = abs(sum(u))
            eta = 1 - (A + A ** (s - 1)) / (1 + A**s)
            norm_bound = 2 * abs(beta) + 4 * alpha * L
            head_bound = (1 + A**s) * (alpha * L * eta - abs(beta))
            Zlower = Q**q * (1 + F(min(cs), P - Q))
            certified = head_bound > 0 and Zlower * head_bound > D * S * norm_bound
            if certified:
                check('W[0] != 0', W[0] != 0)
            records.append(
                {
                    's': s,
                    'f': f,
                    'V0': W[0],
                    'V_s': W[-1],
                    'source_pair': [source_a, source_b],
                    'source_content': gcd(source_a, source_b),
                    'original_pair': [original_a, original_b],
                    'original_content': gcd(original_a, original_b),
                    'nonzero_certified_for_every_positive_m': certified,
                    'f_l1': sum(map(abs, f)),
                }
            )
        u = lift(u)
    negative_Y0 = Q**q - B[q]
    backward = []
    for j in range(q + 1):
        v, r = divmod(P**j * negative_Y0 + D * B[j], Q**j)
        check('not r', not r)
        backward.append(v)
    check('backward[-1] == D', backward[-1] == D)
    result = {
        'words': words,
        'paired_words': [U, V],
        'q': q,
        'orientation': orientation,
        'p': p,
        'P': P,
        'Q': Q,
        'carries': cs,
        'source': m,
        'Y0': Y0,
        'original_source': original,
        'actual_prefix': prefix,
        'prefix_affine': [P0, Q0, C0],
        'D': D,
        'Bq': B[q],
        'source_price': str(K),
        'rows': records,
        'm1_backward_Y0': negative_Y0,
        'm1_backward': backward,
        'Q2_gt_P': Q * Q > P,
        'old_Q3_gt_P2': Q**3 > P * P,
    }
    print(
        'morphic',
        words,
        'shift',
        q,
        'orientation',
        orientation,
        'certified s',
        [r['s'] for r in records if r['nonzero_certified_for_every_positive_m']],
        'm1 virtual start negative',
        negative_Y0 < 0,
        flush=True,
    )
    return result


def check_morphisms():
    out = {'shifted': [], 'controls': [], 'fixed_sources': []}
    for words in (('1', '10'), ('110', '1110'), ('1' * 18, '10')):
        for q, orientation in ((5, 0), (17, 1)):
            out['shifted'].append(shifted_case(words, q, orientation))
    words = ('1101', '10100')
    P, Q, C0 = affine(words[0] + words[1])
    _, _, C1 = affine(words[1] + words[0])
    check('P < Q', P < Q)
    cs = [(C0, C1)[i.bit_count() % 2] for i in range(32)]
    m, xs, _ = realize(P, Q, cs)
    check(
        'all((F(x) <= F(P, Q) ** i * m + F(max(C0, C1), Q - P) for i, x in enumerate(xs)))',
        all(
            (F(x) <= F(P, Q) ** i * m + F(max(C0, C1), Q - P) for i, x in enumerate(xs))
        ),
    )
    for i in range(32):
        check(
            'run_word(xs[i], (words[0] + words[1], words[1] + words[0])[i.bit_count() % 2]) == xs[i + 1]',
            run_word(
                xs[i], (words[0] + words[1], words[1] + words[0])[i.bit_count() % 2]
            )
            == xs[i + 1],
        )
    out['controls'].append(
        {'type': 'contracting', 'words': words, 'P': P, 'Q': Q, 'source': m}
    )
    words = ('110', '110110')
    word = ''.join(words)
    P, Q, C = affine(word, 3, -1)
    check(
        "affine(word, 3, -1) == affine(''.join(reversed(words)), 3, -1)",
        affine(word, 3, -1) == affine(''.join(reversed(words)), 3, -1),
    )
    check(
        '(P - Q) * 5 + C == 0 and run_word(5, word, 3, -1) == 5',
        (P - Q) * 5 + C == 0 and run_word(5, word, 3, -1) == 5,
    )
    out['controls'].append(
        {
            'type': 'minus_cycle',
            'words': words,
            'P': P,
            'Q': Q,
            'C': C,
            'source': 5,
            'pole': 0,
        }
    )
    for H in (12, 22, 55):
        m = 2**H - 1
        check("run_word(m, '1' * H) == 3 ** H - 1", run_word(m, '1' * H) == 3**H - 1)
        out['controls'].append(
            {'type': 'moving_all_odd', 'H': H, 'source': m, 'source_plus_one': m + 1}
        )
    words = ('1' * 18, '10')
    P, Q, C = affine(''.join(words), 5)
    check('Q * Q < P', Q * Q < P)
    out['controls'].append(
        {
            'type': 'five_loss',
            'words': words,
            'P': P,
            'Q': Q,
            'Q2_over_P': str(F(Q * Q, P)),
        }
    )
    expected = ''.join(('1', '10')[i.bit_count() % 2] for i in range(101))
    for m in (27, 31):
        for H in (22, 55, 100):
            xs, _, _ = orbit(m, H)
            bits = ''.join(str(v % 2) for v in xs[:-1])
            first = next(
                (j for j, (a, b) in enumerate(zip(bits, expected)) if a != b), None
            )
            out['fixed_sources'].append(
                {
                    'm': m,
                    'H': H,
                    'tested_words': ['1', '10'],
                    'tested_shift': 0,
                    'first_mismatch': first,
                }
            )
    (HERE / 'thue_morphic.json').write_text(json.dumps(out, indent=2))


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    HERE.mkdir(exist_ok=True)
    check_inverse()
    check_morphisms()
    return CHECKER.finish()


if __name__ == '__main__':
    sys.exit(main())
