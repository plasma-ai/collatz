#!/usr/bin/env python3
"""CONVERGE 4.4 independent verification of ATTACK's plateau/ceiling chain.

Written fresh for this step; imports nothing from the attack scripts.  Every
quantity is recomputed by a different algorithm than the attack used:

* the CF ladder is re-derived as a *certificate chain* (determinant, positive
  integer recursion coefficient, exact alternation by integer power
  comparison) instead of being trusted as a typed-in list;
* the min-over-phases defect sweep uses bitmask XOR + popcount on the
  periodic extension, not per-letter Python comparisons;
* affine constants are the direct sum  c_w = sum_i 3^(q-1-i) 2^(j_i), not
  Horner;
* every ceiling is decided by exact integer inequalities on both sides of
  its boundary.

Exact integer arithmetic only; standard library only.
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "converge_out")
OUT.mkdir(parents=True, exist_ok=True)

report: dict = {"checks": [], "rows": []}
FAIL = []


def check(name: str, ok: bool, detail: str = "") -> bool:
    report["checks"].append({"name": name, "ok": bool(ok), "detail": detail})
    if not ok:
        FAIL.append(name)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))
    return ok


# ---------------------------------------------------------------- CF ladder

# The claimed ladder (numerator h = word length, denominator q = ones), as it
# appears in L261's committed statement (first ten) and in the attack's
# independent driver (four beyond).  Nothing here is trusted: the chain of
# certificates below is what establishes it.
CLAIMED = [
    (1, 1), (2, 1), (3, 2), (8, 5), (19, 12), (65, 41), (84, 53),
    (485, 306), (1054, 665), (24727, 15601), (50508, 31867),
    (125743, 79335), (176251, 111202), (301994, 190537),
]


def side(h: int, q: int) -> int:
    """+1 if h/q < log2 3 (supercritical: 3^q > 2^h), -1 if >, 0 if equal."""
    a, b = 3 ** q, 1 << h
    return 1 if a > b else (-1 if a < b else 0)


t0 = time.time()
sides = [side(h, q) for h, q in CLAIMED]
check(
    "ladder: exact alternation of sides by integer power comparison",
    all(sides[i] * sides[i + 1] == -1 for i in range(len(sides) - 1))
    and sides[0] == 1,
    f"sides={sides}",
)
check(
    "ladder: |h q' - h' q| = 1 for every consecutive pair",
    all(
        abs(CLAIMED[i][0] * CLAIMED[i + 1][1] - CLAIMED[i + 1][0] * CLAIMED[i][1]) == 1
        for i in range(len(CLAIMED) - 1)
    ),
)
coeffs = []
ok_rec = True
for i in range(2, len(CLAIMED)):
    hm, qm = CLAIMED[i - 2]
    h, q = CLAIMED[i - 1]
    hp, qp = CLAIMED[i]
    a1 = (hp - hm) // h
    ok = h * a1 + hm == hp and q * a1 + qm == qp and a1 >= 1
    coeffs.append(a1)
    ok_rec = ok_rec and ok
check(
    "ladder: positive-integer CF recursion (h,q)_{k+1} = a (h,q)_k + (h,q)_{k-1}",
    ok_rec,
    f"a_2..a_13 = {coeffs}",
)
# Alternation + determinant 1 + positive integer recursion from (1,1),(2,1)
# is exactly the CF convergent chain of log2 3; record the reconstructed CF.
report["cf_coefficients_after_a0_a1"] = coeffs
SUPER = [(h, q, CLAIMED[i + 1]) for i, (h, q) in enumerate(CLAIMED[:-1]) if sides[i] == 1]
check("ladder: supercritical rungs with a successor", len(SUPER) == 7,
      f"{[(h, q) for h, q, _ in SUPER]}")

# ------------------------------------------------------- the canonical word

HORIZON = max(h + hp for h, _q, (hp, _qp) in SUPER) + 4


def canonical_word(n_max: int) -> bytearray:
    """W(n) = e(n+1) - e(n), e(n) = max{j : 3^j <= 2^n}.  Independent route:
    maintain 3^e and 2^n as exact integers and step e when it fits."""
    w = bytearray(n_max)
    pow3, pow2, e = 1, 1, 0
    for n in range(n_max):
        pow2 <<= 1                      # now 2^(n+1)
        if pow3 * 3 <= pow2:
            pow3 *= 3
            e += 1
            w[n] = 1
    return w


W = canonical_word(HORIZON)
# Cross-check the word against the *definition* at sampled positions, by
# recomputing e(n) from scratch with a bit-length bracket.
def e_of(n: int) -> int:
    lo, hi = 0, n + 1
    while lo < hi:                       # max j with 3^j <= 2^n
        mid = (lo + hi + 1) // 2
        if 3 ** mid <= (1 << n):
            lo = mid
        else:
            hi = mid - 1
    return lo


samples = [0, 1, 2, 3, 17, 100, 567, 568, 25779, 25780, 25781, HORIZON - 2]
ok = True
for n in samples:
    if n + 1 >= HORIZON:
        continue
    ok = ok and W[n] == e_of(n + 1) - e_of(n)
check("canonical word: sampled letters match the definition e(n+1)-e(n)", ok,
      f"samples={samples}")
prefix_ones = sum(W[:1000])
check("canonical word: prefix density is the critical one (e(1000) ones)",
      prefix_ones == e_of(1000), f"ones in W[0:1000] = {prefix_ones} = e(1000)")

# ------------------------------------------------- profile, phases, defects


def mid_profile(h: int, q: int) -> bytearray:
    return bytearray(
        (2 * q * (n + 1) - 1) // (2 * h) - (2 * q * n - 1) // (2 * h)
        for n in range(h)
    )


def bits_of(seq) -> int:
    v = 0
    for i, b in enumerate(seq):
        if b:
            v |= 1 << i
    return v


def min_phase_defects(h: int, q: int, start: int, length: int):
    """Exhaustive min over all h phases, by XOR+popcount on the periodic
    extension.  Returns (min defect, argmin phases)."""
    C = mid_profile(h, q)
    reps = (length + h) // h + 2
    ext = bits_of(bytes(C) * reps)
    mask = (1 << length) - 1
    wseg = (bits_of(W[start:start + length])) & mask
    best, arg = None, []
    for r in range(h):
        d = ((ext >> r) & mask ^ wseg).bit_count()
        if best is None or d < best:
            best, arg = d, [r]
        elif d == best:
            arg.append(r)
    return best, arg


def affine_constant(word) -> int:
    """c_w = sum_i 3^(q-1-i) 2^(j_i) over the one-positions j_0<...<j_(q-1)."""
    ones = [j for j, b in enumerate(word) if b]
    qq = len(ones)
    return sum(3 ** (qq - 1 - i) * (1 << j) for i, j in enumerate(ones))


# ------------------------------------------------------------- Lemma P rows

for h, q, (hp, qp) in SUPER:
    row = {"rung": [h, q], "successor": [hp, qp]}
    C = mid_profile(h, q)
    N = h + hp - 2
    row["N"] = N
    check(f"({h},{q}): profile has exactly q ones", sum(C) == q)
    # Lemma P, fixed phase: agreement on [1, N], defect at 0 and at N+1.
    bad = [n for n in range(N + 2) if W[n] != C[n % h]]
    row["fixed_defect_positions_through_N_plus_1"] = bad
    check(f"({h},{q}): Lemma P fixed phase — defects exactly at 0 and N+1={N+1}",
          bad == [0, N + 1], f"bad={bad}")
    # shifted window W[1:1+N) defect-free, first defect at N.
    bad_s = [j for j in range(N + 1) if W[j + 1] != C[(j + 1) % h]]
    row["shifted_defect_positions_through_N"] = bad_s
    check(f"({h},{q}): shifted window defect-free to N-1, first defect at j={N}",
          bad_s == [N], f"bad_s={bad_s}")
    # conductor
    D = 3 ** q - (1 << h)
    row["D_bits"] = D.bit_length()
    check(f"({h},{q}): D q' < 2^h (Lemma D+ upper)", D * qp < (1 << h))
    check(f"({h},{q}): 2000 D q' > 693 * 2^h (Lemma D+ lower, ln2>0.693)",
          2000 * D * qp > 693 * (1 << h))
    # Theorem C's safe ceiling, exact integers.
    if hp >= 8:
        M = qp * ((1 << (hp - 2)) - 2 * q)
        Bsafe = (M - 1).bit_length() - 1
        row["M_bits"] = M.bit_length()
        row["B_safe"] = Bsafe
        check(f"({h},{q}): B_safe >= h'-2 = {hp - 2}", Bsafe >= hp - 2,
              f"B_safe={Bsafe}")
        # the conservative inequality, cleared of q' (integers only)
        fires = qp * (1 << N) > (1 << (h + Bsafe)) + qp * q * (1 << (h + 1))
        fails_next = not (qp * (1 << N) > (1 << (h + Bsafe + 1))
                          + qp * q * (1 << (h + 1)))
        check(f"({h},{q}): conservative bound fires at B_safe", fires)
        row["conservative_boundary_sharp"] = fails_next
    report["rows"].append(row)

# ------------------- exact constants and ceilings at the computable rungs

ANCH = {}
for h, q, (hp, qp) in SUPER:
    if h > 1054:
        continue
    C = mid_profile(h, q)
    N = h + hp - 2
    D = 3 ** q - (1 << h)
    rots = [bytes(C[r:]) + bytes(C[:r]) for r in range(h)]
    consts = [affine_constant(r) for r in rots]
    c_mid, c_plus, c_max = consts[0], consts[1 % h], max(consts)
    # L363's budget, at every rotation.
    check(f"({h},{q}): L363 budget c_w < q 3^q holds at every rotation",
          all(c < q * 3 ** q for c in consts))
    check(f"({h},{q}): c_max < q 2^(h+1) (the form the composition uses)",
          c_max < q * (1 << (h + 1)))
    # shifted cell: largest B with D 2^B + c < 2^N, both sides of boundary.
    def shifted_ceiling(c):
        num = (1 << N) - c - 1
        return (num // D).bit_length() - 1 if num >= D else None
    sc_plus, sc_max = shifted_ceiling(c_plus), shifted_ceiling(c_max)
    for nm, c, b in (("c_plus", c_plus, sc_plus), ("c_max", c_max, sc_max)):
        if b is None:
            continue
        check(f"({h},{q}): shifted ceiling {b} at {nm} — fires at B, fails at B+1",
              D * (1 << b) + c < (1 << N) and not (D * (1 << (b + 1)) + c < (1 << N)))
    # prefix cell (one defect): 2^N > (D 2^B + c)^2, both sides.
    def prefix_ceiling(c):
        b = 0
        if (D * 2 + c) ** 2 > (1 << N):
            return None
        while (D * (1 << (b + 1)) + c) ** 2 < (1 << N):
            b += 1
        return b
    pc_mid, pc_max = prefix_ceiling(c_mid), prefix_ceiling(c_max)
    for nm, c, b in (("c_mid", c_mid, pc_mid), ("c_max", c_max, pc_max)):
        if b is None:
            continue
        check(f"({h},{q}): prefix ceiling {b} at {nm} — fires at B, fails at B+1",
              (D * (1 << b) + c) ** 2 < (1 << N)
              and not ((D * (1 << (b + 1)) + c) ** 2 < (1 << N)))
    # the plan's advertised simple forms, decided without floating point
    adv_shift = 0
    while D * (1 << (adv_shift + 1)) <= (1 << N):
        adv_shift += 1
    adv_pref = 0
    while (D * (1 << (adv_pref + 1))) ** 2 <= (1 << N):
        adv_pref += 1
    ANCH[(h, q)] = {
        "N": N, "D_bits": D.bit_length(),
        "c_mid_bits": c_mid.bit_length(), "c_plus_bits": c_plus.bit_length(),
        "c_max_bits": c_max.bit_length(),
        "shifted_exact_c_plus": sc_plus, "shifted_exact_c_max": sc_max,
        "shifted_advertised": adv_shift,
        "prefix_exact_c_mid": pc_mid, "prefix_exact_c_max": pc_max,
        "prefix_advertised": adv_pref,
    }
    print(f"    ({h},{q}) N={N} D_bits={D.bit_length()} "
          f"shifted: exact(c+)={sc_plus} exact(cmax)={sc_max} adv={adv_shift} | "
          f"prefix: exact(cmid)={pc_mid} exact(cmax)={pc_max} adv={adv_pref}")

report["anchors"] = {f"{k[0]},{k[1]}": v for k, v in ANCH.items()}
a84, a1054, a32 = ANCH[(84, 53)], ANCH[(1054, 665)], ANCH[(3, 2)]
check("anchor 208 at rung (84,53) (prefix cell, phase-sharp c_mid)",
      a84["prefix_exact_c_mid"] == 208)
check("anchor 11849 at rung (1054,665) (prefix cell, phase-sharp c_mid)",
      a1054["prefix_exact_c_mid"] == 11849)
check("anchor 24739 at rung (1054,665) (shifted cell, kernel-safe c_max)",
      a1054["shifted_exact_c_max"] == 24739)
check("kernel-safe c_max does not move the prefix anchors",
      a84["prefix_exact_c_max"] == 208 and a1054["prefix_exact_c_max"] == 11849)
check("BRICK: advertised shifted formula = 9 but exact ceiling = 8 at (3,2)",
      a32["shifted_advertised"] == 9 and a32["shifted_exact_c_max"] == 8
      and a32["shifted_exact_c_plus"] == 8)
check("BRICK scope: advertised shifted formula is exact at every other "
      "computable supercritical rung",
      all(v["shifted_advertised"] == v["shifted_exact_c_max"]
          for k, v in ANCH.items() if k != (3, 2) and v["shifted_exact_c_max"] is not None),
      str({f"{k}": (v["shifted_advertised"], v["shifted_exact_c_max"]) for k, v in ANCH.items()}))

# ------------------------------------------- min-over-phases (exhaustive)

for h, q, (hp, qp) in SUPER:
    N = h + hp - 2
    t = time.time()
    m_pre, arg_pre = min_phase_defects(h, q, 0, N + 1)
    m_pre_next, _ = min_phase_defects(h, q, 0, N + 2)
    m_sh, arg_sh = min_phase_defects(h, q, 1, N)
    m_sh_next, _ = min_phase_defects(h, q, 1, N + 1)
    dt = time.time() - t
    check(f"({h},{q}): EXHAUSTIVE min over all {h} phases — prefix L*={N + 1} "
          f"gives 1, next gives 2; shifted N={N} gives 0, next gives 1",
          (m_pre, m_pre_next, m_sh, m_sh_next) == (1, 2, 0, 1),
          f"got {(m_pre, m_pre_next, m_sh, m_sh_next)} argmins {arg_pre}/{arg_sh} "
          f"in {dt:.1f}s")

report["elapsed_s"] = round(time.time() - t0, 1)
report["all_pass"] = not FAIL
report["failures"] = FAIL
(OUT / "results.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
print(f"\n{'ALL CHECKS PASSED' if not FAIL else 'FAILURES: ' + str(FAIL)} "
      f"({len(report['checks'])} checks, {report['elapsed_s']}s)")
sys.exit(0 if not FAIL else 1)
