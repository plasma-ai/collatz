"""Exact first-defect kernel construction, including nonunit defects.

Each finite fixture has its own prescribed positive integer source, replayed
without changing representatives. Tests full kernel rank, signed triangular
completion, the explicit height bound, and source affordability separately.
"""
import json
import random
from fractions import Fraction
from math import gcd
from pathlib import Path
from flint import fmpz_mat

def need(condition, label):
    if not condition:
        raise AssertionError(label)

def source_and_path(e):
    N = len(e)
    M = 8 ** N
    deposit = sum((v * 8 ** j * 9 ** (N - j - 1) for j, v in enumerate(e)))
    g = -deposit * pow(9 ** N, -1, M) % M or M
    states = [g]
    for v in e:
        need(g % 8 == (7 if v else 0), 'original-source native guard')
        g = (9 * g + v) // 8
        states.append(g)
    return states

def first_defect(label, e, c, m):
    p = len(c) - 1
    n = p + m
    N = m + n
    need(len(e) == N and c[-1] != 0, 'window and nonzero leading coefficient')
    Q = fmpz_mat([[e[i + j + 1] - e[i + j] for j in range(n)] for i in range(m)])
    z = [sum((c[k] * (e[i + k + 1] - e[i + k]) for k in range(p + 1))) for i in range(2 * m - 1)]
    need(all((v == 0 for v in z[:m - 1])) and z[m - 1] != 0, 'first defect')
    d = z[m - 1]
    D = abs(d)
    C = fmpz_mat([[c[i - j] if 0 <= i - j <= p else 0 for j in range(m)] for i in range(n)])
    E = fmpz_mat([[int(i == j) for j in range(p)] for i in range(n)])
    V = fmpz_mat([[int(E[i, j]) for j in range(p)] + [int(C[i, j]) for j in range(m)] for i in range(n)])
    need(abs(int(V.det())) == abs(c[-1]) ** m, 'exact coordinate determinant')
    U = Q * C
    need(U == fmpz_mat([[z[i + j] for j in range(m)] for i in range(m)]), 'Hankel defect matrix')
    determinant = int(U.det())
    need(abs(determinant) == D ** m, 'exact triangular determinant')
    rational_solution = U.inv() * (Q * E)
    W = fmpz_mat([[int(determinant * rational_solution[i, j]) for j in range(p)] for i in range(m)])
    need(U * W == determinant * Q * E, 'adjugate image')
    K = determinant * E - C * W
    need(Q * K == fmpz_mat(m, p), 'kernel membership')
    need(K.rank() == p and Q.rank() == m, 'complete family')
    L = sum((abs(v) for v in c))
    boundary = [-c[0]] + [c[i - 1] - c[i] for i in range(1, p + 1)] + [c[p]]
    M = sum((abs(v) for v in boundary)) // 2
    need(sum(boundary) == 0 and all((abs(v) <= M for v in z)), 'binary variation bound')
    height = max((abs(int(K[i, j])) for i in range(n) for j in range(p)))
    bound = D ** m + L * (D + M) ** (m - 1)
    need(height <= bound, 'explicit completion height')
    primitive = [[int(K[i, j]) for i in range(n)] for j in range(p)]
    contents = [gcd(*row) for row in primitive]
    primitive = [[v // contents[j] for v in row] for j, row in enumerate(primitive)]
    primitive_height = max((abs(v) for row in primitive for v in row))
    Hnf, T = Q.transpose().hnf(transform=True)
    need(Hnf == T * Q.transpose() and abs(int(T.det())) == 1, 'exact saturated-kernel transformation')
    zero_rows = [i for i in range(n) if all((Hnf[i, j] == 0 for j in range(m)))]
    need(len(zero_rows) == p, 'saturated-kernel dimension')
    saturated = fmpz_mat([[int(T[i, j]) for j in range(n)] for i in zero_rows]).lll()
    need(saturated.rank() == p and Q * saturated.transpose() == fmpz_mat(m, p), 'reduced saturated family remains complete')
    saturated_height = max((abs(int(saturated[i, j])) for i in range(p) for j in range(n)))
    gs = source_and_path(e)
    f = [gs[j + 1] - gs[j] for j in range(n)]
    entrances = [sum((int(K[i, j]) * f[i] for i in range(n))) for j in range(p)]
    need(all((v % 8 ** m == 0 for v in entrances)), 'original-source divisibility')
    B = Fraction(8 ** (m + n), (9 ** n - 8 ** n) * (gs[0] + 1) + 2 * n * 8 ** n)
    need(B < 1, 'finite fixture must not be mistaken for affordable source')
    h = [sum((c[k] * (gs[i + k + 1] - gs[i + k]) for k in range(p + 1))) for i in range(m + 1)]
    need(all((8 * h[i + 1] == 9 * h[i] + z[i] for i in range(m))), 'native signed-filter recurrence through first defect')
    need(h[0] % 8 ** (m - 1) == 0, "shorter filter's original-source divisibility")
    need(h[0] != 0 or d % 8 == 0, 'zero entrance forces defect divisible by 8')
    short_B = Fraction(8 ** (m + p), (9 ** (p + 1) - 8 ** (p + 1)) * (gs[0] + 1) + 2 * (p + 1) * 8 ** (p + 1))
    need(B < 8 * short_B, 'strict budget comparison')
    if m >= 4:
        need(bound >= B, 'coarse first-defect bill is never affordable for m>=4')
    return {'label': label, 'word': ''.join(map(str, e)), 'filter': c, 'm': m, 'n': n, 'first_defect': d, 'L': L, 'M': M, 'rank': m, 'kernel_dimension': p, 'height': str(height), 'leading_coefficient': c[-1], 'height_bound': str(bound), 'column_contents': contents, 'primitive_height': primitive_height, 'saturated_height': saturated_height, 'short_B': str(short_B), 'original_signed_entrance': str(h[0]), 'g_0': str(gs[0]), 'endpoint': str(gs[-1]), 'B': str(B), 'all_entrances_zero': not any(entrances), 'kernel': [[int(K[i, j]) for i in range(n)] for j in range(p)]}

def fixed_root_exit(source, word, c):
    """Reject both exits at the unchanged root, before any CRT re-lift."""
    e = list(map(int, word))
    states = [Fraction(source)]
    for digit in e:
        g = states[-1]
        need((9 * g.numerator + digit * g.denominator) % 8 == 0, 'fixed-root dyadic guard')
        states.append((9 * g + digit) / 8)
    p = len(c) - 1
    m = len(e) - p
    h = [sum((c[k] * (states[i + k + 1] - states[i + k]) for k in range(p + 1))) for i in range(m)]
    need(all((v == 0 for v in h)), 'fixed-root signed entrance and zero propagation')
    rejected = []
    for digit in (0, 1):
        tape = e + [digit]
        d = sum((c[k] * (tape[m + k] - tape[m + k - 1]) for k in range(p + 1)))
        g = states[-1]
        need((9 * g.numerator + digit * g.denominator) % 8 != 0, 'neither binary exit preserves the fixed root')
        need(d != 0 and abs(d) < 8, 'small first defect')
        rejected.append({'digit': digit, 'defect': d})
    return {'source': str(source), 'word': word, 'filter': c, 'fixed_root_rejected_exits': rejected}

def run():
    rng = random.Random(11880)
    rows = []
    for period in (7, 11, 19, 31):
        m = period - 1
        residues = {i * i % period for i in range(1, period)}
        base = [int(i % period in residues) for i in range(3 * m)]
        e = base[:2 * m] + [1 - base[2 * m]] + [rng.randrange(2) for _ in range(m - 1)]
        rows.append(first_defect(f'QR{period}_first_flip', e, [1] * period, m))
    for digit in (0, 1):
        e = [int(v) for v in '0110'] + [digit, 0]
        rows.append(first_defect(f'integer_root56_formal_exit_{digit}', e, [1, -2, 1], 2))
    for digit in (0, 1):
        e = [int(v) for v in '101110110101001'] + [digit] + [rng.randrange(2) for _ in range(9)]
        rows.append(first_defect(f'rational_root6487_433_exit_{digit}', e, [1, 1, 1, 0, -1, -1], 10))
    for m in (4, 8, 12):
        e = [0] * (2 * m) + [1] + [0] * (m - 1)
        rows.append(first_defect(f'native_factor_defect8_m{m}', e, [-9] + [-1] * (m - 1) + [8], m))
    roots = [fixed_root_exit(Fraction(56), '0110', [1, -2, 1]), fixed_root_exit(Fraction(6487, 433), '101110110101001', [1, 1, 1, 0, -1, -1])]
    result = {'scope': '11 constructive first-defect certificates, including 3 native defect-8 saturation controls, and 2 unchanged-root exit checks; no universal source coverage', 'fixtures': rows, 'fixed_roots': roots}
if __name__ == '__main__':
    run()
