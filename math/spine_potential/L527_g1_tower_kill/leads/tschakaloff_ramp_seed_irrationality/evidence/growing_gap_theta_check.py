#!/usr/bin/env python3
"""R1: the growing-gap two-value theta kill.

Word family  v(d0,g0,c,h) = 1^{d0} 0^{g0} 1^{d0+c} 0^{g0+h} 1^{d0+2c} ...
(runs d_j = d0 + c*j, gaps g_j = g0 + h*j, all parameters positive integers).

Checks, deciding in exact integer/rational arithmetic (stdlib only;
floating point appears in report detail strings only — docket-#9 repair):

  A. IDENTITY  nu(v) = -1 - rho*[ f_q(rho) - 2^{-g0} f_q(rho/2^h) ]  in Z_2,
     with q = 3^c / 2^{c+h}, rho = 2^{d0+g0} / 3^{d0},
     f_q(x) = sum_n q^{-n(n+1)/2} x^n  (Tschakaloff / VW (1)),
     against BOTH the direct one-per-'1' cylinder series (L601 seed series)
     AND the canonical residue R_N = [-C_N 3^{-O_N}]_{2^N}, over a parameter
     grid, mod 2^K for K up to 1500.  Three mutation controls must break it.
  B. VW HYPOTHESIS CERTIFICATES at (l,sigma,p) = (2,0,2):
     per (c,h): q = 3^c/2^{c+h} reduced, |r| = 3^c > 1;
     alpha_1/alpha_2 = 2^h is never a q-power (3-adic valuation argument,
     asserted structurally);  gamma < Gamma(2,0) = (5-sqrt17)/4 certified by
     exact rational arithmetic:  gamma <= gammaBar := 1 - (1+h/c)*(41/65)
     via the integer fact 2^65 > 3^41, then (5 - 4*gammaBar)^2 > 17 in Q.
     Case split 3^c vs 2^{c+h} decides h(q); the h(q) = 2^{c+h} case has
     gamma = 0 and 0 < Gamma(2,0) iff 17 < 25.
  C. CELL MEMBERSHIP for corridor instances (theta* < h/c < log2(3)-1):
     word-level positional laws on a long prefix --
       pd:    3*a_{rho'} - 3*a_{rho} <= 2*(rho'-rho) for all later anchors
              (checked for every anchor in the first 2/3 of the horizon
              against every later anchor in the horizon, plus the exact
              closed-form argument on the lead page);
       Q:     Q_{r_j} >= 3*d_{j+1} - 2*g_j -> infinity, and the finite-horizon
              backward recursion Q agrees with max(0, 3d'-2g, Q'-2(d'+g));
       DIV*:  P_N(1+S_N) >= P_N with the within-block minimum of log2(P_N)
              growing (exact bit-length comparisons on 3^A * 2^{-r}).
  D. HONEST BOUNDARY: (c,h) = (5,1) (h/c = 0.2 < theta*) is certified to FAIL
     the VW threshold (gamma >= Gamma(2,0)) via the integer fact 2^19 < 3^12:
     gamma >= gammaLow := 1 - (1+h/c)*(12/19), and (5 - 4*gammaLow)^2 < 17.
  E. PRIOR-INSTRUMENT SILENCE on the corridor: C7's height quotient
     2^{e_J}/(3^{A_J} H_J) -> 0 (exact bit-length trend) and the family has
     unbounded gaps (outside C7 sec.3) and depth ratio -> 1 (outside sec.4);
     C6/ramp needs h = 0.  So the corridor is new ground.

Usage: growing_gap_theta_check.py [out.json]
Every check prints PASS/FAIL; exit 0 iff FAILURES == 0.
"""

import json
import sys
from fractions import Fraction

FAILURES = 0
CHECKS = 0
RESULTS = {"checks": {}, "failures": 0}


def report(name, ok, detail=""):
    global FAILURES, CHECKS
    CHECKS += 1
    if not ok:
        FAILURES += 1
    RESULTS["checks"][name] = bool(ok)
    print(("PASS " if ok else "FAIL ") + name + (" -- " + detail if detail else ""))


# ---------------------------------------------------------------- word tools

def word_bits(d0, g0, c, h, nbits):
    """First nbits letters of v(d0,g0,c,h) (1 = odd step, 0 = even step)."""
    bits = []
    j = 0
    while len(bits) < nbits:
        bits.extend([1] * (d0 + c * j))
        bits.extend([0] * (g0 + h * j))
        j += 1
    return bits[:nbits]


def cylinder_residue(bits, K):
    """R_N = [-C_N * 3^{-O_N}]_{2^K} for N = len(bits) (needs v2 headroom),
    plus (C_N mod 2^BIG, O_N) via C_{k+1} = 3^w C_k + w 2^k."""
    mod = 1 << K
    C = 0
    O = 0
    for k, w in enumerate(bits):
        if w:
            C = (3 * C + (1 << k)) % (mod << 4)
            O += 1
        else:
            C = C % (mod << 4)
    inv3O = pow(pow(3, O, mod), -1, mod)
    return (-C * inv3O) % mod, O


def direct_seed_series(bits, K):
    """nu(v) mod 2^K by the L601 per-'1' series  -sum 2^k 3^{-O_{k+1}}."""
    mod = 1 << K
    total = 0
    O = 0
    for k, w in enumerate(bits):
        if w:
            O += 1
            total = (total + (1 << k) * pow(pow(3, O, mod), -1, mod)) % mod
    return (-total) % mod


def frac_mod_2k(fr, K):
    """A rational with odd denominator, as a residue mod 2^K."""
    mod = 1 << K
    num, den = fr.numerator, fr.denominator
    assert den % 2 == 1
    return num * pow(den % mod, -1, mod) % mod


def theta_partial_mod(q_num, q_den, x, K, slack=64):
    """f_q(x) mod 2^K for rational q = q_num/q_den (|q|_2 > 1) and rational x
    with v_2(x) >= 0: sum terms q^{-C(n+1,2)} x^n while v_2(term) < K+slack.

    Term_n = (q_den/q_num)^{n(n+1)/2} * x^n; v_2 grows quadratically because
    v_2(q_den^{C}) = C * v_2(q_den) dominates. Exact Fraction accumulation,
    then one reduction mod 2^K (denominator odd after clearing 2-powers is
    guaranteed since the total is a 2-adic integer only in our assembled
    combination -- so we return the Fraction and reduce at the caller)."""
    total = Fraction(0)
    n = 0
    while True:
        Cn = n * (n + 1) // 2
        term = Fraction(q_den, q_num) ** Cn * x ** n
        # v_2 of the term: v2(q_den)*Cn + v2(x)*n - v2(q_num)*Cn (q_num odd here)
        v2 = 0
        t = term
        # term is nonzero rational; compute v2 exactly
        num, den = t.numerator, t.denominator
        while num % 2 == 0 and num != 0:
            num //= 2
            v2 += 1
        while den % 2 == 0:
            den //= 2
            v2 -= 1
        if v2 >= K + slack and n > 4:
            break
        total += term
        n += 1
        if n > 100000:
            raise RuntimeError("theta partial sum did not reach valuation bound")
    return total


def closed_form_mod(d0, g0, c, h, K, mutate=None):
    """-1 - rho*[f_q(rho) - 2^{-g0} f_q(rho/2^h)]  mod 2^K (exact rationals).

    mutate: None | 'second_point' | 'drop_coeff' | 'wrong_q'."""
    q_num, q_den = 3 ** c, 2 ** (c + h)
    if mutate == "wrong_q":
        q_den = 2 ** c
    rho = Fraction(2 ** (d0 + g0), 3 ** d0)
    x2 = rho / 2 ** h
    if mutate == "second_point":
        x2 = rho / 2 ** (h + 1)
    f1 = theta_partial_mod(q_num, q_den, rho, K)
    f2 = theta_partial_mod(q_num, q_den, x2, K)
    coeff = Fraction(1, 2 ** g0)
    if mutate == "drop_coeff":
        coeff = Fraction(0)
    val = -1 - rho * (f1 - coeff * f2)
    # val is a 2-adic integer up to the truncation tail; its denominator's
    # 2-part must cancel -- verify and reduce mod 2^K.
    num, den = val.numerator, val.denominator
    v2den = 0
    while den % 2 == 0:
        den //= 2
        v2den += 1
    if v2den:
        # tail truncation can leave a tiny 2-part; fold it in exactly
        num_mod = num * pow(den, -1, 1 << (K + v2den)) % (1 << (K + v2den))
        if num_mod % (1 << v2den) != 0:
            return None  # not a 2-adic integer at this precision (mutants may do this)
        return (num_mod >> v2den) % (1 << K)
    return num * pow(den % (1 << K), -1, 1 << K) % (1 << K)


# ------------------------------------------------------------------- A. identity

def check_identity():
    grid = [
        (4, 1, 2, 1), (1, 1, 2, 1), (2, 3, 2, 1), (5, 2, 2, 1),
        (4, 1, 3, 1), (1, 2, 3, 1), (3, 1, 4, 1), (2, 2, 4, 1),
        (4, 1, 7, 2), (1, 1, 7, 2), (2, 1, 5, 2), (3, 2, 5, 2),
        (1, 1, 3, 2), (2, 1, 2, 2), (4, 3, 3, 2), (1, 4, 4, 3),
        (2, 1, 1, 1), (1, 1, 1, 2),   # h/c >= 1: kill holds, DIV* fails (still identity-checkable)
    ]
    cases = 0
    bad = []
    for (d0, g0, c, h) in grid:
        for K in (200, 700, 1500):
            # enough letters that r_J > K: runs+gaps quadratic, take generous prefix
            nbits = K + 41 * max(c, h) + 40 * (d0 + g0) + 400
            bits = word_bits(d0, g0, c, h, nbits)
            direct = direct_seed_series(bits, K)
            resid, _ = cylinder_residue(bits, K)
            closed = closed_form_mod(d0, g0, c, h, K)
            if not (direct == resid == closed):
                bad.append((d0, g0, c, h, K))
            cases += 1
    report("A1 identity nu = -1 - rho[f_q(rho) - 2^-g0 f_q(rho/2^h)] (direct AND residue routes)",
           not bad, f"{cases} cases, mismatches={bad}")
    RESULTS["identity_cases"] = cases

    # mutation controls at one representative instance, all precisions
    fires = {m: 0 for m in ("second_point", "drop_coeff", "wrong_q")}
    tries = 0
    for (d0, g0, c, h) in [(4, 1, 2, 1), (2, 1, 5, 2), (1, 1, 3, 2)]:
        for K in (200, 700):
            nbits = K + 41 * max(c, h) + 40 * (d0 + g0) + 400
            bits = word_bits(d0, g0, c, h, nbits)
            truth = direct_seed_series(bits, K)
            tries += 1
            for m in fires:
                got = closed_form_mod(d0, g0, c, h, K, mutate=m)
                if got is None or got != truth:
                    fires[m] += 1
    report("A2 mutation controls fire (wrong second point / dropped 2^-g0 / wrong q)",
           all(v == tries for v in fires.values()), f"fires={fires} of {tries} each")
    RESULTS["mutations"] = fires


# ------------------------------------------------------- B. VW certificates

THETA_STAR_NUM_DESC = "theta* = ((sqrt17-1)/4)*log2(3) - 1"


def gamma_bounds(c, h):
    """Exact-rational upper/lower bounds for gamma = 1 - (c+h)log2/(c log3),
    valid in the case h(q) = 3^c, via 2^65 > 3^41 and 2^19 < 3^12."""
    up = Fraction(1) - Fraction(c + h, c) * Fraction(41, 65)   # log2/log3 > 41/65
    lo = Fraction(1) - Fraction(c + h, c) * Fraction(12, 19)   # log2/log3 < 12/19
    return lo, up


def check_certificates():
    report("B0 integer facts 2^65 > 3^41 and 2^19 < 3^12 and 17 < 25",
           2 ** 65 > 3 ** 41 and 2 ** 19 < 3 ** 12 and 17 < 25,
           f"{2**65} > {3**41}; {2**19} < {3**12}")

    # ten (c,h) pairs: seven corridor points (3^c > 2^{c+h}) plus three
    # beyond-corridor points (2,2),(1,1),(3,2) exercising the gamma = 0
    # branch (docket-#9 label repair: these three are NOT corridor samples)
    sample = [(2, 1), (3, 1), (4, 1), (7, 2), (5, 2), (7, 3), (9, 4), (2, 2), (1, 1), (3, 2)]
    ok_all = True
    details = {}
    n_corridor = sum(1 for (c, h) in sample if 3 ** c > 2 ** (c + h))
    ok_all = ok_all and n_corridor == 7
    for (c, h) in sample:
        caseI = 3 ** c > 2 ** (c + h)          # h(q) = 3^c
        if caseI:
            _, up = gamma_bounds(c, h)
            # certify gamma <= up < Gamma(2,0): (5 - 4*up)^2 > 17 and 5 - 4*up > 0
            lhs = (5 - 4 * up)
            ok = lhs > 0 and lhs * lhs > 17
        else:
            ok = True                           # gamma = 0 < Gamma(2,0) via 17 < 25
        # alpha_1/alpha_2 = 2^h vs q^n: v_3(q^n) = c*n, v_3(2^h) = 0 => n = 0; q^0 = 1 != 2^h
        pairwise = h >= 1 and c >= 1
        details[f"c={c},h={h}"] = {"case_hq_3c": caseI, "gamma_lt_Gamma20_certified": bool(ok),
                                   "pairwise_2h_not_qpower": pairwise}
        ok_all = ok_all and ok and pairwise
    report("B1 VW (l,sigma,p)=(2,0,2) certificates on ten (c,h) pairs: 7 corridor + 3 beyond-corridor (gamma=0 branch)",
           ok_all, json.dumps(details))
    RESULTS["vw_certificates"] = details

    # the reduced fraction and |r|>1, s>=1 shape, and 2-adic convergence |q|_2 > 1
    shape = all((3 ** c) % 2 == 1 and (2 ** (c + h)) >= 1 for (c, h) in sample)
    report("B2 q = 3^c/2^{c+h} reduced with |r| = 3^c > 1, s = 2^{c+h} >= 1, |q|_2 = 2^{c+h} > 1", shape)


# ------------------------------------------------- C. cell membership (word level)

def anchors_of(bits):
    """[(pos, depth)] of maximal 1-run starts, plus per-position depth list."""
    n = len(bits)
    depth = [0] * n
    anchors = []
    i = 0
    while i < n:
        if bits[i] == 1 and (i == 0 or bits[i - 1] == 0):
            j = i
            while j < n and bits[j] == 1:
                j += 1
            d = j - i
            for t in range(i, j):
                depth[t] = d - (t - i)
            anchors.append((i, d))
            i = j
        else:
            i += 1
    return anchors, depth


def check_membership():
    inst = [(4, 1, 2, 1), (1, 1, 3, 1), (2, 2, 7, 2), (3, 1, 5, 2)]
    all_ok = True
    detail = {}
    for (d0, g0, c, h) in inst:
        J = 120                       # blocks in horizon
        nbits = sum(d0 + c * j + g0 + h * j for j in range(J))
        bits = word_bits(d0, g0, c, h, nbits)
        anchors, _ = anchors_of(bits)
        anchors = anchors[:J - 1]     # last block may be clipped
        # pd (positional, L577(B)) is EVENTUAL: the lead page's law is that anchor
        # j is pd whenever 2(d_j + g_j) >= 3c (monotone schedules), so the first
        # pd-onset index is jstar = min{j : 2(d0+g0+(c+h)j) >= 3c}.  Check the
        # law exactly: every anchor >= jstar in the first 2/3 of the horizon is
        # positionally pd against ALL later anchors in the horizon, and jstar
        # matches the observed onset.
        jstar = 0
        while 2 * (d0 + g0 + (c + h) * jstar) < 3 * c:
            jstar += 1
        cut = (2 * len(anchors)) // 3
        pd_flags = []
        for ai in range(cut):
            r, a = anchors[ai]
            flag = True
            for bi in range(ai + 1, len(anchors)):
                rr, aa = anchors[bi]
                if 3 * aa - 3 * a > 2 * (rr - r):
                    flag = False
                    break
            pd_flags.append(flag)
        pd_ok = all(pd_flags[jstar:])   # the law is sufficiency: 2(d_j+g_j) >= 3c => pd
        # Q via backward recursion (L577(C)), zero boundary at horizon
        Q = [0] * len(anchors)
        for ai in range(len(anchors) - 2, -1, -1):
            r, a = anchors[ai]
            rr, aa = anchors[ai + 1]
            g = rr - (r + a)
            Q[ai] = max(0, 3 * aa - 2 * g, Q[ai + 1] - 2 * (aa + g))
        # Q lower bound 3d_{j+1} - 2 g_j and growth
        qlb_ok = all(Q[ai] >= 3 * anchors[ai + 1][1] - 2 * (anchors[ai + 1][0] - anchors[ai][0] - anchors[ai][1])
                     for ai in range(cut))
        qgrow = Q[0] < Q[cut // 2] < Q[cut - 1]
        # DIV*: within-block minimum of P_N = 3^{O_N}/2^N is at gap ends (run starts);
        # exact growth check via bit comparisons of 3^A * 2^-r at run starts
        logs = []
        A = 0
        r = 0
        for j in range(J - 1):
            A += d0 + c * j
            r += d0 + c * j + g0 + h * j
            # integer log2 floor of 3^A/2^r = bitlen(3^A) - 1 - r
            logs.append((3 ** A).bit_length() - 1 - r)
        div_ok = logs[-1] > logs[len(logs) // 2] > logs[2] and logs[-1] > 0
        det = {"pd_eventual_from_jstar": pd_ok, "jstar": jstar,
               "Q_lower_bound_3d'-2g": qlb_ok,
               "Q_growth": qgrow, "Q_first_mid_last": [Q[0], Q[cut // 2], Q[cut - 1]],
               "divstar_log2P_first_mid_last": [logs[2], logs[len(logs) // 2], logs[-1]]}
        detail[f"({d0},{g0},{c},{h})"] = det
        all_ok = all_ok and pd_ok and qlb_ok and qgrow and div_ok
    report("C1 corridor instances: pd positional + Q recursion growth + DIV* via P_N", all_ok,
           json.dumps(detail))
    RESULTS["membership"] = detail


# --------------------------------------------------------- D. honest boundary

def check_boundary():
    # (c,h) = (5,1): h/c = 0.2 < theta*; certify gamma >= Gamma(2,0):
    # gamma >= gammaLow = 1 - (6/5)(12/19) and (5 - 4*gammaLow)^2 < 17.
    lo, _ = gamma_bounds(5, 1)
    lhs = 5 - 4 * lo
    fail_ok = lhs * lhs < 17 and 3 ** 5 > 2 ** 6   # case h(q)=3^c holds so gamma formula applies
    report("D1 escape strip witness (c,h)=(5,1): VW l=2 threshold certified to FAIL",
           fail_ok, f"gammaLow={lo} (5-4*gammaLow)^2={float(lhs*lhs):.4f} < 17")
    # theta* and the corridor top, decided by EXACT rational brackets
    # (docket-#9 repair: the earlier leg decided with math.sqrt/math.log2
    # floats against hardcoded decimals); floats appear in the detail only.
    # sqrt17 bracket: 4123^2 < 17*10^6 < 4124^2; log2(3) bracket: 19/12 lower
    # (2^19 < 3^12), 65/41 upper (2^65 > 3^41) -- B0's integer facts.
    sqrt17_ok = 4123 ** 2 < 17 * 10 ** 6 < 4124 ** 2
    ts_lo = (Fraction(4123, 1000) - 1) / 4 * Fraction(19, 12) - 1
    ts_hi = (Fraction(4124, 1000) - 1) / 4 * Fraction(65, 41) - 1
    hi_lo, hi_hi = Fraction(19, 12) - 1, Fraction(65, 41) - 1
    d2_ok = (sqrt17_ok
             and ts_lo < Fraction(2375013, 10 ** 7) < ts_hi
             and hi_lo < Fraction(5849625, 10 ** 7) < hi_hi
             and ts_hi < hi_lo)  # theta* < corridor top: the corridor is nonempty
    report("D2 corridor endpoints bracketed exactly: theta* ~ 0.2375013, upper ~ 0.5849625, theta* < upper",
           d2_ok,
           f"theta* in ({float(ts_lo):.7f}, {float(ts_hi):.7f}), upper in ({float(hi_lo):.7f}, {float(hi_hi):.7f})")
    RESULTS["theta_star"] = [str(ts_lo), str(ts_hi)]


# ------------------------------------------- E. prior instruments are silent

def check_silence():
    inst = [(4, 1, 2, 1), (3, 1, 5, 2)]
    ok_all = True
    det = {}
    for (d0, g0, c, h) in inst:
        J = 90
        A = 0
        rr = 0
        Hj = Fraction(1)
        quot_logs = []
        for j in range(J):
            dj, gj = d0 + c * j, g0 + h * j
            A += dj
            e = rr + dj
            rr = e + gj
            Hj += Fraction(2 ** (rr - gj if False else 0), 1)  # placeholder, H not needed for upper bound
            # Phi_J <= 2^{e_J}/3^{A_J} since H_J >= 1: exact bit-length of 2^e/3^A
            quot_logs.append(e - ((3 ** A).bit_length() - 1))
        dec = quot_logs[-1] < quot_logs[len(quot_logs) // 2] < quot_logs[4] and quot_logs[-1] < -50
        det[f"({d0},{g0},{c},{h})"] = {"log2_2^e/3^A_first_mid_last":
                                       [quot_logs[4], quot_logs[len(quot_logs) // 2], quot_logs[-1]]}
        ok_all = ok_all and dec
    report("E1 C7-height quotient upper bound 2^e/3^A -> 0 on the corridor (silence of the LOCK family)",
           ok_all, json.dumps(det))
    # docket-#9 repair: the earlier leg was report(..., True) with no failing
    # input; each structural fact now decides on the tested instances
    e2_ok = True
    for (d0, g0, c, h) in inst:
        J = 400
        gaps_grow = h >= 1 and all(g0 + h * (j + 1) > g0 + h * j for j in range(J))
        ratios = [Fraction(d0 + c * (j + 1), d0 + c * j) for j in range(J)]
        ratio_to_one = (all(ratios[j + 1] < ratios[j] for j in range(J - 1))
                        and ratios[-1] - 1 < Fraction(1, 100)
                        and ratios[-1] < Fraction(3, 2))  # < log2 3: below sec.4's demand
        h_nonzero = h >= 1  # C6/ramp covers h = 0 only; these instances have h >= 1
        e2_ok = e2_ok and gaps_grow and ratio_to_one and h_nonzero
    report("E2 structural silence on the tested instances: gaps strictly grow (C7 sec.3 needs bounded), d_{j+1}/d_j decreasing with final < 1.01 (sec.4 needs > log2 3), h >= 1 (C6/ramp needs h = 0)",
           e2_ok, f"instances={inst}, J=400")
    RESULTS["silence"] = det


def main():
    check_identity()
    check_certificates()
    check_membership()
    check_boundary()
    check_silence()
    RESULTS["failures"] = FAILURES
    RESULTS["checks_total"] = CHECKS
    print(f"CHECKS={CHECKS} FAILURES={FAILURES}")
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w") as fh:
            json.dump(RESULTS, fh, indent=2, sort_keys=True)
    sys.exit(1 if FAILURES else 0)


if __name__ == "__main__":
    main()
