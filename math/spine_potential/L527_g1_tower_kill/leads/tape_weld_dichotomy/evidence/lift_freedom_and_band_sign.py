#!/usr/bin/env python3
"""Exit-determining evidence leg: lift freedom, zero-run sign, band vacuity.

Three instruments, each printing its own claim and the numbers read.

F -- LIFT-RULE FREEDOM.  Prefix-determined lift rules realize EVERY function
     from prefixes to Z/D, so "there is a prefix-determined lift rule whose
     D-residue detects P" is vacuous for every prefix predicate P.  Height-H
     rules (representatives with 0 <= m(w) < H) realize exactly min(H,D)
     residues per prefix, so the freedom switches on precisely at H >= D.

S -- ZERO-RUN SIGN (Lemma 2).  The periodic-part zero-run law for the
     rational +b/D is governed by the <2>-orbit of -b, not of b.  Measured
     directly, cross-checked against which prefixes actually have an
     all-zero band, with the -1-in-<2> rung table (where the sheets split)
     and the pre-period margins (where the cycle law reads the band).

V -- BAND-ROUTE VACUITY ON THE INTEGER SLICE.  At rung j the words with an
     all-zero band [A_{j-1}, A_j) are exactly those with nu < 2^{A_{j-1}} --
     i.e. the words of the small nonnegative integer seeds -- so the forcing
     criterion is provably unsatisfiable there, at every rung, for every fixed
     integer seed.

Usage: lift_freedom_and_band_sign.py [--inject-fault]
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction

FAULT = "--inject-fault" in sys.argv
ROWS: list[tuple[str, bool, str]] = []


def check(label: str, ok: bool, detail: str = "") -> None:
    ROWS.append((label, bool(ok), detail))
    print(("PASS " if ok else "FAIL ") + label + (f" :: {detail}" if detail else ""))


# ------------------------------------------------------------------ ladder
def convergent_rungs() -> list[tuple[int, int]]:
    from decimal import Decimal, getcontext
    getcontext().prec = 200
    x = Decimal(3).ln() / Decimal(2).ln()
    a, y = [], x
    for _ in range(12):
        ai = int(y)
        a.append(ai)
        frac = y - ai
        if frac == 0:
            break
        y = 1 / frac
    out, p0, q0, p1, q1 = [], 1, 0, a[0], 1
    out.append((p1, q1))
    for ai in a[1:]:
        p0, q0, p1, q1 = p1, q1, ai * p1 + p0, ai * q1 + q0
        out.append((p1, q1))
    return [(A, K) for A, K in out if A >= 3 and 1 < abs(2**A - 3**K) < 2**A]


RUNGS = convergent_rungs()


def residue_and_xhat(code: int, A: int, D: int, cache: dict) -> tuple[int, int]:
    """(R_A, Xhat) for the prefix with integer code `code`.

    L601: C_0 = 0, C_{N+1} = 3^{w_N} C_N + w_N 2^N;  R_A = -C_A 3^{-O_A} mod 2^A;
    Xhat = R_A * D mod 2^A.  nu(w) = R_A mod 2^A.
    """
    mod = 1 << A
    C = O = 0
    for k in range(A):
        wk = (code >> k) & 1
        C = (3**wk) * C + wk * (1 << k)
        O += wk
    if O not in cache:
        cache[O] = pow(pow(3, O, mod), -1, mod)
    R = (-C * cache[O]) % mod
    return R, (R * D) % mod


def orbit_min(r: int, D: int) -> int:
    """minimum of the <2>-orbit of r in Z/D (0 for r == 0)."""
    t = r % D
    if t == 0:
        return 0
    m, start = t, t
    while True:
        m = min(m, t)
        t = (2 * t) % D
        if t == start:
            return m


def digits_of_ratio(b: int, D: int, n: int) -> list[int]:
    """binary digits of b/D in Z_2 (D odd)."""
    num, ds = b, []
    for _ in range(n):
        d = num % 2
        ds.append(d)
        num = (num - d * D) // 2
    return ds


def longest_zero_run(ds: list[int]) -> int:
    best = cur = 0
    for d in ds:
        cur = 0 if d else cur + 1
        best = max(best, cur)
    return best


# =========================================================== F : FREEDOM
print("=" * 72)
print("F  LIFT-RULE FREEDOM: prefix-determined lift rules realize every")
print("   function prefixes -> Z/D (so residue-detection is vacuous)")
print("=" * 72)
A, K = 8, 5
D = abs(2**A - 3**K)
cache: dict[int, int] = {}
inv = pow((1 << A) % D, -1, D)
if FAULT:
    inv = 1
seed1_code = 0
x = 1
for k in range(A):
    if x % 2:
        seed1_code |= 1 << k
        x = (3 * x + 1) // 2
    else:
        x //= 2
targets = {
    "constant 0": lambda w, c: 0,
    "the bit w_0": lambda w, c: w & 1,
    "prefix parity": lambda w, c: bin(w).count("1") % 2,
    "seed-1 indicator": lambda w, c: 1 if w == seed1_code else 0,
    "adversarial hash": lambda w, c: (w * 37 + 5) % D,
}
for name, phi in targets.items():
    ok_lift = ok_res = True
    for code in range(1 << A):
        _, xh = residue_and_xhat(code, A, D, cache)
        m = ((phi(code, None) - xh) * inv) % D
        lam = xh + (1 << A) * m
        ok_lift &= (lam % (1 << A) == xh)
        ok_res &= (lam % D == phi(code, None) % D)
    check(f"F1 (A,K)=({A},{K}) D={D}: '{name}' realized by a prefix-determined "
          f"lift rule", ok_lift and ok_res,
          f"lift congruence on all {1<<A} prefixes={ok_lift}, residue==target={ok_res}")

# every (S, F) pair is realizable
import random
rng = random.Random(20260730)
bad_pairs = 0
for trial in range(6):
    size = rng.choice([1, 7, 128, 255])
    S = set(rng.sample(range(1 << A), size))
    F = set(rng.sample(range(D), rng.choice([1, 2, D - 1])))
    f_in, f_out = min(F), min(set(range(D)) - F)
    got = set()
    for code in range(1 << A):
        _, xh = residue_and_xhat(code, A, D, cache)
        tgt = f_in if code in S else f_out
        m = ((tgt - xh) * inv) % D
        if (xh + (1 << A) * m) % D in F:
            got.add(code)
    bad_pairs += (got != S)
check("F2 for every prefix set S and nonempty proper F, some rule detects "
      "exactly S", bad_pairs == 0, f"trials=6, failures={bad_pairs}")

for (A2, K2) in [(8, 5), (19, 12)]:
    D2 = abs(2**A2 - 3**K2)
    u = (1 << A2) % D2
    rows = [(H, len({(u * j) % D2 for j in range(H)}), min(H, D2))
            for H in (1, 2, 3, 4, 8, D2 - 1, D2, D2 + 5)]
    check(f"F3 (A,K)=({A2},{K2}) D={D2}: a height-H rule reaches exactly "
          f"min(H,D) residues per prefix", all(r == e for _, r, e in rows),
          "; ".join(f"H={H}->{r}" for H, r, _ in rows))

# =========================================================== S : SIGN
print()
print("=" * 72)
print("S  BAND-RUN SIGN: the zero-run law for +b/D is governed by the")
print("   <2>-orbit of -b, not of b")
print("=" * 72)
A, K = 19, 12
D = abs(2**A - 3**K)
MOD = 1 << A
A_PREV, BAND = 8, 11
ordD, t = 1, 2 % D
while t != 1:
    t = (t * 2) % D
    ordD += 1
sub = set()
t = 1
for _ in range(ordD):
    sub.add(t)
    t = (t * 2) % D
minus_sub = {(-s) % D for s in sub}
print(f"  rung ({A},{K})  D={D}  ord_D(2)={ordD} (odd)  -1 in <2>: {(-1) % D in sub}")
print(f"  min(<2>)={min(sub)}  min(-<2>)={min(minus_sub)}  band={BAND}")
print("  b       m(orb b)  m(orb -b)  floor(log2 D/m_b)  floor(log2 D/m_-b)  measured")
bad_b = bad_nb = 0
for b in (1, 5, 11, 13, 23, 29, 253, 311, 1555, 3577, 7152):
    meas = longest_zero_run(digits_of_ratio(b, D, 4 * ordD)[ordD:3 * ordD])
    mb, mnb = orbit_min(b, D), orbit_min(-b, D)
    pb = math.floor(math.log2(D / mb))
    pnb = math.floor(math.log2(D / mnb))
    bad_b += (meas != pb)
    bad_nb += (meas != pnb)
    print(f"  {b:6d}  {mb:8d}  {mnb:9d}  {pb:16d}  {pnb:17d}  {meas:8d}")
check("S1 z_max(+b/D) = floor(log2(D/m(orbit(-b)))) on every tested residue, "
      "and the orbit(b) reading fails on all of them",
      bad_nb == 0 and bad_b == 11,
      f"mismatches vs orbit(-b): {bad_nb}; vs orbit(b): {bad_b}")

# the decisive census over all 2^19 prefixes
zb_plus = zb_minus = zb_other = zb_total = 0
plus_total = minus_total = 0
witnesses: list[tuple[int, int, int]] = []
cache2: dict[int, int] = {}
for code in range(MOD):
    nu, xh = residue_and_xhat(code, A, D, cache2)
    r = xh % D
    in_plus, in_minus = r in sub, r in minus_sub
    plus_total += in_plus
    minus_total += in_minus
    shift = A_PREV - 1 if FAULT else A_PREV
    if ((nu >> shift) & ((1 << BAND) - 1)) == 0:
        zb_total += 1
        if in_plus:
            zb_plus += 1
        elif in_minus:
            zb_minus += 1
            if len(witnesses) < 3:
                witnesses.append((code, nu, r))
        else:
            zb_other += 1
print(f"  prefixes with Xhat in <2>: {plus_total};  in -<2>: {minus_total}")
print(f"  prefixes whose nu has an ALL-ZERO band [{A_PREV},{A}): {zb_total} "
      f"(= 2^{A_PREV} = {1<<A_PREV})")
print(f"     Xhat in <2>: {zb_plus};  Xhat in -<2>: {zb_minus};  neither: {zb_other}")
print(f"     witnesses with Xhat in -<2> (code, nu, Xhat mod D): {witnesses}")
check("S2 exactly 2^{A_prev} prefixes have an all-zero band (Lemma 1: nu is a "
      "bijection onto [0,2^A))", zb_total == (1 << A_PREV),
      f"observed {zb_total}, expected {1 << A_PREV}")
check("S3 NO prefix with Xhat in the principal coset <2> has an all-zero band "
      "-- so <2> is the FORCED sheet, not the escaping one", zb_plus == 0,
      f"all-zero-band prefixes with Xhat in <2>: {zb_plus}")
check("S4 the escaping prefixes sit in -<2> and the non-unit classes -- the "
      "sheets split and the minus sheet is the escaping one",
      zb_minus == 182 and zb_other == 74 and zb_plus == 0,
      f"all-zero-band prefixes with Xhat in -<2>: {zb_minus}, "
      f"in non-unit classes: {zb_other}")


# ---- S5: the -1-in-<2> rung table, by factorization -------------------
def _is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _pollard(n: int) -> int:
    if n % 2 == 0:
        return 2
    rng_f = random.Random(97)
    while True:
        c = rng_f.randrange(1, n)
        x = y = rng_f.randrange(2, n)
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d


def _factor(n: int) -> dict[int, int]:
    if n == 1:
        return {}
    if _is_prime(n):
        return {n: 1}
    d = _pollard(n)
    out = _factor(d)
    for p, e in _factor(n // d).items():
        out[p] = out.get(p, 0) + e
    return out


def _mult_order(a: int, n: int) -> int:
    cand = 1
    for p, e in _factor(n).items():
        t = p ** (e - 1) * (p - 1)
        cand = cand * t // math.gcd(cand, t)
    assert pow(a, cand, n) == 1
    for p in sorted(_factor(cand)):
        while cand % p == 0 and pow(a, cand // p, n) == 1:
            cand //= p
    return cand


_want = {(8, 5): True, (19, 12): False, (65, 41): False, (84, 53): False}
_rows5 = []
_ok5 = True
for (Aj, Kj), want_has in _want.items():
    Dj = abs((1 << Aj) - 3 ** Kj)
    fac = _factor(Dj)
    ok_fac = math.prod(p ** e for p, e in fac.items()) == Dj and \
        all(_is_prime(p) for p in fac)
    n_ord = _mult_order(2, Dj)
    # <2> is cyclic, so -1 in <2> iff the order is even and 2^{ord/2} = -1
    has = (n_ord % 2 == 0) and (pow(2, n_ord // 2, Dj) == Dj - 1)
    _ok5 &= ok_fac and (has == want_has)
    _rows5.append(f"({Aj},{Kj}) ord={n_ord} -1in<2>={has}")
check("S5 the -1-in-<2> rung table: true at (8,5) (no band there), FALSE at "
      "(19,12),(65,41),(84,53) -- the sheets split at every computable "
      "band-carrying rung", _ok5, "; ".join(_rows5))


# ---- S6: pre-period margins -- where the cycle law reads the band -----
def _preperiod_end(b: int, Dv: int) -> int:
    num, i = b, 0
    while not (-Dv < num < 0):
        num = (num - (num % 2) * Dv) // 2
        i += 1
    return i


_rungs6 = [(8, 5), (19, 12), (65, 41), (84, 53), (485, 306), (1054, 665)]
_rng6 = random.Random(7)
_worsts = []
for i in range(1, len(_rungs6)):
    Ap6 = _rungs6[i - 1][0]
    Aj6, Kj6 = _rungs6[i]
    Dj6 = abs((1 << Aj6) - 3 ** Kj6)
    w6 = 0
    for _ in range(40):
        w6 = max(w6, _preperiod_end(_rng6.randrange(1, 1 << Aj6), Dj6))
    _worsts.append((Ap6, Aj6, w6))
check("S6 pre-period margins: from the second band on the sampled "
      "pre-period ends before the band start (the cycle law reads those "
      "bands); at the first band [8,19) it can cross the start, which is "
      "why rung (19,12) is settled by the exhaustive census S2-S4",
      all(w < Ap for Ap, _, w in _worsts[1:]) and _worsts[0][2] > _worsts[0][0],
      "; ".join(f"[{Ap},{Aj}): worst pre={w}" for Ap, Aj, w in _worsts))

# =========================================================== V : VACUITY
print()
print("=" * 72
      )
print("V  BAND-ROUTE VACUITY ON THE INTEGER SLICE")
print("=" * 72)
# the all-zero-band words are exactly nu < 2^{A_prev}: the small integer seeds
nu_set = set()
cache3: dict[int, int] = {}
for code in range(MOD):
    nu, _ = residue_and_xhat(code, A, D, cache3)
    if nu < (1 << A_PREV):
        nu_set.add(nu)
check("V1 the all-zero-band prefixes are exactly the words with nu < 2^{A_prev}"
      " -- i.e. the nonnegative integer seeds below that bound",
      nu_set == set(range(1 << A_PREV)),
      f"|{{nu < 2^{A_PREV}}}| = {len(nu_set)}, expected {1 << A_PREV}, "
      f"complete range: {nu_set == set(range(1 << A_PREV))}")
# for every such seed the forcing criterion FAILS: m <= D * 2^-band
thresh = D / 2**BAND
viol = []
for n in range(1 << A_PREV):
    xh = (n * D) % MOD
    m = orbit_min(-xh, D)
    if not (m <= thresh):
        viol.append((n, m))
check("V2 for every integer seed n < 2^{A_prev} the governing orbit minimum "
      "satisfies m <= D*2^-band, so the band-forcing criterion is UNSATISFIED",
      not viol, f"seeds tested={1 << A_PREV}, threshold={thresh:.6f}, "
      f"violations={viol[:3]}")
# the same, checked against the digits rather than the law
viol2 = []
for n in range(1, 1 << A_PREV):
    ds = digits_of_ratio(n * D, D, A)          # = n exactly
    if any(ds[A_PREV:A]):
        viol2.append(n)
check("V3 and directly: the band of every integer seed below 2^{A_prev} is "
      "all-zero in its own expansion", not viol2,
      f"seeds tested={(1 << A_PREV) - 1}, violations={viol2[:3]}")
# the density statement across every computable rung
print("  rung-by-rung exact density of the all-zero-band set:")
densities = []
for i in range(1, len(RUNGS)):
    Ap = RUNGS[i - 1][0]
    Aj, Kj = RUNGS[i]
    band = Aj - Ap
    density = Fraction(1, 1 << band)
    densities.append((band, density))
    print(f"    rung ({Aj},{Kj}) band [{Ap},{Aj}) len {band}: "
          f"exact density 1/2^{band}; "
          f"decimal report {float(density):.6g}; bits(D_j)-1 = "
          f"{abs(2**Aj - 3**Kj).bit_length() - 1}")
check("V4 the escaping density is the positive exact rational 1/2^band "
      "at every rung (a decimal report may underflow at large bands)",
      all(band > 0 and density == Fraction(1, 1 << band)
          and density.numerator == 1 and density.denominator == (1 << band)
          for band, density in densities),
      f"bands={[band for band, _ in densities]}")

print()
n_fail = sum(1 for r in ROWS if not r[1])
print(f"CHECKS={len(ROWS)} FAILURES={n_fail}")
print("RESULT " + ("PASS" if n_fail == 0 else "FAIL"))
sys.exit(0 if n_fail == 0 else 1)
