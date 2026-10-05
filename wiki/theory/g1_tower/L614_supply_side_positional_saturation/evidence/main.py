"""Machine evidence for L614 (supply-side positional saturation).

Exact-integer certification of every display of the claim, with a RAW REPLAY
spine: the source mantissa is built from the composed THEOREM U hop equations at
g = 1, and then `T` ITSELF is iterated, so that every corpus quantity -- anchors,
depths a_k = v_2(x_k + 1), scores B_k = 3 a_k - 2 k, pd as a suffix record over
anchors, the clearance from L577(B)'s closed form, the minimum pd depth of
L577(E), Q from L578(b), the telescope of L578(e), DIV* from L601's exact
P_N (1 + S_N), and the bank direction from L600 LEMMA A -- is recovered from the
raw parity word rather than assumed.

Checked, for both the linear ray d_i = d_0 + i (clause (a)-(e) of the claim) and
the variant ceil(3d/2) ray of L34:

- clause (a): scores strictly decrease, every anchor is pd, Q_i = 3 d_{i+1} - 2
  (verified against L577(B)'s closed form evaluated on the realized anchors);
- clause (b): Q -> infinity, ceil(Q/5) nondecreasing and rising, the pd demand
  5 d_i >= Q_i, the gap point not pd, and L578(e)'s telescope exactly;
- clause (c): DIV* strictly rising at block endpoints, in Fraction arithmetic;
- clause (d): the exact base certificates 3^4 = 81 > 64 = 2^6 and
  9^18 > 8^19, the induction step, the non-monotonicity of the raw ceil-ray
  predicate below d = 18 (it holds at 12, fails at 17 -- which is why the
  monotone surrogate 9^d > 8^{d+1} is the one used), and L600 LEMMA A's
  criterion 2^{d'+g} < 3^d at every hop;
- clause (e): the source class realizes the prescribed word EXACTLY under raw T
  iteration, with every bank above the prescribed floor;
- the satisfied-but-not-consumed displays: L610 (0.1)-(0.3) including the bit
  identity, L598 NBT/NBT-F/NBT-Q antecedents, L612/L613 pair multiplicities.

Every check is paired with a mutation control (bottom of the file): a wrong
source residue must break the raw parity word, a shallow ray must break LEMMA
A's criterion, a ray with increasing scores must break every-anchor-pd, and
L578(b)'s integer certificate must hold just below and fail just above its exact
flip point -- the last also recording that the certificate has large slack in
this regime, exactly as L578(f) says a financing cap should.

Exits 0 iff every check is true and every control fires.

Usage: python main.py [--json OUT]
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


def v2(n: int) -> int:
    """2-adic valuation; L577's `v(x)` is applied to `x + 1`."""
    if n == 0:
        raise ValueError("v2(0)")
    return (n & -n).bit_length() - 1


def shortcut_T(x: int) -> int:
    """The shortcut map of L577's setting: (3x+1)/2 at odd x, x/2 at even x."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


# --------------------------------------------------------------------------
# depth words
# --------------------------------------------------------------------------

def ray_ceil3over2(d0: int, hops: int) -> list[int]:
    """The variant ray d_{i+1} = ceil(3 d_i / 2) -- L34's ghost ray as depths."""
    ds = [d0]
    while len(ds) <= hops:
        ds.append(-((-3 * ds[-1]) // 2))  # exact ceil(3d/2)
    return ds


def ray_linear(d0: int, hops: int) -> list[int]:
    """The linear ray: d_i = d_0 + i."""
    return [d0 + i for i in range(hops + 1)]


# --------------------------------------------------------------------------
# the source class, from the composed g=1 hop equations
# --------------------------------------------------------------------------

def source_class(ds: list[int]) -> tuple[int, int]:
    """Residue and modulus for m_0 realizing the depth word at g_i = 1.

    Derived here, not copied: THEOREM U at g=1 is m' 2^{d'+1} = 3^d m + 1, so
    with 2^{A_i} m_i = 3^{D_i} m_0 + C_i one gets A_{i+1} = A_i + d_{i+1} + 1,
    D_{i+1} = D_i + d_i, C_{i+1} = 3^{d_i} C_i + 2^{A_i}.  m_W odd is
    2^{A_W} || 3^{D_W} m_0 + C_W, i.e. m_0 = (2^{A_W} - C_W) 3^{-D_W} mod 2^{A_W+1}.
    """
    a = dsum = carry = 0
    for d, dp in zip(ds, ds[1:]):
        carry = pow(3, d) * carry + pow(2, a)
        dsum += d
        a += dp + 1
    mod = pow(2, a + 1)
    res = (pow(2, a) - carry) * pow(pow(3, dsum), -1, mod) % mod
    return res, mod


def lift_above(res: int, mod: int, floor: int) -> int:
    """Least member of the class strictly above `floor` (class is odd)."""
    k = 0 if res > floor else (floor - res) // mod + 1
    return res + k * mod


# --------------------------------------------------------------------------
# raw replay: every corpus quantity recomputed from the iterated orbit
# --------------------------------------------------------------------------

def raw_replay(x0: int, steps: int) -> tuple[list[int], list[int]]:
    """Iterate T itself.  Returns (values, parity word)."""
    xs, word, x = [x0], [], x0
    for _ in range(steps):
        word.append(x & 1)
        x = shortcut_T(x)
        xs.append(x)
    return xs, word


def anchors_from_raw(xs: list[int]) -> list[tuple[int, int]]:
    """L577's anchors: maximal-odd-run starts.  Returns [(time, depth)]."""
    out = []
    for k, x in enumerate(xs):
        if x & 1 and (k == 0 or not (xs[k - 1] & 1)):
            out.append((k, v2(x + 1)))
    return out


def div_star(word: list[int]) -> list[Fraction]:
    """L601's DIV*: P_N (1 + S_N), P_N = 3^{O_N}/2^N, S_N = sum w_k 2^k 3^{-O_{k+1}}."""
    out, O, S = [], 0, Fraction(0)
    for k, wk in enumerate(word):
        if wk:
            O += 1
            S += Fraction(pow(2, k), pow(3, O))
        out.append(Fraction(pow(3, O), pow(2, k + 1)) * (1 + S))
    return out


def check_word(ds: list[int], floor: int, label: str) -> dict:
    """Full independent check of one depth word."""
    r: dict[str, object] = {"label": label, "depths": ds, "bank_floor": floor}
    hops = len(ds) - 1

    # --- L600 LEMMA A: 2^{d'+g} < 3^d  =>  m' > m unconditionally in m.
    r["lemmaA_bank_rise_all_hops"] = all(
        pow(2, dp + 1) < pow(3, d) for d, dp in zip(ds, ds[1:])
    )

    # --- source class, lifted above the bank floor
    res, mod = source_class(ds)
    m0 = lift_above(res, mod, floor)
    r["m0_odd"] = m0 % 2 == 1
    r["m0_above_floor"] = m0 > floor
    x0 = pow(2, ds[0]) * m0 - 1

    # --- RAW REPLAY of T, and the parity word it actually produces
    nsteps = sum(ds) + hops + 1
    xs, word = raw_replay(x0, nsteps)
    expected = []
    for d in ds:
        expected += [1] * d + [0]
    r["raw_parity_word_is_exact"] = word == expected

    # --- anchors, depths, scores, pd recovered from the raw orbit
    anch = anchors_from_raw(xs[: nsteps + 1])
    r["anchor_count_at_least"] = len(anch) >= hops + 1
    got_depths = [d for (_, d) in anch[: hops + 1]]
    r["raw_depths_match_word"] = got_depths == ds
    times = [t for (t, _) in anch[: hops + 1]]
    r["raw_times_match_r_recursion"] = times == [
        sum(ds[j] + 1 for j in range(i)) for i in range(hops + 1)
    ]

    # L577(A): score B_k = 3 a_k - 2 k; pd iff B is a suffix record over anchors
    B = [3 * d - 2 * t for (t, d) in anch[: hops + 1]]
    r["scores_strictly_decrease"] = all(B[i + 1] < B[i] for i in range(hops))
    r["every_anchor_is_pd"] = all(
        all(B[i] >= B[j] for j in range(i + 1, hops + 1)) for i in range(hops + 1)
    )

    # L577(B) closed form of the clearance, evaluated over the realized anchors
    Q = []
    for i in range(hops):
        e = times[i] + ds[i]
        Q.append(max(0, max(3 * B_d - 2 * (t - e) for (t, B_d) in
                            [(times[j], ds[j]) for j in range(i + 1, hops + 1)])))
    r["Q_equals_3dnext_minus_2"] = Q == [3 * ds[i + 1] - 2 for i in range(hops)]
    r["Q_strictly_increases"] = all(Q[i + 1] > Q[i] for i in range(hops - 1))

    # L577(E): min pd depth = ceil(Q/5).  H1 needs Q -> infinity, hence
    # ceil(Q/5) -> infinity -- NOT strict increase at every step (the linear ray
    # is flat across some steps because of the ceiling; that is not an H1
    # failure, so the check demands nondecrease plus overall growth).
    mpd = [-(-q // 5) for q in Q]
    r["min_pd_depth_nondecreasing"] = all(
        mpd[i + 1] >= mpd[i] for i in range(hops - 1)
    )
    r["min_pd_depth_tends_up"] = mpd[-1] > mpd[0]
    r["pd_demand_d_ge_Q_over_5"] = all(5 * ds[i] >= Q[i] for i in range(hops))
    # the depth-0 even gap point is never pd, since Q > 0 and 5*0 < Q
    r["gap_point_not_pd"] = all(q > 0 for q in Q)

    # L578(e) telescope: S_n - S_{n+1} = 5 d_n - Q_n
    r["L578e_telescope_exact"] = all(
        B[i] - B[i + 1] == 5 * ds[i] - Q[i] for i in range(hops)
    )

    # L578(b) exact integer certificate at (tau,O,E) = (1,0,1)
    # 2^{Q+5 tau} * prod_odd(3x)^3 <= 8 x_e^3 * 3^{3O} * prod_odd(3x+1)^3
    ok_b = ok_c = True
    for i in range(hops):
        xe = xs[times[i] + ds[i]]
        ok_b &= pow(2, Q[i] + 5) <= 8 * pow(xe, 3)
        ok_c &= pow(32, 1) < 8 * pow(xe, 3)        # L578(c) at E = 1
    r["L578b_integer_certificate"] = ok_b
    r["L578c_even_budget_certificate"] = ok_c

    # THEOREM U / L610 (0.1)-(0.3), and the bank sequence, from the raw orbit
    ms = [xs[t] + 1 >> d for (t, d) in anch[: hops + 1]]
    ok_u = ok_bits = True
    for i in range(hops):
        ok_u &= ms[i + 1] * pow(2, ds[i + 1] + 1) == pow(3, ds[i]) * ms[i] + 1
        ok_u &= v2(pow(3, ds[i]) * ms[i] - 1) == 1          # g = 1, L577(D)
        # (0.3): 3^d m = [bits(m'-1)][1^{d'}][0^{g-1}][1] at g = 1
        ok_bits &= (pow(3, ds[i]) * ms[i]
                    == (ms[i + 1] - 1) * pow(2, ds[i + 1] + 1)
                    + (pow(2, ds[i + 1]) - 1) * 2 + 1)
    r["theoremU_and_g_equals_1"] = ok_u
    r["L610_bit_identity_0_3"] = ok_bits
    r["banks_strictly_rise"] = all(ms[i + 1] > ms[i] for i in range(hops))
    r["no_bank_at_or_below_floor"] = all(m > floor for m in ms)

    # L598: NBT satisfied maximally; NBT-F / NBT-Q antecedents empty
    r["NBT_bank_rises_infinitely_often"] = r["banks_strictly_rise"]
    r["no_frozen_hop"] = all(ms[i + 1] != ms[i] for i in range(hops))
    r["no_nonincreasing_run"] = not any(ms[i + 1] <= ms[i] for i in range(hops))
    # informational, not a requirement: d >= 99 is what puts the witness inside
    # NBT-Q's own deep regime.  The no-go does not need it (see the d0 = 4 case).
    r["info_all_depths_at_least_99"] = all(d >= 99 for d in ds)

    # L612 / L613: zero low-low pairs, all pairs multiplicity <= 1
    r["low_low_pair_count_zero"] = sum(
        1 for i in range(hops + 1) for j in range(i + 1, hops + 1)
        if ms[i] <= floor and ms[j] <= floor
    ) == 0
    r["mantissas_pairwise_distinct"] = len(set(ms)) == len(ms)
    r["raw_values_pairwise_distinct"] = len(set(xs)) == len(xs)

    # L601 DIV*: P_N(1+S_N) rising, and rising at the block endpoints
    dv = div_star(word)
    ends = [sum(ds[j] + 1 for j in range(i + 1)) - 1 for i in range(hops + 1)]
    r["DIV_star_endpoints_strictly_increase"] = all(
        dv[ends[i + 1]] > dv[ends[i]] for i in range(hops)
    )
    r["DIV_star_final_exceeds_first"] = dv[-1] > dv[0]

    r["all_true"] = all(v is True for k, v in r.items()
                        if isinstance(v, bool) and not k.startswith("info_"))
    return r


def clause_d_certificates() -> dict:
    """The exact base certificates and the induction step of clause (d)."""
    c: dict[str, object] = {}

    # linear ray: 3^4 = 81 > 64 = 2^6, and 3^{d+1} > 3*2^{d+2} > 2^{d+3}
    c["linear_base_81_gt_64"] = 3**4 == 81 and 2**6 == 64 and 3**4 > 2**6
    c["linear_fails_at_3"] = not (3**3 > 2**5)          # 27 < 32
    c["linear_least_d_is_4"] = min(d for d in range(1, 200)
                                  if pow(3, d) > pow(2, d + 2)) == 4
    c["linear_holds_to_4000"] = all(pow(3, d) > pow(2, d + 2)
                                    for d in range(4, 4001))

    # variant ceil-ray: 9^18 > 8^19 exactly, then multiply by 9 > 8
    c["variant_9_18_exact"] = 9**18 == 150094635296999121
    c["variant_8_19_exact"] = 8**19 == 144115188075855872
    c["variant_base_cert"] = 9**18 > 8**19
    c["variant_holds_from_18_to_4000"] = all(
        pow(3, d) > pow(2, -((-3 * d) // 2) + 1) for d in range(18, 4001)
    )
    # the raw predicate is NOT monotone below 18 -- recorded, since it is why
    # the monotone surrogate 9^d > 8^{d+1} is the one the claim uses.
    c["variant_raw_predicate_holds_at_12"] = (
        pow(3, 12) > pow(2, -((-3 * 12) // 2) + 1)
    )
    c["variant_raw_predicate_fails_at_17"] = not (
        pow(3, 17) > pow(2, -((-3 * 17) // 2) + 1)
    )

    c["all_certificates_hold"] = all(v is True for v in c.values()
                                     if isinstance(v, bool))
    return c


def negative_controls() -> dict:
    """Controls: each must FAIL, or the checks above prove nothing."""
    c: dict[str, object] = {}

    # (1) wrong source residue must break the raw parity word
    ds = ray_linear(99, 4)
    res, mod = source_class(ds)
    bad = lift_above((res + 2) % mod, mod, 10**6)
    _, word = raw_replay(pow(2, ds[0]) * bad - 1, sum(ds) + len(ds))
    exp = [b for d in ds for b in [1] * d + [0]]
    c["wrong_residue_breaks_word"] = word != exp

    # (2) a shallow ray must break L600 LEMMA A's bank-rise criterion
    c["shallow_ray_breaks_lemmaA"] = not all(
        pow(2, dp + 1) < pow(3, d) for d, dp in zip([1, 2, 3], [2, 3, 4])
    )

    # (3) a word whose scores do NOT decrease must fail every-anchor-pd.
    #     d_{i+1} = 2 d_i + 9 makes 3d_{i+1} - 5d_i - 2 = d_i + 25 > 0.
    ds2 = [4]
    while len(ds2) < 5:
        ds2.append(2 * ds2[-1] + 9)
    t2 = [sum(ds2[j] + 1 for j in range(i)) for i in range(len(ds2))]
    B2 = [3 * d - 2 * t for d, t in zip(ds2, t2)]
    c["increasing_score_ray_not_all_pd"] = not all(
        B2[i] >= B2[j] for i in range(len(ds2)) for j in range(i + 1, len(ds2))
    )

    # (4) L578(b)'s certificate 2^{Q+5} <= 8 x_e^3 must be a real numeric
    #     comparison, not an identity.  In this regime it has ENORMOUS slack
    #     (x_e ~ 2^{d'+1} m', so the true margin is ~3*bits(m')), which is
    #     exactly L578(f)'s point that (b) is a financing cap and not a
    #     contradiction.  So the honest control is: locate the exact Q at which
    #     the certificate flips, and confirm it holds below and fails above.
    dsl = ray_linear(99, 3)
    res, mod = source_class(dsl)
    m0 = lift_above(res, mod, 10**6)
    xs, _ = raw_replay(pow(2, dsl[0]) * m0 - 1, sum(dsl) + len(dsl))
    xe = xs[dsl[0]]
    bound = 8 * pow(xe, 3)
    q_break = bound.bit_length() - 5           # least Q with 2^{Q+5} > bound
    c["L578b_holds_just_below_break"] = pow(2, (q_break - 1) + 5) <= bound
    c["L578b_fails_just_above_break"] = not (pow(2, q_break + 5) <= bound)
    c["L578b_slack_is_large_here"] = q_break - (3 * dsl[1] - 2) > 1000

    c["all_controls_fire"] = all(v is True for v in c.values() if isinstance(v, bool))
    return c


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", default=None)
    args = ap.parse_args()

    print("L614 supply-side positional saturation -- exact checks")
    print("raw-replay spine: T is iterated, every quantity read off the word")
    print()

    cases = [
        ("variant ceil(3d/2) ray, d0=128, W=8,  M=1e12",
         ray_ceil3over2(128, 8), 10**12),
        ("variant ceil(3d/2) ray, d0=99,  W=6,  M=1e24",
         ray_ceil3over2(99, 6), 10**24),
        ("linear ray d_i=99+i,    W=10, M=1e12",
         ray_linear(99, 10), 10**12),
        ("linear ray d_i=4+i,     W=12, M=1e6",
         ray_linear(4, 12), 10**6),
        ("linear ray d_i=99+i,    W=20, M=1e50",
         ray_linear(99, 20), 10**50),
    ]

    results = []
    for label, ds, floor in cases:
        r = check_word(ds, floor, label)
        results.append(r)
        flag = "ALL TRUE" if r["all_true"] else "*** FAILURE ***"
        print(f"{label}")
        print(f"    depths[0:4]={ds[:4]}...  hops={len(ds)-1}  {flag}")
        for k, v in r.items():
            if v is False:
                print(f"    FALSE: {k}")
    print()

    d = clause_d_certificates()
    print("clause (d) exact certificates:")
    for k, v in d.items():
        print(f"    {k}={v}")
    print()

    c = negative_controls()
    print("negative controls (each must fire):")
    for k, v in c.items():
        print(f"    {k}={v}")
    print()

    ok = (all(r["all_true"] for r in results)
          and d["all_certificates_hold"] and c["all_controls_fire"])
    print(f"cases_all_true={all(r['all_true'] for r in results)}")
    print(f"certificates_hold={d['all_certificates_hold']}")
    print(f"controls_all_fire={c['all_controls_fire']}")
    print("RESULT PASS" if ok else "RESULT FAIL")

    if args.json:
        with open(args.json, "w") as fh:
            json.dump({"cases": results, "certificates": d, "controls": c,
                       "result": "PASS" if ok else "FAIL"},
                      fh, indent=1, default=str)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
