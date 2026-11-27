"""First test of a source-sensitive two-defect valuation repair.

Uses 96 prescribed binary cylinders, not a whole-source census. Each
fixture keeps the original least positive source, replays every guard,
computes the complete constant-tail stopping valuation, and tests the
candidate no-unit-budget conclusion on all its shorter prefixes. A pass
does not establish that conclusion beyond these fixtures.
"""
import json
from fractions import Fraction
from pathlib import Path

def valuation2(x):
    if not x != 0:
        raise ValueError('exact arithmetic obligation failed')
    return (abs(x) & -abs(x)).bit_length() - 1

def run():
    rows = []
    for a in (0, 1, 4, 12):
        for gap in (1, 2, 7, 16):
            b = a + gap
            for tail in (0, 1, 8):
                N = b + 1 + tail
                M = 8 ** N
                c = -(8 ** a * pow(9, -a - 1, M) + 8 ** b * pow(9, -b - 1, M)) % M
                for minority in (1, 0):
                    source = (c if minority else (-1 - c) % M) or M
                    state = source if minority else source + 1
                    if not state % 8 ** a == 0:
                        raise ValueError('exact arithmetic obligation failed')
                    u = state // 8 ** a
                    sign = 1 if minority else -1
                    P = 9 ** (b + 1) * u + sign * (9 ** (b - a) + 8 ** (b - a))
                    if not P > 0:
                        raise ValueError('exact arithmetic obligation failed')
                    V = valuation2(P)
                    limit = a + V // 3
                    if not limit >= N:
                        raise ValueError('exact arithmetic obligation failed')
                    g = source
                    for j in range(limit):
                        e = minority if j in (a, b) else 1 - minority
                        if not g % 8 == (7 if e else 0):
                            raise ValueError((source, a, b, j))
                        g = (9 * g + e) // 8
                    if not (g if minority else g + 1) % 8 != 0:
                        raise ValueError('exact arithmetic obligation failed')
                    best = Fraction(0)
                    best_m = None
                    for m in range(1, (limit - 1) // 2 + 1):
                        n = m + 1
                        B = Fraction(8 ** (m + n), (9 ** n - 8 ** n) * (source + 1) + 2 * n * 8 ** n)
                        if B > best:
                            best, best_m = (B, m)
                    if not best < 1:
                        raise ValueError((source, a, b, best_m, best))
                    rows.append({'a': a, 'b': b, 'minority': minority, 'requested_tail': tail, 'g_0': str(source), 'u': str(u), 'P': str(P), 'valuation2': V, 'max_constant_tail_prefix': limit, 'largest_B': str(best), 'best_m': best_m})
    result = {'scope': '96 specified two-minority cylinders, both symbols; no universal conclusion', 'rows': rows, 'maximum_B': str(max((Fraction(row['largest_B']) for row in rows)))}
if __name__ == '__main__':
    run()
