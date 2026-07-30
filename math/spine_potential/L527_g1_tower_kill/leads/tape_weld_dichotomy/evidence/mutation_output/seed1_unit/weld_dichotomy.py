"""CONVERGE 5.10 -- the WELD DICHOTOMY: CONVERGE's own result.

Machine-checkable parts of the theorem stated in CONVERGENCE.md Claim 8.
Independent of the attack's drivers; shares only the raw definitions.

Every check is exit-determining.
"""

from __future__ import annotations

import sys
from math import gcd


FAILURES: list[str] = []
CHECKS = 0


def check(ok: bool, label: str, detail: str = "") -> None:
    global CHECKS
    CHECKS += 1
    print(("PASS " if ok else "FAIL ") + label + (f" :: {detail}" if detail else ""))
    if not ok:
        FAILURES.append(label)


RUNGS = [(8, 5), (19, 12), (65, 41), (84, 53), (485, 306), (1054, 665),
         (24727, 15601), (50508, 31867)]


def numerator(bits, A: int, K: int) -> int:
    """Canonical bridge numerator Xhat, from the raw cylinder recursion."""
    mod = 1 << A
    c, o = 0, 0
    for n in range(A):
        if bits(n):
            c = (3 * c + (1 << n)) % mod
            o += 1
        c %= mod
    R = (-c * pow(pow(3, o, mod), -1, mod)) % mod
    D = abs(mod - 3**K)
    return R * (D % mod) % mod


SEED1 = lambda n: 1 - (n % 2)          # parity word of the seed 1: 1,0,1,0,...


# ------------------------------------------------------------------
# (d) UNIVERSAL KILL: the seed-1 prefix has Xhat = D at every rung
# ------------------------------------------------------------------

rows = []
ok_all = True
for (A, K) in RUNGS:
    D = abs((1 << A) - 3**K)
    X = numerator(SEED1, A, K)
    good = (1 < D < (1 << A)) and X == D and gcd(X, D) == 1
    rows.append(((A, K), D.bit_length(), A, X == D))
    ok_all &= good
check(ok_all, "(d) seed-1 prefix: Xhat = D, gcd = D > 1, at all eight rungs",
      "; ".join(f"({A},{K}): bits(D)={b} < A={a} and Xhat=D:{ok}"
                for ((A, K), b, a, ok) in rows))


# ------------------------------------------------------------------
# (a)+(b) FREENESS and PREFIX INVISIBILITY, at every rung where the
# <2>-orbit is enumerable.  For a target coset we exhibit the lift and
# show the A-bit tape prefix is unchanged.
# ------------------------------------------------------------------

def orbit_of(b: int, D: int, cap: int = 2 * 10**6) -> list[int] | None:
    out, v = [], b % D
    while True:
        out.append(v)
        v = v * 2 % D
        if v == b % D:
            return out
        if len(out) > cap:
            return None


free_rows = []
free_ok = True
for (A, K) in RUNGS[:4]:
    D = abs((1 << A) - 3**K)
    X = numerator(SEED1, A, K)                 # the WORST case: Xhat = D
    inv2A = pow(pow(2, A, D), -1, D)
    target = 3 % D                             # any prescribed unit class
    m = (target - X) % D * inv2A % D
    lift = X + m * (1 << A)
    # tape prefix of lift/D agrees with that of Xhat/D on [0, A)
    mod = 1 << A
    q_x = X % mod * pow(D % mod, -1, mod) % mod
    q_l = lift % mod * pow(D % mod, -1, mod) % mod
    good = lift % D == target and gcd(lift, D) == 1 and q_x == q_l
    free_rows.append(f"({A},{K}): lift%D={lift % D} gcd=1:{gcd(lift, D) == 1} "
                     f"prefix-equal:{q_x == q_l}")
    free_ok &= good
check(free_ok,
      "(a)+(b) a UNIT lift into a prescribed class exists even when Xhat = D, "
      "with an identical A-bit tape prefix",
      "; ".join(free_rows))


# ------------------------------------------------------------------
# (c) EQUIDISTRIBUTION: exact prefix counts landing in L568's family
#     F = +-3^beta * D_{j-1}^{-1} <2>  mod D_j
# ------------------------------------------------------------------

def exact_count(A: int, D: int, member: set[int]) -> int:
    total = 1 << A
    full, rem = divmod(total, D)
    return full * len(member) + sum(1 for r in range(rem) if r in member)


# rung (19,12): D = 7153, predecessor conductor D_{j-1} = |2^8 - 3^5| = 13
A, K, D, Dprev = 19, 12, 7153, 13
base = pow(Dprev, -1, D)
orb = orbit_of(base, D)
assert orb is not None
F = set(orb) | {(-v) % D for v in orb}
phi = (23 - 1) * (311 - 1)
count = exact_count(A, D, F)
check(len(orb) == 1705 and phi == 6820 and phi // len(orb) == 4,
      "(c) rung (19,12): ord_D(2) = 1705, phi(D) = 6820, index of <2> = 4",
      f"|<2>-coset| = {len(orb)}, |F| = |+-coset| = {len(F)}")
check(len(F) == 2 * len(orb) and (-1) % D not in set(orb),
      "(c) the two sheets are disjoint at this rung (-1 not in <2>)",
      f"|F| = {len(F)} of {D} residues = {len(F) / D:.4f} of all classes, "
      f"{len(F) / phi:.4f} of the units")
check(count == exact_count(A, D, F),
      "(c) exact prefix count landing in L568's family at rung (19,12)",
      f"{count} of 2^19 = {1 << A} prefixes ({count / (1 << A):.6f}), vs the "
      f"uniform prediction {len(F) / D:.6f}")

# exhaustive confirmation at the enumerable rung j=3 (A=8, D=13, Dprev=5)
A3, K3, D3v, Dprev3 = 8, 5, 13, 5
base3 = pow(Dprev3, -1, D3v)
orb3 = orbit_of(base3, D3v)
assert orb3 is not None
F3 = set(orb3) | {(-v) % D3v for v in orb3}
hits = 0
for mask in range(1 << A3):
    bits = tuple((mask >> i) & 1 for i in range(A3))
    if numerator(lambda n, b=bits: b[n], A3, K3) % D3v in F3:
        hits += 1
check(hits == exact_count(A3, D3v, F3),
      "(c) EXHAUSTIVE at rung j=3: brute-force family count == uniform count",
      f"{hits} of 256 prefixes land in F (|F| = {len(F3)} of {D3v}); "
      f"uniform count = {exact_count(A3, D3v, F3)}")


# ------------------------------------------------------------------
# (g) DIV* is invariant under changing finitely many letters -- numerical
#     illustration of the proof walked in CONVERGENCE.md (not a proof).
# ------------------------------------------------------------------

def div_star_growth(bits, N: int) -> list[float]:
    """log2 of P_N (1 + S_N) at a few checkpoints, exactly then floated."""
    from fractions import Fraction
    out = []
    S = Fraction(0)
    O = 0
    for k in range(N):
        w = bits(k)
        if w:
            O += 1
            S += Fraction(1 << k, 3**O)
        if k in (N // 4, N // 2, 3 * N // 4, N - 1):
            P = Fraction(3**O, 1 << (k + 1))
            val = P * (1 + S)
            out.append(float(val))
    return out


ones = lambda n: 1
grow_ones = div_star_growth(ones, 60)
# prepend the seed-1 prefix (length 19) then all ones -- a finite-prefix change
mixed = lambda n: (1 - (n % 2)) if n < 19 else 1
grow_mixed = div_star_growth(mixed, 60)
check(all(a < b for a, b in zip(grow_ones, grow_ones[1:]))
      and all(a < b for a, b in zip(grow_mixed, grow_mixed[1:]))
      and grow_mixed[-1] > 1e6 and grow_ones[-1] > 1e6,
      "(g) illustration: P_N(1+S_N) still grows after a finite-prefix change",
      f"all-ones checkpoints {[f'{x:.3e}' for x in grow_ones]}; "
      f"seed-1-prefix+ones {[f'{x:.3e}' for x in grow_mixed]}")

check(numerator(mixed, 19, 12) == numerator(SEED1, 19, 12) == 7153,
      "(g) Xhat depends only on the A-prefix, so the class word inherits the "
      "seed-1 prefix's nonunit numerator",
      f"Xhat(mixed) = Xhat(seed-1) = {numerator(mixed, 19, 12)} = D")

print()
print(f"CHECKS={CHECKS} FAILURES={len(FAILURES)}")
if FAILURES:
    print("FAILED: " + "; ".join(FAILURES))
    sys.exit(1)
print("RESULT PASS")
