"""Rebuild slow-ramp escape-repair tests and exact packet identities.

No finite experiment supplies a cofinal size or escape conclusion.
All dependencies are retained exact code and python-flint.
"""

import importlib.util
from fractions import Fraction
from math import gcd, lcm
from pathlib import Path

from flint import fmpq, fmpq_mat, fmpz_mat

from tools import Checker, evidence_parser


SOURCE = (Path(__file__).resolve().parents[6]
          / 'theory/g1_tower/L3291_mixed_grid_taylor_smith/evidence/main.py')
SPEC = importlib.util.spec_from_file_location('mixed_grid_checks', SOURCE)
if SPEC is None or SPEC.loader is None:
    raise ImportError(SOURCE)
C = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(C)


def order_three(value):
    value = abs(int(value))
    if not value:
        raise ArithmeticError('unresolved valuation of zero')
    low, high = 0, value.bit_length()
    while low+1 < high:
        middle = (low+high)//2
        if value % 3**middle:
            high = middle
        else:
            low = middle
    return low


def assignment(cost):
    """Integral primal-dual assignment with an explicit finite sentinel."""
    n = len(cost)
    infinity = 1+(n+1)*max(max(row) for row in cost)
    u, v, matching, way = [0]*(n+1), [0]*(n+1), [0]*(n+1), [0]*(n+1)
    for i in range(1, n+1):
        matching[0], j0 = i, 0
        mins, used = [infinity]*(n+1), [False]*(n+1)
        while True:
            used[j0] = True
            i0 = matching[j0]
            delta, j1 = infinity, 0
            for j in range(1, n+1):
                if not used[j]:
                    current = cost[i0-1][j-1]-u[i0]-v[j]
                    if current < mins[j]:
                        mins[j], way[j] = current, j0
                    if mins[j] < delta:
                        delta, j1 = mins[j], j
            for j in range(n+1):
                if used[j]:
                    u[matching[j]] += delta
                    v[j] -= delta
                else:
                    mins[j] -= delta
            j0 = j1
            if matching[j0] == 0:
                break
        while True:
            j1 = way[j0]
            matching[j0] = matching[j1]
            j0 = j1
            if j0 == 0:
                break
    edges = [(matching[j]-1, j-1) for j in range(1, n+1)]
    value = sum(cost[i][j] for i, j in edges)
    if (value != -v[0] or any(u[i+1]+v[j+1] > cost[i][j]
                              for i in range(n) for j in range(n))):
        raise ArithmeticError('assignment primal-dual certificate failed')
    return value, edges


def resolved_value(checker, cs, h=5):
    for power in range(8, 21):
        precision = 1 << power
        value = C.evaluate(cs, C.residue(3, 1, 1, h, precision), 1 << precision)
        if value:
            C.require(checker, 'finite nonzero value resolved', True)
            return C.vp(value)
    raise ArithmeticError('dyadic precision limit exhausted')


def rank_and_elimination(checker, n):
    rows, _, _ = C.primitive_rows(checker, 5, n)
    sentinel = 1+sum(max(abs(c).bit_length() for c in row) for row in rows)
    cost = [[order_three(c) if c else sentinel for c in row] for row in rows]
    low, edges = assignment(cost)
    determinant = int(fmpz_mat(rows).det())
    C.require(checker, 'actual coefficient determinant nonzero', determinant != 0)
    actual = order_three(determinant)
    tied = False
    for i, j in edges:
        old, cost[i][j] = cost[i][j], sentinel
        alternate, _ = assignment(cost)
        cost[i][j] = old
        if alternate == low:
            tied = True
            break
    expected = {10: (3480, 3480, False), 15: (15376, 15377, True),
                20: (45042, 45042, False)}[n]
    C.require(checker, 'exact 3-adic assignment and cancellation fixture',
              (low, actual, tied) == expected)
    print(f'n={n}: 3-adic minimum, determinant order, tie={expected}', flush=True)
    wanted = {10: {1: (2072, 2024), 5: (1750, 6695)},
              15: {1: (6322, 6313), 5: (6000, 18189)},
              20: {1: (14147, 14362), 5: (13825, 36509),
                   10: (12075, 91965)}}[n]
    basis = []
    for r, original in enumerate(rows[:max(wanted)+1]):
        cs = original[:]
        for previous in basis:
            a, b = cs[-1], previous[-1]
            cs = [b*c-a*z for c, z in zip(cs, previous)]
            C.require(checker, 'exact top coefficient elimination', cs[-1] == 0)
            cs.pop()
            content = gcd(*cs)
            C.require(checker, 'nonzero scalar primitive content', content != 0)
            cs = [c//content for c in cs]
        C.require(checker, 'exact remaining degree', len(cs) == n-r+1 and cs[-1] != 0)
        if cs[-1] < 0:
            cs = [-c for c in cs]
        basis.append(cs)
        if r in wanted:
            value, height = resolved_value(checker, cs), sum(map(abs, cs)).bit_length()
            C.require(checker, 'primitive eliminant value and height fixture',
                      (value, height) == wanted[r])
            print(f'  r={r} degree={n-r}: value={value}, height={height}, '
                  f'margin={value-height}', flush=True)


def offset_test(checker, n, start, expected):
    rows, _, _ = C.primitive_rows(checker, 5, n, start=start)
    orders = [resolved_value(checker, cs) for cs in rows]
    v = max(orders)
    matrix = fmpz_mat([[c << (v-order) for c in cs]
                       for cs, order in zip(rows, orders)])
    reduced, transform = matrix.lll(transform=True)
    C.require(checker, 'offset reduction has exact unimodular membership',
              reduced == transform*matrix and abs(int(transform.det())) == 1)
    height = max(sum(abs(int(c)) for c in row).bit_length()
                 for row in reduced.tolist())
    C.require(checker, 'formal negative-offset margin fixture', v-height == expected)
    print(f'n={n} start={start}: full-basis margin={v-height}', flush=True)


def ordinary_test(checker, n, expected):
    aa, bb = [fmpq(-3)], [fmpq(-1)]
    for j in range(1, 2*n-1):
        ratio = fmpq(3, 2)**(1+(j+4)//5)
        aa.append(aa[-1]*ratio)
        bb.append(bb[-1]*ratio-2**j)
    am = fmpq_mat([[aa[i+j] for j in range(n)] for i in range(n)])
    bm = fmpq_mat([[bb[i+j] for j in range(n)] for i in range(n)])
    determinant = am.det()
    if expected is None:
        C.require(checker, 'ordinary homogeneous singularity fixture', determinant == 0)
        print(f'ordinary n={n}: homogeneous matrix singular; no polynomial verdict')
        return
    C.require(checker, 'ordinary homogeneous matrix invertible', determinant != 0)
    polynomial = (-am.solve(bm)).charpoly()*determinant
    denominator = lcm(*(int(c.denominator) for c in polynomial))
    cs = [int(c*denominator) for c in polynomial]
    content = gcd(*cs)
    cs = [c//content for c in cs]
    margin = resolved_value(checker, cs)-sum(map(abs, cs)).bit_length()
    C.require(checker, 'ordinary-grid primitive margin fixture', margin == expected)
    print(f'ordinary n={n}: margin={margin}', flush=True)


def packet_tests(checker):
    for h in (1, 3, 5, 6):
        for m in range(2, 8):
            depths = list(range(2, m+2))
            d_total, k_total = h*sum(depths), h*sum(d+1 for d in depths)
            packets, monomials, dp, kp = [], [], 0, 0
            for d in depths:
                terms = [2**(kp+(d+1)*u)*3**(d_total-dp-d*u) for u in range(h)]
                packets.append(sum(terms))
                monomials.append(terms)
                dp += h*d
                kp += h*(d+1)
            C.require(checker, 'full packet coefficient gcd',
                      gcd(3**d_total, *packets) == 3**(m+1))
            for y in (1, 7, 19):
                end = Fraction(y)
                for d in depths:
                    for _ in range(h):
                        end = 3**d*(end+1)/2**(d+1)
                C.require(checker, 'exact composed exit identity',
                          2**k_total*end == 3**d_total*y+sum(packets))
                for t in sorted({1, m//2, m}):
                    terms = ([3**d_total*y]+packets[:m-t]
                             +[z for packet in monomials[m-t:] for z in packet])
                    C.require(checker, 'selectively split term count',
                              len(terms) == m+(h-1)*t+1)
                    C.require(checker, 'selectively split evaluated gcd is one',
                              gcd(*(z//3**(m+1) for z in terms)) == 1)
    print('packet identities: h=1,3,5,6; m=2,...,7; Y=1,7,19', flush=True)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    packet_tests(checker)
    if args.quick:
        print('QUICK: n=10 rank/elimination, one negative offset, two ordinary grids')
    for n in ((10,) if args.quick else (10, 15, 20)):
        rank_and_elimination(checker, n)
    offsets = [(10, -15, 220), (10, -10, 271), (10, -5, 311),
               (10, -20, 161), (10, -30, 4), (10, -40, -182), (15, -10, 736)]
    if args.quick:
        offsets = [(10, -30, 4)]
    for case in offsets:
        offset_test(checker, *case)
    ordinary = [(5, None), (10, 38), (15, 33), (20, -25), (25, -109)]
    for case in (ordinary[:2] if args.quick else ordinary):
        ordinary_test(checker, *case)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
