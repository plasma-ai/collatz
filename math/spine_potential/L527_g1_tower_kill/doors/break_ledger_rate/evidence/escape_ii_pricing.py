"""Pricing escape (ii) for the saturation demand.

The demand (the door's saturation-demand record): on a schedule with
d_{i+1} ~ R d_i, g_i ~ beta d_i, prove r_i >= 2^{g_i + j_i} with
j_i ~ c_need * d_i for infinitely many i.  Failure of that bound at one
block is EXACTLY the integer event

    m * 2^{g+d'} = 3^d * rho + 2^g - 1,   1 <= rho < 2^{g+j} odd,  m >= 1   (*)

(the seed-lift law's residue reduction, re-derived independently).  This
module prices whether a linear-forms-in-logarithms instrument -- escape
(ii)'s classical shape; L328's Rhin measure is the corpus instance, and
Rhin's form takes INTEGER coefficients on (1, ln 2, ln 3), which (*) never
supplies -- can EXCLUDE (*) over the full rho range.

When (*) holds, Lambda = ln(m/rho) + (g+d')ln2 - d ln3 = ln(1+(2^g-1)/(rho 3^d))
gives  required := -log2 Lambda ~ alpha d - g + log2 rho  (alpha = log2 3).
A bound of the published (Matveev/three-log) shape |Lambda| > exp(-C h lnB),
with h = height of the one non-{2,3} coefficient m/rho (in bits, times ln2)
and B = g+d' the max integer coefficient, contradicts (*) iff
required >= budget := C * h_bits * lnB.  The wall, made exact here:

 1. BULK: excluding the demand requires excluding rho up to 2^{g+j}, where
    h_bits = g+j = Theta(d); budget/required -> C(beta+c)lnB/(alpha+c) -> inf,
    so for EVERY fixed C there is an explicit crossover d*(C) beyond which
    NO exclusion -- gated at the charitable C=1 on schedule rows in range,
    plus symbolic witness rows at large d (exact rational alpha bracket,
    no big pows).  Published constants (C >= 10^4 for three logs; Rhin's
    two-log form does not even apply) make d* = 1.
 2. rho=1 corner: h_bits = (alpha-R-beta)d + O(1) -- STILL Theta(d), same
    asymptotic no-exclusion, later crossover; witnessed symbolically.
 3. Two-log route (m/rho against 2^{g+d'}/3^d): product of two Theta(d)
    heights = Theta(d^2) budget -- worse by a factor of d; gated.
 4. Lang-quality counterpoint (budget C*h, C=2, NO lnB): exclusion WOULD
    hold at both corners at every depth -- gated.  So the demand is
    Lang-conjecture-strength or digit-level input, never Rhin/Matveev-shape.
    (Consistent: the one proven success at j=0, the adjacent-gap lemma, is a
    digit argument -- and even j=0 has h_bits = g = beta d, out of reach.)

Exactness: alpha bracketed by 1054/665 < alpha < 485/306 (2^1054 < 3^665
and 3^306 < 2^485, asserted; the lower bracket is tight enough to resolve
the ATS margin alpha-R-beta ~ 0.0016); ln lower bounds via largest k with e^k <= B certified
through e < 272/100 (Taylor partial sum + tail, exact rationals, asserted).

Re-run:
  python3 escape_ii_pricing.py            # exit 0, JSON under output/
Mutations (each must exit nonzero):
  --mutation drop_alpha_term | rhin_applies_c200 | integer_coefficient_height
"""
import json
import os
import sys

A_LO, A_LO_DEN = 1054, 665             # A_LO/A_LO_DEN < log2 3
A_HI, A_HI_DEN = 485, 306              # log2 3 < A_HI/A_HI_DEN


def ceil_div(a, b):
    return -((-a) // b)


def ln_floor(B):
    """largest k >= 1 with e^k <= B, certified via e < 272/100 (so
    (272/100)^k <= B implies e^k < B)."""
    assert B >= 3
    k = 1
    while 272 ** (k + 1) <= B * 100 ** (k + 1):
        k += 1
    return k


def certify_e_bracket():
    """e < 272/100 by exact Taylor: e = sum_{k<=17} 1/k! + tail, tail < 2/18!."""
    den, s_num, s_den = 1, 1, 1                 # den = k!, s = sum so far
    for k in range(1, 18):
        den *= k
        s_num, s_den = s_num * den + s_den, s_den * den
    # S_17 + 2/(18*17!) < 272/100, cross-multiplied exactly
    lhs_num = s_num * 18 * den + 2 * s_den
    lhs_den = s_den * 18 * den
    assert lhs_num * 100 < 272 * lhs_den


def schedule_rows(R_num, R_den, b_num, b_den, d0, dmax):
    rows, d = [], d0
    while True:
        g = ceil_div(b_num * d, b_den)
        dn = ceil_div(R_num * d, R_den)
        if dn > dmax:
            return rows
        rows.append((d, g, dn))
        d = dn


def price_row(d, g, dn, j, mutation=None):
    """Exact exponent ledger for one block, all quantities in bits.
    Conservative directions: required is an UPPER bound on -log2|Lambda|
    (generous to the instrument), budgets are LOWER bounds (stingy)."""
    B = g + dn
    lnB = ln_floor(B)
    # far corner (the bulk): rho ~ 2^{g+j}
    req_far = 2 + j + ceil_div(A_HI * d, A_HI_DEN)          # >= alpha d + j + 2
    if mutation == "drop_alpha_term":
        req_far = 2 + j
    h_far = g + j          # bits of rho; h(m/rho) >= this (m may be larger:
    #                        m ~ 2^{(alpha-R)d+j}; using the min is stingy)
    # rho = 1 corner: h = bits of m ~ 3^d/2^{g+dn}, bracketed rationally
    h_one_lo = max(1, A_LO * d // A_LO_DEN - (g + dn))
    h_one_hi = max(1, ceil_div(A_HI * d, A_HI_DEN) - (g + dn) + 1)
    if mutation == "integer_coefficient_height":
        h_far = h_one_lo = h_one_hi = 1
    req_one_hi = max(1, 2 + ceil_div(A_HI * d, A_HI_DEN) - g)
    req_one_lo = max(1, A_LO * d // A_LO_DEN - g - 1)
    C_lang = 2
    if mutation == "rhin_applies_c200":
        C_lang = 200
    return {"d": d, "g": g, "d_next": dn, "j": j, "B_lnfloor": lnB,
            "req_far": req_far, "budget_far_C1": h_far * lnB,
            "req_one_hi": req_one_hi, "req_one_lo": req_one_lo,
            "budget_one_C1": h_one_lo * lnB,
            "budget2_far": h_far * (A_LO * d // A_LO_DEN),  # two-log: h * h(3^d)
            "lang_far": C_lang * h_far, "lang_one": C_lang * h_one_hi}


# name, (R, beta) spec, j rule, bulk-gate start depth (C=1 crossover is
# schedule-dependent; None = out of tabulated range, witness rows carry it),
# witness depths (far corner, rho=1 corner) for the symbolic large-d gates
SCHEDULES = [
    ("w_R (R=6/5, beta=3/10, need j=0.1248d)", "wr",
     lambda d: ceil_div(d, 8), 500, (10 ** 7, 10 ** 7)),
    ("ATS-shape (R=4/3, beta=1/4, fires at j=0)", (4, 3, 1, 4, 24),
     lambda d: 0, 1200, (10 ** 7, 10 ** 365)),
    ("(R=3/2, beta=1/20, need j=0.0199d)", (3, 2, 1, 20, 40),
     lambda d: ceil_div(d, 50), None, (10 ** 11, 10 ** 21)),
]
DMAX = 60000


def main(report_path, mutation=None):
    assert pow(2, 1054) < pow(3, 665) and pow(3, 306) < pow(2, 485)  # alpha
    certify_e_bracket()
    report = {"mutation": mutation, "schedules": []}
    for name, spec, jrule, d_bulk, (dw_far, dw_one) in SCHEDULES:
        rows = (schedule_rows(6, 5, 3, 10, 8, DMAX) if spec == "wr"
                else schedule_rows(*spec, DMAX))
        priced = [price_row(d, g, dn, jrule(d), mutation)
                  for (d, g, dn) in rows]
        # GATE 1 (bulk, C=1, in tabulated range): no exclusion at any row
        # past the schedule's crossover
        n_gate1 = 0
        for p in priced:
            if d_bulk is not None and p["d"] >= d_bulk:
                assert p["req_far"] < p["budget_far_C1"], (name, p)
                n_gate1 += 1
        if d_bulk is not None:
            assert n_gate1 >= 5, (name, "need >= 5 bulk rows")
        for p in priced:
            # GATE 3 (two-log route, C=1, lnB=1): budget ~ d * required
            assert p["req_far"] * max(1, p["d"] // 40) < p["budget2_far"], \
                (name, p)
            # GATE 4 (Lang counterpoint, C=2, no lnB): WOULD exclude, both
            # corners, at every depth
            assert p["req_far"] > p["lang_far"], (name, p)
            assert p["req_one_lo"] > p["lang_one"], (name, p)
        # GATE 2 (symbolic witness rows at large d, C=1, both corners):
        # exact ceils of the same (R, beta) rules at the witness depths
        Rn, Rd_, bn, bd = (6, 5, 3, 10) if spec == "wr" else spec[:4]
        wit = []
        for dw, corner in ((dw_far, "far"), (dw_one, "one")):
            g, dn = ceil_div(bn * dw, bd), ceil_div(Rn * dw, Rd_)
            p = price_row(dw, g, dn, jrule(dw), mutation)
            if corner == "far":
                assert p["req_far"] < p["budget_far_C1"], (name, "witness", p)
            else:
                assert p["req_one_hi"] < p["budget_one_C1"], \
                    (name, "witness", p)
            wit.append({"corner": corner, **p})
        report["schedules"].append(
            {"name": name, "rows": len(priced), "bulk_gate_rows": n_gate1,
             "bulk_gate_from": d_bulk, "witnesses": wit,
             "sample_tail": priced[-2:]})
        last = priced[-1]
        print(f"{name}\n  in-range d={last['d']}: required(far)="
              f"{last['req_far']} vs C=1 budget {last['budget_far_C1']}"
              f" (bulk no-exclusion {'holds' if d_bulk else 'past range'});"
              f" Lang C=2 budget {last['lang_far']} < required -> Lang-quality"
              f" WOULD exclude\n  witnesses: far d={dw_far} "
              f"req {wit[0]['req_far']} < budget {wit[0]['budget_far_C1']};"
              f" rho=1 d={dw_one} req {wit[1]['req_one_hi']} < budget"
              f" {wit[1]['budget_one_C1']}")
    json.dump(report, open(report_path, "w"), indent=1)
    print("ESCAPE-(ii) PRICING: for every fixed C the Matveev-shape budget "
          "C*h*lnB outgrows the available smallness Theta(d) at BOTH corners "
          "of the rho range (explicit crossovers; published constants make "
          "the failure immediate), the two-log route is worse by a factor d, "
          "and L328/Rhin's integer-coefficient form never applies; a "
          "lnB-free C=2 (Lang-quality) bound would exclude at every depth. "
          "-> the saturation demand is digit-level or Lang-quality input, "
          "not L328-shaped.")
    print("ALL GATES PASSED ->", report_path)
    return 0


if __name__ == "__main__":
    args = sys.argv[1:]
    mut = None
    if "--mutation" in args:
        i = args.index("--mutation")
        mut = args[i + 1]
        args = args[:i] + args[i + 2:]
    if args:
        out = args[0]
    else:
        here = os.path.dirname(os.path.abspath(__file__))
        os.makedirs(os.path.join(here, "output"), exist_ok=True)
        out = os.path.join(here, "output", "escape_ii_pricing.json")
    sys.exit(main(out, mut))
