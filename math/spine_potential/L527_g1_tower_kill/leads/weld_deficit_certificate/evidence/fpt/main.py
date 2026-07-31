#!/usr/bin/env python3
"""Evidence for the first-pd-post-tape dichotomy and the seed-cost law.

Exact integer arithmetic; standard library only; no arguments; runs from its own
directory in well under a minute.  Every check is exit-determining: any failure
raises SystemExit.

Checks:
  A. FACT A -- the first pd anchor is the earliest global argmax of
     B_k = 3 v_2(x_k+1) - 2k -- on every odd seed below 60001.
  B. The FPT census below 300000: the family is non-empty, and every FPT witness
     has a compliant prefix of length exactly 2 (the dichotomy's fingerprint),
     while no non-FPT witness does.
  C. FACT B -- d* >= ceil((2 beta + 4)/3) and Delta >= (r* + d*) - beta >
     (2 beta + 3)/3 -- on every FPT seed found.
  D. The 21 pinned least witnesses verify at their thresholds and fail one above,
     and the seed-cost least-squares slope over them is in [1.55, 1.65].
  E. Four firing mutation controls.
"""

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


def max_threshold(n):
    """Largest V with two post-tape compliant pd anchors, or None."""
    info = analyse(n)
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
LIMIT = 300_000
fpt, fpt_witness, nonfpt_len2 = [], [], []
for n in range(1, LIMIT, 2):
    info = analyse(n)
    fp = first_pd(info)
    if fp is None:
        continue
    is_fpt = fp["clock"] >= info["bits"]
    V, plen = max_threshold(n)
    if is_fpt:
        fpt.append((n, info["bits"], fp["clock"], fp["depth"], V, plen))
        if V is not None:
            fpt_witness.append((n, V, plen))
    elif plen == 2:
        nonfpt_len2.append(n)

check("FPT family is non-empty below 300000", len(fpt) >= 4,
      f"{len(fpt)} seeds: {[r[0] for r in fpt]}")
check("every FPT witness has compliant prefix of length exactly 2",
      all(p == 2 for _, _, p in fpt_witness),
      f"{len(fpt_witness)} witnesses: {fpt_witness}")
check("no non-FPT witness has compliant prefix of length 2 "
      "(the dichotomy is exact)", not nonfpt_len2, f"{nonfpt_len2[:5]}")
check("1915 is an FPT witness and the least witness at V=4,5,6",
      1915 in [r[0] for r in fpt]
      and all(weld_count(1915, V) >= 2 for V in (4, 5, 6))
      and not any(weld_count(n, 4) >= 2 for n in range(1, 1915, 2)))

for n, beta, rstar, dstar, _, _ in fpt:
    floor_d = -(-(2 * beta + 4) // 3)
    check(f"FACT B at {n}: d* >= ceil((2b+4)/3)", dstar >= floor_d,
          f"d*={dstar} floor={floor_d}")
    check(f"FACT B at {n}: deficit floor > (2b+3)/3",
          (rstar + dstar) - beta > (2 * beta + 3) / 3,
          f"{(rstar + dstar) - beta} > {(2 * beta + 3) / 3:.2f}")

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
slope = (k * sxy - sx * sy) / (k * sxx - sx * sx)
intercept = (sy - slope * sx) / k
check("seed-cost slope over the 21 verified thresholds is in [1.55, 1.65] "
      "(the tree's 1.5-1.6 bits/V law, extended to V=21)",
      1.55 <= slope <= 1.65, f"slope={slope:.4f} intercept={intercept:.4f}")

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
for n in range(1, LIMIT, 2):
    top, _ = max_threshold(n)
    if top is not None:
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
check("control: 655961 is NOT FPT, so the dichotomy's two branches are both "
      "inhabited", not is_fpt_seed(655961))
check("control: corrupting the least-witness table breaks verification",
      weld_count(655961 ^ 4, 10) < 2)

print()
if FAIL:
    raise SystemExit(f"{len(FAIL)} failure(s): {FAIL}")
print(f"PASS: FACT A, the FPT dichotomy and census, FACT B's price, the 21 "
      f"verified least witnesses, and the {slope:.3f} bits/V cost law")
