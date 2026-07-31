#!/usr/bin/env python3
"""Machine face for the menu-resolution law C2-C5.

Claims tested
-------------
C2  read(x) = 2 + v2(x - xi), and v2(x - xi) = d if d < rho, = rho if d > rho,
    >= rho+1 if d = rho, where d = v2(x+1), rho = v2(a - 4b) - 2.
C3  a germ of finite resolution rho reads the CONSTANT v2(a - 4b) at every
    anchor of depth > rho.
C4  a finite menu's max read is the constant max_j v2(a_j - 4b_j) once the
    depth passes max_j rho_j.
C5  a = 4b  <=>  read(x) = 2 + v2(x+1) identically (the trivial case).

Domain: germ grid b odd in {1,3,5,...,25} x a in 4*{1..400} with v2(a) >= 2,
anchors x = 2^d*m - 1 for d = 0..40 and a mantissa set disjoint from the
transfer-law probe's ranges (m odd in {1,3,...,999} plus five huge
mantissas).  Exact
Python integers throughout; rationals only via Fraction for the centre.

Falsifiers: any trichotomy mismatch; any depth>rho anchor whose read differs
from v2(a-4b); any finite-menu max read that is not the stated constant past
the menu's resolution; a = 4b failing to read 2 + v2(x+1); or a registered
mutation that does not fire.
"""

from __future__ import annotations

from fractions import Fraction

FAILS: list[str] = []
MUT: dict[str, int] = {}


def check(label: str, ok: bool, detail: str = "") -> None:
    print(f"[{'ok ' if ok else 'FAIL'}] {label}{(' :: ' + detail) if detail else ''}")
    if not ok:
        FAILS.append(label)


def v2(n: int) -> int:
    assert n != 0
    n = abs(n)
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def v2_frac(q: Fraction) -> int:
    """2-adic valuation of a nonzero rational."""
    assert q != 0
    return v2(q.numerator) - v2(q.denominator)


MANTISSAS = list(range(1, 1000, 2)) + [2**37 + 1, 2**53 - 1, 10**11 + 1, 3**23, 5**17]
GERMS = [
    (a, b)
    for b in range(1, 26, 2)
    for a in range(4, 1601, 4)
]
GERMS = [(a, b) for (a, b) in GERMS if v2(a) >= 2]

# ---------------------------------------------------------------- C1 + C2
tri_bad = 0
tri_cases = 0
knife_seen = 0
mut_wrong_branch = 0
for a, b in GERMS[::7]:
    xi = Fraction(-a, 4 * b)
    if a == 4 * b:
        rho = None                       # xi = -1 exactly: infinite resolution
    else:
        rho = v2_frac(xi + 1)
        assert rho == v2(a - 4 * b) - 2
    for d in range(0, 25):
        for m in MANTISSAS[::11]:
            x = 2**d * m - 1
            if 4 * b * x + a == 0:
                continue
            read = v2(4 * b * x + a)
            dist = v2_frac(Fraction(x) - xi)
            tri_bad += int(read != 2 + dist)
            dd = v2(x + 1) if x != -1 else 10**9
            if rho is None:
                tri_bad += int(read != 2 + dd)
            elif dd < rho:
                tri_bad += int(dist != dd)
            elif dd > rho:
                tri_bad += int(dist != rho)
            else:
                knife_seen += 1
                tri_bad += int(dist < rho + 1)
                # MUTATION: the capped rule applied on the knife edge
                mut_wrong_branch += int(dist != rho)
            tri_cases += 1
check(f"C1/C2 read = 2 + v2(x - xi) and the trichotomy, {tri_cases} (germ, anchor) pairs",
      tri_bad == 0, f"bad={tri_bad}")
check("the knife edge d = rho is realized in the grid (so the third branch is live)",
      knife_seen > 0, f"knife-edge cases={knife_seen}")
MUT["knife_edge_treated_as_capped"] = mut_wrong_branch

# ---------------------------------------------------------------- C3
c3_bad = 0
c3_cases = 0
for a, b in GERMS[::5]:
    if a == 4 * b:
        continue
    rho = v2(a - 4 * b) - 2
    for d in range(rho + 1, rho + 12):
        for m in MANTISSAS[::7]:
            x = 2**d * m - 1
            c3_bad += int(v2(4 * b * x + a) != v2(a - 4 * b))
            c3_cases += 1
check(f"C3 depth>rho anchors read the CONSTANT v2(a-4b), {c3_cases} pairs",
      c3_bad == 0, f"bad={c3_bad}")

# ---------------------------------------------------------------- C4
MENU = [(a, b) for (a, b) in GERMS[::37] if a != 4 * b][:9]
menu_const = max(v2(a - 4 * b) for a, b in MENU)
rho_max = max(v2(a - 4 * b) - 2 for a, b in MENU)
c4_bad = 0
c4_cases = 0
for d in range(rho_max + 1, rho_max + 15):
    for m in MANTISSAS[::5]:
        x = 2**d * m - 1
        got = max(v2(4 * b * x + a) for a, b in MENU)
        c4_bad += int(got != menu_const)
        c4_cases += 1
check(
    f"C4 the {len(MENU)}-germ menu's max read is the constant {menu_const} past depth {rho_max}, "
    f"{c4_cases} anchors",
    c4_bad == 0,
    f"bad={c4_bad}",
)
# MUTATION: claim the menu tracks the depth (2 + d) instead of the constant
MUT["menu_claimed_to_track_depth"] = sum(
    int(max(v2(4 * b * (2**d * m - 1) + a) for a, b in MENU) != 2 + d)
    for d in range(rho_max + 1, rho_max + 15)
    for m in MANTISSAS[::5]
)

# ---------------------------------------------------------------- C5
c5_bad = 0
c5_cases = 0
for b in range(1, 26, 2):
    a = 4 * b
    for d in range(0, 30):
        for m in MANTISSAS[::9]:
            x = 2**d * m - 1
            c5_bad += int(v2(4 * b * x + a) != 2 + v2(x + 1))
            c5_cases += 1
check(f"C5 a = 4b reads exactly 2 + v2(x+1) (the trivial re-denomination), {c5_cases} pairs",
      c5_bad == 0, f"bad={c5_bad}")
# MUTATION: the same identity asserted for a != 4b must fail
MUT["triviality_claimed_off_diagonal"] = sum(
    int(v2(4 * b * (2**d * m - 1) + a) != 2 + v2(2**d * m - 1 + 1))
    for (a, b) in GERMS[::53] if a != 4 * b
    for d in range(2, 12)
    for m in MANTISSAS[::17]
)

# ------------------------------------------- the committed germ, as a corollary
A = 21_805_902_836
B = 3**19 - 2**30
rho_committed = v2(A - 4 * B) - 2
check("committed (19,30) germ has resolution rho = 1", rho_committed == 1)
check(
    "=> C2 reproduces DERIVATION eq (21) d>=2 read 3, eq (21) d=1 read >=4, eq (22) exit read 2",
    all(v2(4 * B * (2**d * m - 1) + A) == 3 for d in range(2, 30) for m in MANTISSAS[::13])
    and all(v2(4 * B * (2 * m - 1) + A) >= 4 for m in MANTISSAS[::13])
    and all(v2(4 * B * (3**d * m - 1) + A) == 2 for d in range(1, 20) for m in MANTISSAS[::13]),
)

# ---------------------------------------------------------------- mutations
print("\nmutation controls (each must be nonzero):")
for name, count in sorted(MUT.items()):
    print(f"   {name} = {count}")
dead = [name for name, count in MUT.items() if count == 0]
check("every registered mutation fired", not dead, f"silent={dead}")

print("\n== tally ==")
print(f"failures: {len(FAILS)}" + (f" -> {FAILS}" if FAILS else ""))
print("VERDICT:", "PASS menu_resolution_check" if not FAILS else "FAILURES PRESENT")
raise SystemExit(1 if FAILS else 0)
