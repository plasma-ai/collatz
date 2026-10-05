"""THEOREM N -- the collision's wall on DIV* and H1.

Companion (and honest counterweight) to THEOREM M.  The same block skeleton with
a FREE filler alphabet {100, 010} in place of the rigid (100)^m keeps DIV*, H1
(tending horn), the clearance identity and the height row EXACTLY as they were,
while making the subword complexity exponential -- so past an explicit K_0 the
height/complexity collision cannot fire, and sup_K Theta_w(K) is FINITE: the
mechanism excludes small seeds only, never all of them.

Consequence: the kill side is complexity-conditional, not height-conditional,
and the collision residual is inhabited at EVERY height exponent.

Exact integer arithmetic.  Rung: the schedule-level checks are computational
evidence at exactly these scopes; the asymptotics are argued on the lead page.
"""

import sys
from fractions import Fraction

FAIL, NCHECK = [], 0


def check(name, cond, extra=""):
    global NCHECK
    NCHECK += 1
    print(("PASS " if cond else "FAIL ") + name + (f" -- {extra}" if extra else ""))
    if not cond:
        FAIL.append(name)


CANDS = [(2, 1), (84, 53), (485, 306), (1054, 665), (24727, 15601),
         (176251, 111202), (301994, 190537)]
LO_N, LO_D = max([(p, q) for p, q in CANDS if 3 ** q > 2 ** p],
                 key=lambda t: Fraction(*t))
HI_N, HI_D = min([(p, q) for p, q in CANDS if 3 ** q < 2 ** p],
                 key=lambda t: Fraction(*t))


def ge3(O, n):
    if O * LO_N >= n * LO_D:
        return True
    if O * HI_N < n * HI_D:
        return False
    return 3 ** O >= 2 ** n


GROUPS = (b"\x01\x00\x00", b"\x00\x01\x00")     # same length, same ones count


def build_free(depths, choicebits):
    """Blocks 1^{D_i} 0 F_i with F_i a free concatenation of GROUPS; m_i is the
    same greedy maximum as the rigid family (the filler's length and ones count
    do not depend on the choices, so every boundary value is unchanged)."""
    word, N, O, blocks, ci = bytearray(), 0, 0, [], 0
    for D in depths:
        m = 0
        while ge3(O + D + m + 1, N + D + 1 + 3 * (m + 1)):
            m += 1
        start = len(word)
        word.extend(b"\x01" * D + b"\x00")
        for _ in range(m):
            word.extend(GROUPS[choicebits[ci % len(choicebits)]])
            ci += 1
        blocks.append(dict(D=D, m=m, start=start, peak_n=start + D,
                           peak_O=O + D, N_after=len(word), O_after=O + D + m))
        N, O = len(word), O + D + m
    return bytes(word), blocks


def anchors_of(word):
    out, k, n = [], 0, len(word)
    while k < n:
        if word[k]:
            d = 0
            while k + d < n and word[k + d]:
                d += 1
            out.append((k, d))
            k += d
        else:
            k += 1
    return out


def depth_array(word):
    dep = [0] * len(word)
    for r, d in anchors_of(word):
        for j in range(d):
            dep[r + j] = d - j
    return dep


def pd_set(word):
    dep = depth_array(word)
    out, run = set(), -(10 ** 18)
    for k in range(len(word) - 1, -1, -1):
        B = 3 * dep[k] - 2 * k
        if B >= run:
            out.add(k)
        run = max(run, B)
    return out


def clearance_direct(anch, r, d):
    e = r + d
    return max([0] + [3 * dr - 2 * (rho - e) for rho, dr in anch if rho > e])


def complexity(word, K):
    return len({word[i:i + K] for i in range(len(word) - K + 1)})


def sched_sqrt(n, base=22):
    out = []
    for i in range(n):
        v = 1
        while v * v < i + 1:
            v += 1
        out.append(base + v)
    return out


# A fixed RICH choice sequence: all binary words of length 1,2,3,... in
# lexicographic order.  It contains every binary pattern as a factor, so the
# free-choice complexity lower bound below is rigorous, and the word is
# explicit and reproducible -- no randomness anywhere.
BITS = []
_L = 1
while len(BITS) < 200000:
    for v in range(1 << _L):
        BITS.extend(int(b) for b in format(v, f"0{_L}b"))
    _L += 1

depths = sched_sqrt(400)
word, blocks = build_free(depths, BITS)
anch = anchors_of(word)
pdset = pd_set(word)
dep = depth_array(word)
main = [(b["start"], b["D"]) for b in blocks]
mainstarts = {r for r, _ in main}
cut = blocks[-2]["start"]

print("=== THEOREM N: free-filler family, same skeleton ===")
check("N word length and block count", len(word) > 10000, f"len={len(word)}, blocks={len(blocks)}")
check("N boundary values identical to the rigid family (in [1, 8/3))",
      all(ge3(b["O_after"], b["N_after"])
          and 3 ** b["O_after"] * 3 < 2 ** b["N_after"] * 8 for b in blocks))
O, minP = 0, None
for n, ltr in enumerate(word):
    # exact P_n >= 1/4 check: 4 * 3^O >= 2^n
    if not ge3(O, n) and not (4 * 3 ** O >= 2 ** n):
        minP = n
        break
    O += ltr
check("N P_n >= 1/4 at every position (interior dips are bounded)", minP is None,
      f"first violation at n={minP}")
check("N every main anchor is pd", all(r in pdset for r, _ in main if r < cut))
check("N no filler anchor is pd",
      not [r for r, _ in anch if r < cut and r not in mainstarts and r in pdset])
check("N no pd time outside main runs",
      not [k for k in pdset if k < cut
           and not any(r <= k < r + D for r, D in main)])
Qs, okQ, okmin = [], True, True
for i in range(len(blocks) - 2):
    b = blocks[i]
    Qc = 3 * blocks[i + 1]["D"] - 2 * (1 + 3 * b["m"])
    okQ &= Qc == clearance_direct(anch, b["start"], b["D"])
    okmin &= min(dep[k] for k in range(b["start"], b["start"] + b["D"])
                 if k in pdset) == -(-Qc // 5)
    Qs.append(Qc)
check("N clearance identity Q_i = 3D_{i+1} - 2(1+3m_i) unchanged (L577(B))", okQ)
check("N min pd depth = ceil(Q_i/5) unchanged (L577(E))", okmin)
check("N H1 tending horn: Q_i > 3D_i/7 - 8 > 0",
      min(Qs) > 0 and all(Qs[i] > Fraction(3 * blocks[i]["D"], 7) - 8
                          for i in range(len(Qs))),
      f"Q_0={Qs[0]}, Q_last={Qs[-1]}, minQ={min(Qs)}")
S, O, incs = Fraction(0), 0, []
for b in blocks:
    incs.append(Fraction(2 ** b["start"], 3 * 3 ** O))
    O = b["O_after"]
check("N DIV*: per-block S increment > 1/8 (unchanged)",
      min(incs) > Fraction(1, 8), f"min={min(incs)}")

print("=== complexity is exponential, not polynomial ===")
prev = None
rows = []
for K in (9, 12, 15, 18, 21, 24, 27, 30):
    p = complexity(word, K)
    rows.append((K, p))
    ratio = "" if prev is None else f"ratio over K-3 = {p / prev:.3f}"
    print(f"  K={K:>3}  p_prefix(K)={p:>7}  p/2^(K/3)={p / 2 ** (K / 3):>8.3f}  {ratio}")
    prev = p
unsat = [(K, p) for K, p in rows if p < len(word) / 8]   # non-saturating range
check("N complexity doubles per +3 letters on the non-saturating range",
      all(unsat[i + 1][1] >= 1.9 * unsat[i][1] for i in range(len(unsat) - 1)),
      f"range K={[K for K, _ in unsat]} (prefix counts are LOWER bounds; the "
      f"prefix has {len(word)} letters, so counts saturate at large K)")
check("N p_w(K) >= 2^{floor((K-2)/3)} (free-choice bound, rigorous for a rich "
      "choice sequence)",
      all(p >= 2 ** ((K - 2) // 3) for K, p in rows),
      f"counts={[p for _, p in rows]}")

print("=== no firing above an explicit K_0 => sup_K Theta_w(K) is FINITE ===")
# The free-filler family does NOT deny firing at every K (the K=30 instance
# fires -- the honesty clause below).  What it denies the mechanism is
# UNIVERSAL exclusion: past an explicit K_0 the exponential complexity outruns
# the polynomial height, so no K >= K_0 fires and
# sup_K Theta_w(K) <= max_{K < K_0}(2^K + 1) < infinity.


def blocks_only(depths):
    """Block peaks (peak_n, peak_O) without materializing the word."""
    out, N, O = [], 0, 0
    for D in depths:
        m = 0
        while ge3(O + D + m + 1, N + D + 1 + 3 * (m + 1)):
            m += 1
        out.append((N + D, O + D))
        N, O = N + D + 1 + 3 * m, O + D + m
    return out


peaks = blocks_only(sched_sqrt(20000))
first_peak_above = {}
KMAX = 90
for K in range(6, KMAX + 1):
    first_peak_above[K] = next((pn for pn, po in peaks
                                if ge3(po, pn + K)), None)

# Certified range only: K <= KMAX (the schedule list reaches depth K/lambda
# there).  Beyond KMAX the comparison is polynomial n*(K) = O(K^3) against
# exponential 2^{(K-2)/3}, closed by LEMMAS T1/T2 (n_tail.py), not tabulated
# here.
K0 = None
for K in range(6, KMAX + 1):
    if all(first_peak_above[KK] is not None
           and first_peak_above[KK] <= 2 ** ((KK - 2) // 3)
           for KK in range(K, KMAX + 1)):
        K0 = K
        break
print("  n*(K) vs 2^floor((K-2)/3):")
for K in (40, 50, 60, 63, 70, 80, 90):
    t = first_peak_above.get(K)
    print(f"    K={K:>3}  n*(K)={t}  2^floor((K-2)/3)={2 ** ((K - 2) // 3)}  "
          f"{'blocked' if t is not None and t <= 2 ** ((K - 2) // 3) else 'not blocked'}")
check(f"N an explicit K_0 exists: no K in [K_0, {KMAX}] can fire", K0 is not None,
      f"K_0 = {K0}: at K = K_0 the first peak with P_n >= 2^K sits at "
      f"n = {first_peak_above.get(K0)} <= 2^floor((K-2)/3) = "
      f"{2 ** ((K0 - 2) // 3) if K0 else None} <= p_w(K)")
check("N hence sup_K Theta_w(K) < infinity: NO universal exclusion",
      K0 is not None, f"sup <= 2^{K0} + 1 (Theta_w(K) <= 2^K + 1 always)")
check("N honesty clause: the family DOES fire at moderate K",
      first_peak_above[30] is not None
      and first_peak_above[30] > 2 ** ((30 - 2) // 3),
      f"at K=30 the first peak above 2^K is at n={first_peak_above[30]} > "
      f"2^9 = {2 ** 9}, so the K=30 instance is not blocked by this argument")

print(f"CHECKS={NCHECK} FAILURES={len(FAIL)}")
if FAIL:
    print("FAILED:", FAIL)
    sys.exit(1)
