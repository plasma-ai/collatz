#!/usr/bin/env python3
"""Exact evidence for the even-bank ledger cap (word-decided form).

Eight legs, eight mutations that must fire.  Every decision uses Python
``int`` and ``fractions.Fraction``; ``log_2 3`` enters only through integer
certificates.  No floating point decides anything -- floats appear only in
report formatting.

Run with ``python3 main.py``.  Exit 0 and a final ``OVERALL PASS`` is green.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F


def require(cond: bool, tag: str, detail: str = "") -> None:
    if not cond:
        raise AssertionError(f"{tag}: {detail}")


def fires(fn, tag: str) -> None:
    """A mutation must fail.  Silence here would be a dead control."""
    try:
        fn()
    except AssertionError:
        return
    raise AssertionError(f"mutation did not fire: {tag}")


def v2(n: int) -> int:
    require(n > 0, "v2-domain", f"n={n}")
    return (n & -n).bit_length() - 1


def shortcut(x: int, c: int = 1) -> int:
    return (3 * x + c) // 2 if x & 1 else x // 2


def log2_3_certificates() -> tuple[F, F]:
    """19/12 < log_2 3 < 27/17, from two big-int comparisons."""
    require(3**12 > 2**19, "log2-3-lower-certificate")
    require(3**17 < 2**27, "log2-3-upper-certificate")
    return F(19, 12), F(27, 17)


def log2_3_window(q: int = 1 << 20) -> tuple[F, F]:
    """p/q < log_2 3 < (p+1)/q, p = floor(q log_2 3), by binary search on the
    integer comparison 2**mid <= 3**q.  Leg (F) needs a window narrower than
    1/B for its largest stage size B, which the two small certificates alone do
    not give; this costs one big power (~1.6 Mbit at q = 2^20).
    """
    three_q = 3**q
    lo, hi = (3 * q) // 2, (8 * q) // 5
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if three_q > 2**mid:
            lo = mid
        else:
            hi = mid
    require(three_q > 2**lo and three_q < 2 ** (lo + 1), "log2-3-window")
    c_lo, c_hi = log2_3_certificates()
    require(c_lo < F(lo, q) and F(lo + 1, q) < c_hi, "window-inside-certificates")
    return F(lo, q), F(lo + 1, q)


def stage_net_positive(A: int, B: int) -> bool:
    """Decide A*log2(9/8)-B*log2(4/3)>0 by integer powers."""
    require(A >= 0 and B >= 1, "stage-net-domain")
    return 3 ** (2 * A + B) > 2 ** (3 * A + 2 * B)


def least_positive_A(B: int) -> int:
    lo, hi = 0, 4 * B + 4
    require(not stage_net_positive(lo, B), "stage-search-lower")
    require(stage_net_positive(hi, B), "stage-search-upper")
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if stage_net_positive(mid, B):
            hi = mid
        else:
            lo = mid
    return hi


def blocks_of(seed: int, nsteps: int) -> list[dict]:
    """Every COMPLETE anchor block of the orbit prefix, from L577(D)'s
    definitions: anchor r has x_r+1 = 2^d m with d >= 1 and (r == 0 or
    v_2(x_{r-1}+1) == 0); d odd steps reach the exit e = r+d with
    A = x_e+1 = 3^d m; g = v_2(A-1) even steps reach the next anchor."""
    xs = [seed]
    for _ in range(nsteps):
        xs.append(shortcut(xs[-1]))
    dep = [v2(x + 1) for x in xs]
    rs = [k for k, a in enumerate(dep) if a >= 1 and (k == 0 or dep[k - 1] == 0)]
    out: list[dict] = []
    for i in range(len(rs) - 1):
        r, rp = rs[i], rs[i + 1]
        d = dep[r]
        e = r + d
        if e >= len(xs) or rp <= e or rp + dep[rp] >= len(xs):
            continue
        out.append({
            "r": r, "rp": rp, "d": d, "dp": dep[rp], "e": e, "g": rp - e,
            "mp": (xs[rp] + 1) >> dep[rp],
            "A": 3**d * ((xs[r] + 1) >> d),
            "xr": xs[r], "xrp": xs[rp], "xe": xs[e],
            "run_vals": [xs[t] for t in range(r, e)],
            "gap_vals": [xs[t] for t in range(e, rp)],
        })
    return out


BATTERY = list(range(3, 700, 2)) + [10_087, 2**20 - 5, 2**31 + 11, 3**17]


# ------------------------------------------------------------------ leg A + B

def leg_ab(mutate_factorisation: bool = False,
           invert_cap: bool = False) -> dict:
    """(A) the exact anchor factorization; (B) the cap."""
    nfac = ncap = 0
    tightest = None
    for seed in BATTERY:
        rows = blocks_of(seed, 200)
        if len(rows) < 3:
            continue
        x0 = rows[0]["xr"]
        D = E = 0
        P = F(1)
        su = F(0)
        cap = F(0)
        for b in rows:
            A, g = b["A"], b["g"]
            u = F(2**g - 1, A)
            # the block telescope, computed straight off the orbit values
            direct = F(1)
            for x in b["gap_vals"]:
                require(x % 2 == 0, "even-gap", f"seed={seed} x={x}")
                direct *= F(x + 2, x + 1)
            require(direct == 1 + u == F(A + 2**g - 1, A),
                    "block-telescope", f"seed={seed} r={b['r']}")
            require(2 ** (b["dp"] + g) * b["mp"] == A + 2**g - 1,
                    "honest-hop", f"seed={seed} r={b['r']}")
            D += b["d"]
            E += g
            P *= 1 + u
            # (A) exact: (x_{r'}+1) * 2^(D+E) == (x0+1) * 3^D * P
            rhs = F(x0 + 1) * 3**D * (F(1) if mutate_factorisation else P)
            require(F(b["xrp"] + 1) * 2 ** (D + E) == rhs,
                    "factorisation", f"seed={seed} r={b['r']}")
            nfac += 1
            # (B) the cap, in exact rationals: 2^{-R} == 2^(D+E)/3^D
            su += u
            term = F(3**D, 2 ** (D + E)) if invert_cap else F(2 ** (D + E), 3**D)
            cap += term
            bound = cap / (x0 + 1)
            require(su < bound, "cap",
                    f"seed={seed} r={b['r']} sum={su} bound={bound}")
            ratio = su / bound
            tightest = ratio if tightest is None else max(tightest, ratio)
            ncap += 1
    require(nfac > 0 and ncap > 0, "leg-ab-nonvacuity")
    assert tightest is not None
    return {"anchors": nfac, "prefixes": ncap, "tightest_ratio": tightest}


# ---------------------------------------------------------------------- leg C

def leg_c(mutate_coefficient: bool = False) -> dict:
    """The fence-witness stream: g_j = 1; d_j = 2 except d_j = 1 at j = 2^t.

    The WHOLE infinite series is certified below 31: the head to J = 12000 as
    one integer comparison at common denominator 3^{2J}, the tail by the exact
    closed form Sum_{j>=M} j x^j = x^M (M/(1-x) + x/(1-x)^2) at x = 8/9 under
    the per-j majorant term_j = (8/9)^j (3/2)^{kappa_j} <= (3/2) j (8/9)^j
    (equivalent integer premise 2*3^kappa <= 3j*2^kappa, asserted per j;
    kappa_j = #{t : 2^t < j} <= log2 j + 1 for every j)."""
    lo, hi = log2_3_certificates()
    coeff_lo = (lo - 2) if mutate_coefficient else (2 * lo - 3)
    coeff_hi = (hi - 2) if mutate_coefficient else (2 * hi - 3)
    require(coeff_lo > 0, "witness-coefficient-positive", f"lo={coeff_lo}")

    J = 12000
    kap = 0
    D = E = 0
    num = 0                       # head numerator over denominator 3^{2J}
    samples = {}
    for j in range(1, J + 1):
        # block j-1 of the stream (0-indexed): d = 1 exactly at 2^t, t >= 0
        b = j - 1
        if b >= 1 and (b & (b - 1)) == 0:
            kap += 1
            D += 1
        else:
            D += 2
        E += 1
        require(D == 2 * j - kap, "D-closed-form", f"j={j}")
        require(2 * 3**kap <= 3 * j * 2**kap, "majorant-premise", f"j={j}")
        num += 2 ** (D + E) * 3 ** (2 * J - D)
        if j in (1, 10, 100, 1000, 4000, 12000):
            samples[j] = (lo * D - D - E, hi * D - D - E,
                          F(2 ** (D + E), 3**D))
    head = F(num, 3 ** (2 * J))
    require(samples[1000][2] < F(1, 10**40), "witness-tail-small")
    M = J + 1
    tail = F(3, 2) * F(8, 9) ** M * (9 * M + 72)
    require(tail < F(1, 10**600), "closed-form-tail")
    require(head + tail < 31, "whole-series-below-31",
            f"head={float(head)}")
    # bank conclusion constant: 31/ln2 < 45  <=>  e^31 < 2^45, via
    # e < 27183/10000 (series upper bound) and one integer comparison.
    s = F(0)
    fact = 1
    for k in range(14):
        if k:
            fact *= k
        s += F(1, fact)
    s += F(1, fact * 13)
    require(s < F(27183, 10000), "e-upper-certificate")
    require(27183**31 < 2**45 * 10000**31, "log-bank-below-45")
    return {"coefficient": (coeff_lo, coeff_hi), "series": head,
            "samples": samples}


# ---------------------------------------------------------------------- leg D

def leg_d(widen_lower: bool = False) -> dict:
    """L379's filed two-sided f-bracket, and the reset-toll floor term."""
    nbr = neq = 0
    for seed in BATTERY:
        for b in blocks_of(seed, 200):
            A, g, xp = b["A"], b["g"], b["xrp"]
            u = F(2**g - 1, A)
            lower = F(1, 2 * xp - 1) if widen_lower else F(1, 2 * xp + 1)
            require(lower <= u < F(1, xp), "f-bracket",
                    f"seed={seed} r={b['r']} g={g}")
            attack = F(2**g, 2 * A)            # the reset-toll floor term
            require(attack >= F(1, 2 * xp + 1), "floor-vs-filed",
                    f"seed={seed} r={b['r']}")
            if attack == F(1, 2 * xp + 1):
                require(g == 1, "coincidence-only-at-g1",
                        f"seed={seed} r={b['r']} g={g}")
                neq += 1
            nbr += 1
    require(nbr > 0, "leg-d-nonvacuity")
    return {"blocks": nbr, "coincide_at_g1": neq}


# ---------------------------------------------------------------------- leg E

def leg_e(drop_cone: bool = False) -> dict:
    """Clause (f)'s cone with the even bank retained on the restrictive side."""
    npair = 0
    for seed in [3, 7, 27, 703, 10_087, 2**20 - 5, 6171, 9663, 77031]:
        xs = [seed]
        for _ in range(300):
            xs.append(shortcut(xs[-1]))
        dep = [v2(x + 1) for x in xs]
        rs = [k for k, a in enumerate(dep)
              if a >= 1 and (k == 0 or dep[k - 1] == 0)]
        if len(rs) < 3:
            continue
        e = rs[0] + dep[rs[0]]
        A = xs[e] + 1
        # Q_r = D3(x_e) = max_h (3 a_{e+h} - 2h).  The prefix enters the
        # 1 <-> 2 cycle, whose scores fall by four per cycle, so this finite
        # max equals the infinite-tail max.
        Qr = max(3 * dep[e + h] - 2 * h for h in range(len(dep) - e))
        Q = 0 if drop_cone else Qr
        for k in range(e + 1, min(e + 90, len(xs))):
            tau, a = k - e, dep[k]
            M = (xs[k] + 1) >> a
            O = sum(1 for t in range(e, k) if xs[t] & 1)
            P = F(1)
            for t in range(e, k):
                if xs[t] % 2 == 0:
                    P *= F(xs[t] + 2, xs[t] + 1)
            require(F(2 ** (tau + a) * M) == F(A) * 3**O * P,
                    "transfer-identity", f"seed={seed} k={k}")
            require(3 * a <= 2 * tau + Q, "cone", f"seed={seed} k={k}")
            require(F(A) ** 3 * 3 ** (3 * O) * P**3
                    <= F(2 ** (5 * tau + Q)) * M**3,
                    "cone-with-bank", f"seed={seed} k={k}")
            npair += 1
    require(npair > 0, "leg-e-nonvacuity")
    return {"pairs": npair}


# ---------------------------------------------------------------------- leg F

def leg_f(claim_divergence: bool = False) -> dict:
    """Certify that the removed stage-doubled word has a convergent series.

    Stage n contains A_n gain blocks followed by B_n loss blocks.  The exact
    rule has one surplus gain beyond the least positive net, so stage endpoints
    contract ``2^{-R}`` by more than 8/9.  Ordered geometric sums then give the
    whole series bound 108.  ``claim_divergence`` is the live red mutation:
    putting this word back as a witness must fail after the certificate is
    established.
    """
    L20, H20 = log2_3_window(1 << 20)
    up_lo, up_hi = 2 * L20 - 3, 2 * H20 - 3
    dn_lo, dn_hi = L20 - 2, H20 - 2
    require(up_lo > 0 > dn_hi, "two-type-signs")

    r = (2 - H20) / (2 * L20 - 3)
    require(r == F(217599, 89089), "stage-rule-r", f"r={r}")
    expected_A = [4, 11, 41, 158, 627, 2503, 10006, 40019, 160073]
    stages = []
    for n, expected in enumerate(expected_A):
        B = 4**n
        A = int(r * B) + 2
        require(A == expected, "stage-A", f"n={n} A={A}")
        require(stage_net_positive(A - 1, B), "stage-surplus-gain",
                f"n={n} A={A} B={B} least={least_positive_A(B)}")
        # Correct enclosure pairing: lower with lower, upper with upper.
        net_lo = A * up_lo + B * dn_lo
        net_hi = A * up_hi + B * dn_hi
        require(0 < net_lo < net_hi, "stage-correct-enclosure", f"n={n}")
        stages.append((n, A, B, net_lo, net_hi))

    L21, _ = log2_3_window(1 << 21)
    gamma_lower = (2 * r + 1) * L21 - (3 * r + 2)
    require(gamma_lower == F(346109, 186833174528),
            "fixed-stage-margin", f"margin={gamma_lower}")

    U, V = F(8, 9), F(4, 3)
    gain_bound = U / (1 - U)
    reverse_loss_bound = 1 / (1 - 1 / V)
    total_bound = (gain_bound + reverse_loss_bound) / (1 - U)
    require(gain_bound == 8 and reverse_loss_bound == 4
            and total_bound == 108, "stage-series-bound")

    # Record, and thereby fix, the old endpoint cross-pairing defect.
    _, A8, B8, correct_lo, correct_hi = stages[-1]
    wrong_lo = A8 * up_lo + B8 * dn_hi
    wrong_hi = A8 * up_hi + B8 * dn_lo
    require(correct_lo < wrong_lo and wrong_hi < correct_hi,
            "stage-cross-pairing-detected")

    if claim_divergence:
        # The mutation restores the word as a divergence witness.  Divergence
        # of the ordered series needs the stage contraction to fail, i.e. the
        # exact per-B margin r*alpha - beta to be non-positive.  The computed
        # margin decides; the leg fires because it is positive.
        require(gamma_lower <= 0, "stage-witness-series-converges",
                f"exact margin {gamma_lower} > 0 forces sum < {total_bound}")
    return {
        "stages": stages,
        "blocks_checked": sum(A + B for _, A, B, _, _ in stages),
        "margin": gamma_lower,
        "total_bound": total_bound,
        "cross_gaps": (wrong_lo - correct_lo, correct_hi - wrong_hi),
    }


# ---------------------------------------------------------------------- leg G

def leg_g(tighten_upper: bool = False) -> dict:
    """The word-decided dichotomy's finite skeleton, the anchor/odd-point run
    comparison, and the constant-1 tightness family.

    Per orbit: (i) per-j  1/(3(x_{r_{j+1}}+1)) < u_j < 2/(x_{r_{j+1}}+1)
    (the bracket pushed through 2x+1 < 3(x+1) and x+1 <= 2x); (ii) the
    P-sandwich  SC/P_N <= (x_{r_0}+1) * Sum 1/(x_{r_j}+1) <= SC  with
    SC = Sum 2^{-R_j}; (iii) P_N >= 1 + Sum u_j (product expansion, the
    (<=)-direction's engine); (iv) Sum_anchors 1/x_r <= Sum_odd 1/x
    <= 3 Sum_anchors 1/x_r (runs grow geometrically).  Family: on
    (4^k-1)/3 the constant-1 cap ratio equals 1 - 2^{-(2k-1)} exactly.
    With ``tighten_upper`` the bracket's upper half is tightened to
    1/(x'+1), which must fail on an extremal block."""
    norb = 0
    for seed in BATTERY:
        rows = blocks_of(seed, 200)
        if len(rows) < 3:
            continue
        x0 = rows[0]["xr"]
        D = E = 0
        P = F(1)
        su = F(0)
        sc = F(0)
        srec = F(0)
        s_odd = F(0)
        s_anc = F(0)
        for b in rows:
            A, g, xp = b["A"], b["g"], b["xrp"]
            u = F(2**g - 1, A)
            upper = F(1, xp + 1) if tighten_upper else F(2, xp + 1)
            require(F(1, 3 * (xp + 1)) < u < upper,
                    "dichotomy-bracket", f"seed={seed} r={b['r']} g={g}")
            D += b["d"]
            E += g
            P *= 1 + u
            su += u
            sc += F(2 ** (D + E), 3**D)
            srec += F(1, b["xrp"] + 1)
            s_anc += F(1, b["xr"])
            for x in b["run_vals"]:
                require(x % 2 == 1, "run-odd", f"seed={seed}")
                s_odd += F(1, x)
        require(sc / P <= (x0 + 1) * srec <= sc, "P-sandwich",
                f"seed={seed}")
        require(P >= 1 + su, "product-expansion", f"seed={seed}")
        require(s_anc <= s_odd <= 3 * s_anc, "run-comparison",
                f"seed={seed}")
        norb += 1
    require(norb > 0, "leg-g-nonvacuity")
    # constant-1 tightness family: single-block orbits (4^k-1)/3
    fam = []
    for k in range(7, 13):
        seed = (4**k - 1) // 3
        d = v2(seed + 1)
        m = (seed + 1) >> d
        A = 3**d * m
        g = v2(A - 1)
        require(d == 1 and g == 2 * k - 1, "family-shape", f"k={k}")
        u = F(2**g - 1, A)
        ratio = u * (seed + 1) / F(2 ** (d + g), 3**d)
        require(ratio == 1 - F(1, 2 ** (2 * k - 1)), "constant-1-tightness",
                f"k={k} ratio={ratio}")
        fam.append((k, ratio))
    return {"orbits": norb, "family": fam}


# ---------------------------------------------------------------------- leg H

def leg_h(super_log: bool = False) -> dict:
    """The adaptive-greedy corner word: d_j = 2 iff R_j < tau_j, g_j = 1,
    tau_j = (theta) log_2 (j+2) with theta = 1/2 (theta = 3/2 under the
    ``super_log`` mutation, which must kill the divergence minorant).

    All decisions and checks are integer comparisons:
      R_j < tau_j        <=>  3^{2D} < 2^{2(D+E)} (j+2)^{2 theta}
      band |R-tau| < 1   <=>  3^{2D} strictly within factor 4 of 2^{2(D+E)}(j+2)
      minorant 2^{-R_j} > (1/2)(j+2)^{-1/2}  <=>  3^{2D} < 4*2^{2(D+E)}(j+2)
    """
    # All-step induction certificate.  For j>=2 the target increment is
    # bounded by the j=2 value: ((j+3)/(j+2))^3 <= (5/4)^3 < 2, hence
    # Delta_j<1/6.  Meanwhile alpha>1/6 and beta<1/2.
    require(5**3 < 2 * 4**3, "greedy-target-increment-below-sixth")
    require(9**6 > 2 * 8**6, "greedy-alpha-above-sixth")
    require(16 < 18, "greedy-beta-below-half")
    # First two choices are gains and R_2 lies strictly inside the unit band:
    # alpha < (1/2)log2(3), and 0 < 2alpha < 1.
    require(9**2 < 3 * 8**2, "greedy-first-two-gains")
    require(8**2 < 9**2 < 2 * 8**2, "greedy-base-band")
    # The two symbolic case bounds use only the four strict inequalities above.
    all_step_certificate = True

    J = 20_000
    n3 = n2 = 1
    D = E = 0
    minorant_ok = True
    band_ok = True
    for j in range(J):
        if super_log:
            up = n3 < n2 * (j + 2) ** 3      # theta = 3/2
        else:
            up = n3 < n2 * (j + 2)           # theta = 1/2
        if up:
            n3 *= 81
            n2 <<= 6
            D += 2
        else:
            n3 *= 9
            n2 <<= 4
            D += 1
        E += 1
        # every hop over this alphabet has q = 3 d' - 2 <= 4 <= 5: H2 at
        # V = 1 (and Q <= 4: later anchors contribute 6 - 2(1 + 2k) < 0)
        jj = j + 1
        if not super_log:
            if not (n3 * 4 > n2 * (jj + 2) and n3 < n2 * (jj + 2) * 4):
                band_ok = False
        if not (n3 < 4 * n2 * (jj + 2)):
            minorant_ok = False
    require(band_ok, "greedy-band")
    require(minorant_ok, "greedy-minorant",
            "2^(-R_j) >= (1/2)(j+2)^(-1/2) failed")
    require(min(5 * d + 2 - 3 * dp for d in (1, 2) for dp in (1, 2)) == 1,
            "greedy-strict-suffix-record")
    return {"blocks": J, "D": D, "E": E,
            "all_step_certificate": all_step_certificate}


# ------------------------------------------------------------------------ main

def main() -> int:
    print("EVEN-BANK LEDGER CAP -- EXACT EVIDENCE (word-decided form)")
    print(f"python={sys.version.split()[0]} arithmetic=int/Fraction "
          "dependencies=stdlib-only")
    lo, hi = log2_3_certificates()
    print(f"certified log_2 3 in [{lo}, {hi}] via 3^12>2^19 and 3^17<2^27")

    ab = leg_ab()
    print(f"PASS (A) anchor factorisation (x_r'+1)2^(D+E) = (x_r0+1)3^D P "
          f"exact on {ab['anchors']} anchors")
    print(f"PASS (B) cap sum u_j < (1/(x_r0+1)) sum 2^(-R_j) on "
          f"{ab['prefixes']} prefixes; tightest ratio "
          f"{float(ab['tightest_ratio']):.6f} < 1 "
          f"(page claims the proved constant 2)")

    c = leg_c()
    print(f"PASS (C) fence-witness stream: coefficient 2log_2(3)-3 in "
          f"[{float(c['coefficient'][0]):.9f}, "
          f"{float(c['coefficient'][1]):.9f}] > 0, slope excess LINEAR")
    for k in sorted(c["samples"]):
        rl, rh, term = c["samples"][k]
        print(f"         j={k:5d}: R_j in [{float(rl):12.4f}, "
              f"{float(rh):12.4f}]  2^(-R_j)={float(term):.6e}")
    print(f"PASS (C) WHOLE series sum_(j>=1) 2^(-R_j) < 31 (head to 12000 = "
          f"{float(c['series']):.9f} exact, closed-form tail < 10^-600); "
          f"bank BOUNDED on the witness word, log2 P < 31/ln2 < 45")

    d = leg_d()
    print(f"PASS (D) L379's filed two-sided f-bracket (tier 1) "
          f"1/(2x'+1) <= u < 1/x' on {d['blocks']} blocks; the reset-toll "
          f"floor term (1/2)2^g/A coincides with the filed lower half on "
          f"{d['coincide_at_g1']} blocks, all g=1")

    e = leg_e()
    print(f"PASS (E) clause-(f) cone with the bank retained: "
          f"A^3 3^(3O) P^3 <= 2^(5tau+Q) M^3 on {e['pairs']} pairs")

    f_ = leg_f()
    print(f"PASS (F) stage-doubled word removed as a witness: exact rule "
          f"r=217599/89089 has r*alpha-beta > {f_['margin']}; ordered "
          f"series is < {f_['total_bound']}, not divergent")
    print("         stage   (2,1)x A   (1,1)x B     corrected net enclosure")
    for n, A, B, rl, rh in f_["stages"]:
        print(f"         {n:5d}  {A:9d}  {B:9d}    "
              f"[{float(rl):8.5f}, {float(rh):8.5f}]")
    print(f"         corrected endpoint pairing detects old cross-gaps "
          f"{f_['cross_gaps'][0]}, {f_['cross_gaps'][1]}")

    g = leg_g()
    print(f"PASS (G) word-decided dichotomy skeleton on {g['orbits']} "
          f"orbits: per-j 1/(3(x'+1)) < u < 2/(x'+1), the P-sandwich, "
          f"P >= 1 + sum u, and the anchor/odd-point run comparison "
          f"sum_anc <= sum_odd <= 3 sum_anc; constant-1 tightness "
          f"ratio = 1 - 2^(-(2k-1)) exact on (4^k-1)/3, k=7..12")

    h = leg_h()
    print(f"PASS (H) adaptive-greedy all-step certificate: "
          f"(5/4)^3<2, (9/8)^6>2, beta<1/2 and the first-two-step base "
          f"prove |R_j-(1/2)log2(j+2)|<1 for every j; "
          f"{h['blocks']} blocks replayed exactly")
    print("         Therefore NT and 2^(-R_j)>(1/2)(j+2)^(-1/2) hold "
          "for all j; strict suffix-score drop proves every anchor pd with "
          "Q in {1,4}, hence H2 at V=1")

    fires(lambda: leg_ab(mutate_factorisation=True), "(A) drop (1+u)")
    fires(lambda: leg_ab(invert_cap=True), "(B) invert 2^(-R) -> 2^(+R)")
    fires(lambda: leg_c(mutate_coefficient=True), "(C) coefficient log_2(3)-2")
    fires(lambda: leg_d(widen_lower=True), "(D) widen 1/(2x'+1) -> 1/(2x'-1)")
    fires(lambda: leg_e(drop_cone=True), "(E) drop the cone charge Q_r")
    fires(lambda: leg_f(claim_divergence=True),
          "(F) reinsert convergent stage word as witness")
    fires(lambda: leg_g(tighten_upper=True), "(G) tighten upper to 1/(x'+1)")
    fires(lambda: leg_h(super_log=True), "(H) super-log target theta=3/2")
    print("PASS all eight mutations fired")

    print("OVERALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
