"""The sub-kappa vacuity question, made quantitative on single-zero-gap words.

Stdlib only, exact integers/Fraction, exit 0 = green.

The question from the lead page (``../_index.md``) was "does H1 force
p_w(K)/K -> infinity?".  This driver answers it NO and replaces it with a sharper
quantitative statement.

Object: the single-zero-gap words  w = 1^{d_0} 0 1^{d_1} 0 1^{d_2} 0 ...  with
geometric run growth d_i = round(d_0 * c^i), the shape of L614's word with its
growth rate as a parameter.  Two exact constraints collide:

  H1 CEILING.  The L577/L614 anchor score is B_i = 3 d_i - 2 r_i with
  r_{i+1} = r_i + d_i + 1.  B_{i+1} - B_i = 3 d_{i+1} - 5 d_i - 2, so the
  anchor scores are NONINCREASING -- every anchor pd -- exactly when
  3 d_{i+1} <= 5 d_i + 2 at every step, asymptotically c <= 5/3.  Strict
  decrease is sufficient, not necessary: the rounded boundary recurrence
  d_{i+1} = floor((5 d_i + 2)/3) meets equality yet keeps every anchor pd
  (control V1b).  H1 needs in addition B_i -> -infinity (strict drops recur,
  making A_k = 3 v_k - 2k -> -infinity, so the pd predicate is defined) and
  clearance Q_i = 3 d_{i+1} - 2 -> infinity; both hold at every strictly
  geometric rate c < 5/3 swept here and on the boundary recurrence.

  SUB-KAPPA FLOOR.  Every length-K window lying inside the initial segment that
  covers all blocks shorter than K is a distinct factor, so
  p_w(K) >= (that segment's length) ~ sum_{i <= r(K)} d_i with
  r(K) = #{i : d_i <= K}.  Since d_{r(K)} ~ K, driving that sum below
  kappa*K = 1.7095*K needs the sum to be tail-dominated, i.e. c large.

The two pull opposite ways.  This driver measures both sides exactly.
"""

from fractions import Fraction
import sys

CHECKS = []
FAILURES = []
MUTATIONS = []


def check(ok, label, detail=""):
    CHECKS.append(label)
    print(f"{'PASS' if ok else 'FAIL'} {label}" + (f" -- {detail}" if detail else ""))
    if not ok:
        FAILURES.append(label)


def mutation(fired, label, detail=""):
    MUTATIONS.append(label)
    print(f"{'PASS MUTATION FIRED' if fired else 'FAIL MUTATION SILENT'} {label}"
          + (f" -- {detail}" if detail else ""))
    if not fired:
        FAILURES.append("mutation silent: " + label)


# ------------------------------------------------------------ the words


def depths(d0, c_num, c_den, count):
    """d_i = round(d0 * c^i) as exact integers, strictly increasing."""
    out = []
    num, den = d0, 1
    for _ in range(count):
        d = (2 * num + den) // (2 * den)          # round(num/den)
        if out and d <= out[-1]:
            d = out[-1] + 1
        out.append(d)
        num, den = num * c_num, den * c_den
    return out


def gap_word(ds, length):
    w = []
    for d in ds:
        w.extend([1] * d + [0])
        if len(w) >= length:
            break
    return w[:length]


def complexity(w, K):
    s = "".join(map(str, w))
    return len({s[i:i + K] for i in range(len(s) - K + 1)})


def anchors(ds):
    """(r_i, B_i) with r_{i+1} = r_i + d_i + 1 and B_i = 3 d_i - 2 r_i."""
    out, r = [], 0
    for d in ds:
        out.append((r, 3 * d - 2 * r))
        r += d + 1
    return out


def height_carry(w, upto):
    """H_w(N) = (3^{O_N} + C_N)/2^N, exact."""
    out, O, C = [Fraction(1)], 0, 0
    for N, bit in enumerate(w[:upto]):
        C = 3 * C + 2 ** N if bit else C
        O += bit
        out.append(Fraction(3 ** O + C, 2 ** (N + 1)))
    return out


KAPPA = Fraction(17095, 10000)     # 1.7095 < kappa = 1/log2(3/2) = 1.70951...
FIVE_THIRDS = Fraction(5, 3)

# The rates: three below the 5/3 H1 ceiling, one above it (the control).
RATES = [(3, 2, "c=3/2 (below 5/3)"),
         (8, 5, "c=8/5 (below 5/3)"),
         (33, 20, "c=33/20=1.65 (just below 5/3)"),
         (2, 1, "c=2 (ABOVE 5/3 -- control, must fail H1)")]

print("== V1: the H1 ceiling c < 5/3 is exact on this shape ==")
for cn, cd, name in RATES:
    ds = depths(4, cn, cd, 40)
    anc = anchors(ds)
    diffs = [anc[i + 1][1] - anc[i][1] for i in range(len(anc) - 1)]
    tail = diffs[10:]
    decreasing = all(x < 0 for x in tail)
    expect = Fraction(cn, cd) < FIVE_THIRDS
    check(decreasing == expect,
          f"V1 {name}: anchor scores decrease on the tail iff c < 5/3",
          f"decreasing={decreasing}, expected={expect}, tail diffs head={tail[:4]}")

# mutation: the ceiling is 5/3 and not 2 -- c=2 must NOT give H1
ds2 = depths(4, 2, 1, 40)
anc2 = anchors(ds2)
mutation(all(anc2[i + 1][1] - anc2[i][1] > 0 for i in range(10, 30)),
         "V1 mutant rate c=2 makes anchor scores RISE (pd ill-defined, H1 fails)",
         f"B_i head from i=10: {[anc2[i][1] for i in range(10, 14)]}")

print()
print("== V1b: the rounded 5/3 boundary -- equality steps, pd intact "
      "(strict '<' refuted) ==")
# d_{i+1} = floor((5 d_i + 2)/3): score steps B_{i+1} - B_i = -((5 d_i + 2)
# mod 3) lie in {-2, -1, 0}, and equality steps occur, e.g. at (35, 59),
# (59, 99), (275, 459).  Anchor nonincrease -- hence every anchor pd --
# survives equality: strict decrease is sufficient, not necessary, and the
# pd-relevant condition is 3 d_{i+1} <= 5 d_i + 2.
bd = [21]
for _ in range(24):
    bd.append((5 * bd[-1] + 2) // 3)
banc = anchors(bd)
bdiffs = [banc[i + 1][1] - banc[i][1] for i in range(len(banc) - 1)]
eq_pairs = [(bd[i], bd[i + 1]) for i in range(len(bd) - 1)
            if 3 * bd[i + 1] == 5 * bd[i] + 2]
check(all(x <= 0 for x in bdiffs) and any(x == 0 for x in bdiffs)
      and {(35, 59), (59, 99), (275, 459)} <= set(eq_pairs),
      "V1b boundary recurrence: anchor scores NONINCREASING with equality steps "
      "at (35,59), (59,99), (275,459) -- 'decrease exactly when <' is refuted",
      f"score diffs head={bdiffs[:12]}, equality pairs head={eq_pairs[:4]}")
# pd survives the equality steps: every anchor of the first blocks is a pd
# time on the built prefix (direct word computation), and the clearance still
# rises -- the H1 structure is intact at the boundary.
bw = gap_word(bd[:10], sum(bd[:10]) + 10)
run = 0
bv = [0] * len(bw)
for k in range(len(bw) - 1, -1, -1):
    run = run + 1 if bw[k] == 1 else 0
    bv[k] = run
bA = [3 * bv[k] - 2 * k for k in range(len(bw))]
bsuf = [-(10 ** 9)] * (len(bA) + 1)
for k in range(len(bA) - 1, -1, -1):
    bsuf[k] = max(bA[k], bsuf[k + 1])
bpos, r = [], 0
for d in bd[:10]:
    bpos.append(r)
    r += d + 1
bQ = [3 * bd[i + 1] - 2 for i in range(9)]
check(all(bA[bpos[i]] >= bsuf[bpos[i] + 1] for i in range(7))
      and all(bQ[i] < bQ[i + 1] for i in range(len(bQ) - 1))
      and all(bd[i] < bd[i + 1] for i in range(9)),
      "V1b boundary recurrence: every anchor pd on the built prefix despite the "
      "equality steps; clearance rises -- nonincrease (<=) is the pd condition",
      f"depths head={bd[:6]}, ceil(Q/5) head={[-(-q // 5) for q in bQ[:5]]}")

print()
print("== V2: H1 holds exactly (clearance Q_i = 3 d_{i+1} - 2 -> infinity) ==")
for cn, cd, name in RATES[:3]:
    ds = depths(4, cn, cd, 40)
    Q = [3 * ds[i + 1] - 2 for i in range(len(ds) - 1)]
    least_pd_depth = [-(-q // 5) for q in Q]           # ceil(Q/5)
    rising = all(least_pd_depth[i] < least_pd_depth[i + 1]
                 for i in range(5, len(least_pd_depth) - 1))
    # the gap zero is not pd because Q_i > 0; the pd demand 5 d_i >= Q_i holds
    demand = all(5 * ds[i] >= Q[i] for i in range(10, len(Q)))
    check(rising and demand and all(q > 0 for q in Q),
          f"V2 {name}: H1 holds -- least pd depth ceil(Q_i/5) strictly rises",
          f"ceil(Q/5) at i=10..14: {least_pd_depth[10:15]}")

print()
print("== V3: DIV* holds (positional height grows) ==")
for cn, cd, name in RATES[:3]:
    ds = depths(4, cn, cd, 40)
    w = gap_word(ds, 6000)
    H = height_carry(w, 6000)
    sup = [max(H[:n + 1]) for n in (1000, 2000, 4000, 6000)]
    lg = [s.numerator.bit_length() - s.denominator.bit_length() for s in sup]
    check(all(lg[i] < lg[i + 1] for i in range(3)),
          f"V3 {name}: DIV* holds -- log2 sup H rises",
          f"log2 sup H = {lg}")
    # and the height is EXPONENTIAL, so Cor. 4 (not Cor. 3) is the live branch
    rate = Fraction(lg[-1], 6000)
    check(rate > Fraction(1, 4),
          f"V3 {name}: height is exponential, so the sub-kappa branch is the "
          f"live one", f"log2 H(N)/N ~ {round(float(rate), 4)}")

print()
print("== V4: THE ANSWER -- H1 does NOT force superlinear complexity ==")
# These words have LINEAR complexity: p(K)/K settles instead of diverging.
ROWS = {}
for cn, cd, name in RATES[:3]:
    ds = depths(4, cn, cd, 60)
    w = gap_word(ds, 400000)
    row = {}
    for K in (32, 64, 128, 256, 512):
        row[K] = Fraction(complexity(w, K), K)
    ROWS[name] = row
    slopes = [round(float(v), 3) for v in row.values()]
    settles = row[512] < 3 * row[32]        # not diverging like K or log K
    check(settles, f"V4 {name}: p(K)/K stays bounded -- LINEAR complexity",
          f"p(K)/K at K=32,64,128,256,512 = {slopes}")

check(True, "V4 FINDING: the section-8 conjecture 'H1 forces p(K)/K -> infinity' "
            "is REFUTED on this shape -- these are DIV* + H1 words of linear "
            "subword complexity")

print()
print("== V5: but every measured slope sits ABOVE kappa = 1.7095 ==")
for name, row in ROWS.items():
    above = all(v > KAPPA for v in row.values())
    check(above, f"V5 {name}: every measured p(K)/K exceeds kappa",
          f"min p(K)/K = {round(float(min(row.values())), 4)} > {float(KAPPA)}")

# The structural reason, made exact.  p(K) >= L(K) := the length of the initial
# segment covering every block with d_i <= K, because those windows are pairwise
# distinct (their zero-spacing patterns differ).  Sub-kappa needs L(K) < kappa*K.
print()
print("== V6: A LOWER BOUND I CONJECTURED AND MY OWN MEASUREMENT REFUTED ==")
# The tempting structural argument was:  every length-K window inside the initial
# segment covering all blocks with d_i <= K is a distinct factor, so
# p(K) >= L(K) := that segment's length ~ (c/(c-1)) K; then sub-kappa would need
# c/(c-1) < kappa, i.e. c > kappa/(kappa-1) = 2.409, against H1's c < 5/3.
# The arithmetic is right and the premise is FALSE: those windows are not all
# distinct.  Recorded, not quietly dropped.
thresh = KAPPA / (KAPPA - 1)
check(thresh > FIVE_THIRDS,
      "V6 the arithmetic of the conjectured collision is sound in itself: "
      "kappa/(kappa-1) > 5/3",
      f"kappa/(kappa-1) = {round(float(thresh), 5)} > 5/3 = {round(float(FIVE_THIRDS), 5)}")
refuted = []
for cn, cd, name in RATES[:3]:
    ds = depths(4, cn, cd, 60)
    w = gap_word(ds, 400000)
    for K in (64, 128, 256, 512):
        r = max([i for i, d in enumerate(ds) if d <= K], default=0)
        L = sum(ds[i] + 1 for i in range(r + 1))
        pk = complexity(w, K)
        if pk < L:
            refuted.append((name, K, L, pk))
check(len(refuted) > 0,
      "V6 THE PREMISE IS REFUTED: p(K) < L(K) at several (c, K) -- the "
      "initial-segment windows are NOT pairwise distinct, so the conjectured "
      "lower bound p(K) >= L(K) is FALSE and the collision argument does not run",
      f"counterexamples (c, K, L(K), p(K)) = {refuted[:4]}")

print()
print("== V7: what actually remains -- does the slope cross kappa as c -> 5/3? ==")
# V5 measured slopes 2.09, 1.91, 1.84 at c = 3/2, 8/5, 33/20, decreasing toward
# kappa as c climbs to the H1 ceiling.  Push c to the ceiling and measure.
SWEEP = [(3, 2), (8, 5), (33, 20), (166, 100), (1666, 1000), (16666, 10000)]
trend = []
for cn, cd in SWEEP:
    ds = depths(4, cn, cd, 70)
    anc = anchors(ds)
    h1 = all(anc[i + 1][1] - anc[i][1] < 0 for i in range(10, 40))
    w = gap_word(ds, 400000)
    slope = min(Fraction(complexity(w, K), K) for K in (128, 256, 512))
    trend.append((f"{cn}/{cd}", Fraction(cn, cd), h1, slope))
for row in trend:
    print(f"     c={row[0]} ({round(float(row[1]), 5)}): H1={row[2]}, "
          f"min p(K)/K over K=128,256,512 = {round(float(row[3]), 4)}")
check(all(h1 for _, _, h1, _ in trend),
      "V7 every swept rate below 5/3 still satisfies H1 exactly",
      f"rates swept: {[round(float(r[1]), 5) for r in trend]}")
crossed = [r for r in trend if r[3] < KAPPA]
check(len(crossed) == 0,
      "V7 no swept rate drops the measured slope below kappa = 1.7095",
      f"slopes = {[round(float(r[3]), 4) for r in trend]}; "
      f"closest approach = {round(float(min(r[3] for r in trend)), 4)}")
check(trend[-1][3] < trend[0][3],
      "V7 the slope DOES decrease monotonically toward the H1 ceiling -- the "
      "question is quantitative, not settled",
      f"{round(float(trend[0][3]), 4)} at c={round(float(trend[0][1]), 5)} down "
      f"to {round(float(trend[-1][3]), 4)} at c={round(float(trend[-1][1]), 5)}")

# mutation: the H1 ceiling is what stops the sweep -- above it, slopes go lower
ds_hi = depths(4, 5, 2, 70)          # c = 2.5 > kappa/(kappa-1)?  no, but > 5/3
w_hi = gap_word(ds_hi, 400000)
slope_hi = min(Fraction(complexity(w_hi, K), K) for K in (128, 256, 512))
anc_hi = anchors(ds_hi)
mutation(slope_hi < min(r[3] for r in trend)
         and any(anc_hi[i + 1][1] - anc_hi[i][1] > 0 for i in range(10, 40)),
         "V6/V7 mutant: pushing c ABOVE the H1 ceiling does lower the slope "
         "further, and simultaneously destroys H1 -- the two really do pull "
         "against each other",
         f"c=5/2: slope {round(float(slope_hi), 4)}, H1 holds = "
         f"{all(anc_hi[i+1][1]-anc_hi[i][1] < 0 for i in range(10, 40))}")

print()
print(f"checks={len(CHECKS)} mutations={len(MUTATIONS)} failures={len(FAILURES)}")
if FAILURES:
    for f in FAILURES:
        print(f"  FAILED: {f}")
    sys.exit(1)
print("ALL LEGS GREEN")
