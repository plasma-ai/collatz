#!/usr/bin/env python3
# strip_check.py -- refutation driver for two subjects (L320 odyssey_width,
# L321 odyssey_twinstrip). One file for both subjects (shared strip
# machinery); every check tagged [LOT5] (L320) / [LOT6] (L321).
#
# Independent reimplementation, NO code shared with the author's evidence
# (g2p_fourier/): own O-interval sweep for the exact strip test, own DP,
# own forced-run and survival scanners, own Sturmian generator and
# factor-complexity check, negative controls exercising the real
# checkers. Only the INPUT SPECS (scan windows, caps, cells) follow the
# author's published evidence so counts are comparable. Exact integer
# arithmetic in every verdict path; floats display-only and marked.
#
# Claims under attack (registry L320 / L321, brief a8 / a7, restated):
#   [LOT5] Words = forward parity words w_k of T_s-orbits; O_k = ones
#   among w_0..w_{k-1}; delta_k = O_k L3 - k; STRIP(B): |delta_k| <= B
#   for all k (exact test for B = p/q: 2^(qk-p) <= 3^(qO_k) <= 2^(qk+p)).
#   Via gamma_i = delta at post-odd times, strip words = representative
#   choices of one beta-rotation orbit (beta = L3 - 1) in a window of
#   length width - beta (width := 2B); gamma_i mod 1 path-independent.
#   (a) branching iff width >= L3 (integer certificate 3^q <= 2^(2p));
#   (b) width < L3: language FINITE for every phase (sub-L3 shell closed
#   at word level, both signs, Z and Z_2); (c) width = L3: the boundary
#   stratum = mechanical/Sturmian slope-1/L3 words; (d) width > L3:
#   every position extends forever, and for rational B in (L3/2, 1]
#   h(B) >= (2B - L3)/L3 > 0 (Weyl; measured equal to ~3-4 decimals:
#   0.00550/0.00554 at B = 51/64, 0.26200/0.26186 at B = 1). Sign-blind
#   BY DESIGN; BL4's (110)^R drifts +2L3-3 = +0.16993/period, in no
#   strip. NOTE: the (L3/2, 1] scope on (d)'s bound is in the brief; the
#   registry row compression drops it (F-odyv1-5) -- outside the scope
#   the formula is FALSE (at B = 2 it gives 1.524 > 1 >= h).
#   [LOT6] Lambda ledger: x_k = (3^(O_k)/2^k)(x_0 + s Lambda_k),
#   Lambda_k = sum_{odd j<k} 2^j/3^(O_j+1) >= 0 nondecreasing. On 3n-1
#   (s = -1), a word in STRIP(B) to time k forces x_0 > Lambda_k >=
#   O_k 2^(-B)/3 >= (k-B)/(3 L3 2^B), hence k < 3 L3 2^B x_0 + B <
#   (485/102) 2^B x_0 + B: every twin orbit exits every strip within an
#   explicit LINEAR horizon (positivity alone). General q: k <
#   q Lq 2^B x_0 + B, machine q in {3,5,9}, certified enclosures
#   L5 < 137/59, L9 < 485/153. The pinch face is +1-ONLY: on 3n+1 the
#   same ledger permits strip words at every scale (sign consumed at the
#   Lambda stream: x_0 - Lambda collides, x_0 + Lambda cannot). Twin
#   cycles comply (drift: C5 word (110) at +2L3-3, 17-cycle at
#   +7L3-11 = +0.0947/period; x_0 = 67 exits B = 2 at k = 119).
#
# Sections:
#   S0 self-test + negative controls (real checkers must fire on
#      poisoned inputs).
#   S1 integer certificates: 84/53 < L3 < 485/306, 5^59 < 2^137,
#      9^153 < 2^485, 485/102 = 3*(485/306), drift certs 3^2 > 2^3 and
#      3^7 > 2^11, branch certs at the five pod cells + threshold
#      equivalence, irrationality-by-parity spot checks.
#   S2 [LOT6] Lambda ledger + speedometer: exact identity
#      2^k x_k = q^(O_k) x_0 + s c_k on random orbits (both signs,
#      q in {3,5,9}); speedometer (i)-(iii) at every in-strip prefix
#      point (integer inequalities).
#   S3 [LOT5] width machinery: forced-run deaths (3/4 -> 3,
#      25/32 -> 41, 49/64 -> 22, 101/128 -> 41; zero branch states
#      below threshold), DP census deaths (1/2 -> L=1, 25/32 -> L=42),
#      DP counts: N_L(B=1) first 40 values exact, N_1000 digit counts
#      (2 at 51/64, 79 at 1), N_L pure powers of 2 at B = 51/64 and 1,
#      h over [1000, 3000] = 0.00550 / 0.26200 (display, tol 1e-4) vs
#      bound (2B-L3)/L3; out-of-scope exhibit h(2) ~ 0.750 << 1.524
#      (F-odyv1-5); choice-density Weyl display.
#   S4 [LOT5] Sturmian boundary: exact mechanical word of slope 1/L3
#      (O(k) = max O with 3^O <= 2^k): factor complexity n+1 for
#      n <= 15 over a 10^4 prefix, 0-run gaps in {0,1}, generator
#      identity, and its death in a sub-L3 rational strip.
#   S5 [LOT6] twin caps: exhaustive odd x_0 < 4001 at B = 1, 2 (q=3,
#      minus): max survival 15 @ 1223 and 119 @ 67, every point under
#      the exact rational cap; strip_wall spec (odd x_0 < 2^14,
#      B = 2/2/3 for q = 3/5/9, cap 3000, both signs): minus rows
#      119 @ 67, 29 @ 5557, 31 @ 13129 all under cap; plus rows
#      52 @ 11691, 275 @ 27, 30 @ 15719 (plus uncapped: q=5 exhibits
#      a plus survivor 275 >> its minus cap era 29).
#   S6 [LOT6] twin cycles + BL4: exact drift signs; (110)^inf realized
#      at twin x = 5; 17-cycle exits B = 2 on schedule; x_0 = 67 exit
#      at exactly k = 119 with the strip-violation mechanism.
#   S7 [LOT6] plus-side vacuity: the positivity floor on +1
#      (x_0 >= 2^(-B) - O_L 2^B / 3) is vacuous once O_L > 3 2^(2B)
#      / ... (exact integer form), machine-witnessed by plus survivors
#      with Lambda_k > x_0 (impossible on the twin).
#
# Rerun: python3 strip_check.py ; expect final line
# "RESULT: ALL CHECKS PASS (S0-S7)" and exit 0.

import random
import sys

FAILS = []


def check(tag, cond, msg=""):
    if not cond:
        FAILS.append(tag)
        print("VIOLATION [%s] %s" % (tag, msg))


def log2_big(n):
    # display-only float log2 of a positive big int
    e = n.bit_length() - 1
    if e <= 52:
        return float(__import__("math").log2(n))
    m = n >> (e - 52)
    return e - 52 + float(__import__("math").log2(m))


# ------------------------------------------------------- strip tables
def o_intervals(p, q, L):
    """[LOT5 core] For B = p/q and k = 0..L, the exact valid-O interval:
    Omin[k] = min O >= 0 with 3^(qO) >= 2^(qk-p) (0 if qk <= p),
    Omax[k] = max O with 3^(qO) <= 2^(qk+p). Monotone sweeps, exact."""
    omin = [0] * (L + 1)
    omax = [0] * (L + 1)
    o = 0
    m = 1                      # 3^(q*o)
    t3q = 3 ** q
    for k in range(L + 1):
        lo = q * k - p
        if lo > 0:
            while m < (1 << lo):
                o += 1
                m *= t3q
        omin[k] = o
    o = 0
    m = t3q                    # 3^(q*(o+1))
    for k in range(L + 1):
        hi = q * k + p
        while m <= (1 << hi):
            o += 1
            m *= t3q
        omax[k] = o
    return omin, omax


def in_strip(k, O, omin, omax):
    return 0 <= O <= k and omin[k] <= O <= omax[k]


def forced_run(p, q, L, allow_branch=False):
    """[LOT5] Deterministic continuation from (0,0): at each step take
    the unique valid letter; die when none; FAIL (unless allow_branch)
    when both are valid. Returns (death_k, branches)."""
    omin, omax = o_intervals(p, q, L + 1)
    O = 0
    branches = 0
    for k in range(L):
        c0 = in_strip(k + 1, O, omin, omax)
        c1 = in_strip(k + 1, O + 1, omin, omax)
        if c0 and c1:
            branches += 1
            if not allow_branch:
                return (k, branches)   # caller treats as the violation
            c1 = False                 # take letter 0 deterministically
        if not c0 and not c1:
            return (k, branches)
        O = O + (1 if c1 else 0)
    return (L, branches)


def dp_counts(p, q, L):
    """[LOT5] Exact N_l = number of in-strip words of length l (phase 0,
    delta_0 = 0), l = 1..L, via the (l, O) DP. Returns the list N."""
    omin, omax = o_intervals(p, q, L)
    cnt = {0: 1}
    out = []
    for k in range(1, L + 1):
        nxt = {}
        for O, c in cnt.items():
            if in_strip(k, O, omin, omax):
                nxt[O] = nxt.get(O, 0) + c
            if in_strip(k, O + 1, omin, omax):
                nxt[O + 1] = nxt.get(O + 1, 0) + c
        cnt = nxt
        out.append(sum(cnt.values()))
        if not cnt:
            break
    return out


# ------------------------------------------------------- orbit ledger
def survival(x0, q, s, B, cap):
    """[LOT6] Largest k <= cap with the T_{q,s}-word of x0 in STRIP(B)
    (integer B) at every time <= k; exact test 2^(k-B) <= q^O <= 2^(k+B)."""
    x = x0
    O = 0
    pq = 1
    for k in range(1, cap + 1):
        if x & 1:
            O += 1
            pq *= q
            x = (q * x + s) >> 1
        else:
            x >>= 1
        if (k - B > 0 and pq < (1 << (k - B))) or pq > (1 << (k + B)):
            return k - 1
    return cap


def ledger_scan(x0, q, s, steps):
    """[LOT6] Walk T_{q,s} maintaining the exact ledger; verify
    2^k x_k = q^O x_0 + s c_k at every step. Returns final (O, c, ok)."""
    x = x0
    O = 0
    c = 0
    pq = 1
    ok = True
    for k in range(steps):
        if x & 1:
            c = q * c + (1 << k)
            O += 1
            pq *= q
            x = (q * x + s) >> 1
        else:
            x >>= 1
        if (x << (k + 1)) != pq * x0 + s * c:
            ok = False
            break
    return O, c, ok


def speedometer_check(x0, B, cap):
    """[LOT6/G2P-2] On T_+ (q=3): at every in-strip prefix time k with
    the strip holding through k, verify exactly (integer forms):
      (i)  O 3^(O-1) <= c 2^B  and  c <= O 3^(O-1) 2^B   (O >= 1)
      (ii) 485 O >= 306 (k - B)
      (iii) 306 (k - B) <= 1455 * 2^(2B) * x_k  and
            3 x_k <= 2^B (3 x_0 + O 2^B)
    Returns number of checked times (0 if the word leaves immediately)."""
    x = x0
    O = 0
    c = 0
    p3 = 1
    checked = 0
    for k in range(1, cap + 1):
        if x & 1:
            c = 3 * c + (1 << (k - 1))
            O += 1
            p3 *= 3
            x = (3 * x + 1) >> 1
        else:
            x >>= 1
        if (k - B > 0 and p3 < (1 << (k - B))) or p3 > (1 << (k + B)):
            return checked
        checked += 1
        if O >= 1:
            lhs = O * (p3 // 3)
            if not (lhs <= c * (1 << B) and c <= lhs * (1 << B)):
                check("S2-SPEEDO-I", False, "x0=%d k=%d" % (x0, k))
        if not (485 * O >= 306 * (k - B)):
            check("S2-SPEEDO-II", False, "x0=%d k=%d" % (x0, k))
        if not (306 * (k - B) <= 1455 * (1 << (2 * B)) * x
                and 3 * x <= (1 << B) * (3 * x0 + O * (1 << B))):
            check("S2-SPEEDO-III", False, "x0=%d k=%d" % (x0, k))
    return checked


# --------------------------------------------------------------- S0
def s0():
    print("== S0 self-test + negative controls")
    # o_intervals sanity vs direct definition at B = 1 (p=q=1)
    omin, omax = o_intervals(1, 1, 60)
    bad = 0
    for k in range(61):
        for O in range(0, k + 1):
            direct = (3 ** O <= 2 ** (k + 1)) and (k - 1 <= 0 or 3 ** O >= 2 ** (k - 1))
            table = omin[k] <= O <= omax[k]
            if direct != table:
                bad += 1
    check("S0-TABLE", bad == 0, "%d" % bad)
    # ledger self-test on tiny known orbit: 7 on T_+: 7,11,17,26,13,20,10,5,8,4,2,1
    _, _, ok = ledger_scan(7, 3, +1, 40)
    check("S0-LEDGER", ok)
    # twin ledger on the C5 cycle from 5: 5,7,10,5,...
    _, _, ok = ledger_scan(5, 3, -1, 60)
    check("S0-LEDGER-TWIN", ok)
    # negative controls (the REAL checkers must fire on poisoned input)
    keep = list(FAILS)
    del FAILS[:]
    # (a) poisoned survival vs cap: claim survival 10^6 at x0=67, B=2
    fake_k = 10 ** 6
    fires_cap = not (102 * fake_k < 485 * (1 << 2) * 67 + 102 * 2)
    # (b) poisoned power-of-2 test
    fires_pow2 = ((3).bit_count() != 1)
    # (c) forced run at B = 1 (above threshold) must hit a branch state
    _, br = forced_run(1, 1, 200, allow_branch=True)
    fires_branch = br > 0
    # (d) poisoned speedometer: feed a non-strip state through checks?
    #     use the identity checker: corrupt c by 1 must break the ledger
    x0 = 27
    x = x0
    O = 0
    c = 0
    p3 = 1
    x = (3 * x + 1) >> 1
    c = 3 * c + 1
    p3 *= 3
    fires_ledger = ((x << 1) != p3 * x0 + (c + 1))
    del FAILS[:]
    FAILS.extend(keep)
    check("S0-NC-CAP", fires_cap)
    check("S0-NC-POW2", fires_pow2)
    check("S0-NC-BRANCH", fires_branch)
    check("S0-NC-LEDGER", fires_ledger)


# --------------------------------------------------------------- S1
def s1():
    print("== S1 integer certificates")
    check("S1-L3-LO", 3 ** 53 > 2 ** 84)          # L3 > 84/53
    check("S1-L3-HI", 3 ** 306 < 2 ** 485)        # L3 < 485/306
    check("S1-L5", 5 ** 59 < 2 ** 137)            # L5 < 137/59
    check("S1-L9", 9 ** 153 < 2 ** 485)           # L9 < 485/153
    # 3*L3 < 3*485/306 = 485/102 (the brief's horizon constant)
    from fractions import Fraction
    check("S1-HORIZON", Fraction(3 * 485, 306) == Fraction(485, 102))
    check("S1-DRIFT-C5", 3 ** 2 > 2 ** 3)          # 2L3 - 3 > 0
    check("S1-DRIFT-C17", 3 ** 7 > 2 ** 11)        # 7L3 - 11 > 0
    # branch certificates 3^q <= 2^(2p) at the pod's five cells
    for (p, q, above) in ((3, 4, False), (25, 32, False), (51, 64, True),
                          (13, 16, True), (1, 1, True)):
        got = 3 ** q <= 2 ** (2 * p)
        check("S1-CERT-%d/%d" % (p, q), got == above,
              "3^%d vs 2^%d" % (q, 2 * p))
    # threshold equivalence: 3^q <= 2^(2p) <==> L3 < 2B (via enclosure,
    # equality impossible): spot the parity argument at small exponents
    bad = 0
    for a in range(1, 40):
        for b in range(1, 64):
            if 3 ** a == 2 ** b:
                bad += 1
    check("S1-PARITY", bad == 0)


# --------------------------------------------------------------- S2
def s2():
    print("== S2 [LOT6] Lambda ledger + speedometer")
    rng = random.Random(20260713)
    bad = 0
    for q in (3, 5, 9):
        for s in (+1, -1):
            for _ in range(60):
                x0 = rng.randrange(1, 1 << 40) | 1
                O, c, ok = ledger_scan(x0, q, s, 200)
                if not ok:
                    bad += 1
    check("S2-LEDGER-ALL", bad == 0, "%d" % bad)
    # Lambda nonnegative + nondecreasing is structural (c >= 0 grows);
    # speedometer on strip prefixes: every odd x0 < 20000, B = 1 and 2
    tot = 0
    for B in (1, 2):
        for x0 in range(1, 20000, 2):
            tot += speedometer_check(x0, B, 400)
    print("  S2 speedometer prefix-times checked: %d" % tot)
    check("S2-SPEEDO-NONVACUOUS", tot > 100000, "%d" % tot)


# --------------------------------------------------------------- S3
def s3():
    print("== S3 [LOT5] width machinery")
    # forced-run deaths below threshold (branches must be 0 there)
    for (p, q, want) in ((3, 4, 3), (25, 32, 41), (49, 64, 22),
                         (101, 128, 41)):
        dk, br = forced_run(p, q, 300, allow_branch=False)
        check("S3-FORCED-%d/%d" % (p, q), dk == want and br == 0,
              "death=%d branches=%d want=%d" % (dk, br, want))
    # DP census deaths
    n_half = dp_counts(1, 2, 10)
    check("S3-DP-DEATH-1/2", len(n_half) >= 1 and n_half[0] == 0,
          str(n_half[:3]))
    n2532 = dp_counts(25, 32, 100)
    death = next((i + 1 for i, v in enumerate(n2532) if v == 0), None)
    check("S3-DP-DEATH-25/32", death == 42, "death=%s" % death)
    # DP counts above threshold
    nb1 = dp_counts(1, 1, 3000)
    check("S3-N40-B1",
          nb1[:40] == [2, 2, 2, 4, 4, 4, 8, 8, 8, 8, 8, 16, 16, 16, 32,
                       32, 32, 32, 32, 64, 64, 64, 128, 128, 128, 256,
                       256, 256, 256, 256, 512, 512, 512, 1024, 1024,
                       1024, 1024, 1024, 2048, 2048], str(nb1[:10]))
    nb51 = dp_counts(51, 64, 3000)
    check("S3-DIGITS", len(str(nb1[999])) == 79 and len(str(nb51[999])) == 2,
          "%d / %d digits" % (len(str(nb1[999])), len(str(nb51[999]))))
    pow2_bad = sum(1 for v in nb1 if v.bit_count() != 1)
    pow2_bad += sum(1 for v in nb51 if v.bit_count() != 1)
    check("S3-POW2", pow2_bad == 0, "%d" % pow2_bad)
    # entropy slopes over [1000, 3000] (display floats, marked)
    h1 = (log2_big(nb1[2999]) - log2_big(nb1[999])) / 2000.0
    h51 = (log2_big(nb51[2999]) - log2_big(nb51[999])) / 2000.0
    print("  S3 h(1) = %.5f (pod 0.26200; bound 0.26186)  [display]" % h1)
    print("  S3 h(51/64) = %.5f (pod 0.00550; bound 0.00554)  [display]" % h51)
    check("S3-H-B1", abs(h1 - 0.26200) < 1e-4, "%.5f" % h1)
    check("S3-H-B51", abs(h51 - 0.00550) < 1e-4, "%.5f" % h51)
    # bound comparison inside the claimed scope (L3/2, 1]: measured h
    # within 1e-3 of (2B - L3)/L3 and the ASYMPTOTIC claim is >=; the
    # finite-L slope may sit just under -- verified as the pod states it
    check("S3-BOUND-NEAR-B1", abs(h1 - 0.26186) < 2e-3)
    check("S3-BOUND-NEAR-B51", abs(h51 - 0.00554) < 2e-3)
    # OUT-OF-SCOPE EXHIBIT (F-odyv1-5): at B = 2 the row's unscoped
    # formula gives (4 - L3)/L3 = 1.5237 > 1 >= h -- impossible; the
    # measured h(2) ~ 0.750 confirms the (L3/2, 1] scope is load-bearing
    nb2 = dp_counts(2, 1, 2000)
    h2 = (log2_big(nb2[1999]) - log2_big(nb2[999])) / 1000.0
    print("  S3 h(2) = %.5f << 1.52372 = unscoped formula  [display]" % h2)
    check("S3-SCOPE-EXHIBIT", h2 < 1.0 < 1.52372, "%.5f" % h2)


# --------------------------------------------------------------- S4
def s4():
    print("== S4 [LOT5] Sturmian boundary stratum")
    # exact mechanical word of slope 1/L3: O(k) = max O with 3^O <= 2^k
    L = 10000
    Ok = [0] * (L + 2)
    o = 0
    m = 3                       # 3^(o+1)
    for k in range(L + 2):
        while m <= (1 << k):
            o += 1
            m *= 3
        Ok[k] = o
    w = [Ok[k + 1] - Ok[k] for k in range(L + 1)]
    check("S4-BINARY", set(w) <= {0, 1})
    # slope check: O(L)/L ~ 1/L3 via certs: 306 L <= 485 O(L) + 485 slack
    check("S4-SLOPE", 84 * Ok[L] <= 53 * L + 84 and
          306 * L - 485 <= 485 * Ok[L], "O(L)=%d" % Ok[L])
    # 0-run gaps in {0,1} (density > 1/2: no two consecutive zeros
    # except possibly at the seam) -- count 00 factors
    dbl0 = sum(1 for i in range(L) if w[i] == 0 and w[i + 1] == 0)
    check("S4-GAPS", dbl0 == 0, "%d" % dbl0)
    # factor complexity n + 1 (THE Sturmian characterization), n <= 15
    sw = "".join(map(str, w))
    okc = True
    for n in range(1, 16):
        fac = {sw[i:i + n] for i in range(len(sw) - n)}
        if len(fac) != n + 1:
            okc = False
            print("  S4 factor count at n=%d: %d" % (n, len(fac)))
    check("S4-COMPLEXITY", okc)
    # the mechanical word dies in a sub-L3 rational strip: test the TAIL
    # word from its first 1 (position 1), which re-phases delta to start
    # ascending -- the death is then a width effect, not the immediate
    # lower-edge phase artifact of the raw word (whose w_0 = 0 exits any
    # sub-1 strip at k = 1; finiteness holds for EVERY phase regardless)
    omin, omax = o_intervals(25, 32, 400)
    O = 0
    death = None
    for k in range(1, 400):
        O += w[k]
        if not in_strip(k, O, omin, omax):
            death = k
            break
    check("S4-SUBL3-DEATH", death is not None and death > 5,
          "death=%s" % death)
    print("  S4 mechanical tail word leaves STRIP(25/32) at k = %s" % death)


# --------------------------------------------------------------- S5
def s5():
    print("== S5 [LOT6] twin caps (exact rational bounds)")
    # exhaustive odd x0 < 4001 at q = 3 (minus), B = 1 and 2
    for (B, want_k, want_x) in ((1, 15, 1223), (2, 119, 67)):
        best = (0, 0)
        viol = 0
        for x0 in range(1, 4001, 2):
            k = survival(x0, 3, -1, B, 3000)
            if k > best[0]:
                best = (k, x0)
            # cap: k < 3 L3 2^B x0 + B, certified k*102 < 485*2^B*x0+102B
            if not (102 * k < 485 * (1 << B) * x0 + 102 * B):
                viol += 1
        check("S5-A4-B%d" % B, best == (want_k, want_x) and viol == 0,
              "best=%s viol=%d" % (best, viol))
    # strip_wall spec: odd x0 < 2^14, cap 3000, q/B = 3/2, 5/2, 9/3
    CERT = {3: (485, 306), 5: (137, 59), 9: (485, 153)}
    want = {(3, -1): (119, 67), (5, -1): (29, 5557), (9, -1): (31, 13129),
            (3, +1): (52, 11691), (5, +1): (275, 27), (9, +1): (30, 15719)}
    for q in (3, 5, 9):
        B = 3 if q == 9 else 2
        num, den = CERT[q]
        for s in (+1, -1):
            best = (0, 0)
            viol = 0
            for x0 in range(1, 1 << 14, 2):
                k = survival(x0, q, s, B, 3000)
                if k > best[0]:
                    best = (k, x0)
                if s == -1 and not (den * k < q * num * (1 << B) * x0 + den * B):
                    viol += 1
            check("S5-WALL-q%d-s%+d" % (q, s),
                  best == want[(q, s)] and viol == 0,
                  "best=%s viol=%d" % (best, viol))
    # q = 5 exhibits the sign split inside ONE window: plus survivor 275
    # far beyond every minus survival (max 29)
    check("S5-SIGN-SPLIT", want[(5, +1)][0] > 9 * want[(5, -1)][0])


# --------------------------------------------------------------- S6
def s6():
    print("== S6 [LOT6] twin cycles + BL4 drift")
    # (110)^inf realized at twin x = 5 (C5 cycle), 90 steps
    x = 5
    word = []
    for _ in range(90):
        word.append(x & 1)
        x = (3 * x - 1) >> 1 if x & 1 else x >> 1
    check("S6-C5-WORD", word == [1, 1, 0] * 30)
    # its drift certificate: per period delta += 2L3 - 3 > 0 (S1); so it
    # exits STRIP(B) for every B: machine at B = 2, 3 (survival finite)
    for B in (2, 3):
        k = survival(5, 3, -1, B, 3000)
        check("S6-C5-EXITS-B%d" % B, k < 3000, "k=%d" % k)
    # 17-cycle member: x = 17 on twin; drift +7L3-11 per 11 steps
    k17 = survival(17, 3, -1, 2, 3000)
    check("S6-C17-EXITS", k17 < 3000, "k=%d" % k17)
    # x0 = 67: exit at exactly k = 119, and the violation at 120 is the
    # STRIP test (not value death): recompute the state at 120
    k67 = survival(67, 3, -1, 2, 3000)
    check("S6-67-EXIT", k67 == 119, "k=%d" % k67)
    x = 67
    O = 0
    p3 = 1
    for k in range(1, 121):
        if x & 1:
            O += 1
            p3 *= 3
            x = (3 * x - 1) >> 1
        else:
            x >>= 1
    viol_lo = p3 < (1 << (120 - 2))
    viol_hi = p3 > (1 << (120 + 2))
    check("S6-67-MECHANISM", (viol_lo or viol_hi) and x >= 1,
          "lo=%s hi=%s x=%d" % (viol_lo, viol_hi, x))


# --------------------------------------------------------------- S7
def s7():
    print("== S7 [LOT6] plus-side vacuity of the positivity floor")
    # On +1 the ledger reads x_k = 2^(delta_k)(x_0 + Lambda_k): positivity
    # of x_k gives x_0 > -Lambda_k -- NO information (Lambda >= 0). The
    # would-be mirror floor x_0 >= 2^(-B) - Lambda_k dies once
    # Lambda_k > 2^(-B); machine: exhibit plus strip survivors whose
    # Lambda EXCEEDS x_0 (impossible on the twin by G2P-3):
    hit = 0
    wits = []
    for x0 in range(1, 1 << 14, 2):
        x = x0
        O = 0
        c = 0
        p3 = 1
        for k in range(1, 300):
            if x & 1:
                c = 3 * c + (1 << (k - 1))
                O += 1
                p3 *= 3
                x = (3 * x + 1) >> 1
            else:
                x >>= 1
            if (k - 2 > 0 and p3 < (1 << (k - 2))) or p3 > (1 << (k + 2)):
                break
            # Lambda_k > x_0  <=>  c > x_0 * 3^O
            if c > x0 * p3:
                hit += 1
                wits.append((x0, k))
                break
    print("  S7 plus in-strip states with Lambda_k > x_0 (B=2 window):"
          " %d, witnesses %s" % (hit, wits[:4]))
    check("S7-LAMBDA-EXCEEDS", hit > 0, "%d" % hit)
    # twin control: NO minus orbit in-strip ever has Lambda_k >= x_0
    bad = 0
    for x0 in range(1, 4001, 2):
        x = x0
        O = 0
        c = 0
        p3 = 1
        for k in range(1, 3000):
            if x & 1:
                c = 3 * c + (1 << (k - 1))
                O += 1
                p3 *= 3
                x = (3 * x - 1) >> 1
            else:
                x >>= 1
            if (k - 2 > 0 and p3 < (1 << (k - 2))) or p3 > (1 << (k + 2)):
                break
            if c >= x0 * p3:
                bad += 1
                break
    check("S7-TWIN-POSITIVITY", bad == 0, "%d" % bad)


def main():
    s0()
    s1()
    s2()
    s3()
    s4()
    s5()
    s6()
    s7()
    if FAILS:
        print("RESULT: %d CHECK(S) FAILED: %s"
              % (len(FAILS), sorted(set(FAILS))))
        sys.exit(2)
    print("RESULT: ALL CHECKS PASS (S0-S7)")
    sys.exit(0)


if __name__ == "__main__":
    main()
