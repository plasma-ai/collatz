"""Exact constant-ratio bordered determinants, full content, and original pullback.

Finite tests only. Each named binary source is lifted once, then held fixed at
all tested orders and shifts. Full-digit and signed controls are separate.
"""

from .checks import require
import json
import math
import random
from fractions import Fraction as F
from pathlib import Path
from flint import fmpz_mat
from . import module_pairs as mp

OUT = Path(__file__).resolve().parents[1] / 'output'


def v2(z):
    require(z, 'z')
    z = abs(z)
    return (z & -z).bit_length() - 1


def det(rows):
    return int(fmpz_mat(rows).det()) if rows else 1


def lift(word, p, q, c0):
    bank = 0
    for j, e in enumerate(word):
        bank = p * bank + (c0 + e) * q**j
    mod = q ** len(word)
    u0 = -bank * pow(p, -len(word), mod) % mod
    if u0 == 0:
        u0 = mod
    u = [u0]
    for e in word:
        t = p * u[-1] + c0 + e
        require(t % q == 0, 't % q == 0')
        u.append(t // q)
    return [(p - q) * x + c0 for x in u]


def full_digits(p, q, count):
    ys, es = ([1], [])
    for _ in range(count):
        e = -p * ys[-1] % q
        es.append(e)
        ys.append((p * ys[-1] + e) // q)
    return (ys, es)


def one(p, q, c, es, ys, n, shift, chart, name, compare_module=False):
    M = 2 * n - 1
    e = es[shift : shift + M]
    y = ys[shift : shift + M + 1]
    require(len(e) == M and len(y) == M + 1, 'len(e) == M and len(y) == M + 1')
    require(
        all((q * y[j + 1] == p * y[j] + c * e[j] for j in range(M))),
        'all((q * y[j + 1] == p * y[j] + c * e[j] for j in range(M)))',
    )
    H = [[y[i + j + 1] for j in range(n)] for i in range(n)]
    Delta = det(H)
    require(Delta % c ** (n - 1) == 0, 'Delta % c ** (n - 1) == 0')
    delta = Delta // c ** (n - 1)
    digit_matrix = [
        [q * e[i + j] - p * e[i + j - 1] for j in range(1, n)] for i in range(1, n)
    ]
    D = det(digit_matrix)
    if shift + M < len(es):
        parity_det = det(
            [[es[shift + i + j + 1] % 2 for j in range(n)] for i in range(n)]
        )
        require(Delta % 2 == parity_det % 2, 'Delta % 2 == parity_det % 2')
    previous = det([[y[i + j + 1] for j in range(n - 1)] for i in range(n - 1)])
    require(D % 2 == previous % 2, 'D % 2 == previous % 2')
    A, B = (p * D, q ** (2 * n - 1) * delta - p * y[0] * D)

    def raw_at(Y):
        bank = [q**j * y[j] - p**j * y[0] for j in range(M + 1)]
        return det(
            [
                [p ** (i + j + 1) * Y + bank[i + j + 1] for j in range(n)]
                for i in range(n)
            ]
        )

    forced = q ** (n - 1) ** 2 * c ** (n - 1)
    if n <= 9:
        for Y in [0, 1, y[0]]:
            require(
                raw_at(Y) == forced * (A * Y + B), 'raw_at(Y) == forced * (A * Y + B)'
            )
    require(
        A * y[0] + B == q ** (2 * n - 1) * delta,
        'A * y[0] + B == q ** (2 * n - 1) * delta',
    )
    if not Delta:
        return dict(
            name=name,
            p=p,
            q=q,
            shift=shift,
            n=n,
            normal=False,
            D=str(D),
            source=str(ys[0]),
        )
    a, b, den = chart
    original = (den * ys[0] - b) // a
    require(a * original + b == den * ys[0], 'a * original + b == den * ys[0]')
    bank = q**shift * y[0] - p**shift * ys[0]
    ao = A * p**shift * a
    bo = A * (p**shift * b + bank * den) + B * q**shift * den
    z = ao * original + bo
    require(
        z == q**shift * den * q ** (2 * n - 1) * delta,
        'z == q ** shift * den * q ** (2 * n - 1) * delta',
    )
    g = math.gcd(ao, bo)
    ap, bp, zp = (ao // g, bo // g, z // g)
    norm = abs(original * ap) + abs(bp)
    K = v2(zp)
    require(zp and norm >= abs(zp) >= 2**K, 'zp and norm >= abs(zp) >= 2 ** K')
    base = (shift + 2 * n - 1) * v2(q) + v2(den) - v2(g)
    require(K == base + v2(delta), 'K == base + v2(delta)')
    raw_norm = abs(original * ao) + abs(bo)
    odd_g = g >> v2(g)
    require(norm * g == raw_norm, 'norm * g == raw_norm')
    row = dict(
        name=name,
        p=p,
        q=q,
        c=c,
        source=str(ys[0]),
        original=str(original),
        shift=shift,
        n=n,
        normal=True,
        Delta=str(Delta),
        delta=str(delta),
        D=str(D),
        raw_A=str(A),
        raw_B=str(B),
        original_A=str(ap),
        original_B=str(bp),
        content=str(g),
        odd_content=str(odd_g),
        K_base=base,
        v2_delta=v2(delta),
        K_exact=K,
        norm=str(norm),
        value=str(zp),
        exact_norm_over_conductor=str(F(norm, 2**K)),
        excess_bits=math.log2(norm) - K,
    )
    if delta % 2:
        rr = F(D, delta)
        r, s = (rr.numerator, rr.denominator)
        require(s % 2 == 1, 's % 2 == 1')
        h = math.gcd(p * r, q ** (2 * n - 1) * s)
        require(
            h == math.gcd(p, s) * math.gcd(r, q ** (2 * n - 1)),
            'h == math.gcd(p, s) * math.gcd(r, q ** (2 * n - 1))',
        )
        primitive_value = q ** (2 * n - 1) * s // h
        require(
            primitive_value // (1 << v2(primitive_value)) == s // math.gcd(p, s),
            'primitive_value // (1 << v2(primitive_value)) == s // math.gcd(p, s)',
        )
        row['unit_reduced_cofactor_numerator'] = str(r)
        row['unit_reduced_cofactor_denominator'] = str(s)
        row['unit_value_odd_part_before_chart'] = str(s // math.gcd(p, s))
    if compare_module:
        module = mp.one(p, q, c, e, y, name)
        AA, PP = [list(map(F, r)) for r in module['primitive_pair']]
        d = module['reduced_degree']
        av = p ** (d + 1) * sum((t * F(q, p) ** i for i, t in enumerate(AA)))
        bv = c * p**d * sum((t * F(q, p) ** i for i, t in enumerate(PP)))
        require(
            av.denominator == bv.denominator == 1,
            'av.denominator == bv.denominator == 1',
        )
        av, bv = (int(av), int(bv))
        mg = math.gcd(av, bv)
        av, bv = (av // mg, bv // mg)
        hg = math.gcd(A, B)
        ah, bh = (A // hg, B // hg)
        row['module_projected_A'] = str(av)
        row['module_projected_B'] = str(bv)
        row['same_projective_direction'] = av * bh == bv * ah
        row['module_polynomial_bill_ratio'] = module['bill_ratio']
    return row


def cycles():
    out = []
    for mul, add, start in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)]:
        vals = [start]
        n = start
        P, Q, E = (1, 1, 0)
        for _ in range(1000):
            odd = n % 2
            alpha = mul if odd else 1
            digit = add if odd else 0
            E = alpha * E + digit * Q
            P *= alpha
            Q *= 2
            n = (alpha * n + digit) // 2
            vals.append(n)
            require(Q * n == P * start + E, 'Q * n == P * start + E')
            if n == start:
                break
        require(vals[-1] == start, 'vals[-1] == start')
        out.append(
            dict(multiplier=mul, offset=add, start=start, orbit=vals, P=P, Q=Q, E=E)
        )
    return out


def main():
    rng = random.Random(11283)
    rows = []
    count = 79
    for p, q, c0, chart in [
        (9, 8, 0, (1, 5, 2)),
        (243, 128, 106, (115, 251, 36)),
        (2187, 2048, 0, (139, 2363, 128)),
    ]:
        for name, word in [
            ('fixed_random_lift', [rng.randrange(2) for _ in range(count)]),
            ('fixed_thue_morse_lift', [i.bit_count() % 2 for i in range(count)]),
        ]:
            ys = lift(word, p, q, c0)
            require(ys[0] % (p - q) == c0 % (p - q), 'ys[0] % (p - q) == c0 % (p - q)')
            for shift in [0, 3, 7]:
                for n in [2, 3, 4, 5, 7, 9, 12, 16, 24, 32]:
                    rows.append(
                        one(
                            p,
                            q,
                            p - q,
                            word,
                            ys,
                            n,
                            shift,
                            chart,
                            name,
                            compare_module=shift == 0 and n <= 12,
                        )
                    )
        ys, word = full_digits(p, q, count)
        for n in [2, 3, 4, 5, 7, 9, 12, 16, 24, 32]:
            rows.append(
                one(p, q, 1, word, ys, n, 0, (1, 0, 1), 'fixed_full_digit_control')
            )
        for bit in [0, 1]:
            ys = [-bit] * (count + 1)
            es = [bit] * count
            for n in [2, 3, 4, 7]:
                rows.append(
                    one(p, q, p - q, es, ys, n, 0, (1, 0, 1), 'signed_fixed_point')
                )
    ys, word = full_digits(3, 2, count)
    for shift in [0, 3, 7]:
        for n in [2, 3, 4, 5, 7, 9, 12, 16, 24, 32]:
            rows.append(
                one(
                    3,
                    2,
                    1,
                    word,
                    ys,
                    n,
                    shift,
                    (1, 0, 1),
                    'positive_q2_control',
                    compare_module=shift == 0 and n <= 12,
                )
            )
    controls = cycles()
    normal = [r for r in rows if r['normal']]
    comparisons = [r for r in normal if 'same_projective_direction' in r]
    summary = dict(
        cases=len(rows),
        normal=len(normal),
        unit_cases=sum((r['v2_delta'] == 0 for r in normal)),
        module_comparisons=len(comparisons),
        same_projective_directions=sum(
            (r['same_projective_direction'] for r in comparisons)
        ),
        minimum_excess=min((r['excess_bits'] for r in normal)),
        nonzero_D_failures=sum((r['D'] == '0' for r in normal)),
        control_cycles=len(controls),
    )
    (OUT / 'bordered_carries.json').write_text(
        json.dumps(dict(summary=summary, rows=rows, cycles=controls), indent=2) + '\n'
    )
    print(json.dumps(summary))


if __name__ == '__main__':
    main()
