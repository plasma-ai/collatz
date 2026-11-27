"""Exact tests on 321 retained clock inputs and 115 generated short-relation domains."""

from __future__ import annotations

import json
from math import gcd, lcm, log2
from pathlib import Path

from checks import check


def decode(S: int, Q: int, u: int, N: int, h: int) -> list[int] | None:
    """Decode the unique numerator word, rejecting every floor violation."""
    word = []
    for v in range(u, 1, -1):
        r = S - Q ** (v - 1)
        if r <= 0:
            return None
        k = (r & -r).bit_length() - 1
        if k < h or N - k < (v - 1) * h:
            return None
        word.append(k)
        S = r >> k
        N -= k
    if S != 1 or h > N:
        return None
    return [*word, N]


root = Path(__file__).resolve().parents[1]
source = json.loads((root / 'assets' / 'arithmetic_clocks.json').read_text())
check(len(source['cases']) == 321, 'All 321 declared clock inputs are present')
check(
    len({tuple(row.values()) for row in source['cases']}) == 321,
    'Clock inputs are distinct',
)
out = {'cases': []}
for row in source['cases']:
    q, s, d, h, u, N, E = [row[key] for key in ('q', 's', 'd', 'h', 'u', 'N', 'E')]
    check(
        q in (3, 5) and s in (-1, 1) and ((q, s) != (5, -1)),
        'q in (3, 5) and s in (-1, 1) and ((q, s) != (5, -1))',
    )
    check(
        1 <= d <= 16 and 1 <= h <= 4 and (1 <= d * u <= 100000),
        '1 <= d <= 16 and 1 <= h <= 4 and (1 <= d * u <= 100000)',
    )
    Q, A, Y, X = (q**d, 1 << h, q ** (d * u), 1 << N)
    check(
        Y < X <= (Q + 1) ** u if s == 1 else (Q - 1) ** u <= X < Y,
        'Y < X <= (Q + 1) ** u if s == 1 else (Q - 1) ** u <= X < Y',
    )
    check(
        N - h * u == E and Q > A and (E >= 1), 'E == N - h * u and Q > A and (E >= 1)'
    )
    H, B = (1 << E, Q - A)
    z = s * pow(Y, -1, H) % H
    zn = (H - 1) * Q ** (u - 1) * (Q + A * H)
    zd = abs(X * X - Y * Y)
    interval = z * zd <= zn
    next_bit = (Y * z - s) % (2 * H) == H
    bank = (A**u * z - s) % B == 0
    full = None
    if interval and next_bit and bank:
        m, n = ((A**u * z - s) // B, (Y * z - s) // (B * H))
        c = s * (m - n)
        P = (Y - A**u) // B
        full = decode(P + c * (X + Y), Q, u, N, h)
        if full is not None:
            check(m > 0 and n > 0 and (c >= 0), 'm > 0 and n > 0 and (c >= 0)')
            value = n
            for kk in full:
                numerator = Q * value + s
                check(numerator > 0, 'numerator > 0')
                check(
                    (numerator & -numerator).bit_length() - 1 == kk,
                    '(numerator & -numerator).bit_length() - 1 == kk',
                )
                value = numerator >> kk
                check(
                    value > 0 and gcd(value, 2 * q) == 1,
                    'value > 0 and gcd(value, 2 * q) == 1',
                )
            check(value == m, 'value == m')
    out['cases'].append(
        dict(
            **row,
            interval=interval,
            next_bit=next_bit,
            bank=bank,
            decoder_pass=full is not None,
            log2_inverse_fraction=round(log2(z) - E, 6),
            log2_interval_fraction=round(log2(zn) - log2(zd) - E, 6),
            word=full if full is not None and len(full) < 30 else None,
        )
    )
out['convergent_summary'] = {}
for q, s in ((3, 1), (3, -1), (5, 1)):
    rows = [r for r in out['cases'] if (r['q'], r['s']) == (q, s)]
    out['convergent_summary'][f'{q},{s}'] = {
        'candidates': len(rows),
        'depths': sorted({r['d'] for r in rows}),
        'interval_pass': sum(r['interval'] for r in rows),
        'all_arithmetic_pass': sum(
            r['interval'] and r['next_bit'] and r['bank'] for r in rows
        ),
        'decoder_pass': sum(r['decoder_pass'] for r in rows),
        'interval_passes': [r for r in rows if r['interval']],
        'smallest_excess_log2': min(
            (
                r['log2_inverse_fraction'] - r['log2_interval_fraction']
                for r in rows
                if r['d'] >= 2
            ),
            default=None,
        ),
    }
factor_rows = []
for key, expected in {
    '3,1': (229, 1, 1, 1),
    '3,-1': (44, 4, 3, 3),
    '5,1': (48, 2, 2, 2),
}.items():
    summary = out['convergent_summary'][key]
    actual = tuple(
        summary[field]
        for field in (
            'candidates',
            'interval_pass',
            'all_arithmetic_pass',
            'decoder_pass',
        )
    )
    check(actual == expected, f'Exact retained clock outcomes for {key}')
for q, s in ((3, 1), (3, -1), (5, 1)):
    for d in range(2, 7):
        Q = q**d
        accepted = 0
        for t in range(2, 257):
            Y = Q**t
            N = Y.bit_length() if s == 1 else Y.bit_length() - 1
            X = 1 << N
            if not (Y < X <= (Q + 1) ** t if s == 1 else (Q - 1) ** t <= X < Y):
                continue
            delta = abs(X - Y)
            covered = 1
            large = []
            for k in range(1, t):
                Yk = Q**k
                for lam in (Yk.bit_length() - 1, Yk.bit_length()):
                    relation = abs((1 << lam) - Yk)
                    g = gcd(delta, relation)
                    det = abs(N * k - lam * t)
                    if det:
                        check(pow(2, det, g) == 1 % g, 'pow(2, det, g) == 1 % g')
                    covered = lcm(covered, g)
                    if g > 1:
                        large.append((k, lam, g.bit_length(), det))
            check(delta % covered == 0, 'delta % covered == 0')
            G = gcd(N, d * t)
            phi = abs((1 << N // G) - q ** (d * t // G))
            pc = gcd(covered, phi)
            factor_rows.append(
                {
                    'q': q,
                    's': s,
                    'd': d,
                    't': t,
                    'N': N,
                    'G': G,
                    'log2_delta': round(log2(delta), 6),
                    'covered_fraction_log': round(log2(covered) / log2(delta), 6),
                    'phi_fraction_log': round(log2(pc) / log2(phi), 6)
                    if phi > 1
                    else None,
                    'full_cover': covered == delta,
                    'nontrivial_short_relations': len(large),
                }
            )
            accepted += 1
            if accepted == 8:
                break
out['factor_cases'] = factor_rows
check(len(factor_rows) == 115, 'Complete declared short-relation clock domain')
check(
    not any(row['full_cover'] for row in factor_rows),
    'No full denominator covered in this finite domain',
)
vals = sorted(r['covered_fraction_log'] for r in factor_rows)
out['factor_summary'] = {
    'cases': len(vals),
    'full_cover': sum(r['full_cover'] for r in factor_rows),
    'min': vals[0],
    'median': vals[len(vals) // 2],
    'max': vals[-1],
    'max_cases': sorted(
        factor_rows, key=lambda r: r['covered_fraction_log'], reverse=True
    )[:5],
}
(root / 'output' / 'arithmetic_clocks.json').write_text(
    json.dumps(out, indent=2) + '\n'
)
print(
    json.dumps(
        {k: v for k, v in out.items() if k not in ('cases', 'factor_cases')}, indent=2
    )
)
