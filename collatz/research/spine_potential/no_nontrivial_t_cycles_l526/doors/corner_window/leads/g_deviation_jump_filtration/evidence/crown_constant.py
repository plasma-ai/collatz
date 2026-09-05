#!/usr/bin/env python3
"""CONVERGE 121.2 extension N4: the crown side of the corner congruence, exactly.

Once the E=4 crown is pinned to beta + j*alpha (rung 11 / N3), every crown site
is an explicit 2-3 monomial in (Z/Delta)^*, because G^alpha = 3/2 and
G^beta = 4/3 there.  The crown's whole contribution to rung 1's congruence is
therefore one explicit RATIONAL constant per crown -- no G survives.

The identity is verified at a positive-Delta analogue cell in the same rotation
regime (A,K) = (27,17), where Delta is small enough to compute in, and the six
corner constants are then evaluated exactly.

Run:  python3 crown_constant.py [OUTDIR]
"""

from fractions import Fraction as F
import json
from pathlib import Path
import sys

checks: list[dict] = []
failures = 0


def check(name, cond, detail=""):
    global failures
    ok = bool(cond)
    failures += int(not ok)
    checks.append({"name": name, "ok": ok, "detail": detail})
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" :: {detail}" if detail else ""))


def modrat(fr: F, n: int) -> int:
    """A rational as a residue mod n (denominator must be invertible)."""
    return (fr.numerator * pow(fr.denominator, -1, n)) % n


# ---------------------------------------------------------------------------
# 1.  The presentation, checked in a real (Z/Delta)^* .
# ---------------------------------------------------------------------------
a, k = 27, 17                      # same regime as the corner: 2a>K, 2b>a, 3b>2a
al, be = a - k, 2 * k - a
D = 2 ** a - 3 ** k
u, v = 8, 5                        # k*u - a*v = 136 - 135 = 1
check("analogue cell is positive-Delta and in the corner rotation regime",
      D > 0 and 2 * al > k and 2 * be > al and 3 * be > 2 * al and k * u - a * v == 1,
      f"(A,K)=({a},{k}) alpha={al} beta={be} Delta={D}")

G = (pow(2, u, D) * pow(pow(3, v, D), -1, D)) % D
check("G^K = 2 and G^A = 3 in (Z/Delta)^*",
      pow(G, k, D) == 2 % D and pow(G, a, D) == 3 % D)
check("G^alpha = 3/2 and G^beta = 4/3 in (Z/Delta)^*",
      pow(G, al, D) == modrat(F(3, 2), D) and pow(G, be, D) == modrat(F(4, 3), D),
      "the two generators of the crown's monomial algebra")


def crown_site(j: int) -> int:
    """The site beta + j*alpha reduced into [0,K)."""
    return (be + j * al) % k


def crown_value_rational(j: int) -> F:
    """G^(site) as an explicit rational: (4/3)(3/2)^j 2^-t, t the wrap count."""
    t = (be + j * al - crown_site(j)) // k
    return F(4, 3) * F(3, 2) ** j * F(1, 2) ** t


bad = 0
for j in range(-6, 7):
    lhs = pow(G, crown_site(j), D)
    rhs = modrat(crown_value_rational(j), D)
    bad += int(lhs != rhs)
check("every crown site's G-power equals its explicit 2-3 rational",
      bad == 0, f"j=-6..6 violations={bad}")

# Discriminating control: perturb the wrap count by one and the identity must
# break at every j (the residues differ by a factor two).
bad_ctl = 0
for j in range(-6, 7):
    t = (be + j * al - crown_site(j)) // k
    wrong = F(4, 3) * F(3, 2) ** j * F(1, 2) ** (t + 1)
    bad_ctl += int(pow(G, crown_site(j), D) == modrat(wrong, D))
check("control: an off-by-one wrap count breaks the identity at every j",
      bad_ctl == 0, f"j=-6..6 spurious_matches={bad_ctl}")

# ---------------------------------------------------------------------------
# 2.  The six corner crowns as six explicit constants.
# ---------------------------------------------------------------------------
CROWNS = [
    ((2, 1, 0), (0, 1, 0)),
    ((0, -1, -2), (1, 0, 0)),
    ((1, 0, -1, -2), (0, 0, 0, 0)),
    ((3, 2, 1, 0), (0, 0, 0, 0)),
    ((0, -1, -2, -4), (0, 0, 0, 0)),
    ((0, -2, -3, -4), (0, 0, 0, 0)),
]
A_C = 325919355854421968365
K_C = 205632218873398596256
AL_C, BE_C = A_C - K_C, 2 * K_C - A_C


def corner_constant(offsets, labels) -> F:
    tot = F(0)
    for j, lab in zip(offsets, labels):
        site = (BE_C + j * AL_C) % K_C
        t = (BE_C + j * AL_C - site) // K_C
        tot += 2 ** lab * F(4, 3) * F(3, 2) ** j * F(1, 2) ** t
    return tot


constants = []
print("\nthe six E=4 crowns, as exact rational constants:")
for offsets, labels in CROWNS:
    C = corner_constant(offsets, labels)
    constants.append({"offsets": list(offsets), "labels": list(labels),
                      "constant": str(C), "float": float(C),
                      "E": sum(2 ** x for x in labels)})
    print(f"   J={list(offsets)} labels={list(labels)}  C = {C} = {float(C):.6f}")
check("all six constants have crown mass four and are pairwise distinct",
      all(c["E"] == 4 for c in constants)
      and len({c["constant"] for c in constants}) == 6)
def smooth23(x: int) -> int:
    """x with all factors 2 and 3 divided out; 1 iff x is 2-3 smooth."""
    for p in (2, 3):
        while x % p == 0:
            x //= p
    return x


dens = [F(c["constant"]).denominator for c in constants]
nums = [F(c["constant"]).numerator for c in constants]
check("every constant's denominator is 2-3 smooth (and the numerators are not)",
      all(smooth23(d) == 1 for d in dens) and any(smooth23(n) != 1 for n in nums),
      f"denominators={dens} -> {[smooth23(d) for d in dens]}; "
      f"numerators={nums} -> {[smooth23(n) for n in nums]}")

# The same construction, evaluated at the analogue cell where it can be tested
# against a literal sum in (Z/Delta)^*.
bad_sum = 0
for offsets, labels in CROWNS:
    literal = sum(2 ** lab * pow(G, (be + j * al) % k, D)
                  for j, lab in zip(offsets, labels)) % D
    closed = modrat(sum(2 ** lab * F(4, 3) * F(3, 2) ** j
                        * F(1, 2) ** ((be + j * al - (be + j * al) % k) // k)
                        for j, lab in zip(offsets, labels)), D)
    bad_sum += int(literal != closed)
check("crown sum = the closed-form constant, verified in a literal (Z/Delta)^*",
      bad_sum == 0, f"crowns={len(CROWNS)} violations={bad_sum}")

# Control: a crown NOT of the pinned form (a free root r) has no such closed
# form -- its value depends on r, so the constant test must fail for r != the
# pinned offsets.  Shown by exhibiting two distinct residues at the same shape.
free_vals = {pow(G, (be + 5 * al + r) % k, D) for r in (1, 2, 3)}
check("control: unpinned crown sites take several distinct residues",
      len(free_vals) > 1,
      f"residues={sorted(free_vals)} (so the constant exists only because N3 pins the positions)")

report = {"stamp": "121.2", "seat": "CONVERGE extension N4",
          "analogue": {"A": a, "K": k, "Delta": D, "G": G},
          "corner_constants": constants,
          "checks": checks, "failures": failures,
          "status": "pass" if failures == 0 else "fail"}
outdir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("output")
outdir.mkdir(parents=True, exist_ok=True)
(outdir / "crown-constant-report.json").write_text(
    json.dumps(report, indent=2, sort_keys=True) + "\n")
print(f"\nreport={outdir / 'crown-constant-report.json'}")
print(f"failures={failures}")
print(f"status={'pass' if failures == 0 else 'fail'}")
raise SystemExit(0 if failures == 0 else 1)
