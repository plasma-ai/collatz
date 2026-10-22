#!/usr/bin/env python3
"""Jump-level height battery for the sum-modulus lead (exact certificates).

What this checks
----------------
For the five reference sources of the steady-drift driver (PB4's xi*,
Thue-Morse, the seeded pseudorandom prefix with seed 0x5350, Fibonacci and
paperfolding, in that driver's conventions with a_0 included), and for each of
F_5 and F_23, the Berlekamp-Massey profile of g_n = a_n - a_(n-1),
n = 2..120, gives the Lemma J jump levels r* = ceil((N_1+1)/2) <= 40.

1. Scope: exactly 268 (source, prime, r*) rows; each row is full
   (rank_p M_r = r) and untrapped (rank_p [M_r; 1] = r + 1) over its prime.
2. Spanning certificates: the saturated integer kernel Lambda_r (unimodular
   column operations) is reduced by python-flint's LLL; the reduced rows are
   checked exactly to lie in ker M_r, to have rank dim Lambda_r = r + 1, and to
   have the same Gram determinant as the saturated basis, hence to be a basis
   of Lambda_r.  Their sup norm H is an upper bound on lambda_(r+1)(Lambda_r);
   it is not the exact minimum and gives no lower bound.
3. Witnesses: the least sup norm among reduced rows and pairs b_i +- b_j with
   p !| Q(1) is recorded (an upper bound on the least modular witness).
4. Budget: every row has H <= 8 and witness height <= 6, far inside 2^(5r).
5. Controls: the end-defect windows (r, seed, g_0) = (9, 9000, 27),
   (12, 12005, 234), (16, 16005, 6208) have g_0 = gcd of q_0 over Lambda_r,
   which proves lambda_(r+1) >= g_0, and a certified basis of height exactly
   g_0; the four interior-defect windows (14, 1401), (14, 1402), (18, 1801),
   (18, 1802) have spanning height 1; EF28 (r = 28) has g_0 = 13306782 and a
   certified basis of height g_0, below 2^(5r); all_plus is trapped and
   alternating untrapped at r = 4, 8, 16.
6. Witness shape at r = 20, 30, 36, 40 (not only jump levels): on the
   pseudorandom family the least-height reduced rows with 115 !| Q(1) have
   height at most 2 and at least 16 nonzero coefficients; on Thue-Morse a
   reduced row is 1 + z^k for some k (an anti-agreement run).
7. EF28 with a declared tail a_n = (-1)^popcount(n-85) for n >= 85, kept
   outside the 268 rows: its jump rows are full and untrapped, r = 28 is not
   an F_5 jump level of this completion, and its certified heights at the jump
   levels r = 23..27 are 25, 57, 249, 2435 and 3584407.
8. The original Lemma J1 implication is checked at all 400 reference
   (source, prime, r) levels, and the EF28 inverse-column and folded-kernel
   identities, its exact-SP norm comparison, and all defect controls'
   nontrapping checks are preserved.

Arithmetic: exact integers; flint only proposes the reduced basis, which is
then certified exactly.  Deterministic.  Dependencies: the repository
environment (python-flint).  A finite table decides nothing infinite.

Usage: uv run --no-sync python <this file> [--quick]
Runtime: about 5 s (--quick, r* <= 24, about 1 s).
"""

import importlib.util
import json
import math
import random
import sys
from pathlib import Path

import flint

from tools import Checker, evidence_parser

DESCRIPTION = 'Jump-level height battery for the sum-modulus lead.'
FAMILIES = ('pb4', 'thue_morse', 'pseudorandom', 'fibonacci', 'paperfolding')
HERE = Path(__file__).resolve().parent


def xi_star(length):
    xi, n = [], 1
    while len(xi) <= length:
        xi += [1] * n + [0]
        n += 1
    return xi[:length + 1]


def family(name, length, seed=0x5350):
    """Coefficients a_0..a_length, in the steady-drift driver's conventions."""
    if name == 'pb4':
        return [(-1) ** bit for bit in xi_star(length)]
    if name == 'thue_morse':
        return [(-1) ** (bin(j).count('1') % 2) for j in range(length + 1)]
    if name == 'pseudorandom':
        rng = random.Random(seed)
        return [rng.choice((-1, 1)) for _ in range(length + 1)]
    if name == 'fibonacci':
        w = '0'
        while len(w) <= length:
            w = ''.join('01' if c == '0' else '0' for c in w)
        return [(-1) ** int(c) for c in w[:length + 1]]
    if name == 'paperfolding':
        out = [1]
        for n in range(1, length + 1):
            m = n
            while m % 2 == 0:
                m //= 2
            out.append(1 if m % 4 == 1 else -1)
        return out
    if name == 'all_plus':
        return [1] * (length + 1)
    if name == 'alternating':
        return [(-1) ** j for j in range(length + 1)]
    raise ValueError(name)


def sp_matrix(a, r):
    return [[a[j - k] for k in range(2 * r + 1)] for j in range(2 * r + 1, 3 * r + 1)]


def int_kernel(matrix):
    """Saturated Z-basis of {q : M q = 0}, by unimodular column operations."""
    rows = [list(r) for r in matrix]
    n = len(rows[0])
    unimod = [[int(i == j) for j in range(n)] for i in range(n)]

    def colop(c1, c2, a, b, c, d):
        for block in (rows, unimod):
            for row in block:
                x, y = row[c1], row[c2]
                row[c1], row[c2] = a * x + b * y, c * x + d * y

    piv = 0
    for i in range(len(rows)):
        cols = [c for c in range(piv, n) if rows[i][c] != 0]
        if not cols:
            continue
        while len(cols) > 1:
            cols.sort(key=lambda c: abs(rows[i][c]))
            c0 = cols[0]
            for c in cols[1:]:
                colop(c0, c, 1, 0, -(rows[i][c] // rows[i][c0]), 1)
            cols = [c for c in range(piv, n) if rows[i][c] != 0]
        if cols[0] != piv:
            colop(piv, cols[0], 0, 1, 1, 0)
        piv += 1
    return [[unimod[i][c] for i in range(n)] for c in range(piv, n)]


def rank_mod_p(matrix, p):
    rows = [[x % p for x in row] for row in matrix]
    rank = 0
    for col in range(len(rows[0]) if rows else 0):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inv = pow(rows[rank][col], -1, p)
        rows[rank] = [(x * inv) % p for x in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][col]:
                f = rows[i][col]
                rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def bm_profile_mod_p(seq, p):
    """Linear-complexity profile L(1..N) of seq over F_p (Berlekamp-Massey)."""
    seq = [x % p for x in seq]
    conn, prev = [1], [1]
    L, m, b = 0, 1, 1
    profile = []
    for n, s_n in enumerate(seq):
        d = s_n
        for i in range(1, L + 1):
            if i < len(conn):
                d = (d + conn[i] * seq[n - i]) % p
        if d == 0:
            m += 1
        else:
            coef = (d * pow(b, -1, p)) % p
            new = conn + [0] * max(0, len(prev) + m - len(conn))
            for i, c in enumerate(prev):
                new[i + m] = (new[i + m] - coef * c) % p
            if 2 * L <= n:
                prev, b, L, m = conn, d, n + 1 - L, 1
            else:
                m += 1
            conn = new
        profile.append(L)
    return profile


def jump_levels(a, p, r_max):
    g = [a[n] - a[n - 1] for n in range(2, 3 * r_max + 1)]
    Lg = bm_profile_mod_p(g, p)
    jumps = [N for N in range(1, len(Lg)) if Lg[N] > Lg[N - 1]]
    return sorted({math.ceil((N1 + 1) / 2) for N1 in jumps if math.ceil((N1 + 1) / 2) <= r_max})


def certified_kernel(a, r):
    """Saturated kernel, certified LLL basis, height, and q_0 gcd."""
    M = sp_matrix(a, r)
    K = int_kernel(M)
    n = 2 * r + 1
    Kf = flint.fmpz_mat(K)
    L = Kf.lll()
    B = [[int(L[i, j]) for j in range(n)] for i in range(L.nrows())]
    member = all(sum(row[k] * q[k] for k in range(n)) == 0 for row in M for q in B)
    same = (L.rank() == len(K)) and ((Kf * Kf.transpose()).det() == (L * L.transpose()).det())
    height = max(max(abs(x) for x in q) for q in B)
    g0 = 0
    for q in K:
        g0 = math.gcd(g0, q[0])
    return {'M': M, 'K': K, 'B': B, 'certified': member and same, 'dim': len(K), 'height': height, 'g0': g0}


def witness_height(B, p):
    witness = modular_witness(B, p)
    return max(map(abs, witness)) if witness is not None else None


def modular_witness(B, p):
    """Smallest exhibited row or pair, with deterministic ties; no optimality claim."""
    best = None
    best_key = None
    cands = list(B)
    for i in range(len(B)):
        for j in range(i + 1, len(B)):
            cands.append([x + y for x, y in zip(B[i], B[j])])
            cands.append([x - y for x, y in zip(B[i], B[j])])
    for q in cands:
        if sum(q) % p:
            key = (max(map(abs, q)), sum(map(abs, q)), tuple(q))
            if best_key is None or key < best_key:
                best, best_key = q, key
    return best


def table_row(name, p, r, kernel):
    witness = modular_witness(kernel['B'], p)
    return dict(source=name, prime=p, r=r,
                spanning_height=kernel['height'],
                witness_height=max(map(abs, witness)), witness=witness)


def check_table(table, actual_rows, sources):
    """The frozen table is an input witness, checked against newly computed kernels."""
    if table.get('r_max') != 40 or table.get('prefixes') != sources:
        return False
    held = table.get('rows', [])
    keys = lambda row: (row['source'], row['prime'], row['r'])
    if [keys(row) for row in held] != [keys(row) for row in actual_rows]:
        return False
    for row, fresh in zip(held, actual_rows):
        a, r, p = sources[row['source']], row['r'], row['prime']
        q = row.get('witness')
        if not isinstance(q, list) or len(q) != 2*r+1 or not all(type(x) is int for x in q):
            return False
        if any(sum(x*y for x, y in zip(eq, q)) for eq in sp_matrix(a, r)) or sum(q) % p == 0:
            return False
        if row['spanning_height'] < fresh['spanning_height']:
            return False
        if row['spanning_height'] > (8 if row['source'] != 'ef28_tm_tail' else 2 ** (5*r)):
            return False
        if row.get('witness_height') != max(map(abs, q)):
            return False
        if max(map(abs, q)) > (6 if row['source'] != 'ef28_tm_tail' else 2 ** (5*r)):
            return False
    return True


def periodic_window(r, seed, defect):
    rng = random.Random(seed)
    pattern = [rng.choice((-1, 1)) for _ in range(r)]
    a = [1] + [pattern[(n - 1) % r] for n in range(1, 3 * r + 1)]
    a[defect] = -a[defect]
    return a


def main():
    args = evidence_parser(DESCRIPTION).parse_args()
    checker = Checker()
    reference_path = HERE.parents[1] / 'steady_drift_return_residual/evidence/sum_modulus_selection.py'
    spec = importlib.util.spec_from_file_location('sm_reference', reference_path)
    reference = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(reference)
    reference_agrees = True
    for name in FAMILIES:
        a = family(name, 122)
        reference_agrees &= a == reference.family(name, 122)
        g = [a[n] - a[n-1] for n in range(2, 121)]
        for p in (5, 23):
            reference_agrees &= bm_profile_mod_p(g, p) == reference.bm_mod_p(g, p)
    checker.check('prefix and BM conventions match the original steady-drift driver', reference_agrees)
    r_max = 24 if args.quick else 40
    rows = []
    records = []
    prefixes = {name: family(name, 120) for name in FAMILIES}
    cache = {}
    implication_checks = 0
    implication_ok = True
    for name in FAMILIES:
        a = family(name, 3 * 40 + 2)
        for p in (5, 23):
            profile = bm_profile_mod_p([a[n] - a[n-1] for n in range(2, 3*r_max+1)], p)
            for r in range(1, r_max+1):
                hypothesis = all(profile[3*r-2-t] >= r-t for t in range(r))
                implication_checks += 1
                if hypothesis:
                    matrix = sp_matrix(a, r)
                    implication_ok &= rank_mod_p(matrix, p) == r
                    implication_ok &= rank_mod_p(matrix + [[1] * (2*r+1)], p) == r+1
            for r in jump_levels(a, p, r_max):
                if (name, r) not in cache:
                    cache[(name, r)] = certified_kernel(a, r)
                kd = cache[(name, r)]
                full = rank_mod_p(kd['M'], p) == r
                untrapped = rank_mod_p(kd['M'] + [[1] * (2 * r + 1)], p) == r + 1
                rows.append((name, p, r, full and untrapped, kd['certified'] and kd['dim'] == r + 1,
                             kd['height'], witness_height(kd['B'], p)))
                records.append(table_row(name, p, r, kd))
    if not args.quick:
        checker.check('scope: 268 (source, prime, r*) jump rows with r* <= 40', len(rows) == 268, str(len(rows)))
    checker.check(f'Lemma J1 implication at all {implication_checks} reference levels',
                  implication_ok and implication_checks == 10*r_max)
    checker.check(f'{len(rows)} jump rows full and untrapped over their prime', all(x[3] for x in rows))
    checker.check('every jump row: certified LLL basis of Lambda_r with dim r+1', all(x[4] for x in rows))
    checker.check('every jump row: modular witness among reduced rows and pairs', all(x[6] is not None for x in rows))
    max_h = max(x[5] for x in rows)
    max_w = max(x[6] for x in rows if x[6] is not None)
    checker.check(f'spanning height <= 8 (max {max_h}) and witness height <= 6 (max {max_w}) on every row',
                  max_h <= 8 and max_w <= 6)
    checker.check('every row inside the SM budget: H <= 2^(5r)', all(x[5] <= 2 ** (5 * x[2]) for x in rows))
    for name in FAMILIES:
        sel = [x for x in rows if x[0] == name]
        print(f'  {name}: {len(sel)} rows, max H {max(x[5] for x in sel)}, '
              f'max witness height {max(x[6] for x in sel)}')
    # end-defect, interior-defect and periodic controls
    for r, seed, g0_pin in ((9, 9000, 27), (12, 12005, 234), (16, 16005, 6208)):
        kd = certified_kernel(periodic_window(r, seed, 3 * r), r)
        checker.check(f'end defect r={r}: g_0 = {g0_pin} (so lambda_(r+1) >= g_0), certified height g_0',
                      kd['g0'] == g0_pin and kd['height'] == g0_pin and kd['certified'] and kd['dim'] == r+1
                      and any(sum(q) % 115 for q in kd['K']))
    for r, seed in ((14, 1401), (14, 1402), (18, 1801), (18, 1802)):
        kd = certified_kernel(periodic_window(r, seed, 3 * r // 2), r)
        checker.check(f'interior defect r={r} seed={seed}: certified spanning height 1',
                      kd['height'] == 1 and kd['dim'] == r + 1 and kd['certified']
                      and any(sum(q) % 115 for q in kd['K']))
    ef = [1, -1, -1, -1, 1, -1, 1, 1, 1, -1, -1, -1, 1, -1,
          -1, -1, 1, 1, -1, -1, -1, 1, -1, 1, -1, -1, 1, -1]
    a_ef = [1] + [ef[(n - 1) % 28] for n in range(1, 85)]
    a_ef[84] = -a_ef[84]
    kd = certified_kernel(a_ef, 28)
    checker.check('EF28: g_0 = 13306782, certified height g_0, below 2^(5r)',
                  kd['g0'] == 13306782 and kd['height'] == 13306782 and kd['certified']
                  and kd['dim'] == 29 and kd['height'] < 2 ** 140)
    circulant = [[ef[(i-j) % 28] for j in range(28)] for i in range(28)]
    pinned_w = [2438387, 3311675, -1048741, -1467509, 3680951, 2375357, -5177143,
                1830055, 5736101, -1212529, -1759603, 4020847, 2830619, -3756727,
                1562861, 5059357, -2215435, -2560063, 4584785, -1190777, -7168813,
                -1395709, 3635243, -4394483, -3084013, 5455793, 420395, -6075287]
    checker.check('EF28: exact inverse-column identity, primitive certificate, det C = 3 mod 5, sum = -6',
                  all(sum(x*y for x, y in zip(row, pinned_w)) == -2*13306782*int(i == 27)
                      for i, row in enumerate(circulant))
                  and math.gcd(13306782, *pinned_w) == 1
                  and int(flint.fmpz_mat(circulant).det()) % 5 == 3 and sum(ef) == -6)
    checker.check('EF28: folded system on the saturated integer kernel',
                  all(sum(circulant[i][s] * sum(q[k] for k in range(s, 57, 28)) for s in range(28))
                      == -2*q[0]*int(i == 27) for q in kd['K'] for i in range(28)))
    sp_bound = 57*58*115
    checker.check('EF28: full and untrapped over F_5, with g_0 above exact-SP bound 380190',
                  rank_mod_p(kd['M'], 5) == 28
                  and rank_mod_p(kd['M'] + [[1]*57], 5) == 29
                  and sp_bound == 380190 < kd['g0'])
    for name in ('all_plus', 'alternating'):
        a = family(name, 60)
        trapped = [all(sum(q) == 0 for q in int_kernel(sp_matrix(a, r))) for r in (4, 8, 16)]
        checker.check(f'{name}: trapped at r = 4, 8, 16 is {trapped}',
                      all(trapped) if name == 'all_plus' else not any(trapped))
    shapes_ok = True
    for r in (20, 30, 36, 40):
        if r > r_max:
            continue
        rows_pr = certified_kernel(family('pseudorandom', 3 * 40 + 2), r)['B']
        wit = [q for q in rows_pr if sum(q) % 115]
        h = min(max(abs(x) for x in q) for q in wit)
        shapes_ok &= h <= 2 and all(sum(1 for x in q if x) >= 16 for q in wit if max(abs(x) for x in q) == h)
        rows_tm = certified_kernel(family('thue_morse', 3 * 40 + 2), r)['B']
        shapes_ok &= any(abs(q[0]) == 1 and sum(1 for x in q if x) == 2
                         and abs(sum(q)) == 2 and max(map(abs, q)) == 1 for q in rows_tm)
    checker.check('witness shapes: pseudorandom dense (height <= 2, support >= 16), Thue-Morse 1 + z^k', shapes_ok)
    if not args.quick:
        tail = a_ef + [(-1) ** (bin(n - 85).count('1') % 2) for n in range(85, 3 * 40 + 3)]
        tail_rows = {}
        prefixes['ef28_tm_tail'] = tail[:121]
        ok = True
        for p in (5, 23):
            for r in jump_levels(tail, p, 40):
                kd = certified_kernel(tail, r)
                ok &= kd['certified'] and rank_mod_p(kd['M'], p) == r
                ok &= rank_mod_p(kd['M'] + [[1] * (2 * r + 1)], p) == r + 1
                tail_rows[(p, r)] = kd['height']
                records.append(table_row('ef28_tm_tail', p, r, kd))
        expected = {23: 25, 24: 57, 25: 249, 26: 2435, 27: 3584407}
        checker.check('EF28 with Thue-Morse tail: jump rows full, untrapped, certified', ok)
        checker.check('EF28 tail: r = 28 is not an F_5 jump level', (5, 28) not in tail_rows)
        checker.check('EF28 tail: heights 25, 57, 249, 2435, 3584407 at r = 23..27 over F_5',
                      all(tail_rows.get((5, r)) == h for r, h in expected.items()))
        table = json.loads((HERE / 'assets/jump_height_table.json').read_text())
        checker.check('retained table covers every reference and EF28-tail row with valid witnesses',
                      check_table(table, records, prefixes))
        corrupted = json.loads(json.dumps(table))
        corrupted['rows'][0]['witness'][0] += 1
        checker.check('retained-table mutation breaks the kernel witness',
                      not check_table(corrupted, records, prefixes))
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
