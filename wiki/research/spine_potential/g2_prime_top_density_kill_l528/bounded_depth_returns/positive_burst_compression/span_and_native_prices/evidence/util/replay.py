"""Replay exact witnesses independently of their discovery computations."""

import itertools
import json
import math
from pathlib import Path

import flint

from .common import (
    P, Y, allowance, data, det, evaluate, integral_rows, order, rank, require,
)
from .polynomial import native, record

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def read(name):
    return json.loads((ASSETS / name).read_text())


def height(r):
    return max(map(abs, r))


def check_vector(U, r, s=9):
    n, m = len(U), len(U[0])
    require(len(r) == m and r[n] % 2, 'Wrong specified odd coordinate')
    A = flint.fmpz_mat(integral_rows(U, s))
    require(A.rank() == n, 'Native matrix missing full row rank')
    require(A * flint.fmpz_mat([[x] for x in r]) == flint.fmpz_mat(n, 1),
            'Not an exact ordinary kernel vector')
    return A


def image(name):
    d = read(name)
    n, M, c, s = (d[x] for x in ('n', 'M', 'c', 'denominator'))
    bits, cutoff, cols, U = native(d['word'], n, M, c)
    require((bits, cutoff, cols, U) == (d['bits'], c, d['columns'], d['U']),
            'Wrong native word, anchor or exponents')
    check_vector(U, d['r'], s)
    L = d['declared_degree']
    scalars = []
    coefficient_bound = 0
    require(len(d['bezout']) == len(d['records']), 'Missing Bezout entry')
    for saved, b in zip(d['records'], d['bezout']):
        rec = record(U, saved['pivot'], s)
        for key in ('free', 'degree', 'scalar', 'quotient_height'):
            require(rec[key] == saved[key], f'Incorrect divided {key}')
        require(rec['f'] == P(saved['f']), 'Incorrect complete common factor')
        require(rec['degree'] <= L, 'Unpaid polynomial degree')
        # record checks EVERY coordinate of A_B adj(A_B) A_F = det(A_B) A_F.
        # Exact division then proves the entire lift, without expanding its sum.
        scalars.append(rec['scalar'])
        coefficient_bound += ((len(cols)-n) * height(d['r']) * abs(b)
                              * (2 if s == 9 else 4)**(L-rec['degree'])
                              * rec['quotient_height'])
        del rec
    g = math.gcd(*scalars)
    require(g == d['g'] > 0, 'Wrong scalar gcd')
    require(sum(b*x for b, x in zip(d['bezout'], scalars)) == g,
            'Complete scalar Bezout identity fails')
    require(g % 2, 'Image lost its odd character')
    require(coefficient_bound > 0, 'Missing polynomial coefficient cost')
    if s == 9:
        require(g*height(d['r']) <= allowance(n), 'Complete image exceeds allowance')
    if n == 32:
        C = math.prod(9**j-8**j for j in range(1, 2*n+1))
        require(c == 2 and g <= C and height(d['r']) <= 9**(4*n*n),
                'Separate same-anchor bounds fail')
        require(9**23 < 2**73 and 9**(6*n*n+n) <= allowance(n),
                'Two-bound implication arithmetic fails')
        require(L == 12621, 'Wrong full n32 degree')
    print(f'complete image {name}: g={g}, L={L}, '
          f'image bits={math.log2(g*height(d["r"])):.6f}, '
          f'coefficient-bound bits={math.log2(coefficient_bound):.6f}', flush=True)


def native_prices():
    for n in (32, 36, 48):
        d = read(f'narrow_TM_{n}.json')
        bits, c, cols, U = native('TM', n, d['M'], n)
        require((bits, c, cols, U) == (d['bits'], d['c'], d['cols'], d['U']),
                'Narrow witness uses a different word or anchor')
        A = check_vector(U, d['r'])
        require(A.ncols()-A.rank() == 1 and math.gcd(*d['r']) == 1,
                'Narrow vector is not the primitive rank-one generator')
        require(height(d['r']) > allowance(n), 'Narrow lower bound is paid')
    d = read('image_TM_32_2_9.json')
    A = check_vector(d['U'], d['r'])
    rows = read('wide_basis_0.json') + read('wide_basis_1.json')
    K = flint.fmpz_mat(rows)
    require(K.nrows() == K.rank() == A.ncols()-A.rank() == 31,
            'Wide family does not span the full rational kernel')
    require(K*A.transpose() == flint.fmpz_mat(K.nrows(), A.nrows()),
            'Wide family contains a nonkernel vector')
    require(max(map(height, rows)) <= allowance(32), 'Wide span is unpaid')
    require(d['r'] in rows, 'Saved odd vector missing from paid span')


def local_matrix(bits, n, c):
    lo = 1-2*n
    eps = dict(zip(range(lo, n-2), map(int, bits)))
    require(eps[1-c] >= eps[-c], 'Non-strict local terminal start')
    C = {lo: 0}
    for h in range(lo, n-2):
        C[h+1] = C[h]+eps[h]
    return [[(i-k)*(i-k-1)//2+C[i-k]-C[0]
             for k in range(c, 2*n+1)] for i in range(1, n+1)]


def small_lift(name):
    d = read(name)
    n, s, U = d['n'], d['denominator'], d['U']
    require(U == data(list(map(int, d['bits'])), n), 'Wrong shifted local word')
    check_vector(U, d['r'], s)
    T = [P(x) for x in d['T']]
    L = d['declared_degree']
    require(len(T) == len(U[0]) and all(x.degree() <= L for x in T),
            'Incomplete polynomial lift or unpaid degree')
    require(all(sum((Y**u*x for u, x in zip(row, T)), P()) == 0 for row in U),
            'Complete polynomial relation fails')
    g = int(d['complete_scalar_gcd'])
    require([evaluate(x, L, s) for x in T] == [g*x for x in d['r']],
            'Entire evaluated image fails')
    require(g == 1 and height(d['r']) <= allowance(n), 'Small repair not paid')


def local_obstructions():
    d = read('cutoff_three.json')
    U = local_matrix(d['bits'], 4, 3)
    require(U == d['U'], 'Cutoff-three exponent matrix differs')
    q = 8*pow(9, -1, 13) % 13
    require(order(q, 13) == 12 and rank([[pow(q, e, 13) for e in row]
                                      for row in U], 13) == 3,
            'Long-order prime-13 rank defect missing')
    require(d['bits'] == '100101000', 'Wrong cutoff-three word')
    check_vector(U, d['r'])
    f, scalars = P(), []
    for J, saved in zip(itertools.combinations(range(6), 4), d['records']):
        require(list(J) == saved['pivot'], 'Incomplete maximal-minor enumeration')
        f = f.gcd(det([[Y**row[j] for j in J] for row in U]))
        rec = record(U, list(J), 9)
        require(rec['scalar'] == saved['scalar'] and rec['degree'] == saved['degree'],
                'Incorrect cutoff-three complete divided scalar')
        scalars.append(rec['scalar'])
    require(len(scalars) == len(d['records']) == 15, 'Missing cutoff-three pivot')
    require(f == P(d['polynomial_gcd']) == Y**8*(Y-1)**3, 'Wrong polynomial gcd')
    require(math.gcd(*scalars) == 13 and sum(b*x for b, x in zip(d['bezout'], scalars)) == 13,
            'Prime-13 complete-family identity fails')
    C = math.prod(9**j-8**j for j in range(1, 9))
    require(C % 13 and 13*height(d['r']) <= allowance(4), 'Wrong prime support or price')

    w = read('single_pivot.json')
    U = data(list(map(int, w['bits'])), 4)
    require(U == w['exponents'] and w['bits'] == '000001100', 'Wrong single-pivot witness')
    C = Y
    for j in range(1, 9):
        C *= Y**j-1
    for J, saved in zip(itertools.combinations(range(7), 4), w['records']):
        D = det([[Y**row[j] for j in J] for row in U])
        require(list(J) == saved['pivot'] and D == P(saved['minor']) and D,
                'Missing or incorrect maximal minor')
        left = D
        while (g := left.gcd(C)).degree() > 0:
            left, remainder = divmod(left, g)
            require(not remainder, 'Nonexact cyclotomic stripping')
        require(left.degree() > 0 and left == P(saved['non_small_order_part']),
                'Single small-order pivot exists')
    require(len(w['records']) == 35, 'Single-pivot enumeration incomplete')
    for name in ('divided_shift13_0_4_9.json', 'divided_shift13_1_4_9.json',
                 'divided_no_single_pivot_4_9.json'):
        small_lift(name)
    for a, b, c in itertools.product((0, 1), repeat=3):
        require(b >= a or c >= b, 'One-step anchor selection fails')


def jets():
    for path in sorted(ASSETS.glob('jet_*.json')):
        d = read(path.name)
        source = read(d['input'])
        U, r = source['U'], source['r']
        n, m, p, J, e = len(U), len(U[0]), d['p'], d['jets'], d['modulus_exponent']
        mod = p**e
        q = 8*pow(9, -1, mod) % mod
        A = [[[math.comb(u, j)*pow(q, u-j, mod) % mod if u >= j else 0
               for u in row] for row in U] for j in range(J+1)]
        require(all(sum(x*y for x, y in zip(row, r)) % mod == 0 for row in A[0]),
                'Jet input is not in the evaluated kernel')
        B = [[0]*(J*m) for _ in range(J*n)]
        target = []
        for k in range(1, J+1):
            for i in range(n):
                target.append(-sum(x*y for x, y in zip(A[k][i], r)) % mod)
                for ell in range(1, k+1):
                    for col in range(m):
                        B[(k-1)*n+i][(ell-1)*m+col] = A[k-ell][i][col]
        dual, den = d['dual'], int(d['dual_denominator'])
        require(len(dual) == J*n and all(mod*x % den == 0 for x in dual),
                'Jet dual is not integral on modulus columns')
        require(all(sum(dual[i]*B[i][j] for i in range(J*n)) % den == 0
                    for j in range(J*m)), 'Jet dual is not integral on allowed columns')
        value = sum(x*y for x, y in zip(dual, target))
        require(value == int(d['dual_target']) and den//math.gcd(den, value) == p,
                'Necessary first prime factor not certified')


def exchange_families():
    """Replay the unsuccessful ninety-chart scalar reduction on each input."""
    for name, expected in (('image_0011_12_2_9.json', 125),
                           ('image_1010010101_12_2_9.json', 121)):
        saved = read(name)
        U, n = saved['U'], saved['n']
        m = len(U[0])
        pivots = [list(range(n)), list(range(m-n, m))]
        dp = [None]*(n+1)
        dp[0] = (0, [])
        for col in reversed(range(m)):
            for i in reversed(range(1, n+1)):
                if dp[i-1] is not None:
                    trial = (dp[i-1][0]+U[i-1][col], dp[i-1][1]+[col])
                    if dp[i] is None or trial[0] > dp[i][0]:
                        dp[i] = trial
        pivots.append(sorted(dp[n][1]))
        for J in pivots[:]:
            pivots.extend(sorted([x for x in J if x != j]+[col])
                          for j in J for col in range(m) if col not in J)
        seen, count, g = set(), 0, 0
        for J in pivots:
            if tuple(J) in seen:
                continue
            seen.add(tuple(J))
            rec = record(U, J, 9)
            g = math.gcd(g, rec['scalar'])
            count += 1
            del rec
            if count == 90:
                break
        require(count == 90 and g == expected, 'Different exchange-family scalar gcd')
        print(f'complete exchange family {name}: charts={count}, gcd={g}', flush=True)


def periodic_spans(quick=False):
    witnesses = read('periodic_spans.json')
    require([d['k'] for d in witnesses] == [300, 360, 420, 480], 'Wrong periodic witnesses')
    for d in witnesses[:1] if quick else witnesses:
        k, p, a = d['k'], d['p'], d['a']
        digits = [5+2*int(x) for x in d['word']]
        require(p == k+1 and len(digits) == p and p <= a+1 < 2*p, 'Invalid fold range')
        C = flint.fmpz_mat([[digits[(a-1+i-j) % p] for j in range(p)]
                            for i in range(1, k+1)])
        h = list(map(int, d['primitive_projection']))
        require(math.gcd(*h) == 1 and C.rank() == p-1, 'Not a primitive line kernel')
        require(C*flint.fmpz_mat([[x] for x in h]) == flint.fmpz_mat(k, 1),
                'Folded kernel relation fails')
        require(sum(map(abs, h))*9**a >= 8**(k+a), 'Periodic last minimum is paid')
        D = flint.fmpz_mat([[digits[(a-1+i-j) % p] for j in range(1, a+1)]
                            for i in range(1, k+2)])
        require(D.rank() == k+1 and 9**p < 8**(k+p), 'Rank or early-repeat repair fails')
    d = read('periodic_flip_basis.json')
    w = [int(witnesses[0]['word'][i % 301]) for i in range(750)]
    w[225] ^= 1
    require(d['bits'] == w and d['flip'] == 225, 'Repair changed a different word')
    k, a = 300, 450
    v = [5+2*x for x in w]
    T = flint.fmpz_mat([[v[a-1+i-j] for j in range(a+1)] for i in range(1, k+1)])
    K = flint.fmpz_mat(d['basis'])
    require(K.rank() == K.nrows() == a+1-T.rank() == 151, 'Repair span incomplete')
    require(K*T.transpose() == flint.fmpz_mat(151, k), 'Repair equations fail')
    H = max(sum(map(abs, row)) for row in d['basis'])
    require(H*9**a < 8**(k+a), 'Repair span unpaid')
    D = flint.fmpz_mat([[v[a-1+i-j] for j in range(1, a+1)] for i in range(1, k+2)])
    require(D.rank() == k+1, 'Repair lacks rank increase')
    require(not any(w[i:i+k] == w[i+301:i+301+k] for i in range(a-301+1)),
            'Period-301 repeat survives the stated repair')
