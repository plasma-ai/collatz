"""Exact ternary boundary guards and complete native original prices."""
import importlib.util
import json
import math
import sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path

import flint
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT / 'wiki/research/models_computation/source_arithmetic_tools/logarithms/evidence/util'))
import centered
import fixtures

P, Q, R = 243, 128, 115
LAM = F(P, Q)


def need(ok, message):
    if not ok:
        raise ValueError(message)


def rank3(rows, pivots=False):
    if not rows:
        return [] if pivots else 0
    a = [[x % 3 for x in row] for row in rows]
    r, columns = 0, []
    for j in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inv = pow(a[r][j], -1, 3)
        a[r] = [(x * inv) % 3 for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][j]:
                scale = a[i][j]
                a[i] = [(x - scale * y) % 3 for x, y in zip(a[i], a[r])]
        r += 1
        columns.append(j)
        if r == len(a):
            break
    return columns if pivots else r


def recurrence_exists(h, order):
    if len(h) <= order:
        return True
    if order == 0:
        return all(x % 3 == 0 for x in h)
    rows = [h[r:r + order] for r in range(len(h) - order)]
    augmented = [row + [h[r + order]] for r, row in enumerate(rows)]
    return rank3(rows) == rank3(augmented)


def check_jump(h, length, j):
    need(recurrence_exists(h[:length - 1], j), 'preceding prefix fits order J')
    need(not recurrence_exists(h[:length], j), 'new prefix does not fit order J')
    need(recurrence_exists(h[:length], j + 1), 'new prefix fits order J+1')


def cofactor_row(aug):
    c = len(aug) - 1
    columns = rank3(aug, pivots=True)
    need(len(columns) == c + 1, 'full finite-field rank')
    b = flint.fmpz_mat([[row[j] for j in columns] for row in aug])
    det = int(b.det())
    need(det % 3 != 0, 'chosen determinant is a ternary unit')
    inv = b.inv()
    cof = [inv[j, 0] * det for j in range(c + 1)]
    need(all(x.denominator == 1 for x in cof), 'integral cofactors')
    cof = [int(x) for x in cof]
    g = math.gcd(*cof)
    need(g > 0 and g % 3 != 0, 'full content is a ternary unit')
    w = [0] * len(aug[0])
    for j, x in zip(columns, cof):
        w[j] = x // g
    need(all(sum(x * y for x, y in zip(w, row)) == 0 for row in aug[1:]), 'exact integral annihilation')
    delta = sum(x * y for x, y in zip(w, aug[0]))
    need(delta % 3 != 0, 'primitive boundary residue')
    need(max(map(abs, w)) ** 2 * 2 ** (2 * (c - 1)) <= c ** c, 'primitive Hadamard coefficient ceiling')
    return w


def small_profiles():
    count = 0
    for j in range(1, 5):
        for tail in product((-1, 1), repeat=2 * j + 1):
            h = [1] + list(tail)
            jumps = [n for n in range(1, 2 * j + 2)
                     if recurrence_exists(h[:n - 1], j)
                     and not recurrence_exists(h[:n], j)
                     and recurrence_exists(h[:n], j + 1)]
            if not jumps:
                continue
            for c in range(1, j + 1):
                width = 2 * j + 2 - c
                aug = [h[r:r + width] for r in range(c + 1)]
                need(rank3(aug) == c + 1, 'every small augmented rank')
                cofactor_row(aug)
                count += 1
    return count


def native_row(case, row):
    h, j, length = case['h'], case['J'], case['jump_length']
    check_jump(h, length, j)
    c, width, w = row['c'], row['N'], row['W']
    need(width == 2 * j + 2 - c and len(w) == width, 'complete jump window')
    aug = [h[r:r + width] for r in range(c + 1)]
    need(rank3(aug) == c + 1, 'augmented rank modulo three')
    need(all(sum(x * y for x, y in zip(w, a)) == 0 for a in aug[1:]), 'retained row constraints')
    delta = sum(x * y for x, y in zip(w, aug[0]))
    need(delta % 3 != 0 and sum(w) % 2 == 0 and delta % 2 == 0, 'boundary and parity guards')
    word = [(x + 1) // 2 for x in h]
    y0 = int(case['source_y0'])
    bs = [2 * y + 1 for y in centered.native_chain(y0, word)]
    paid = centered.check_row([0] + w, word, c, y0)
    before = sum(w[i] * bs[i] for i in range(width)) // 2
    value = paid['value']
    need(Q * value == P * before + R * (delta // 2), 'preceding endpoint identity')
    need(value % 3 == delta % 3 != 0, 'nonzero source value modulo three')
    need(paid['height'] <= 64 ** c, 'finite row height comparison')


def hval(cs):
    acc, power = 0, 1
    for x in reversed(cs):
        acc = Q * acc + x * power
        power *= P
    return acc


def valuation(x, prime):
    need(x != 0, 'valuation is not taken at zero')
    out = 0
    while x % prime == 0:
        x //= prime
        out += 1
    return out


def pade_guard(case):
    h, u, v = case['h'], case['P0'], case['P1']
    ell, n, height = len(v) - 1, case['contact'], case['H']
    need(len(u) == len(v) and max(map(abs, u + v)) <= height, 'complete coefficient bound')
    need(all((u[k] if k <= ell else 0) + sum(v[r] * h[k - r] for r in range(min(k, ell) + 1)) == 0 for k in range(n)), 'finite Pade contact')
    up, vp = hval(u), hval(v)
    aa, cc = -P * vp, R * up
    t0 = int(case['source_t0'])
    t = t0
    for sign in h[:n]:
        num = P * t - (17 - sign) // 2
        need(num % Q == 0, 'native Pade endpoint integrality')
        t = num // Q
        need(t > 0, 'positive actual endpoint')
    b0 = 230 * t0 - 17
    value = aa * b0 + cc
    need(value % Q ** n == 0, 'complete binary Pade conductor')
    ceiling = 757 * height * (b0 + 1) * P ** ell
    need(abs(value) <= ceiling, 'complete real magnitude without a real-root guard')
    original = 36 * t0 - 5
    ap, bp = 115 * aa, 269 * aa + 18 * cc
    g = math.gcd(ap, bp)
    ev = (ap // g) * original + bp // g
    need(g * ev == 18 * value, 'full original content and denominator')
    guard = u[-1] != 0 and valuation(u[-1], 3) < 5
    if case['kind'] == 'noninteger_real_root':
        need(F(-cc, aa) == F(4541960489, 8799273) > 516, 'exact positive real root')
        need(guard and value != 0 and valuation(value, 3) == valuation(u[-1], 3), 'ternary guard is useful')
        need(valuation(ev, 2) >= 7 * n + 1 - valuation(g, 2), 'primitive binary conductor')
        need(abs(ev) <= 18 * ceiling // g, 'primitive magnitude')
    else:
        need(case['kind'] == 'ordinary_positive_zero' and value == 0 and not guard, 'positive zero is refused')
        need(F(vp, P ** ell) == F(115, P ** 13), 'nonzero tiny real denominator does not suffice')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    count = small_profiles()
    check.check(f'{count} small jump windows: exact ranks and primitive cofactor guards', count > 0)
    cases = json.loads((HERE / 'assets/rows.json').read_text())
    total = 0
    for case in cases:
        for row in case['rows']:
            native_row(case, row)
            total += 1
    check.check('eighteen full native boundary rows at nine fixed finite originals', total == 18 and len(cases) == 9)
    for case in json.loads((HERE / 'assets/pade.json').read_text()):
        pade_guard(case)
        check.check(case['kind'], True)
    path = ROOT / 'wiki/theory/models_computation/L11235_bounded_prefix_thue_tower_exclusion/evidence/main.py'
    spec = importlib.util.spec_from_file_location('tower_evidence', path)
    need(spec is not None and spec.loader is not None, 'retained tower evidence module')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    thin = module.thin_fixture()
    check.check('K=16 complete block transport and ternary guard at actual degree 959', thin['actual_degree'] == 959 and thin['top_numerator'] == -52)
    fixtures.main()
    check.check('complete retained positive-zero and cycle controls', True)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
