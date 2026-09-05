"""CONVERGE 32.2 new work — the exact depth-admissibility and reach law.

The dossier's window hypothesis (W) is

    N = 2(p_{r+1} - p_r) - b - 23 >= 0   and
    2^N q_{r+1}^4 > (q_j (q_j + q_{j+1}) 9^{m-2})^4 ,     b = p_{r+1}+p_r-2.

Substituting b collapses N to a quantity that does not mention j at all:

    N_r = p_{r+1} - 3 p_r - 21 .

This script certifies that identity and the two consequences drawn from it in
`depth_reach_draft.md`, with exact integers only:

  A. N_r = p_{r+1} - 3p_r - 21 identically (so leg 1 of (W) is a property of the
     DEPTH alone -- level-free).
  B. N_r >= 0 forces a_{r+1} >= 3;  the admissible depth set through r <= 34 is
     computed exactly.  In particular a_4 = 2 makes depth 3 INADMISSIBLE for
     every level, which is why r = 3 fails the size leg at j = 8,10,11,12,13.
  C. Leg 2 is a reach condition: each admissible r covers a contiguous level
     block [r+2, J(r)], and J(r) is computed exactly.  The union of these
     blocks is compared against the levels that actually need a depth
     (Cond_3-failing levels above the exact base).
"""

import json
import sys


def cmp_23(i, j):
    n2, n3, d2, d3 = max(i, 0), max(j, 0), max(-i, 0), max(-j, 0)
    a, b = (2 ** n2) * (3 ** n3), (2 ** d2) * (3 ** d3)
    return (a > b) - (a < b)


def cf(n):
    A, B, out = (0, 1), (1, 0), []
    for _ in range(n):
        t = 0
        while cmp_23(t * B[0] - A[0], t * B[1] - A[1]) <= 0:
            t += 1
        out.append(t - 1)
        A, B = B, (A[0] - (t - 1) * B[0], A[1] - (t - 1) * B[1])
    return out


# Exact certification reaches a_16: beyond that 3^{q_n} leaves integer range
# (q_15 > 10^7 already).  Digits a_17.. are taken from the 32.1 reduction note's
# pinned list (tier 0, cited not re-derived) and used ONLY in the clearly
# labelled look-ahead section.
NMAX = 17
AD = cf(NMAX)
PINNED_TAIL = [4, 3, 1, 1, 15, 1, 9, 2, 5, 7, 1, 1, 4, 8]  # a_16..a_29, cited
assert AD[16] == PINNED_TAIL[0], "exact a_16 disagrees with the pinned list"
AD_EXT = AD + PINNED_TAIL[1:]
P, Q = [1, 1], [0, 1]
for n in range(1, len(AD_EXT)):
    P.append(AD_EXT[n] * P[-1] + P[-2])
    Q.append(AD_EXT[n] * Q[-1] + Q[-2])
p, q = P[1:], Q[1:]
EXACT_TO = 16  # a_0..a_16 certified by the exact 2-3 algorithm above
JMAX = 15      # levels whose (W) test needs only exactly-certified data
JMAX_EXT = 28  # look-ahead, resting on the pinned digit list

FAIL = []


def check(c, label, detail=""):
    if not c:
        FAIL.append(f"{label}: {detail}")


# ---- A. the collapse N = p_{r+1} - 3 p_r - 21
for r in range(0, EXACT_TO - 1):
    b = p[r + 1] + p[r] - 2
    check(2 * (p[r + 1] - p[r]) - b - 23 == p[r + 1] - 3 * p[r] - 21,
          f"A.collapse r={r}")
N = {r: p[r + 1] - 3 * p[r] - 21 for r in range(0, len(p) - 2)}

# ---- B. N_r >= 0 forces a_{r+1} >= 3
for r in range(1, len(p) - 2):
    # p_{r+1} - 3p_r = (a_{r+1} - 3) p_r + p_{r-1}
    check(p[r + 1] - 3 * p[r] == (AD_EXT[r + 1] - 3) * p[r] + p[r - 1],
          f"B.identity r={r}")
    if N[r] >= 0:
        check(AD_EXT[r + 1] >= 3, f"B.digit r={r}", f"a_{r+1}={AD_EXT[r+1]} but N={N[r]}")
ADMISSIBLE = [r for r in range(3, EXACT_TO - 1) if N[r] >= 0]
ADMISSIBLE_EXT = [r for r in range(3, JMAX_EXT - 1) if N[r] >= 0]
check(N[3] == -26, "B.depth3", f"N_3={N[3]}")
check(AD[4] == 2, "B.a4", f"a_4={AD[4]}")

# ---- C. reach: leg 2, exact
def leg2(r, j):
    """2^{N_r} q_{r+1}^4 > (q_j (q_j+q_{j+1}) 9^{m-2})^4, exactly.

    N_r reaches ~10^13 in the look-ahead range, so 2^{N_r} is never
    materialised: if N_r is at least the bit length of the right-hand side the
    inequality is immediate (q_{r+1} >= 1), and otherwise 2^{N_r} is small.
    """
    m = j - r
    Y = (q[j] * (q[j] + q[j + 1]) * 9 ** (m - 2)) ** 4
    if N[r] >= Y.bit_length():
        return True
    return 2 ** N[r] * q[r + 1] ** 4 > Y


REACH = {}
for r in ADMISSIBLE_EXT:
    ok = [j for j in range(r + 2, JMAX_EXT) if leg2(r, j)]
    # contiguity: the admissible level set must be an interval [r+2, J(r)]
    contiguous = ok == list(range(r + 2, (ok[-1] + 1) if ok else r + 2))
    check(contiguous, f"C.contiguous r={r}", f"{ok}")
    REACH[r] = dict(J=ok[-1] if ok else None, span=len(ok), N=N[r],
                    a_next=AD_EXT[r + 1], contiguous=contiguous)


def cond3_fails(j):
    d = q[j] - 3 * q[j - 1]
    if d < 0:
        return True
    rhs = 49 ** 4 * q[j + 1] ** 4
    if d > 400:  # 3^400 has 634 bits; rhs is asserted smaller, so 3^d > rhs
        assert rhs < 3 ** 400, "cond3 shortcut invalid at j=%d" % j
        return False
    return 3 ** d < rhs


NEED = [j for j in range(7, JMAX + 1) if cond3_fails(j)]
NEED_EXT = [j for j in range(7, JMAX_EXT) if cond3_fails(j)]
COVER = {}
for j in NEED_EXT:
    rs = [r for r in ADMISSIBLE_EXT if r <= j - 2 and leg2(r, j)]
    COVER[j] = rs
    if not rs:
        FAIL.append(f"C.uncovered j={j}: no admissible depth reaches this "
                    f"Cond_3-failing level")

print("a_1..a_16 (exact)     :", AD[1:17])
print("a_17..a_29 (pinned)   :", AD_EXT[17:])
print("N_r = p_{r+1}-3p_r-21 :", {r: N[r] for r in range(3, 17)})
print("admissible r (exact)  :", ADMISSIBLE)
print("admissible r (pinned) :", ADMISSIBLE_EXT)
print("  (depth 3: N_3 =", N[3], "because a_4 =", AD[4], "< 3 -> inadmissible "
      "at EVERY level)")
print()
print("reach of each admissible depth (exact, leg 2 of (W)):")
for r in ADMISSIBLE_EXT:
    R = REACH[r]
    print(f"  r={r:2d} (a_next={R['a_next']:2d}, N_r={R['N']:>7d}): "
          f"covers j in [{r+2}, {R['J']}]  ({R['span']} levels), "
          f"contiguous={R['contiguous']}")
print()
print(f"Cond_3-failing levels, exact range 7..{JMAX}: {NEED}")
print(f"Cond_3-failing levels, pinned range 7..{JMAX_EXT-1}: {NEED_EXT}")
for j in NEED_EXT:
    print(f"  j={j:2d}: admissible depths reaching it -> {COVER[j]}")

with open(sys.argv[sys.argv.index("--output") + 1], "w") as fh:
    json.dump(dict(cf_exact=AD, cf_extended=AD_EXT, exact_to=EXACT_TO, N={str(k): v for k, v in N.items()},
                   admissible_exact=ADMISSIBLE, admissible_extended=ADMISSIBLE_EXT,
                   reach={str(k): v for k, v in REACH.items()},
                   cond3_failing_exact=NEED, cond3_failing_extended=NEED_EXT,
                   cover={str(k): v for k, v in COVER.items()},
                   failures=FAIL), fh, indent=1)

print()
if FAIL:
    print(f"DEPTH REACH CHECK: {len(FAIL)} finding(s)")
    for f in FAIL[:20]:
        print("  -", f)
    sys.exit(1)
print("DEPTH REACH CHECK PASSED — exact integers only")
