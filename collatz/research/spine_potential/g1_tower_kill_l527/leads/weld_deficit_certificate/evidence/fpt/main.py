#!/usr/bin/env python3
"""Evidence for the record-post-tape placement dichotomy and the seed-cost law.

Exact integer arithmetic, with fractions.Fraction at the two rational gates;
standard library only; no arguments; runs from its own directory in about a
minute.  Every check is exit-determining: any failure raises SystemExit.

Checks:
  A. FACT A -- the first pd anchor is the earliest global argmax of
     B_k = 3 v_2(x_k+1) - 2k -- on every odd seed below 60001.
  B. The corrected censuses on every odd seed in [1, 3000000): the
     placement-index census of the second post-tape pd anchor at threshold
     zero (2:7 bin included), and the actual compliant-prefix-length census at
     each seed's maximum positive threshold, recomputed from the suffix
     maxima; the placement dichotomy (placement index exactly 2 on the FPT
     branch) together with its three exact length-3 counterexamples 775835,
     1551659, 2068893.
  C. FACT B -- d* >= ceil((2 beta + 4)/3) and 3((r* + d*) - beta) >
     2 beta + 3 -- on every FPT seed found.
  D. The 21 pinned least witnesses verify at their thresholds and fail one above,
     and the seed-cost least-squares slope over them is in [31/20, 33/20],
     decided in exact rationals.
  E. Five firing mutation controls.
"""

from fractions import Fraction

FAIL = []


def check(name, condition, detail=""):
    print(f"[{'PASS' if condition else 'FAIL'}] {name}"
          + (f" -- {detail}" if detail else ""))
    if not condition:
        FAIL.append(name)


def v2(m):
    return (m & -m).bit_length() - 1


def analyse(n):
    """Anchors of the positive shortcut-T orbit of n with pd flags and
    clearances, per L577's anchor vocabulary."""
    xs = [n]
    x = n
    while x != 1:
        x = (3 * x + 1) // 2 if x & 1 else x // 2
        xs.append(x)
    K = len(xs) - 1
    for _ in range(2):                       # the 1,2 tail, so the terminal
        x = (3 * x + 1) // 2 if x & 1 else x // 2   # anchor gets its true Q=1
        xs.append(x)
    B = [3 * v2(xs[k] + 1) - 2 * k for k in range(len(xs))]
    suf = list(B)
    for k in range(len(xs) - 2, -1, -1):
        suf[k] = max(B[k], suf[k + 1])
    anchors = []
    for r in range(K + 1):
        if xs[r] & 1 and (r == 0 or not (xs[r - 1] & 1)):
            d = v2(xs[r] + 1)
            e = r + d
            anchors.append({"clock": r, "depth": d, "Q": suf[e] + 2 * e,
                            "B": B[r], "pd": B[r] == suf[r]})
    return {"bits": n.bit_length(), "K": K, "anchors": anchors, "B": B}


def prefix_at(info, V):
    out = []
    for a in info["anchors"]:
        if not a["pd"]:
            continue
        if a["Q"] <= V:
            break
        out.append(a)
    return out


def weld_count(n, V):
    info = analyse(n)
    return sum(1 for a in prefix_at(info, V) if a["clock"] >= info["bits"])


def max_threshold(info):
    """Largest V with two post-tape compliant pd anchors (or None), and the
    placement index at which the second post-tape pd anchor is first seen in
    the threshold-zero compliant prefix (or None).  The placement index is
    not a prefix length: returning when the second post-tape anchor is first
    seen says nothing about later compliant pd anchors."""
    pre = prefix_at(info, 0)
    seen, minQ = 0, None
    for i, a in enumerate(pre):
        minQ = a["Q"] if minQ is None else min(minQ, a["Q"])
        if a["clock"] >= info["bits"]:
            seen += 1
            if seen == 2:
                return minQ - 1, i + 1
    return None, None


def first_pd(info):
    for a in info["anchors"]:
        if a["pd"]:
            return a
    return None


# ---- A ---------------------------------------------------------------------
bad = []
for n in range(1, 60001, 2):
    info = analyse(n)
    gmax = max(info["B"][: info["K"] + 1])
    earliest = min(k for k in range(info["K"] + 1) if info["B"][k] == gmax)
    fp = first_pd(info)
    if fp is None or fp["clock"] != earliest:
        bad.append(n)
check("FACT A: first pd anchor is the earliest global argmax of B "
      "(all 30000 odd seeds < 60001)", not bad, f"counterexamples {bad[:5]}")

# ---- B, C ------------------------------------------------------------------
LIMIT = 300_000        # the DL-U pair domain (with the pinned least witnesses)
CENSUS = 3_000_000     # the census domain: every odd seed in [1, 3000000)

# The two corrected censuses over [1, 3000000).  PLACEMENT_CENSUS is the
# placement index of the second post-tape pd anchor in the threshold-zero
# compliant prefix; its 2-bin is the record-post-tape branch.
# PREFIX_LEN_CENSUS is the actual compliant-prefix length at each seed's
# maximum positive threshold, recomputed from the suffix maxima.
PLACEMENT_CENSUS = {2: 7, 3: 2452, 4: 11662, 5: 25016, 6: 30899, 7: 25602,
                    8: 14726, 9: 5995, 10: 1657, 11: 249, 12: 25}
PREFIX_LEN_CENSUS = {2: 4, 3: 1042, 4: 2979, 5: 4659, 6: 5251, 7: 3305,
                     8: 1648, 9: 722, 10: 319, 11: 145, 12: 70, 13: 40,
                     14: 28, 15: 15, 16: 1}
LEN3 = [775835, 1551659, 2068893]

placement_census, preflen_census = {}, {}
fpt, fpt_witness, len2_all, dl_u_tops = [], [], [], []
for n in range(1, CENSUS, 2):
    info = analyse(n)
    fp = first_pd(info)
    if fp is None:
        continue
    is_fpt = fp["clock"] >= info["bits"]
    V, place = max_threshold(info)
    if is_fpt:
        fpt.append((n, info["bits"], fp["clock"], fp["depth"], V, place))
    if place is None:
        continue
    placement_census[place] = placement_census.get(place, 0) + 1
    if V >= 1:
        plen = len(prefix_at(info, V))   # the oracle length, not the placement
        preflen_census[plen] = preflen_census.get(plen, 0) + 1
        if plen == 2:
            len2_all.append(n)
        if is_fpt:
            fpt_witness.append((n, V, place, plen))
        if n < LIMIT:
            dl_u_tops.append((n, V))

check("placement-index census of the second post-tape pd anchor at threshold "
      "zero matches the corrected dictionary (2:7 bin included)",
      placement_census == PLACEMENT_CENSUS,
      f"{sorted(placement_census.items())}")
check("actual compliant-prefix-length census at each seed's maximum positive "
      "threshold matches the corrected dictionary",
      preflen_census == PREFIX_LEN_CENSUS,
      f"{sorted(preflen_census.items())}")
check("FPT family below 3000000: 16 seeds, of which 7 are witnesses",
      len(fpt) == 16 and len(fpt_witness) == 7,
      f"{len(fpt)} seeds, witnesses {[r[0] for r in fpt_witness]}")
check("every FPT witness has second-post-tape placement index exactly 2 "
      "(placement, not prefix length)",
      all(place == 2 for _, _, place, _ in fpt_witness),
      f"{[(n, place) for n, _, place, _ in fpt_witness]}")
check("the length-exactly-two reading is false: 775835, 1551659, 2068893 are "
      "the FPT witnesses with compliant prefix length 3, at maximum positive "
      "threshold 3, with length 3 at each of V = 1, 2, 3",
      sorted(n for n, _, _, plen in fpt_witness if plen != 2) == LEN3
      and all(V == 3 for n, V, _, _ in fpt_witness if n in LEN3)
      and all(len(prefix_at(analyse(m), W)) == 3
              for m in LEN3 for W in (1, 2)),
      f"{fpt_witness}")
check("every length-2 witness is FPT (two links leave no room for a pre-tape "
      "record)",
      sorted(len2_all)
      == sorted(n for n, _, _, plen in fpt_witness if plen == 2),
      f"{sorted(len2_all)}")
info_775835 = analyse(775835)
pre_775835 = prefix_at(info_775835, 3)
check("775835: bitlength 20, first pd anchor at clock 20, compliant prefix "
      "(r,d,Q) = (20,17,5),(42,5,4),(48,2,10), all post-tape",
      info_775835["bits"] == 20
      and first_pd(info_775835)["clock"] == 20
      and [(a["clock"], a["depth"], a["Q"]) for a in pre_775835]
      == [(20, 17, 5), (42, 5, 4), (48, 2, 10)]
      and all(a["clock"] >= info_775835["bits"] for a in pre_775835))
check("1915 is an FPT witness and the least witness at V=4,5,6",
      1915 in [r[0] for r in fpt]
      and all(weld_count(1915, V) >= 2 for V in (4, 5, 6))
      and not any(weld_count(n, 4) >= 2 for n in range(1, 1915, 2)))

for n, beta, rstar, dstar, _, _ in fpt:
    floor_d = -(-(2 * beta + 4) // 3)
    check(f"FACT B at {n}: d* >= ceil((2b+4)/3)", dstar >= floor_d,
          f"d*={dstar} floor={floor_d}")
    check(f"FACT B at {n}: deficit floor > (2b+3)/3, decided in integers",
          3 * ((rstar + dstar) - beta) > 2 * beta + 3,
          f"3*{(rstar + dstar) - beta} > {2 * beta + 3}")

# ---- D ---------------------------------------------------------------------
LEAST = [
    (1, 795), (2, 889), (3, 889), (4, 1915), (5, 1915), (6, 1915),
    (7, 33019), (8, 33019), (9, 213103), (10, 655961), (11, 7429887),
    (12, 7429887), (13, 173715739), (14, 173715739), (15, 504856617),
    (16, 11333377767), (17, 11333377767), (18, 11333377767),
    (19, 41308974939), (20, 41308974939), (21, 41308974939),
]
for V, n in LEAST:
    check(f"least witness {n} carries two post-tape compliant pd anchors at V={V}",
          weld_count(n, V) >= 2)
for n in sorted({n for _, n in LEAST}):
    top = max(V for V, m in LEAST if m == n)
    check(f"{n} fails at V={top + 1} (its threshold range is exact at the top)",
          weld_count(n, top + 1) < 2)

pts = [(V, n.bit_length()) for V, n in LEAST]
k = len(pts)
sx = sum(V for V, _ in pts)
sy = sum(b for _, b in pts)
sxx = sum(V * V for V, _ in pts)
sxy = sum(V * b for V, b in pts)
slope = Fraction(k * sxy - sx * sy, k * sxx - sx * sx)
intercept = (sy - slope * sx) / k
check("seed-cost slope over the 21 verified thresholds is in [31/20, 33/20] "
      "(the tree's 1.5-1.6 bits/V law, extended to V=21; decided in exact "
      "rationals)", Fraction(31, 20) <= slope <= Fraction(33, 20),
      f"slope={slope}={float(slope):.4f} intercept={float(intercept):.4f}")

# ---- E: firing mutation controls -------------------------------------------
# ---- D2: THEOREM DL-U, the universal placement demand ----------------------
def dl_u_bound(V):
    return -(-(V + 1) // 5) + 1 + (V + 5) // 3


def dl_u_audit(n, V):
    """Checks every step of THEOREM DL-U on the witness n at threshold V."""
    info = analyse(n)
    beta = info["bits"]
    pre = prefix_at(info, V)
    post = [a for a in pre if a["clock"] >= beta]
    if len(post) < 2:
        return False
    p, pp = post[0], post[1]
    pd_clocks = [a["clock"] for a in info["anchors"] if a["pd"]]
    tau = pp["clock"] - p["clock"] - p["depth"]
    N = pp["clock"] + pp["depth"]
    return all([
        pd_clocks[pd_clocks.index(p["clock"]) + 1] == pp["clock"],  # (i)
        p["Q"] <= 5 * p["depth"],                                   # pd criterion
        p["depth"] >= -(-(V + 1) // 5),                              # (ii)
        pp["depth"] >= (V + 5) // 3,                                 # (iii)
        tau >= 1,
        p["Q"] == 3 * pp["depth"] - 2 * tau,                         # next-pd identity
        N - beta >= dl_u_bound(V),                                   # (iv)
    ])


def dl_u_slack(n, V):
    """(Delta - bound, depth slack at (ii), depth slack at (iii)) or None."""
    info = analyse(n)
    beta = info["bits"]
    post = [a for a in prefix_at(info, V) if a["clock"] >= beta]
    if len(post) < 2:
        return None
    p, pp = post[0], post[1]
    N = pp["clock"] + pp["depth"]
    return (N - beta - dl_u_bound(V),
            p["depth"] - -(-(V + 1) // 5),
            pp["depth"] - (V + 5) // 3)


PAIRS = [(V, n) for V, n in LEAST]
for n, top in dl_u_tops:
    PAIRS += [(V, n) for V in range(1, top + 1)]
bad_u = [(n, V) for V, n in PAIRS if not dl_u_audit(n, V)]
check(f"THEOREM DL-U: every witness at threshold V has certificate placement "
      f"demand >= ceil((V+1)/5)+1+floor((V+5)/3), and every step of its "
      f"derivation holds -- checked on {len(PAIRS)} (witness, threshold) pairs",
      not bad_u, f"violations {bad_u[:5]}")

slacks = [dl_u_slack(n, V) for V, n in PAIRS]
slacks = [s for s in slacks if s is not None]
check("control: step (iii)'s depth bound D(V) is attained, so that step of "
      "DL-U cannot be improved", any(s[2] == 0 for s in slacks),
      f"min depth slack at (iii) = {min(s[2] for s in slacks)}")
check("DL-U is a valid but NOT sharp bound on this family -- recorded as a "
      "fact, not claimed as sharpness",
      min(s[0] for s in slacks) > 0,
      f"minimum observed slack Delta - bound = {min(s[0] for s in slacks)}")


def is_fpt_seed(n):
    info = analyse(n)
    return first_pd(info)["clock"] >= info["bits"]


check("control: flipping a digit of FPT seed 1915 destroys the FPT property",
      not is_fpt_seed(1915 ^ 2))
check("control: the FACT B depth floor is tight -- some FPT seed meets it "
      "with equality, so floor+1 would be false",
      any(d == -(-(2 * b + 4) // 3) for _, b, _, d, _, _ in fpt))
check("control: 655961 is NOT FPT, so the placement dichotomy's two branches "
      "are both inhabited", not is_fpt_seed(655961))
check("control: corrupting the least-witness table breaks verification",
      weld_count(655961 ^ 4, 10) < 2)
check("control: placement is not length -- an FPT witness with placement "
      "index 2 has prefix length 3, so the tautological reading fails on a "
      "real input",
      any(place == 2 and plen == 3 for _, _, place, plen in fpt_witness))

print()
if FAIL:
    raise SystemExit(f"{len(FAIL)} failure(s): {FAIL}")
print(f"PASS: FACT A, the placement dichotomy and the corrected censuses, "
      f"FACT B's price, the 21 verified least witnesses, and the "
      f"{float(slope):.3f} bits/V cost law")
