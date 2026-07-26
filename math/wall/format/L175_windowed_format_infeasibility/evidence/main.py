#!/usr/bin/env python3
"""Evidence for L175 (windowed C1 = 0 format: infeasibility ceiling).

What this checks (every certificate exact)
------------------------------------------
1. TABLES FROM SCRATCH: U27 (18 unit classes), doubling an 18-cycle,
   live sets and child classes at both signs from the shortcut-map
   preimage formulas, and the four negation-conjugacy table facts
   (live sets negate, child classes negate mod 9, lift trios negate
   mod 27, doubling commutes with negation) by enumeration.
2. STRICT-DAG POTENTIAL (Lemma 1): the integer potential beta (0
   except -37 on {2, 8, 11, 20}, -10 on {13, 22}, -74 on {17, 26} at
   +1; the mirror beta_-(a) = beta_+(-a) at -1) satisfies every slot
   inequality beta(a) <= max over the slot trio minus a of beta(t)
   + (64p - 37) with ZERO violations and EXACTLY 8 tight slots per
   gauge (the six live rows' p = 0 slots plus (13, 1) and (22, 1) at
   +1; mirrors at -1); every tight-slot maximizer drops strictly in
   the depth grading d (0 / 1 on {2, 8, 11, 20} / 2 on
   {13, 22, 17, 26}), so the tight graph is acyclic; the perturbed
   potential beta' = beta - d (values {0, -38, -12, -76}) satisfies
   every slot inequality with slack >= 1 -- exhaustively on the 24
   slots per gauge with p <= 3 (minimum slack exactly 1, attained
   exactly at the 8 formerly tight slots) and with slack >= 143 on
   every slot with 4 <= p < 40 (floor constant -76 + 256 - 37 = 143).
3. TAIL DOMINATION (Lemma 2): with v_q(a) = q^(-beta'(a)), the row
   ratio R_a(q) = sum over live slots p < 8 of q^(-s(a, p)) +
   q^(-399) / (1 - q^(-64)) bounds (T_q v_q)(a) / v_q(a); every slot
   exponent s(a, p) >= 1 and the p >= 8 tail exponent 64p - 113 >=
   399, so each R_a is strictly decreasing in q > 1; R_a(21/20) < 1
   exactly for all 18 rows in BOTH gauges (worst ratio in
   (0.9641, 0.9642)) -- infeasibility for every q >= 21/20.
4. CORNER CERTIFICATES (Lemma 4): the frozen 4-subinterval partition
   100663/10^5 -> 25167/25000 -> 3149/3125 -> 12721/12500 -> 21/20
   (adjacency and nondegeneracy exact); on each subinterval [ql, qh]
   the corner operator (p = 0 weight q^37 evaluated at qh -- the one
   negative exponent in the window -- p >= 1 weights at ql, exact
   geometric p >= 40 tail at ql, trio minimum replaced by the frozen
   one-lift selection sigma) dominates T_q entrywise for q in
   [ql, qh]; the frozen positive integer vector w satisfies the
   STRICT reverse inequality (corner sum + tail) < w(a) on all 18
   rows; the mirror gauge is checked with w_-(a) = w_+(-a),
   sigma_-(a) = -sigma_+(-a) mod 27 -- infeasibility on
   [100663/10^5, 21/20], both gauges.
5. CONSEQUENCES: the committed pin pair -- fresh exact feasibility
   vectors at q = 100662/10^5 in both gauges (the L160 pin,
   re-derived) against the ceiling at 100663/10^5, so sup{feasible q}
   lies in [100662, 100663]/10^5; the digit bounds by bigint
   640000-powers (full mode): gamma(C1=0) >= 0.6092,
   ceiling <= 0.6102 with four-place sharpness (> 0.6101), the
   price upper endpoint 64 log2(100663/100477) in (0.1707, 0.1708);
   and the separation arithmetic 0.6112620 - 0.6102 = 0.0010620 >=
   0.001062 against the published Krasikov-Lagarias level-3 value
   (literature data; pure arithmetic on the quoted constant).

Certificate vectors and selections come from float power iteration
(floats appear ONLY in the searches that produced the frozen integer
literals); every committed inequality is exact integer/Fraction
arithmetic. Deterministic. Exit 0 iff all checks pass.

Runtime: ~1.5 s (--quick: skips the 640000-exponent bigint digit
certificates), ~5 s (default = full).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

# ------------------------------------------------------------- tables

U27 = [a for a in range(27) if a % 3 != 0]
P_WINDOW = 40
G = -37


def child9(a, eps):
    """mod-9 class of the odd shortcut preimage at points == a
    (mod 27), or None when there is none or it is a non-unit (the
    engine books only unit children)."""
    num = (2 * a - eps) % 27
    if num % 3 != 0:
        return None
    u9 = (num // 3) % 9
    if u9 % 3 == 0:
        return None
    return u9


def live_set(eps):
    return sorted(a for a in U27 if child9(a, eps) is not None)


def lifts(b9):
    return [b9, b9 + 9, b9 + 18]


# --------------------------------------------- potentials and slots

BETA_P = {a: 0 for a in U27}
BETA_P.update(
    {2: -37, 8: -37, 11: -37, 20: -37, 13: -10, 22: -10, 17: -74, 26: -74}
)
DEPTH_P = {a: 0 for a in U27}
DEPTH_P.update({2: 1, 8: 1, 11: 1, 20: 1, 13: 2, 22: 2, 17: 2, 26: 2})


def mirror(table):
    return {a: table[(-a) % 27] for a in U27}


def slot_list(eps, p_max):
    """All slots (a, p) with p < p_max and 2^p a live at eps, each
    with its trio (the child's lift set)."""
    live = set(live_set(eps))
    out = []
    for a in U27:
        x = a
        for p in range(p_max):
            if x in live:
                out.append((a, p, lifts(child9(x, eps))))
            x = (2 * x) % 27
    return out


def slot_slack(beta, a, p, trio):
    """Slack of the slot inequality beta(a) <= max over the trio minus
    a of beta(t) + (64p - 37)."""
    return max(beta[t] for t in trio if t != a) + (64 * p - 37) - beta[a]


# ------------------------------------- corner certificates (frozen)

# Fresh frozen certificates: partition of [100663/10^5, 21/20] into 4
# subintervals, each with a one-lift selection sigma (at +1) and a
# positive integer vector w (at +1); the mirror gauge derives by
# negation.  Floats produced these literals offline; the checks below
# re-verify them exactly.
CORNER_CERTS = [
    (Fraction(100663, 100000),
     Fraction(25167, 25000),
     {2: 19, 8: 23, 11: 25, 17: 11, 20: 4, 26: 8},
     {1: 50905268, 2: 77805389, 4: 33133200, 5: 32363477, 7: 21848390,
      8: 50642378, 10: 49399988, 11: 66929614, 13: 50469140,
      14: 33349634, 16: 21202328, 17: 100000001, 19: 43818725,
      20: 75482595, 22: 65410063, 23: 28707016, 25: 18806865,
      26: 77155718}),
    (Fraction(25167, 25000),
     Fraction(3149, 3125),
     {2: 19, 8: 23, 11: 25, 17: 11, 20: 4, 26: 8},
     {1: 48525613, 2: 76316237, 4: 31515058, 5: 30887832, 7: 20695057,
      8: 49570973, 10: 47297659, 11: 65087118, 13: 49092726,
      14: 31689751, 16: 20171363, 17: 100000001, 19: 41945371,
      20: 73936003, 22: 63268021, 23: 27392508, 25: 17888734,
      26: 77550119}),
    (Fraction(3149, 3125),
     Fraction(12721, 12500),
     {2: 19, 8: 23, 11: 25, 17: 11, 20: 4, 26: 8},
     {1: 27729450, 2: 60588916, 4: 17071062, 5: 17406417, 7: 10414621,
      8: 37257606, 10: 28402612, 11: 45623334, 13: 35958970,
      14: 16993873, 16: 10667447, 17: 100000001, 19: 24428785,
      20: 57066505, 22: 43724958, 23: 14971074, 25: 9174958,
      26: 82074103}),
    (Fraction(12721, 12500),
     Fraction(21, 20),
     {2: 19, 8: 23, 11: 25, 17: 11, 20: 4, 26: 8},
     {1: 1864722, 2: 17768471, 4: 610713, 5: 705754, 7: 197868,
      8: 5798114, 10: 2166569, 11: 4406385, 13: 10252406, 14: 607428,
      16: 229898, 17: 76034552, 19: 1019061, 20: 13868939,
      22: 7803784, 23: 331957, 25: 108134, 26: 100000001}),
]


def corner_cert_holds(eps, ql, qh, sigma, w):
    """Exact strict corner domination on [ql, qh]: the p = 0 weight
    (exponent -37 < 0, increasing in q) evaluated at qh, the p >= 1
    weights (positive exponents, decreasing in q) at ql, the exact
    geometric p >= 40 tail at ql with the vector maximum, and the
    trio minimum replaced by the frozen selection sigma (the selected
    value dominates the minimum from above); STRICT < w(a) on all 18
    rows refutes any T_q-feasible vector for every q in [ql, qh]."""
    live = set(live_set(eps))
    pw = {}
    for p in range(P_WINDOW):
        e = 64 * p + G
        pw[p] = qh ** (-e) if e < 0 else Fraction(1) / (ql**e)
    wmax = max(w.values())
    tail = (
        Fraction(1) / ql ** (64 * P_WINDOW + G)
        * wmax
        / (1 - Fraction(1) / ql**64)
    )
    for a in U27:
        s = Fraction(0)
        x = a
        for p in range(P_WINDOW):
            if x in live:
                s += pw[p] * w[sigma[x]]
            x = (2 * x) % 27
        if s + tail >= w[a]:
            return False
    return True


# --------------------------------------- feasibility at the L160 pin


def apply_op(u, pows, eps):
    live = set(live_set(eps))
    out = {}
    for a in U27:
        s = 0
        x = a
        for p in range(P_WINDOW):
            if x in live:
                s += pows[p] * min(u[t] for t in lifts(child9(x, eps)))
            x = (2 * x) % 27
        out[a] = s
    return out


def feasible_vector(eps, q_frac, scale=10**7, rounds=60):
    """Search (float) then certify (exact) a positive integer u with
    T u >= u componentwise at rate q_frac; None if not found."""
    qf = float(q_frac)
    pows_f = {p: qf ** (-(64 * p + G)) for p in range(P_WINDOW)}
    u = {a: 1.0 for a in U27}
    for _ in range(600):
        v = apply_op(u, pows_f, eps)
        m = max(v.values())
        u = {a: v[a] / m for a in U27}
    ui = {a: int(u[a] * scale) for a in U27}
    pows = {p: Fraction(1) / (q_frac ** (64 * p + G)) for p in range(P_WINDOW)}
    for _ in range(rounds):
        tu = apply_op(ui, pows, eps)
        if all(tu[a] >= ui[a] > 0 for a in U27):
            return ui
        ui = {a: min(ui[a], int(tu[a])) for a in U27}
        if any(ui[a] <= 0 for a in U27):
            return None
    tu = apply_op(ui, pows, eps)
    return ui if all(tu[a] >= ui[a] > 0 for a in U27) else None


# ---------------------------------------------------------------- main

Q_STAR = Fraction(100663, 10**5)
Q0 = Fraction(21, 20)
C_LO = Fraction(100662, 10**5)


def main():
    arguments = evidence_parser(
        "Verify L175: the strict-DAG potential and its perturbation "
        "(zero violations, 8 tight slots per gauge, slack >= 1 "
        "everywhere), exact tail domination R_a(21/20) < 1 on all "
        "rows in both gauges, the frozen 4-subinterval corner "
        "certificates covering [100663/10^5, 21/20] in both gauges, "
        "the negation-conjugacy table facts, the committed pin pair "
        "100662/100663 over 10^5, and the consequence digit bounds "
        "by bigint powers."
    ).parse_args()
    checker = Checker()

    # 1. tables and negation conjugacy ------------------------------
    checker.check("tables: |U27| = 18", len(U27) == 18)
    seen, a = set(), 1
    for _ in range(18):
        seen.add(a)
        a = 2 * a % 27
    checker.check(
        "tables: doubling a -> 2a is an 18-cycle on U27",
        len(seen) == 18 and a == 1,
    )
    lp, lm = live_set(+1), live_set(-1)
    checker.check(
        "tables: live(+1) = {2, 8, 11, 17, 20, 26} with child classes "
        "(1, 5, 7, 2, 4, 8); live(-1) = {1, 7, 10, 16, 19, 25}",
        lp == [2, 8, 11, 17, 20, 26]
        and [child9(x, +1) for x in lp] == [1, 5, 7, 2, 4, 8]
        and lm == [1, 7, 10, 16, 19, 25],
    )
    checker.check(
        "conjugacy: the four table facts -- live(-1) = -live(+1) mod "
        "27; child9(-a, -1) = -child9(a, +1) mod 9; lift trios "
        "negate mod 27; doubling commutes with negation",
        lm == sorted(-x % 27 for x in lp)
        and all(child9(-x % 27, -1) == -child9(x, +1) % 9 for x in lp)
        and all(
            sorted((-t) % 27 for t in lifts(child9(x, +1)))
            == sorted(lifts(child9((-x) % 27, -1)))
            for x in lp
        )
        and all((2 * ((-x) % 27)) % 27 == (-(2 * x)) % 27 for x in U27),
    )

    # 2. strict-DAG potential (Lemma 1) -----------------------------
    beta = {+1: BETA_P, -1: mirror(BETA_P)}
    depth = {+1: DEPTH_P, -1: mirror(DEPTH_P)}
    beta_pert = {
        eps: {a: beta[eps][a] - depth[eps][a] for a in U27}
        for eps in (+1, -1)
    }
    checker.check(
        "potential: beta' = beta - depth takes the values "
        "{0, -38, -12, -76} (at +1: -38 on {2, 8, 11, 20}, -12 on "
        "{13, 22}, -76 on {17, 26}, 0 elsewhere; mirror at -1)",
        sorted(set(beta_pert[+1].values())) == [-76, -38, -12, 0]
        and all(
            beta_pert[+1][a]
            == {2: -38, 8: -38, 11: -38, 20: -38, 13: -12, 22: -12,
                17: -76, 26: -76}.get(a, 0)
            for a in U27
        )
        and all(
            beta_pert[-1][a] == beta_pert[+1][(-a) % 27] for a in U27
        ),
    )
    tight = {}
    for eps in (+1, -1):
        slots = slot_list(eps, P_WINDOW)
        slacks = {
            (a, p): slot_slack(beta[eps], a, p, trio)
            for a, p, trio in slots
        }
        checker.check(
            f"potential: the slot system for beta has ZERO violations "
            f"at eps = {eps:+d} ({len(slots)} slots, p < 40)",
            all(s >= 0 for s in slacks.values()),
        )
        tight[eps] = sorted(k for k, s in slacks.items() if s == 0)
    checker.check(
        "potential: EXACTLY 8 tight slots per gauge -- at +1 the six "
        "live rows' p = 0 slots plus (13, 1) and (22, 1); the "
        "negation mirror at -1",
        tight[+1]
        == sorted([(x, 0) for x in lp] + [(13, 1), (22, 1)])
        and tight[-1]
        == sorted(
            [((-x) % 27, 0) for x in lp] + [(14, 1), (5, 1)]
        ),
    )
    for eps in (+1, -1):
        ok_dag = True
        for a, p, trio in slot_list(eps, P_WINDOW):
            if slot_slack(beta[eps], a, p, trio) != 0:
                continue
            m = max(beta[eps][t] for t in trio if t != a)
            ok_dag &= all(
                depth[eps][t] <= depth[eps][a] - 1
                for t in trio
                if t != a and beta[eps][t] == m
            )
        checker.check(
            f"potential: every tight-slot maximizer drops strictly in "
            f"depth at eps = {eps:+d} (the tight graph is acyclic)",
            ok_dag,
        )
    for eps in (+1, -1):
        small = [
            (a, p, trio) for a, p, trio in slot_list(eps, 4)
        ]
        slacks = [
            slot_slack(beta_pert[eps], a, p, trio) for a, p, trio in small
        ]
        min_at = sorted(
            (a, p)
            for a, p, trio in small
            if slot_slack(beta_pert[eps], a, p, trio) == 1
        )
        checker.check(
            f"potential: beta' slack >= 1 on all {len(small)} slots "
            f"with p <= 3 at eps = {eps:+d}, minimum EXACTLY 1, "
            f"attained exactly at the 8 formerly tight slots",
            len(small) == 24
            and all(s >= 1 for s in slacks)
            and min(slacks) == 1
            and min_at == tight[eps],
        )
        deep = [
            slot_slack(beta_pert[eps], a, p, trio)
            for a, p, trio in slot_list(eps, P_WINDOW)
            if p >= 4
        ]
        checker.check(
            f"potential: beta' slack >= 143 on every slot with "
            f"4 <= p < 40 at eps = {eps:+d} (floor constant "
            f"-76 + 64*4 - 37 = 143)",
            -76 + 64 * 4 - 37 == 143 and all(s >= 143 for s in deep),
        )

    # 3. tail domination at q >= 21/20 (Lemma 2) --------------------
    checker.check(
        "tail: the p >= 8 slot exponents are >= 64*8 - 113 = 399 "
        "(64p - 113 increasing in p)",
        64 * 8 - 113 == 399,
    )
    worst = Fraction(0)
    ok_expo, ok_rows = True, True
    for eps in (+1, -1):
        for a in U27:
            r = Fraction(0)
            x = a
            live = set(live_set(eps))
            for p in range(8):
                if x in live:
                    trio = lifts(child9(x, eps))
                    s_ap = (
                        max(beta_pert[eps][t] for t in trio if t != a)
                        + 64 * p
                        - 37
                        - beta_pert[eps][a]
                    )
                    ok_expo &= s_ap >= 1
                    r += Fraction(1) / Q0**s_ap
                x = (2 * x) % 27
            r += (Fraction(1) / Q0**399) / (1 - Fraction(1) / Q0**64)
            ok_rows &= r < 1
            worst = max(worst, r)
    checker.check(
        "tail: every slot exponent s(a, p) >= 1, so each row ratio "
        "R_a is strictly decreasing in q > 1 and the certificate "
        "covers ALL q >= 21/20",
        ok_expo,
    )
    checker.check(
        "tail: R_a(21/20) < 1 exactly on all 18 rows in BOTH gauges "
        "(worst ratio in (0.9641, 0.9642))",
        ok_rows
        and Fraction(9641, 10**4) < worst < Fraction(9642, 10**4),
    )

    # 4. corner certificates on [100663/10^5, 21/20] (Lemma 4) ------
    checker.check(
        "corners: the frozen partition starts at 100663/10^5, ends "
        "at 21/20, is adjacent and nondegenerate (4 subintervals)",
        len(CORNER_CERTS) == 4
        and CORNER_CERTS[0][0] == Q_STAR
        and CORNER_CERTS[-1][1] == Q0
        and all(ql < qh for ql, qh, _, _ in CORNER_CERTS)
        and all(
            CORNER_CERTS[i][1] == CORNER_CERTS[i + 1][0]
            for i in range(3)
        ),
    )
    checker.check(
        "corners: the corner-weight choice is sound -- the p = 0 "
        "exponent -37 is the ONLY negative exponent in the window "
        "(its weight increases in q, so it corners at qh; all "
        "others corner at ql), and the geometric tail corners at ql",
        all(
            (64 * p + G < 0) == (p == 0) for p in range(P_WINDOW)
        ),
    )
    for i, (ql, qh, sigma_p, w_p) in enumerate(CORNER_CERTS):
        checker.check(
            f"corners: subinterval {i + 1} selection is a one-lift "
            f"choice from each live row's child trio at +1",
            sorted(sigma_p) == lp
            and all(
                sigma_p[x] in lifts(child9(x, +1)) for x in lp
            ),
        )
        checker.check(
            f"corners: subinterval {i + 1} strict corner domination "
            f"at eps = +1 (integer w, all 18 rows, exact tail)",
            corner_cert_holds(+1, ql, qh, sigma_p, w_p),
        )
        w_m = {a: w_p[(-a) % 27] for a in U27}
        sigma_m = {
            x: (-sigma_p[(-x) % 27]) % 27 for x in lm
        }
        checker.check(
            f"corners: subinterval {i + 1} strict corner domination "
            f"at eps = -1 (mirror vector and selection)",
            corner_cert_holds(-1, ql, qh, sigma_m, w_m),
        )

    # 5. consequences -----------------------------------------------
    for eps in (+1, -1):
        checker.check(
            f"pins: exact feasibility at q = 100662/10^5, "
            f"eps = {eps:+d} (fresh integer vector, T u >= u > 0) -- "
            f"with the ceiling at 100663/10^5 the committed pin pair "
            f"brackets sup{{feasible q}} in [100662, 100663]/10^5",
            feasible_vector(eps, C_LO) is not None,
        )
    checker.check(
        "consequence: the separation arithmetic -- 0.6112620 - "
        "0.6102 = 0.0010620 >= 0.001062 exactly (the published "
        "Krasikov-Lagarias level-3 value is literature data; the "
        "comparison is pure arithmetic on the quoted constant)",
        Fraction(6112620, 10**7) - Fraction(6102, 10**4)
        == Fraction(1062, 10**6)
        and Fraction(1062, 10**6) >= Fraction(1062, 10**6),
    )
    if not arguments.quick:
        p662 = 100662**640000
        p663 = 100663**640000
        p0 = (10**5) ** 640000
        checker.check(
            "consequence: gamma(C1=0) >= 64 log2(100662/10^5) >= "
            "0.6092 (bigint 100662^640000 >= 2^6092 * (10^5)^640000)",
            p662 >= 2**6092 * p0,
        )
        checker.check(
            "consequence: the ceiling 64 log2(100663/10^5) <= 0.6102 "
            "(bigint 100663^640000 <= 2^6102 * (10^5)^640000), so "
            "gamma(C1=0) is two-sided in [0.6092, 0.6102]",
            p663 <= 2**6102 * p0,
        )
        checker.check(
            "consequence: 0.6102 is the four-place ceiling digit "
            "(100663^640000 >= 2^6101 * (10^5)^640000)",
            p663 >= 2**6101 * p0,
        )
        p477 = 100477**640000
        checker.check(
            "consequence: the price upper endpoint "
            "64 log2(100663/100477) lies in (0.1707, 0.1708) -- with "
            "L160's floor 0.1597 the additive-budget price (B) is "
            "two-sided in [0.1597, 0.1708]",
            2**1707 * p477 <= p663 <= 2**1708 * p477,
        )

    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
