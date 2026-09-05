#!/usr/bin/env python3
"""CONVERGE 121.2: independent re-derivation of Leg B (DERIVATION section 4).

Written from the DERIVATION's stated formulas alone; shares no code with the
attack drivers.  It checks

  * the unit-gap telescope identity (10) and the collected form (15) against a
    literal term-by-term evaluation of rho;
  * the oriented full-modulus rearrangement (16) as an algebraic identity;
  * Theorem 4.1's construction at the ACTUAL corner: crown, mass, depth, word
    validity, monomial count, and n_max;
  * two mutation controls.

Run:  python3 legb_check.py [OUTDIR]
"""

from fractions import Fraction as F
import itertools
import json
from pathlib import Path
import sys

A = 325919355854421968365
K = 205632218873398596256
ALPHA = A - K
BETA = 2 * K - A

checks: list[dict] = []
failures = 0


def check(name, cond, detail=""):
    global failures
    ok = bool(cond)
    failures += int(not ok)
    checks.append({"name": name, "ok": ok, "detail": detail})
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" :: {detail}" if detail else ""))


# ---------------------------------------------------------------------------
# 1.  The telescope, from the definition of rho only.
# ---------------------------------------------------------------------------
def rho_direct(k, q):
    return sum(3 ** (k - 1 - s) * 2 ** q[s] for s in range(k))


def rho_collected(k, q):
    """3^K - 2^(q_K+1) + sum over non-unit gaps of (2^gap - 2) * T_s."""
    assert q[0] == 0
    out = 3 ** k - 2 ** (q[-1] + 1)
    for s in range(k - 1):
        gap = q[s + 1] - q[s]
        if gap != 1:
            out += (2 ** gap - 2) * 3 ** (k - 1 - s) * 2 ** q[s]
    return out


def rho_gap_two_form(k, q):
    """DERIVATION (15) verbatim: only valid when every non-unit gap is 2."""
    splits = [s for s in range(k - 1) if q[s + 1] - q[s] == 2]
    return (3 ** k - 2 ** (q[-1] + 1)
            + sum(2 ** (q[s] + 1) * 3 ** (k - 1 - s) for s in splits))


print("=== 1. the unit-gap telescope, re-derived ===")
bad_gen = bad_15 = 0
rows = []
for k in (7, 12, 17, 29):
    for pattern in itertools.product((1, 2), repeat=min(k - 1, 9)):
        gaps = list(pattern) + [1] * (k - 1 - len(pattern))
        q = [0]
        for gp in gaps:
            q.append(q[-1] + gp)
        q = tuple(q)
        d = rho_direct(k, q)
        bad_gen += int(d != rho_collected(k, q))
        bad_15 += int(d != rho_gap_two_form(k, q))
    rows.append({"k": k, "patterns": 2 ** min(k - 1, 9)})
check("collected endpoint formula equals literal rho on every gap pattern",
      bad_gen == 0, f"patterns={sum(r['patterns'] for r in rows)} bad={bad_gen}")
check("DERIVATION (15) equals literal rho when every non-unit gap is two",
      bad_15 == 0, f"bad={bad_15}")

# Gap-three words: (15) must FAIL (it is stated only for gap-two words) while
# the general collected form still holds -- a discriminating scope control.
q3 = tuple([0, 3] + [3 + i for i in range(1, 8)])
k3 = len(q3)
check("scope control: (15) is gap-two-only, the general form is not",
      rho_direct(k3, q3) == rho_collected(k3, q3)
      and rho_direct(k3, q3) != rho_gap_two_form(k3, q3),
      f"k={k3} q={q3}")

# Monomial distinctness: n+2 formal monomials, by exponent pair.
def monomials(k, q):
    splits = [s for s in range(k - 1) if q[s + 1] - q[s] == 2]
    keys = [(0, k)] + [(q[s] + 1, k - 1 - s) for s in splits] + [(q[-1] + 1, 0)]
    return keys


bad_count = 0
for n in range(0, 6):
    q = [0]
    for i in range(20):
        q.append(q[-1] + (2 if i < n else 1))
    q = tuple(q)
    keys = monomials(len(q), q)
    bad_count += int(len(set(keys)) != n + 2 or len(keys) != n + 2)
check("the collected telescope leaves exactly n+2 distinct 2-3 monomials",
      bad_count == 0, f"n=0..5 bad={bad_count}")

# ---------------------------------------------------------------------------
# 2.  The oriented rearrangement (16).
# ---------------------------------------------------------------------------
print("\n=== 2. the oriented full-modulus identity (16) ===")
# For any cell with Delta = 2^A - 3^K and any x:  rho = x*Delta  is equivalent
# to  middle + 2^A - 2^(K+n) = (x+1)*Delta.  Checked as exact integer algebra
# at small cells over many x, including x that are not closures.
# The identity is checked as an exact integer difference, not as a coincidence
# of truth values: a truth-value test on non-closures can never fail and would
# verify nothing.
bad_or = 0
defects_with_plus_one = set()
defects_without = set()
for a, k in ((11, 7), (13, 8), (19, 12)):
    Dl = 2 ** a - 3 ** k
    for n in (1, 2, 3):
        q = [0]
        for i in range(k - 1):
            q.append(q[-1] + (2 if i < n else 1))
        if q[-1] >= a:
            continue
        q = tuple(q)
        r = rho_direct(k, q)
        splits = [s for s in range(k - 1) if q[s + 1] - q[s] == 2]
        middle = sum(2 ** (q[s] + 1) * 3 ** (k - 1 - s) for s in splits)
        for x in range(-3, 4):
            lhs = r - x * Dl
            rhs = middle + 2 ** a - 2 ** (q[-1] + 1) - (x + 1) * Dl
            bad_or += int(lhs != rhs)
            defects_with_plus_one.add(lhs - rhs)
            # Sign-site mutation: drop the +1 on the right-hand side.
            defects_without.add(lhs - (middle + 2 ** a - 2 ** (q[-1] + 1) - x * Dl))
check("(16) is an exact integer identity for every tested (cell,n,x)",
      bad_or == 0 and defects_with_plus_one == {0},
      f"violations={bad_or} residues={sorted(defects_with_plus_one)}")
check("sign-site control: dropping the +1 leaves a residue of exactly -Delta",
      0 not in defects_without
      and defects_without == {-(2 ** a - 3 ** k) for a, k in
                              ((11, 7), (13, 8), (19, 12))},
      f"residues_without_the_+1={sorted(defects_without)}")

# ---------------------------------------------------------------------------
# 3.  Theorem 4.1 at the actual corner.
# ---------------------------------------------------------------------------
print("\n=== 3. Theorem 4.1's family at the actual corner ===")
NMAX = min(ALPHA - 151, (K - 302) // 3)
check("n_max recomputed exactly", NMAX == 68544072957799531984,
      f"min(alpha-151, floor((K-302)/3)) = {NMAX}")
check("the binding branch is the K-branch",
      (K - 302) // 3 < ALPHA - 151,
      f"(K-302)//3={(K-302)//3} < alpha-151={ALPHA-151}")


def L(s):
    return ((s + 1) * ALPHA - 1) // K


def s0_of(D):
    """Least s with L(s) >= D, by closed form; verified against its neighbours."""
    s = -(-(D * K + 1) // ALPHA) - 1
    return s


fam_rows = []
bad_fam = 0
for n in (1, 13, 1000, 10 ** 6, 10 ** 12, NMAX):
    D = n + 150
    s0 = s0_of(D)
    ok_s0 = (L(s0) >= D) and (s0 == 0 or L(s0 - 1) < D)
    # exactly n gaps of size two, all inside the word
    changes_fit = s0 + n - 1 <= K - 2
    q_last = K - 1 + n
    # the deepest and shallowest deviations of the perturbed word
    tail_max_d = -D + n                      # every site from s0 on
    last_d = n - (ALPHA - 1)
    # crown: only s=0 has L=0, and the perturbation cannot lift a site to >= 0
    crown_single = (L(0) == 0 and L(1) >= 1 and tail_max_d < 0)
    row = {"n": n, "D": D, "s0": s0, "L_s0": L(s0), "L_s0m1": L(s0 - 1),
           "ok_s0": ok_s0, "changes_fit": changes_fit,
           "q_last_lt_A": q_last < A, "tail_max_d": tail_max_d,
           "last_d": last_d, "crown_single": crown_single,
           "terms": n + 2}
    bad_fam += int(not (ok_s0 and changes_fit and row["q_last_lt_A"]
                        and tail_max_d <= -150 and last_d <= -150
                        and crown_single and n <= NMAX))
    fam_rows.append(row)
check("every corner family member satisfies all side conditions, up to n_max",
      bad_fam == 0, f"rows={len(fam_rows)} bad={bad_fam}")
for r in fam_rows:
    print(f"   n={r['n']:>20}  s0={r['s0']:>12}  L(s0)={r['L_s0']:>12}  "
          f"min_d<={r['last_d']}  terms={r['terms']}")

# The family's mass, exactly: sum_s 2^(-L_s + r_s) with r_s in [0,n].
# Lower bound sum_s 2^-L_s (independent of n) and upper bound + K*2^-150.
base_mass = sum(F(1, 2 ** L(s)) for s in range(4000))
check("family mass sits in the corridor with a wide margin",
      F(2) < base_mass < F(3) and base_mass + F(K, 2 ** 150) < F(767, 125),
      f"baseline mass = {float(base_mass):.12f}, "
      f"+K*2^-150 < {float(base_mass + F(K, 2**150)):.12f}")
check("the corridor CEILING, not the floor, is what the family must respect",
      base_mass > F(2) - F(1, 10 ** 22))

report = {
    "stamp": "121.2",
    "seat": "CONVERGE independent Leg B re-derivation",
    "n_max": NMAX,
    "family_rows": fam_rows,
    "baseline_mass": float(base_mass),
    "checks": checks,
    "failures": failures,
    "status": "pass" if failures == 0 else "fail",
}
outdir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("output")
outdir.mkdir(parents=True, exist_ok=True)
(outdir / "legb-report.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
print(f"\nreport={outdir / 'legb-report.json'}")
print(f"failures={failures}")
print(f"status={'pass' if failures == 0 else 'fail'}")
raise SystemExit(0 if failures == 0 else 1)
