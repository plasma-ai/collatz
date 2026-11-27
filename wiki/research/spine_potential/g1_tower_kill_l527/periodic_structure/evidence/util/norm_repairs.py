"""Exact square parametrization, fixed-kernel root lifts, signed heights and full control decoding."""

from __future__ import annotations

import json
from fractions import Fraction
from math import gcd
from pathlib import Path

from checks import check


def v2(n: int) -> int:
    """Return the exact binary valuation of a nonzero integer."""
    check(n, 'n')
    return (n & -n).bit_length() - 1


def vp(n: int, p: int) -> int:
    """Return the exact valuation of a positive integer at the given prime."""
    check(n > 0, 'Prime valuation has a positive input')
    out = 0
    while n % p == 0:
        out += 1
        n //= p
    return out


def decode(S: int, Q: int, u: int, N: int, h: int) -> list[int] | None:
    """Decode the unique numerator word, rejecting every floor violation."""
    word = []
    for v in range(u, 1, -1):
        r = S - Q ** (v - 1)
        if r <= 0:
            return None
        k = v2(r)
        if k < h or N - k < (v - 1) * h:
            return None
        word.append(k)
        S = r >> k
        N -= k
    return [*word, N] if S == 1 and h <= N else None


out = {}
param_count = 0
for a in range(3, 65537, 2):
    E = v2(a * a - 1)
    H = 1 << E
    check(E >= 3, 'E >= 3')
    eps = 1 if (a - 1) % (H // 2) == 0 else -1
    r = (a - eps) // (H // 2)
    check(r > 0 and r % 2 == 1, 'r > 0 and r % 2 == 1')
    check(a == H * r // 2 + eps, 'a == H * r // 2 + eps')
    check(a * a >= H * H * r * r // 16, 'a * a >= H * H * r * r // 16')
    check(v2(a * a + 1) == 1, 'v2(a * a + 1) == 1')
    for q in (3, 5):
        if a % q == 0:
            check(r % q, 'r % q')
            check(
                vp((1 << E - 1) * r + eps, q) == vp(a, q),
                'vp((1 << E - 1) * r + eps, q) == vp(a, q)',
            )
    param_count += 1
out['square_parameter_checks'] = param_count


def roots(c: int, s: int, E: int) -> list[int]:
    """Enumerate all odd quadratic roots by complete binary lifting."""
    rr = [1]
    H = 2
    for _ in range(1, E):
        HH = 2 * H
        rr = [b for a in rr for b in (a, a + H) if (c * b * b - s) % HH == 0]
        H = HH
    return rr


root_checks = 0
for c in range(1, 64, 2):
    for s in (-1, 1):
        for E in range(1, 11):
            H = 1 << E
            rr = roots(c, s, E)
            brute = [a for a in range(1, H, 2) if (c * a * a - s) % H == 0]
            check(sorted(rr) == brute, 'sorted(rr) == brute')
            exact = [a for a in rr if (c * a * a - s) % (2 * H) == H]
            if E >= 3:
                check(
                    len(exact) == (2 if (c - s) % 8 == 0 else 0),
                    'len(exact) == (2 if (c - s) % 8 == 0 else 0)',
                )
            root_checks += 1
out['complete_root_checks'] = root_checks
check(
    144 * 124 * 29**2 == 15016896 < 2**24, '144 * 124 * 29 ** 2 == 15016896 < 2 ** 24'
)
check(8640 < 2**14, '8640 < 2 ** 14')
check(Fraction(24 * 7, 10) < 17, 'Fraction(24 * 7, 10) < 17')
check(24**2 > 540, '24 ** 2 > 540')
check(41**2 > 1620, '41 ** 2 > 1620')
check(
    Fraction(7, 5 + 7 * 16) + Fraction(2, 16 + 12) < 1,
    'Fraction(7, 5 + 7 * 16) + Fraction(2, 16 + 12) < 1',
)
check(82**4 * 41 * 9 * 1024**35 < 3**1024, '82 ** 4 * 41 * 9 * 1024 ** 35 < 3 ** 1024')
check(Fraction(1024, 1024 - 35) < 3, 'Fraction(1024, 1024 - 35) < 3')
out['tail_anchors'] = {
    'square_total_depth_bound': 2**24,
    'square_depth_cutoff_using_half_period': 256,
    'comparison_rhs': 144 * 124 * 29**2,
    'root_height_constant_positive': 24,
    'root_height_constant_both_three_signs': 41,
}


def try_kernel(row: dict[str, int], c: int) -> list[dict[str, object]]:
    """Check every root class against the exact interval, bank and decoder."""
    q, s, d, h, u, N, E = [row[key] for key in ('q', 's', 'd', 'h', 'u', 'N', 'E')]
    Q, A, H, Y, X = (q**d, 1 << h, 1 << E, q ** (d * u), 1 << N)
    k, B = (d * u, Q - A)
    check(vp(c, q) <= 1, 'vp(c, q) <= 1')
    j = max(0, (k - vp(c, q) + 1) // 2)
    base = q**j
    check(c * base * base % Y == 0, 'c * base * base % Y == 0')
    Znum = (H - 1) * Q ** (u - 1) * (Q + A * H)
    Zden = abs(X * X - Y * Y)
    check(
        Znum < H * H * Zden,
        'Retained interval excludes every nonminimal q-divisible lift',
    )
    rr = roots(c, s, E)
    rr = [a for a in rr if (c * a * a - s) % (2 * H) == H]
    inverse = pow(base, -1, H)
    answers = []
    for ar in rr:
        b = ar * inverse % H
        check(b > 0 and b % 2 == 1, 'b > 0 and b % 2 == 1')
        a = base * b
        z = c * a * a // Y
        check(z % 2 == 1 and Y * z == c * a * a, 'z % 2 == 1 and Y * z == c * a * a')
        check((Y * z - s) % (2 * H) == H, '(Y * z - s) % (2 * H) == H')
        interval = z * Zden <= Znum
        bank = (A**u * z - s) % B == 0
        word = None
        if interval and bank:
            m, n = ((A**u * z - s) // B, (Y * z - s) // (B * H))
            cc = s * (m - n)
            check(m > 0 and n > 0 and (cc >= 0), 'm > 0 and n > 0 and (cc >= 0)')
            P = (Y - A**u) // B
            word = decode(P + cc * (X + Y), Q, u, N, h)
            if word:
                val = n
                for kk in word:
                    num = Q * val + s
                    check(v2(num) == kk, 'v2(num) == kk')
                    val = num >> kk
                    check(
                        val > 0 and gcd(val, 2 * q) == 1,
                        'val > 0 and gcd(val, 2 * q) == 1',
                    )
                check(val == m, 'val == m')
        if interval:
            R = Fraction(X, Y)
            rhs = Fraction(H - 1, H * H) * (1 + Fraction(A * H, Q)) / abs(R * R - 1)
            check(
                Fraction(c * a * a, H * H) <= rhs, 'Fraction(c * a * a, H * H) <= rhs'
            )
        answers.append(
            {
                'c': c,
                'interval': interval,
                'bank': bank,
                'word': word,
                'a': a if a.bit_length() < 200 else None,
                'z': z if z.bit_length() < 200 else None,
                'a_bits': a.bit_length(),
                'z_bits': z.bit_length(),
            }
        )
    return answers


source = json.loads(
    (
        Path(__file__).resolve().parents[1] / 'assets' / 'arithmetic_clocks.json'
    ).read_text()
)
height_checks = 0
for row in source['cases']:
    if row['q'] != 3:
        continue
    q, s, d, h, u, N, E = [row[key] for key in ('q', 's', 'd', 'h', 'u', 'N', 'E')]
    k, Q, A, H, X, Y = (d * u, 3**d, 1 << h, 1 << E, 1 << N, 3 ** (d * u))
    Znum = (H - 1) * Q ** (u - 1) * (Q + A * H)
    Zden = abs(X * X - Y * Y)
    check(H < Y, 'H < Y')
    sep_constant = 540 if s == 1 else 1080
    check(
        abs(X - Y) * sep_constant * k**14 > Y, 'abs(X - Y) * sep_constant * k ** 14 > Y'
    )
    check(
        Y * Znum < 1620 * k**14 * H * H * Zden,
        'Y * Znum < 1620 * k ** 14 * H * H * Zden',
    )
    if s == 1:
        check(
            Y * Znum < 540 * k**14 * H * H * Zden,
            'Y * Znum < 540 * k ** 14 * H * H * Zden',
        )
    height_checks += 1
out['signed_clock_and_height_checks'] = height_checks
free_checks = 0
for row in source['cases']:
    q, s, d, h, u, E = [row[key] for key in ('q', 's', 'd', 'h', 'u', 'E')]
    k, Y, A, H, B = (d * u, q ** (d * u), 1 << h, 1 << E, q**d - (1 << h))
    z = (s + H) * pow(Y, -1, 2 * H) % (2 * H)
    if B > 1:
        zb = s * pow(A**u, -1, B) % B
        z += 2 * H * ((zb - z) * pow(2 * H, -1, B) % B)
    a, c = (q ** (k // 2), q ** (k % 2) * z)
    check(c * a * a == Y * z, 'c * a * a == Y * z')
    check((c * a * a - s) % (2 * H) == H, '(c * a * a - s) % (2 * H) == H')
    check((A**u * z - s) % B == 0, '(A ** u * z - s) % B == 0')
    free_checks += 1
out['free_kernel_reparametrization_checks'] = free_checks
kernels = (1, 3, 5, 7, 11, 13, 17, 23, 31, 33, 41, 47, 55, 65, 73, 79, 89, 97)
rows = [r for r in source['cases'] if r['E'] <= 1024]
all_cases = []
for row in rows:
    for c in kernels:
        branches = try_kernel(row, c)
        all_cases.append(
            dict(
                **{key: row[key] for key in ('q', 's', 'd', 'h', 'u', 'N', 'E')},
                c=c,
                branches=branches,
            )
        )
out['finite_scope'] = {
    'clock_source': 'assets/arithmetic_clocks.json cases',
    'clock_filter': 'E<=1024',
    'clock_count': len(rows),
    'kernels': kernels,
    'rule': 'all exact root classes, least positive q-divisible lift in each; larger lifts only increase z',
}
out['summary'] = {}
for q, s in ((3, 1), (3, -1), (5, 1)):
    cases = [c for c in all_cases if (c['q'], c['s']) == (q, s)]
    intervals = [
        {**{key: c[key] for key in ('q', 's', 'd', 'h', 'u', 'N', 'E')}, **b}
        for c in cases
        for b in c['branches']
        if b['interval']
    ]
    out['summary'][f'{q},{s}'] = {
        'clocks': len({(c['d'], c['h'], c['u'], c['N']) for c in cases}),
        'kernel_cases': len(cases),
        'branches': sum(len(c['branches']) for c in cases),
        'interval_passes': intervals,
        'all_arithmetic_pass': sum(b['bank'] for b in intervals),
        'decoder_pass': sum(b['word'] is not None for b in intervals),
    }
out['cases'] = all_cases
check(
    param_count == 32767 and root_checks == 640,
    'Complete parameter and small-root domains',
)
check(
    height_checks == 273 and free_checks == 321,
    'All declared signed heights and free-kernel inputs',
)
check(
    len(rows) == 112 and len(all_cases) == 2016,
    'Complete retained clock/kernel product',
)
check(
    sum(row['branches'] for row in out['summary'].values()) == 1634,
    'All exact root branches accounted for',
)
check(
    sum(row['decoder_pass'] for row in out['summary'].values()) == 6,
    'Exactly six retained controls decode',
)
(Path(__file__).resolve().parents[1] / 'output' / 'norm_repairs.json').write_text(
    json.dumps(out, indent=2) + '\n'
)
print(json.dumps({key: val for key, val in out.items() if key != 'cases'}, indent=2))
