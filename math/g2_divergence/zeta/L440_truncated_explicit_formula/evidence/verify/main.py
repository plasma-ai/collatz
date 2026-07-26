#!/usr/bin/env python3
"""V11 original attack on L440: quantifier closure + boundary edges.

Legs (all independent of the halo law -- raw letters only):

1. (a) per-y identity CLOSED: for A <= 6, cap in {A, A+2, A+6}
   (including the boundary cap = A), both signs, EVERY residue
   y mod 2^cap: the multiset {min(ell(W(y), V^inf), cap) : V}
   equals {m with multiplicity 2^{A-1-m}} + {min(ell*, cap)}.
   Since W(y)|_cap depends only on y mod 2^cap, this closes the
   y in Z_2 quantifier at these depths.
2. (b) blind-range count at SMALL windows incl. the L = A edge:
   for L in [3, 10], every A <= L, every j in [A, L], both signs:
   #survivors == 2^{A+L-j} by direct letter sweep.
3. (c) deep range with an INDEPENDENT cycle finder: for L in
   [4, 8], A <= L, j in {j*, j* + 3}: survivor set == in-window
   elements of T_d-cycles of period dividing A, cycles found by
   direct orbit-closure search (no census list, no atom formula).
4. A > L corner survey (prose probe, not a refutation leg): does
   the (c) set equality ever FAIL for A > L (outside the claimed
   hypothesis)? The page's honesty prose observes it held at
   (11, 7). Report any failure found for A <= 12, L in [3, 7].

Exit 1 with a witness on failure of legs 1-3; leg 4 only reports.
"""
import sys


def letters_of(y, d, n):
    out = []
    for _ in range(n):
        out.append(y & 1)
        y = (3 * y + d) // 2 if y & 1 else y // 2
    return out


def ell_seq(a, b, cap):
    for i in range(cap):
        if a[i] != b[i]:
            return i
    return cap


def cycles_in_window(d, L):
    per = {}
    for y in range(1, (1 << L) + 1):
        z = y
        for step in range(1, 3000):
            z = (3 * z + d) // 2 if z & 1 else z // 2
            if z == y:
                per[y] = step
                break
            if z > (1 << 42):
                break
    return per


fails = 0


def chk(cond, msg):
    global fails
    if not cond:
        fails += 1
        print(f'[FAIL] {msg}')


# leg 1: per-y identity, quantifier closed
for d in (+1, -1):
    for A in range(1, 7):
        for cap in (A, A + 2, A + 6):
            for y in range(1 << cap):
                w = letters_of(y, d, cap)
                # multiset via counts per exponent
                got = [0] * (cap + 1)
                for mask in range(1 << A):
                    vinf = [(mask >> (i % A)) & 1 for i in range(cap)]
                    got[ell_seq(w, vinf, cap)] += 1
                expect = [0] * (cap + 1)
                for m in range(A):
                    expect[m] += 1 << (A - 1 - m)
                prefix = [w[i % A] for i in range(cap)]
                estar = ell_seq(w, prefix, cap)
                expect[estar] += 1
                # note: m = A-1 bucket gets 2^0 = 1 word PLUS the
                # prefix word when estar = A-1 -- impossible since
                # estar >= A; buckets are disjoint as claimed
                chk(got == expect,
                    f'per-y identity fails: d={d} A={A} cap={cap} '
                    f'y={y} got={got} expect={expect}')

print('leg 1 (per-y identity, all residues, incl. cap = A edge): done')

# leg 2: blind-range window count, small windows incl. L = A
for d in (+1, -1):
    for L in range(3, 11):
        for A in range(1, L + 1):
            surv = [0] * (L + 1)
            for y in range(1, (1 << L) + 1):
                w = letters_of(y, d, L + 1)
                pref = [w[i % A] for i in range(L + 1)]
                e = ell_seq(w, pref, L + 1)
                for j in range(A, min(e, L) + 1):
                    surv[j] += 1
            for j in range(A, L + 1):
                chk(surv[j] == 1 << (A + L - j),
                    f'blind count fails: d={d} L={L} A={A} j={j} '
                    f'got={surv[j]} expect={1 << (A + L - j)}')
print('leg 2 (blind range, L in [3,10], L = A edge included): done')

# leg 3: deep range with independent cycle finder
def j_star(A, L):
    j = 0
    while (1 << j) <= 3 ** A << (L + 1):
        j += 1
    return j


for d in (+1, -1):
    for L in range(4, 9):
        percyc = cycles_in_window(d, L)
        for A in range(1, L + 1):
            expect = {y for y, p in percyc.items() if A % p == 0}
            for j in (j_star(A, L), j_star(A, L) + 3):
                got = set()
                for y in range(1, (1 << L) + 1):
                    w = letters_of(y, d, j + 1)
                    pref = [w[i % A] for i in range(j + 1)]
                    if ell_seq(w, pref, j + 1) >= j:
                        got.add(y)
                chk(got == expect,
                    f'deep range fails: d={d} L={L} A={A} j={j} '
                    f'got={sorted(got)} expect={sorted(expect)}')
print('leg 3 (deep range vs independent cycle search): done')

# leg 4: A > L corner survey (report only)
report = []
for d in (+1, -1):
    for L in range(3, 8):
        percyc = cycles_in_window(d, L)
        for A in range(L + 1, 13):
            expect = {y for y, p in percyc.items() if A % p == 0}
            j = j_star(A, L)
            got = set()
            for y in range(1, (1 << L) + 1):
                w = letters_of(y, d, j + 1)
                pref = [w[i % A] for i in range(j + 1)]
                if ell_seq(w, pref, j + 1) >= j:
                    got.add(y)
            if got != expect:
                report.append((d, L, A, sorted(got), sorted(expect)))
if report:
    print(f'leg 4: set equality FAILS at {len(report)} A > L corners '
          '(outside claimed hypothesis):')
    for r in report[:5]:
        print('   ', r)
else:
    print('leg 4: set equality held at every surveyed A > L corner')

if fails:
    print(f'{fails} FAILURES')
    sys.exit(1)
print('ALL L440 ATTACK LEGS PASS')
