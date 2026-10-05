#!/usr/bin/env python3
"""Reviewer's independent leg for L12 (fresh-context review, 2026-09-18).

Structurally different from the author's evidence, which rebuilds the
preimage relation by a forward scan n <= 2N and compares sets.  Here:

Leg 1 (direct inversion + brute filter).  For each m the candidate
   preimages are found by solving each branch equation over the
   integers with divisibility tests (backward direction), and the
   result is compared with an independent brute-force filter
   {n in [1, 3m+3] : C(n) == m} using a locally defined C (no import
   of tools).  Both are then compared with the statement's closed form.
Leg 2 (complete residue-class certificate).  The claim is periodic in
   m mod 6 except for positivity; the certificate checks, for every
   residue r mod 6 and symbolically in t (m = 6t + r), the exact
   Fraction (m-1)/3 = 2t + (r-1)/3: integrality and parity of the
   constant term decide existence of the odd preimage.  Corollary B is
   checked over every residue mod 18 symbolically in s.  Positivity is
   handled by the edge m = 1 (r = 1, t = 0) and by m >= 4 when r = 4.
Leg 3 (edge cases and consequence sentences).  m = 1..40 listed and
   checked by hand-visible printout; (A) and (B) checked as their own
   surfaces; mod-18 table checked to be exactly a bijection
   {4,10,16} -> {1,3,5}; 'determined by m mod 18' checked and the
   failure of 'determined by m mod 6' exhibited (so the modulus is not
   vacuous).

Exit 0 iff every check passes.  Exact integer/Fraction arithmetic.
"""
import sys
from fractions import Fraction

N = int(sys.argv[1]) if len(sys.argv) > 1 else 200_000
failures = []


def check(name, ok, detail=''):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}" + (f' -- {detail}' if detail and not ok else ''))
    if not ok:
        failures.append(name)
    return ok


def C(n):
    assert n >= 1
    return n // 2 if n % 2 == 0 else 3 * n + 1


def closed_form(m):
    s = {2 * m}
    if m % 6 == 4:
        s.add((m - 1) // 3)
    return s


def invert(m):
    """Backward solve: even branch n/2 = m; odd branch 3n+1 = m."""
    s = set()
    n_even = 2 * m
    if n_even >= 1 and n_even % 2 == 0:
        s.add(n_even)
    if (m - 1) % 3 == 0:
        n_odd = (m - 1) // 3
        if n_odd >= 1 and n_odd % 2 == 1:
            s.add(n_odd)
    return s


# ---------------- Leg 1: direct inversion vs brute filter vs closed form
inv_ok = True
brute_ok = True
BRUTE = 3000  # brute filter range (O(m) each)
for m in range(1, N + 1):
    inv = invert(m)
    if inv != closed_form(m):
        inv_ok = False
        print('   inversion mismatch at m =', m, inv, closed_form(m))
        break
for m in range(1, BRUTE + 1):
    # any preimage n satisfies n = 2m or 3n+1 = m, so n <= 2m; use 3m+3 for slack
    brute = {n for n in range(1, 3 * m + 4) if C(n) == m}
    if brute != closed_form(m):
        brute_ok = False
        print('   brute mismatch at m =', m, brute, closed_form(m))
        break
check(f'leg1: backward inversion equals closed form for m <= {N}', inv_ok)
check(f'leg1: brute-force filter equals closed form for m <= {BRUTE}', brute_ok)

# properties of the odd preimage for m == 4 mod 6, and no odd preimage otherwise
props_ok = True
none_ok = True
for m in range(1, N + 1):
    if m % 6 == 4:
        n = (m - 1) // 3
        props_ok &= (n % 2 == 1) and (n >= 1) and (n != 2 * m) and (C(n) == m) and (n < m)
    else:
        # the integer (m-1)/3, when it is an integer, must NOT be a preimage
        if (m - 1) % 3 == 0:
            n = (m - 1) // 3
            none_ok &= (n == 0) or (C(n) != m)
check(f'leg1: odd preimage odd, positive, distinct, < m, and C(n)=m (m <= {N})', props_ok)
check(f'leg1: for m != 4 mod 6, integer (m-1)/3 is 0 or not a preimage (m <= {N})', none_ok)

# ---------------- Leg 2: complete residue-class certificate (covers ALL m)
# m = 6t + r, t >= 0 integer, r in 0..5.  (m-1)/3 = 2t + (r-1)/3.
cert_ok = True
for r in range(6):
    const = Fraction(r - 1, 3)
    integral = const.denominator == 1
    odd_const = integral and (const.numerator % 2 == 1)
    # 2t is even for every integer t, so parity of 2t + const is parity of const
    exists_odd_preimage_for_all_t = integral and odd_const
    # Statement: odd preimage exists iff r == 4
    if exists_odd_preimage_for_all_t != (r == 4):
        cert_ok = False
        print('   residue certificate fails at r =', r)
    # positivity: for r == 4, n = 2t + 1 >= 1 for all t >= 0 (m >= 4)
    if r == 4 and not (2 * 0 + const >= 1):
        cert_ok = False
    # r == 1: const = 0, n = 2t is even -> never an odd preimage; t = 0 gives n = 0 not positive
    if r == 1 and not (const == 0):
        cert_ok = False
check('leg2: residue-class certificate: odd preimage exists iff m == 4 (mod 6), for all t >= 0', cert_ok)

# Even branch: n even, C(n) = n/2 = m  <=>  n = 2m; 2m even and positive for m >= 1: symbolic
check('leg2: even branch pinned to n = 2m (2m even, >= 2)', all((2 * m) % 2 == 0 and 2 * m >= 2 for m in range(1, 1000)))

# Corollary B symbolic over all residues mod 18: m = 18s + r
tableB_ok = True
table = {}
for r in range(18):
    if r % 6 != 4:
        continue
    const = Fraction(r - 1, 3)          # n = 6s + const
    assert const.denominator == 1
    table[r] = int(const) % 6            # 6s vanishes mod 6
tableB_ok &= table == {4: 1, 10: 3, 16: 5}
check('leg2: mod-18 table {4->1, 10->3, 16->5} exact and complete over residues == 4 mod 6', tableB_ok,
      f'got {table}')
check('leg2: table is a bijection {4,10,16} -> {1,3,5}', sorted(table.values()) == [1, 3, 5])

# ---------------- Leg 3: edge cases, consequence sentences as their own surfaces
print('  edge table m=1..40: m -> preimages (closed form) | brute')
for m in range(1, 41):
    brute = {n for n in range(1, 3 * m + 4) if C(n) == m}
    print(f'    {m:3d} -> {sorted(closed_form(m))} | {sorted(brute)}' + ('  <-- branch' if m % 6 == 4 else ''))
check('leg3: m=1 preimages == {2} (0 excluded)', closed_form(1) == {2} == {n for n in range(1, 10) if C(n) == 1})
check('leg3: m=4 preimages == {8, 1}', closed_form(4) == {8, 1} == {n for n in range(1, 20) if C(n) == 4})
check('leg3: m=7 (== 1 mod 6): (7-1)/3 = 2 is NOT a preimage; set == {14}', {n for n in range(1, 30) if C(n) == 7} == {14})

# (A) exactly one or two; branching iff m == 4 mod 6; such m even and == 1 mod 3; odd or 3|m never branch
A_ok = True
for m in range(1, N + 1):
    k = len(invert(m))
    A_ok &= k in (1, 2)
    A_ok &= (k == 2) == (m % 6 == 4)
    if k == 2:
        A_ok &= (m % 2 == 0) and (m % 3 == 1)
    if m % 2 == 1 or m % 3 == 0:
        A_ok &= k == 1
check(f'leg3: consequence (A) on the inverted relation, m <= {N}', A_ok)
# CRT: 4 mod 6 == (0 mod 2 and 1 mod 3), exhaustively over residues mod 6
check('leg3: 4 mod 6 <=> (even and == 1 mod 3) over all residues', all(((r % 6 == 4) == (r % 2 == 0 and r % 3 == 1)) for r in range(6)))

# (B) on the inverted relation: for each branching m the actual odd preimage residue follows the table
B_ok = True
for m in range(1, N + 1):
    if m % 6 == 4:
        odd = [n for n in invert(m) if n % 2 == 1]
        B_ok &= len(odd) == 1 and odd[0] % 6 == {4: 1, 10: 3, 16: 5}[m % 18]
check(f'leg3: consequence (B) on the inverted relation, m <= {N}', B_ok)
# 'determined by m mod 18' is not vacuous: m mod 6 alone does NOT determine n mod 6
n4 = [n for n in invert(4) if n % 2][0]
n10 = [n for n in invert(10) if n % 2][0]
check('leg3: m mod 6 alone does not determine n mod 6 (m=4 -> n=1, m=10 -> n=3)', n4 % 6 != n10 % 6)

# cousin mirror (proof-page extra, not in the statement): quick sanity
def Cm(n):
    return n // 2 if n % 2 == 0 else 3 * n - 1
cousin_ok = True
for m in range(1, 3000):
    brute = {n for n in range(1, 3 * m + 4) if Cm(n) == m}
    exp = {2 * m} | ({(m + 1) // 3} if m % 6 == 2 else set())
    cousin_ok &= brute == exp
    if m % 6 == 2:
        cousin_ok &= ((m + 1) // 3) % 6 == {2: 1, 8: 3, 14: 5}[m % 18]
check('leg3: cousin mirror (3n-1) closed form and table, m < 3000 (proof-page extra)', cousin_ok)

print('ALL CHECKS PASS' if not failures else f'FAILURES: {failures}')
sys.exit(0 if not failures else 1)
