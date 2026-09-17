#!/usr/bin/env python3
"""CONVERGE 154.1 -- third, independent re-derivation of the 154.1 witnesses.

Written cold from the STATED RULES (route pages, universal_ladder_lemma.md,
mcld_program.md), not from the attack's harnesses.  Where the attack enumerates
K-subsets and sums carry monomials, this file works dynamics-first: it iterates
the literal affine maps and detects cycles, then reads the words off the orbits.
The universal ladder U is rebuilt from Phi on nonincreasing exponent sequences.

Every check prints its produced numbers; no check is reported by exit code
alone.  Standard library only, exact integer/Fraction arithmetic.
"""

from __future__ import annotations

import bisect
import itertools
from fractions import Fraction

FAILS: list[str] = []


def check(name: str, cond: bool, detail: str = "") -> None:
    tag = "OK  " if cond else "FAIL"
    if not cond:
        FAILS.append(name)
    print(f"  [{tag}] {name}{(' :: ' + detail) if detail else ''}")


# --------------------------------------------------------------------------
# 1. Dynamics-first cycle census for the two-branch affine map
#    y -> (3y+c)/2 if y odd else y/2.
# --------------------------------------------------------------------------


def step(y: int, c: int) -> int:
    return (3 * y + c) // 2 if y & 1 else y // 2


def cycle_census(c: int, bound: int) -> dict[tuple[int, ...], list[int]]:
    """All positive cycles of the two-branch 3y+c map with elements <= bound.

    Returns {canonical cycle tuple: sorted elements}.
    """
    found: dict[tuple[int, ...], list[int]] = {}
    for start in range(1, bound + 1):
        seen: dict[int, int] = {}
        y = start
        for t in range(4 * bound):
            if y in seen:
                cyc = []
                z = y
                while True:
                    cyc.append(z)
                    z = step(z, c)
                    if z == y:
                        break
                if min(cyc) > 0 and max(cyc) <= bound:
                    key = tuple(sorted(cyc))
                    found[key] = sorted(cyc)
                break
            if y <= 0 or y > 8 * bound:
                break
            seen[y] = t
            y = step(y, c)
    return found


def orbit_word(x: int, c: int, length: int) -> tuple[tuple[int, ...], int]:
    """Odd-step positions of the first `length` steps, and the endpoint."""
    qs: list[int] = []
    y = x
    for j in range(length):
        if y & 1:
            qs.append(j)
        y = step(y, c)
    return tuple(qs), y


# --------------------------------------------------------------------------
# 2. Carry spectrum and the universal ladder, rebuilt from their definitions.
# --------------------------------------------------------------------------


def carry(qs) -> int:
    qs = tuple(qs)
    k = len(qs)
    return sum(3 ** (k - 1 - i) * 2**q for i, q in enumerate(qs))


def spectrum(a: int, k: int) -> list[int]:
    return sorted(carry(q) for q in itertools.combinations(range(a), k))


def phi(e: tuple[int, ...]) -> Fraction:
    """Phi(e) = 4 * sum_j (3/2)^j (2^{e_j} - 1)."""
    return sum(
        (Fraction(3, 2) ** j) * (2 ** e[j] - 1) for j in range(len(e))
    ) * 4


def universal_ladder(height: int, length: int) -> list[Fraction]:
    """U restricted to sequences with e_0 <= height, support length <= length."""
    vals: set[Fraction] = set()

    def rec(prefix: tuple[int, ...], cap: int) -> None:
        vals.add(phi(prefix))
        if len(prefix) == length:
            return
        for e in range(cap, 0, -1):
            rec(prefix + (e,), e)

    rec((), height)
    return sorted(vals)


def caps(a: int, k: int) -> tuple[Fraction, Fraction, Fraction]:
    """(B_H, B_L, B) in normalized coordinates, per universal_ladder_lemma.md."""
    h = a - k
    b_h = Fraction(4 * (2 ** (h + 1) - 1))
    b_l = 8 * (Fraction(3, 2) ** (k + 1) - 1)
    return b_h, b_l, min(b_h, b_l)


# --------------------------------------------------------------------------
# 3. MCLD prefix walk, transcribed from mcld_program.md's stated rule.
# --------------------------------------------------------------------------


def three_free(n: int) -> int:
    while n % 3 == 0:
        n //= 3
    return n


def mcld_prefix(x: int, c: int, crossings: int):
    """n_r, f_r, x_{n_r}, L'_r = lcm_nu v_nu, and the per-block table."""
    from math import lcm

    cur, n, f, modulus, blocks = x, 0, 0, 1, []
    for _ in range(crossings):
        start = cur
        s = 0
        while cur & 1:
            cur = (3 * cur + c) // 2
            s += 1
        d = 0
        while cur % 2 == 0:
            cur //= 2
            d += 1
        u = (start + c) >> s
        v = three_free(u)
        modulus = lcm(modulus, v)
        blocks.append((start, s, d, u, v, cur))
        n += s + d
        f += s
    return n, f, cur, modulus, blocks


# ==========================================================================
print("=" * 74)
print("A. TWIN (K,A)=(7,11), c=-1 -- dynamics-first census (no word enumeration)")
print("=" * 74)

twin_cycles = cycle_census(-1, 400)
sel = []
for key, cyc in twin_cycles.items():
    x0 = min(cyc)
    qs, end = orbit_word(x0, -1, len(cyc))
    if end == x0 and len(cyc) == 11 and len(qs) == 7:
        sel.append((x0, cyc, qs))
print(f"  positive 3n-1 cycles with elements <= 400 : {len(twin_cycles)}")
for key, cyc in sorted(twin_cycles.items(), key=lambda kv: min(kv[1])):
    q, _ = orbit_word(min(cyc), -1, len(cyc))
    print(f"    cycle least={min(cyc):4d}  A={len(cyc):3d}  K={len(q):3d}  {cyc}")
check("exactly one (K,A)=(7,11) twin cycle found by dynamics", len(sel) == 1)
if sel:
    x0, cyc, qs = sel[0]
    print(f"  the (7,11) cycle, as a set : {cyc}")
    print(f"  its word from x0={x0}      : {qs}")
    filed = [17, 25, 34, 37, 41, 55, 61, 68, 82, 91, 136]
    check(
        "its 11 orbit values are exactly the filed twin closure list",
        cyc == filed,
        f"{cyc}",
    )
    # Each rotation is one filed "hit x"; check the closure equation for each.
    signed_delta = 2**11 - 3**7
    ok = True
    rows = []
    for v in cyc:
        w, end = orbit_word(v, -1, 11)
        s = carry(w)
        ok &= end == v and len(w) == 7 and (-1) * s == v * signed_delta
        rows.append((v, w, s))
    check(
        "every rotation closes and satisfies x*(2^A-3^K) = c*S(w) with c=-1",
        ok,
        f"signed_Delta={signed_delta}",
    )
    print(f"  sample rotation rows (x, word, S(w)) : {rows[:3]} ...")
    check("S(w)/139 == x for each rotation", all(s == 139 * v for v, _, s in rows))
    # Upper gap at each hit is zero, by definition of a hit.
    values = spectrum(11, 7)
    gaps = []
    for v in cyc:
        t = 139 * v
        i = bisect.bisect_left(values, t)
        gaps.append(values[i] - t)
    check("all eleven upper gaps are zero", set(gaps) == {0}, f"gaps={set(gaps)}")

# ==========================================================================
print()
print("=" * 74)
print("B. POSITIVE SATURATION (K,A)=(5,8), c = Delta = 13 -- dynamics-first")
print("=" * 74)

delta58 = 2**8 - 3**5
print(f"  Delta = 2^8 - 3^5 = {delta58}  (positive: {delta58 > 0})")
sat_cycles = cycle_census(delta58, 6000)
eight_five = []
for key, cyc in sat_cycles.items():
    x0 = min(cyc)
    qs, end = orbit_word(x0, delta58, len(cyc))
    if end == x0 and len(cyc) == 8 and len(qs) == 5:
        eight_five.append(cyc)
print(f"  positive 3n+13 cycles with elements <= 6000 : {len(sat_cycles)}")
print(f"  of those with A=8 total steps and K=5 odd   : {len(eight_five)}")
words_from_dynamics = set()
for cyc in eight_five:
    for v in cyc:
        w, end = orbit_word(v, delta58, 8)
        if end == v and len(w) == 5:
            words_from_dynamics.add(w)
all_words = set(itertools.combinations(range(8), 5))
print(f"  distinct words realised by those cycles      : {len(words_from_dynamics)}")
print(f"  C(8,5) = {len(all_words)} words in the cell")
check(
    "every one of the 56 words is realised by an actual positive 3n+13 cycle",
    words_from_dynamics == all_words,
    f"missing={sorted(all_words - words_from_dynamics)}",
)
check("Delta > 0 at the saturation cell", delta58 > 0)
# and the arithmetic reason: x = S(w) because c = Delta.
check(
    "for every word, x = S(w) is the cycle value at that word position",
    all(carry(w) in set().union(*[set(c) for c in eight_five]) for w in all_words),
)
print(f"  gcd(c, Delta) at the saturation cell = {__import__('math').gcd(delta58, delta58)}"
      f"  (NOT primitive: the honest caveat the adjudication states)")

# ==========================================================================
print()
print("=" * 74)
print("C. COORDINATE COLLAPSE (1)-(3): normalised spectrum == U below the cap")
print("=" * 74)

for (a, k) in [(8, 5), (11, 7), (9, 4), (12, 8), (10, 3), (13, 9)]:
    b_h, b_l, b = caps(a, k)
    m = 3**k - 2**k
    s = 2 ** (k - 3) if k >= 3 else Fraction(1, 2 ** (3 - k))
    norm = sorted(Fraction(v - m, 1) / s for v in spectrum(a, k))
    below = [v for v in norm if v < b]
    u = [v for v in universal_ladder(a - k + 2, k + 2) if v < b]
    check(
        f"(A,K)=({a},{k}) normalised-cell prefix == U cap[0,B), B={b}",
        below == u,
        f"|prefix|={len(below)} B_H={b_h} B_L={b_l}",
    )

print("  -- and the three displayed equivalences, exhaustively, at (A,K)=(8,5):")
a, k = 8, 5
m, s = 3**k - 2**k, 2 ** (k - 3)
b_h, b_l, b = caps(a, k)
vals = spectrum(a, k)
u_all = universal_ladder(a - k + 2, k + 2)
eq1 = eq2 = eq3 = 0
for y in range(m, vals[-1] + 1):
    z = Fraction(y - m, s)
    if not z < b:
        continue
    in_c = y in set(vals)
    in_u = z in set(u_all)
    assert in_c == in_u, (y, z, in_c, in_u)
    eq1 += 1
    # (2): gap identity
    i = bisect.bisect_left(vals, y)
    if i < len(vals):
        g_direct = vals[i] - y
        ups = [uu for uu in u_all if uu >= z]
        if ups and (Fraction(g_direct, s) + z) < b:
            assert Fraction(g_direct, s) == min(ups) - z, (y, g_direct)
            eq2 += 1
    # (3): integrality dichotomy
    if i < len(vals):
        g = vals[i] - y
        assert (g > 0) == (g >= 1) == (y not in set(vals))
        eq3 += 1
check(f"(1) membership equivalence verified at {eq1} integer targets below cap", eq1 > 0)
check(f"(2) gap identity verified at {eq2} targets below cap", eq2 > 0)
check(f"(3) integrality dichotomy verified at {eq3} targets", eq3 > 0)

# ==========================================================================
print()
print("=" * 74)
print("D. AFFINE COVARIANCE of the one-sided gaps -- widened beyond the attack")
print("=" * 74)


def gaps(values: list[int], t: int):
    lo = bisect.bisect_right(values, t) - 1
    hi = bisect.bisect_left(values, t)
    if lo < 0 or hi >= len(values):
        return None
    return t - values[lo], values[hi] - t


cmp_count = 0
for (a, k) in [(8, 5), (9, 5), (10, 6), (11, 7)]:
    d = 2**a - 3**k
    if d == 0:
        continue
    vals = spectrum(a, k)
    for x in range(1, max(1, abs(vals[-1] // d)) + 1):
        t = x * d
        base = gaps(vals, t)
        if base is None:
            continue
        for q in (2, 3, 5, 7, 11, abs(d)):
            scaled = sorted(q * v for v in vals)
            assert gaps(scaled, q * t) == (q * base[0], q * base[1])
            cmp_count += 1
        refl = sorted(-v for v in vals)
        assert gaps(refl, -t) == (base[1], base[0])
        cmp_count += 1
check(f"covariance law holds in {cmp_count} independent comparisons", cmp_count > 452,
      "positive scale multiplies both gaps; negative scale exchanges them")

# ==========================================================================
print()
print("=" * 74)
print("E. MCLD TAIL-SCOPE WITNESSES, rebuilt from mcld_program.md's stated rule")
print("=" * 74)

full_a, full_k, x, crossings = 13, 8, 347, 2
n, f, x_n, modulus, blocks = mcld_prefix(x, 1, crossings)
a_r, k_r = full_a - n, full_k - f
t_x = (pow(2, full_a - n, modulus) * x - pow(3, k_r, modulus) * x_n) % modulus
print(f"  start x={x}, c=+1, {crossings} complete crossing blocks")
for (st, s_, d_, u_, v_, en) in blocks:
    print(f"    block start={st:5d} s={s_} d={d_} u={u_:5d} v_3free={v_:5d} end={en:5d}")
print(f"  n_r={n} f_r={f} x_(n_r)={x_n} L'_r={modulus}")
print(f"  residual cell (k_r,a_r)=({k_r},{a_r})   t_x(r)={t_x}")
lhs = modulus * 2 ** (n - f) * 3**f
rhs = 2 ** (2 * full_a - full_k)
print(f"  collapse criterion  L'_r*2^(sum d)*3^(sum s) = {lhs}  >=  2^(2A-K) = {rhs}"
      f"  -> {lhs >= rhs}")
check("collapse criterion holds at the toy row", lhs >= rhs)
spec = spectrum(a_r, k_r)
print(f"  max C({a_r},{k_r}) = {spec[-1]};  L'_r > max C : {modulus > spec[-1]}")
check("L'_r exceeds the residual spectrum maximum", modulus > spec[-1])
hits = [q for q in itertools.combinations(range(a_r), k_r) if carry(q) == t_x]
print(f"  words in C({a_r},{k_r}) with carry == t_x(r) : {hits}")
check("the tail target is a unique actual carry", len(hits) == 1)
dev = t_x - (3**k_r - 2**k_r)
bh, bl, bb = caps(a_r, k_r)
print(f"  tail deviation t_x - m_k = {dev};  D_H = {bh * 2**(k_r-3)}"
      f"  D_L = {bl * 2**(k_r-3)}  first cap = {bb * 2**(k_r-3)}")
check(
    "tail deviation exceeds BOTH cap thresholds (height and support)",
    Fraction(dev) > bh * 2 ** (k_r - 3) and Fraction(dev) > bl * 2 ** (k_r - 3),
    f"dev={dev} > D_H={bh * 2**(k_r-3)} and > D_L={bl * 2**(k_r-3)}",
)

print()
print("  affine crossing-boundary witness, rebuilt by dynamics:")
sat_a, sat_k = 11, 6
sat_delta = 2**sat_a - 3**sat_k
x3 = 1361
w3, end3 = orbit_word(x3, sat_delta, sat_a)
orb = []
y = x3
for _ in range(sat_a):
    orb.append(y)
    y = step(y, sat_delta)
print(f"  cell (K,A)=({sat_k},{sat_a}) Delta=c={sat_delta}; x={x3}")
print(f"  orbit = {orb}")
print(f"  word  = {w3}; closes: {end3 == x3}; least element: {min(orb) == x3}")
check("(6,11) c=Delta=1319 word closes on its least element",
      end3 == x3 and min(orb) == x3 and w3 == (0, 1, 2, 4, 6, 9))
check("word has minimal period A=11 (no proper rotation symmetry)",
      all((tuple(orb[i:] + orb[:i]) != tuple(orb)) for i in range(1, sat_a)))
full_dev = x3 - (3**sat_k - 2**sat_k)
fbh, fbl, fbb = caps(sat_a, sat_k)
print(f"  full deviation = {full_dev}; first cap = {fbb * 2**(sat_k-3)}"
      f" -> below: {Fraction(full_dev) < fbb * 2**(sat_k-3)}")
check("full carry sits below its universal-prefix cap",
      Fraction(full_dev) < fbb * 2 ** (sat_k - 3))
split = 4
tail_w = tuple(q - split for q in w3 if q >= split)
tail_s = carry(tail_w)
tk, ta = len(tail_w), sat_a - split
tdev = tail_s - (3**tk - 2**tk)
tbh, tbl, tbb = caps(ta, tk)
print(f"  split at n={split} (a crossing boundary: {split in w3 and split-1 not in w3})")
print(f"  tail word={tail_w} tail cell (K,A)=({tk},{ta}) S(V)={tail_s}"
      f" deviation={tdev}")
print(f"  tail D_H = {tbh * 2**(tk-3)}   tail D_L = {tbl * 2**(tk-3)}"
      f"   first cap = {tbb * 2**(tk-3)}")
check("tail carry sits ABOVE its own universal-prefix cap (TC fails here)",
      Fraction(tdev) > tbb * 2 ** (tk - 3))
print("  NOTE: this witness violates the SUPPORT cap D_L=65/2 only "
      f"(height cap D_H={tbh * 2**(tk-3)} is not violated); the literal +1 "
      "witness above violates both.")

# ==========================================================================
print()
print("=" * 74)
print("F. CORNER COROLLARY inequalities (6)-(11), re-derived symbolically")
print("=" * 74)

K = 205632218873398596256
A = 325919355854421968365
h = A - K
t0 = 11235001691093021257301
Xstar = 17233559145553948757361
print(f"  corner cell K={K}")
print(f"             A={A}   h=A-K={h}")
check("X*/t0 < 767/500 by exact cross multiplication",
      Xstar * 500 < 767 * t0, f"{Xstar*500} < {767*t0}")
# (7)-(10) as pure rational inequalities in 2^A, 2^K with 3^K < 2^A.
c8 = Fraction(35, 64) - Fraction(267, 500)
print(f"  (8) coefficient 35/64 - 267/500 = {c8} (= 103/8000: {c8 == Fraction(103,8000)})")
check("(8) 103/8000 * 2^A > 9/4 * 2^K holds for h >= 8",
      Fraction(103, 8000) * 2**8 > Fraction(9, 4), f"needs 2^h > {Fraction(9,4)/Fraction(103,8000)}")
tail_sum = sum(Fraction(3**j, 2 ** (j + 1)) for j in range(2, 9))
print(f"  (9) (D_7-D_0)/2^K = sum_(j=2..8) 3^j/2^(j+1) = {tail_sum} = {float(tail_sum):.4f} < 37")
check("(9) D_7 - D_0 < 37 * 2^K", tail_sum < 37)
print(f"  (10) (D_H-D_0)/2^K = 29/64*2^h + 3/4; at h=7 that is "
      f"{Fraction(29,64)*128 + Fraction(3,4)} > 37")
check("(10) D_H - D_0 > 37 * 2^K already at h = 7",
      Fraction(29, 64) * 2**7 + Fraction(3, 4) > 37)
check("corner h is astronomically above both thresholds", h > 8)
# D_H < D_L at the corner needs (499/1000) 3^K > 2^K, i.e. (3/2)^K > 1000/499.
check("D_H < D_L at the corner (height is the first cap)",
      Fraction(3, 2) ** 20 > Fraction(1000, 499),
      "(3/2)^K > 1000/499 already at K=20; corner K is ~2e20")

# ==========================================================================
print()
print("=" * 74)
if FAILS:
    print(f"CONVERGE_REDERIVE_FAIL: {FAILS}")
    raise SystemExit(1)
print("CONVERGE_REDERIVE_OK -- all independent re-derivations agree")
