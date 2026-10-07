"""Exact-integer verification of the clearance financing cap (L578).

Re-derives every decision from the definitions -- exact integers and
Fractions only; no floating point anywhere in a decision.  The claim's own
legs are S2 (the reduction frame and the tau-form certificates) and S7 (the
exact (E, O)-form certificates and the even-step budget); the remaining
sections re-check neighboring rows' finite content on the same machinery
(S3 the anchor-freshness witnesses, S4 the exact-depth residue class, S5/S6
the cut-criterion wall computations, S8 the score-identity walls, S9 the
pd-clock pacing law), each stating what it checks, with mutation controls
proving the checks bite.  Exit 0 = every check passes.  Expected runtime:
about a minute.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction

# ---------------------------------------------------------------- S1 machinery


def v(x: int) -> int:
    """L527's checkpoint depth v_2(x + 1)."""
    return (x + 1 & -(x + 1)).bit_length() - 1


def step(x: int) -> int:
    """The shortcut map T."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def orbit_to_one(n: int, cap: int = 10**7, tail: int = 8) -> list[int]:
    """Orbit values until the first return to 1, then `tail` further turns of the
    genuine 1 -> 2 -> 1 cycle so the tail is present and the list ends at 1."""
    xs = [n]
    while xs[-1] != 1 and len(xs) < cap:
        xs.append(step(xs[-1]))
    xs += [2, 1] * tail
    return xs


def d3_profile(xs: list[int]) -> list[int]:
    """prof[k] = max_{j >= k} (3 v(x_j) - 2 (j - k)), attained.

    Computed by the backward recurrence prof[k] = max(3 v(x_k), prof[k+1] - 2).
    The tail past the first 1 is the 1 -> 2 -> 1 cycle, whose scores fall by 2
    per step forever, so prof at the last index is exactly 3 v(1) = 3.
    """
    prof = [0] * len(xs)
    prof[-1] = 3 * v(xs[-1])
    for k in range(len(xs) - 2, -1, -1):
        prof[k] = max(3 * v(xs[k]), prof[k + 1] - 2)
    return prof


def anchors(xs: list[int]) -> list[int]:
    """Maximal-odd-run starts: times r with v(x_r) >= 1 and (r = 0 or v = 0)."""
    return [r for r in range(len(xs)) if v(xs[r]) >= 1 and (r == 0 or v(xs[r - 1]) == 0)]


# ------------------------------------------------- S2 route + Targets A/B


def check_orbit(n: int, report: dict) -> None:
    xs = orbit_to_one(n)
    prof = d3_profile(xs)
    ancs = anchors(xs)
    L = len(xs)
    # pd(k) iff prof[k] == 3 v(x_k)
    pd = [prof[k] == 3 * v(xs[k]) for k in range(L)]

    # (A) pd is an anchor-only record: pd(k) iff B_k >= B_rho for anchors rho > k.
    B = [3 * v(xs[k]) - 2 * k for k in range(L)]
    for k in range(L - 1):
        later = [B[r] for r in ancs if r > k]
        if later:
            report["A_anchor_only_record"] &= pd[k] == (B[k] >= max(later))

    for i, r in enumerate(ancs):
        d = v(xs[r])
        e = r + d
        if e >= L - 1:
            continue
        report["run_law_exact_decrement"] &= all(v(xs[r + t]) == d - t for t in range(d + 1))
        report["even_exit_value"] &= xs[e] == 3**d * ((xs[r] + 1) >> d) - 1
        Q = prof[e]

        # (B)/(C): closed anchor form and the one-block recursion.
        later = [3 * v(xs[rho]) - 2 * (rho - e) for rho in ancs if rho > r]
        report["B_closed_anchor_form"] &= Q == max([0] + later)
        if i + 1 < len(ancs) and ancs[i + 1] + v(xs[ancs[i + 1]]) < L - 1:
            rp = ancs[i + 1]
            dp, g = v(xs[rp]), rp - e
            report["C_gap_positive"] &= g >= 1 and dp >= 1
            report["C_one_block_recursion"] &= Q == max(0, 3 * dp - 2 * g, prof[rp + dp] - 2 * (dp + g))
            # (D) THEOREM U on the anchor stream, with the positive Mersenne carry.
            m, mp = (xs[r] + 1) >> d, (xs[rp] + 1) >> dp
            report["D_theorem_U"] &= mp * 2 ** (dp + g) == 3**d * m + (2**g - 1)

        # (E) minimum pd depth in the block, and pd of the anchor itself.
        for a in range(1, d + 1):
            report["E_min_pd_depth"] &= pd[e - a] == (5 * a >= Q)

        # A1: at a pd anchor, Q <= 5 d <= 5 log2(x_r + 1)  (integer form 2^d <= x_r+1).
        if pd[r]:
            report["A1_pd_cap"] &= Q <= 5 * d
            report["A1_lock"] &= 2**d <= xs[r] + 1
            report["A1_windows"] += 1
        else:
            report["A1_nonpd_seen"] |= Q > 5 * d

        if Q <= 0:
            continue
        # (1) the attaining identity at the EARLIEST attaining later anchor.
        best = max(later)
        j_star = min(rho for rho in ancs if rho > r and 3 * v(xs[rho]) - 2 * (rho - e) == best)
        tau, D = j_star - e, v(xs[j_star])
        report["eq1_attaining_identity"] &= Q == 3 * D - 2 * tau
        report["eq1_tau_positive"] &= tau >= 1
        report["A2_windows"] += 1

        # A2 as the exact integer certificate (5):
        #   2^{Q + 5 tau} * B^3  <=  8 x_e^3 * 3^{3 tau} * A^3,
        # A = prod (3x+1), B = prod (3x) over odd window points [e, j_star).
        Aprod, Bprod, O = 1, 1, 0
        for k in range(e, j_star):
            if xs[k] % 2:
                Aprod *= 3 * xs[k] + 1
                Bprod *= 3 * xs[k]
                O += 1
        report["A2_integer_certificate"] &= (
            2 ** (Q + 5 * tau) * Bprod**3 <= 8 * xs[e] ** 3 * 3 ** (3 * tau) * Aprod**3
        )
        # the sharper pre-density form with 3^{3 O} in place of 3^{3 tau}
        report["A2_sharp_certificate"] &= (
            2 ** (Q + 5 * tau) * Bprod**3 <= 8 * xs[e] ** 3 * 3 ** (3 * O) * Aprod**3
        )
        # L521(e)'s own integer form on this window: 2^{v+N} prod 3x <= 2 x_s 3^O prod (3x+1)
        report["L521e_integer_form"] &= (
            2 ** (D + tau) * Bprod <= 2 * xs[e] * 3**O * Aprod
        )
        # A3-sharpened (11) at B = 6, integer form:
        #   2^{Q + 5 tau} * 6^{3 tau} <= 8 x_e^3 * 19^{3 tau}   whenever every
        # odd window value is >= 6 (equivalently >= 7, they are odd).
        if all(xs[k] >= 6 for k in range(e, j_star)):
            report["A3_tail_floor_six"] &= (
                2 ** (Q + 5 * tau) * 6 ** (3 * tau) <= 8 * xs[e] ** 3 * 19 ** (3 * tau)
            )
            report["A3_windows"] += 1

        # B(2): the two-thirds-rate deep hit 3 D = Q + 2 tau > 2 tau.
        report["B_two_thirds"] &= 3 * D > 2 * tau

        # canonical witness: the earliest attainer IS the next pd anchor.
        nxt_pd_anchor = min((rho for rho in ancs if rho > r and pd[rho]), default=None)
        if nxt_pd_anchor is not None:
            report["canonical_witness_is_next_pd_anchor"] &= j_star == nxt_pd_anchor

        # (19) score drop at a pd anchor: S_n - S_{n+1} = 5 d - Q >= 0.
        if pd[r] and nxt_pd_anchor is not None:
            S_n = 3 * d - 2 * r
            S_n1 = 3 * v(xs[nxt_pd_anchor]) - 2 * nxt_pd_anchor
            report["eq19_score_drop"] &= S_n - S_n1 == 5 * d - Q and 5 * d - Q >= 0
            # (21) the mantissa/record-margin pinch, integer form, tail >= 6:
            # (21) is (12) rearranged through the score drop (19),
            # Q = 5 d - (S_n - S_{n+1}), so the clause-(c) consequence reads
            #   2^{Q + 5 tau} * 6^{3 O} <= 8 * x_e^3 * 19^{3 O}
            # (O may be weakened to tau at the all-step floor; the O-form is
            # checked, with Q written through the score drop).
            if all(xs[k] >= 6 for k in range(e, j_star)):
                report["eq21_pinch"] &= (
                    2 ** ((5 * d - (S_n - S_n1)) + 5 * tau) * 6 ** (3 * O)
                    <= 8 * xs[e] ** 3 * 19 ** (3 * O)
                )

    report["orbits"] += 1
    report["times"] += L
    report["anchors"] += len(ancs)


def s2(seed_hi: int, extra: list[int]) -> dict:
    report = {
        k: True
        for k in (
            "A_anchor_only_record",
            "run_law_exact_decrement",
            "even_exit_value",
            "B_closed_anchor_form",
            "C_gap_positive",
            "C_one_block_recursion",
            "D_theorem_U",
            "E_min_pd_depth",
            "A1_pd_cap",
            "A1_lock",
            "eq1_attaining_identity",
            "eq1_tau_positive",
            "A2_integer_certificate",
            "A2_sharp_certificate",
            "L521e_integer_form",
            "A3_tail_floor_six",
            "B_two_thirds",
            "canonical_witness_is_next_pd_anchor",
            "eq19_score_drop",
            "eq21_pinch",
        )
    }
    report.update(
        A1_windows=0, A2_windows=0, A3_windows=0, orbits=0, times=0, anchors=0,
        A1_nonpd_seen=False,
    )
    for n in range(1, seed_hi):
        check_orbit(n, report)
    for n in extra:
        check_orbit(n, report)
    return report


# ------------------------------------------------------------------ S3 DEFECTS


def s3() -> dict:
    """D1: consecutive anchors with equal mantissa (so L378 gives no anchor-stream
    freshness).  L378's own scope -- consecutive DEEP points (v >= 2) -- is
    checked to be intact on the same orbits."""
    out = {}
    for label, x in (("from_3", 3), ("from_23", 23)):
        xs = orbit_to_one(x)
        ancs = anchors(xs)
        r, rp = ancs[0], ancs[1]
        d, dp = v(xs[r]), v(xs[rp])
        m, mp = (xs[r] + 1) >> d, (xs[rp] + 1) >> dp
        g = rp - (r + d)
        out[label] = {
            "anchor": xs[r], "d": d, "m": m,
            "even_exit": xs[r + d], "g": g,
            "next_anchor": xs[rp], "d_next": dp, "m_next": mp,
            "equal_mantissa": m == mp,
            "theorem_U": [mp * 2 ** (dp + g), 3**d * m + (2**g - 1)],
        }
        # L378 intact: first DEEP point (odd, v >= 2) after a deep point differs.
        deep = [k for k in range(len(xs)) if xs[k] % 2 and v(xs[k]) >= 2]
        ok = True
        for a, b in zip(deep, deep[1:]):
            ma = (xs[a] + 1) >> v(xs[a])
            mb = (xs[b] + 1) >> v(xs[b])
            ok &= ma != mb
        out[label]["L378_consecutive_deep_intact"] = ok
        out[label]["first_deep_after"] = next(
            ((xs[k], (xs[k] + 1) >> v(xs[k])) for k in deep if k > r), None
        )
    out["D1_confirmed"] = all(out[k]["equal_mantissa"] for k in ("from_3", "from_23"))
    out["D1_theorem_U_holds"] = all(
        out[k]["theorem_U"][0] == out[k]["theorem_U"][1] for k in ("from_3", "from_23")
    )
    out["L378_intact"] = all(out[k]["L378_consecutive_deep_intact"] for k in ("from_3", "from_23"))
    return out


# ----------------------------------------------------------------------- S4 C1


def s4(hi: int = 14, reps: int = 3) -> dict:
    """C1: m == 3^{-d}(1 - 2^g + 2^{g+D}) mod 2^{g+D+1} realizes (d, g, D) exactly.

    Re-derived here: build the class, take `reps` representatives, run the
    GENUINE orbit from x = 2^d m - 1 and read d, g, D off the orbit.
    Mutation: drop the 2^{g+D} bit (predicts depth >= D, not exact D).
    """
    ok, mutation_caught, cases = True, 0, 0
    for d in range(1, hi):
        for g in range(1, hi):
            for D in range(1, hi):
                mod = 2 ** (g + D + 1)
                m0 = (pow(3, -d, mod) * (1 - 2**g + 2 ** (g + D))) % mod
                for t in range(reps):
                    m = m0 + t * mod
                    if m % 2 == 0:
                        ok = False
                    x = 2**d * m - 1
                    xs = [x]
                    for _ in range(d + g):
                        xs.append(step(xs[-1]))
                    ok &= all(xs[i] % 2 == 1 for i in range(d))
                    ok &= xs[d] == 3**d * m - 1
                    ok &= v(xs[d]) == 0 and xs[d] % 2 == 0
                    ok &= (xs[d] & -xs[d]).bit_length() - 1 == g  # v_2(x_e) == g exactly
                    ok &= v(xs[d + g]) == D  # exact target depth
                    cases += 1
                # mutation: the depth-at-least class, without the exact bit
                modm = 2 ** (g + D)
                mm = (pow(3, -d, modm) * (1 - 2**g)) % modm
                if mm % 2 == 0:
                    mm += modm
                xm = 2**d * mm - 1
                if xm > 0:
                    y = xm
                    for _ in range(d):
                        y = step(y)
                    if y > 0 and ((y & -y).bit_length() - 1) == g:
                        z = y >> g
                        if v(z) != D:
                            mutation_caught += 1
    return {"C1_exact_class": ok, "cases": cases, "mutation_depth_at_least_only": mutation_caught}


# ----------------------------------------------------------------------- S5 C6


def word_of_blocks(ds: list[int], gs: list[int]) -> list[int]:
    w = []
    for d, g in zip(ds, gs):
        w += [1] * d + [0] * g
    return w


def cut_data(ds: list[int], gs: list[int], nmax: int) -> list[dict]:
    """For the block word, at each block cut n: J_n, r_n, S_n and the two
    normalized quantities of (19), all as exact Fractions."""
    rows = []
    for n in range(1, nmax + 1):
        J = sum(ds[:n])
        r = sum(d + g for d, g in zip(ds[:n], gs[:n]))
        # S_n = sum_{j < J} 2^{t_j} / 3^{j+1} over the one positions t_j
        S = Fraction(0)
        j = 0
        t = 0
        for k in range(n):
            for i in range(ds[k]):
                S += Fraction(2 ** (t + i), 3 ** (j + i + 1))
            j += ds[k]
            t += ds[k] + gs[k]
        rows.append(
            {
                "n": n, "J": J, "r": r,
                "first_limit": Fraction(3**J, 2**r),          # = 2^{-H_n}
                "second_limit": Fraction(3**J, 2**r) * S,     # = 2^{-H_n} S_n
                "S": S,
            }
        )
    return rows


def s5(nmax: int = 36) -> dict:
    """C6 on the equal-depth/gap schedule d_n = g_n = n + 2 and on the family."""
    out = {}
    ds = [n + 2 for n in range(nmax + 2)]
    gs = list(ds)
    rows = cut_data(ds, gs, nmax)

    # (21): J_n = n(n+3)/2 and r_n = n(n+3) = 2 J_n
    out["eq21_JR"] = all(
        row["J"] == row["n"] * (row["n"] + 3) // 2 and row["r"] == 2 * row["J"] for row in rows
    )
    # first limit is exactly (3/4)^{J_n}
    out["first_limit_is_3_4_pow_J"] = all(
        row["first_limit"] == Fraction(3, 4) ** row["J"] for row in rows
    )
    # (23)/(24): the normalized carry equals sum_{k<n}(3/4)^{J_n-J_k}(1-(2/3)^{k+2})
    # and is < n (3/4)^{n+1}
    ok23, ok24 = True, True
    for row in rows:
        n = row["n"]
        Js = [sum(ds[:k]) for k in range(n)]
        pred = sum(
            Fraction(3, 4) ** (row["J"] - Jk) * (1 - Fraction(2, 3) ** (k + 2))
            for k, Jk in enumerate(Js)
        )
        ok23 &= pred == row["second_limit"]
        ok24 &= row["second_limit"] < n * Fraction(3, 4) ** (n + 1)
    out["eq23_block_sum_identity"] = ok23
    out["eq24_decay_bound"] = ok24
    out["cut_hypotheses_decay"] = (
        rows[-1]["first_limit"] < Fraction(1, 10**6)
        and rows[-1]["second_limit"] < Fraction(1, 10**3)
    )
    # (26): every positive seed realizing blocks 0..n-1 plus one more odd bit is
    # at least (4/3)^{J_n} (1 - normalized carry)
    out["eq26_source_lower_bound"] = [
        [row["n"], str(Fraction(4, 3) ** row["J"] * (1 - row["second_limit"]))[:24]]
        for row in rows[-3:]
    ]
    # all-pd and Q -> infinity for the schedule, from the positional criterion
    S_scores, Q = [], []
    rr = 0
    for k in range(nmax):
        S_scores.append(3 * ds[k] - 2 * rr)
        rr += ds[k] + gs[k]
    out["all_anchors_pd_scores_descend"] = all(
        S_scores[k] - S_scores[k + 1] == 4 * k + 5 > 0 for k in range(nmax - 1)
    )
    for k in range(nmax - 1):
        Q.append(3 * ds[k + 1] - 2 * gs[k])
    out["Q_equals_n_plus_5"] = all(Q[k] == k + 5 for k in range(nmax - 1))

    # (19b) block-margin identity, exact 2-adic-free integer form:
    #   normalized carry = sum_{k<n} 2^{-(H_n-H_k)} (1-(2/3)^{d_k}) with
    #   H_n = r_n - L3 J_n; here 2^{-(H_n-H_k)} = 3^{J_n-J_k}/2^{r_n-r_k}.
    ok19b = True
    for row in rows:
        n = row["n"]
        acc = Fraction(0)
        for k in range(n):
            Jk, rk = sum(ds[:k]), sum(d + g for d, g in zip(ds[:k], gs[:k]))
            acc += Fraction(3 ** (row["J"] - Jk), 2 ** (row["r"] - rk)) * (
                1 - Fraction(2, 3) ** ds[k]
            )
        ok19b &= acc == row["second_limit"]
    out["eq19b_block_margin_identity"] = ok19b

    # the one-parameter family: alpha in (L3-1, 3/2); check Q -> infinity and
    # the positive block margin h_k, both by exact rational/integer tests.
    fam = {}
    for num, den in ((3, 5), (1, 1), (7, 5), (149, 100)):
        alpha = Fraction(num, den)
        dsf = [n + 2 for n in range(nmax + 2)]
        gsf = [-((-alpha * d).numerator // (-alpha * d).denominator) if False else
               (alpha * d).__ceil__() for d in dsf]
        Qf = [3 * dsf[k + 1] - 2 * gsf[k] for k in range(nmax)]
        # h_k > 0 <=> g_k > (L3-1) d_k <=> 2^{g_k + d_k} > 3^{d_k}
        hpos = all(2 ** (gsf[k] + dsf[k]) > 3 ** dsf[k] for k in range(nmax))
        # alpha > L3 - 1  <=>  2^{1+alpha} > 3 ; exact rational test
        above = 2 ** (1 + alpha) > 3 if False else (
            2 ** (alpha.numerator + alpha.denominator) > 3**alpha.denominator
        )
        fam[f"alpha={num}/{den}"] = {
            "alpha_above_L3_minus_1": above,
            "alpha_below_3_2": alpha < Fraction(3, 2),
            # the claim is Q_n >= (3 - 2 alpha) d_n + 1, which -> infinity because
            # 3 - 2 alpha > 0; at alpha near 3/2 the rate is tiny, so the CLAIMED
            # inequality is what gets checked, never a monotonicity the claim
            # does not assert.
            "Q_lower_bound_claim": all(
                Fraction(Qf[k]) >= (3 - 2 * alpha) * dsf[k] + 1 for k in range(nmax)
            ),
            "Q_rate_positive": 3 - 2 * alpha > 0,
            "Q_first_last": [Qf[0], Qf[-1]],
            "block_margin_positive": hpos,
            "scores_descend": all(2 * (dsf[k] + gsf[k]) - 3 > 0 for k in range(nmax)),
        }
    out["family"] = fam
    return out


# ----------------------------------------------- S6 the deficit identity


def s6(seed_hi: int = 400) -> dict:
    """The cut criterion's second hypothesis IS the orbit value at the cut.

    Exact identity, re-derived here on genuine positive orbits:
        (3^J / 2^{t_J}) * S_J  =  x_{t_J} - x_0 * 3^J / 2^{t_J},
    where t_j are the one positions and S_J = sum_{j<J} 2^{t_j}/3^{j+1}.
    Hence on ANY positive-integer orbit the quantity (19) requires to vanish is
    >= 1 - o(1), never o(1); and the first hypothesis 3^J/2^{t_J} -> 0 is
    exactly the archimedean deficit 2^{H} <= x_0 P bounded by L63(i)+(ii).
    """
    ok_id, ok_floor, ok_ge_one, samples = True, True, True, []
    worst = None
    for n in range(1, seed_hi):
        xs = orbit_to_one(n)
        ones = [k for k in range(len(xs)) if xs[k] % 2]
        for J in range(1, min(len(ones), 40)):
            tJ = ones[J]
            S = sum(Fraction(2 ** ones[j], 3 ** (j + 1)) for j in range(J))
            lhs = Fraction(3**J, 2**tJ) * S
            rhs = Fraction(xs[tJ]) - Fraction(n * 3**J, 2**tJ)
            ok_id &= lhs == rhs
            # the archimedean floor: 2^{t_J} <= x_0 * 3^J * P  with P = prod(1+1/(3x))
            P = Fraction(1)
            for k in range(tJ):
                if xs[k] % 2:
                    P *= Fraction(3 * xs[k] + 1, 3 * xs[k])
            ok_floor &= Fraction(2**tJ) <= Fraction(n) * 3**J * P
            ok_id &= Fraction(xs[tJ]) == Fraction(n * 3**J, 2**tJ) * P
            # the orbit value x_{t_J}: (19)'s quantity plus x_0 3^J / 2^{t_J}
            val = lhs + Fraction(n * 3**J, 2**tJ)
            ok_ge_one &= val >= 1
            if worst is None or val < worst[0]:
                worst = (val, n, J, tJ)
        if n < 6:
            samples.append({"seed": n, "ones": ones[:8]})
    # C6 family vs the divergent-orbit logarithmic cap on H:
    #   family: H_n >= c J_n (linear);  divergent orbit: 2^{H} <= x_0 P and
    #   log2 P <= 1/(2 ln 2) + (1/6) log2 J  (L63(ii)/L134(iii) form).
    # Exact integer test at alpha = 1 (d_n = g_n = n+2): 2^{r_n} >= 3^{J_n} (4/3)^{J_n}
    fam_linear = True
    for nn in range(1, 30):
        J = sum(k + 2 for k in range(nn))
        r = 2 * J
        fam_linear &= 2**r * 3**J >= 3**J * 4**J  # 2^{2J} >= 4^J, i.e. H_n >= J_n log2(4/3)
    # The corpus cap 2^{H} <= x_0 P with log2 P <= 1/(2 ln 2) + (1/6) log2 J is
    # beaten by the family's linear H: (4/3)^{J} > x_0 * 2 * J   already at
    # J = 200 for any x_0 <= 2^64 (2 > e^{1/2} and J^{1/6} <= J).
    cap_violated = Fraction(4, 3) ** 200 > 2**64 * 2 * 200
    return {
        "cut_identity_exact": ok_id,
        "archimedean_floor_holds": ok_floor,
        "second_hypothesis_at_least_one": ok_ge_one,
        "min_value_seen": [str(worst[0])[:20], {"seed": worst[1], "J": worst[2], "t_J": worst[3]}],
        "family_H_grows_linearly": fam_linear,
        "family_beats_log_cap": bool(cap_violated),
        "samples": samples,
    }


# --------------------------------------------------------------- mutations


def mutations() -> dict:
    """Each control must FAIL a check, proving the check is not vacuous."""
    out = {}
    # M1: A1 with 4 in place of 5 must break at some pd anchor.
    broke = False
    for n in range(1, 400):
        xs = orbit_to_one(n)
        prof, ancs = d3_profile(xs), anchors(xs)
        for r in ancs:
            d = v(xs[r])
            if prof[r] == 3 * d and r + d < len(xs) and prof[r + d] > 4 * d:
                broke = True
    out["M1_pd_cap_five_to_four_breaks"] = broke
    # M2: THEOREM U with the carry sign reversed must break.
    broke = False
    for n in range(1, 400):
        xs = orbit_to_one(n)
        ancs = anchors(xs)
        for r, rp in zip(ancs, ancs[1:]):
            d, dp = v(xs[r]), v(xs[rp])
            g = rp - (r + d)
            m, mp = (xs[r] + 1) >> d, (xs[rp] + 1) >> dp
            if mp * 2 ** (dp + g) != 3**d * m - (2**g - 1):
                broke = True
    out["M2_mersenne_carry_reversed_breaks"] = broke
    # M3: the cut criterion applied to an eventually periodic word must NOT
    # have its second hypothesis vanish (the trivial-cycle tail 1^1 0^1 ...).
    ds = [1] * 40
    gs = [1] * 40
    rows = cut_data(ds, gs, 30)
    out["M3_periodic_word_second_limit_bounded_away"] = rows[-1]["second_limit"] > Fraction(1, 2)
    # M4: A2's integer certificate weakened three ways; record which FIRE.
    # (The plain "delete the factor 8" mutation does not fire on convergent
    #  seeds -- the certificate has slack there -- so the battery is reported
    #  honestly rather than a single control being claimed.)
    fires = {"drop_factor_8": False, "x_cubed_to_squared": False,
             "three_pow_3tau_to_3tau_minus_3": False}
    for n in range(1, 900):
        xs = orbit_to_one(n)
        prof, ancs = d3_profile(xs), anchors(xs)
        for r in ancs:
            d = v(xs[r])
            e = r + d
            if e >= len(xs) - 1 or prof[e] <= 0:
                continue
            later = [(3 * v(xs[rho]) - 2 * (rho - e), rho) for rho in ancs if rho > r]
            if not later:
                continue
            best = max(val for val, _ in later)
            j_star = min(rho for val, rho in later if val == best)
            tau = j_star - e
            Q = prof[e]
            A = B = 1
            for k in range(e, j_star):
                if xs[k] % 2:
                    A *= 3 * xs[k] + 1
                    B *= 3 * xs[k]
            lhs = 2 ** (Q + 5 * tau) * B**3
            fires["drop_factor_8"] |= not lhs <= xs[e] ** 3 * 3 ** (3 * tau) * A**3
            fires["x_cubed_to_squared"] |= not lhs <= 8 * xs[e] ** 2 * 3 ** (3 * tau) * A**3
            if tau >= 1:
                fires["three_pow_3tau_to_3tau_minus_3"] |= not lhs <= (
                    8 * xs[e] ** 3 * 3 ** (3 * tau - 3) * A**3
                )
    out["M4_A2_certificate_mutations_that_fire"] = fires
    # M4b: the original single control, kept for the record.
    broke = False
    for n in range(1, 400):
        xs = orbit_to_one(n)
        prof, ancs = d3_profile(xs), anchors(xs)
        for r in ancs:
            d = v(xs[r])
            e = r + d
            if e >= len(xs) - 1:
                continue
            Q = prof[e]
            if Q <= 0:
                continue
            later = [(3 * v(xs[rho]) - 2 * (rho - e), rho) for rho in ancs if rho > r]
            if not later:
                continue
            best = max(later)[0]
            j_star = min(rho for val, rho in later if val == best)
            tau = j_star - e
            Aprod, Bprod = 1, 1
            for k in range(e, j_star):
                if xs[k] % 2:
                    Aprod *= 3 * xs[k] + 1
                    Bprod *= 3 * xs[k]
            if not (2 ** (Q + 5 * tau) * Bprod**3 <= xs[e] ** 3 * 3 ** (3 * tau) * Aprod**3):
                broke = True
    out["M4b_A2_endpoint_factor_deleted_breaks_NOT_A_CHECK"] = str(broke)
    return out


# ------------------------------------------- S7 the exact (E, O) sharpening


def s7(seed_hi: int = 3000, extra: tuple[int, ...] = (2**60 - 1, 2**101 - 1)) -> dict:
    """N1: the financing cap in the exact (E, O) form, and its consequences.

    Claim (mine, from L521(e)'s own INTEGER form, not its tau-weakening):
      (i)  Q_i <= 3(log2 x_e + 1) + 3 eta - 5 E - c O,  c = 5 - 3 L3,
           integer certificate  2^{Q+5tau} B^3 <= 8 x_e^3 3^{3O} A^3.
      (ii) hence 5E + cO < 3(log2 x_e + 1 + eta) whenever Q > 0.
      (iii) on a tail whose odd values are all >= 6:
           5E + c_6 O < 3(log2 x_e + 1), integer form
             2^{5 tau} 6^{3 O} < 8 x_e^3 19^{3 O},
           and in particular the EVEN-STEP BUDGET
             E < (3/5)(log2 x_e + 1), integer form  32^E < 8 x_e^3,
           hence also g_i < (3/5)(log2 x_e + 1) since E >= g_i.
    The comparison recorded: the tau-form (13) gives only tau < 3(log2 x_e+1)/c_6
    (coefficient 3/c_6 > 245); (iii) gives 3/5 on the same even steps.
    """
    rep = {k: True for k in ("N1_i_integer", "N1_ii", "N1_iii_integer", "N1_even_budget",
                             "N1_gap_budget", "N1_E_ge_g")}
    rep.update(windows=0, tail6_windows=0, worst_ratio_num=0, worst_ratio_den=1,
               max_E=0, max_E_over_bound=None)
    for n in list(range(1, seed_hi)) + list(extra):
        xs = orbit_to_one(n)
        prof, ancs = d3_profile(xs), anchors(xs)
        L = len(xs)
        for r in ancs:
            d = v(xs[r])
            e = r + d
            if e >= L - 1:
                continue
            Q = prof[e]
            if Q <= 0:
                continue
            later = [(3 * v(xs[rho]) - 2 * (rho - e), rho) for rho in ancs if rho > r]
            if not later:
                continue
            best = max(val for val, _ in later)
            j_star = min(rho for val, rho in later if val == best)
            tau = j_star - e
            g = min(rho for _, rho in later) - e  # the block's own even gap
            A = B = 1
            O = 0
            for k in range(e, j_star):
                if xs[k] % 2:
                    A *= 3 * xs[k] + 1
                    B *= 3 * xs[k]
                    O += 1
            E = tau - O
            rep["windows"] += 1
            rep["N1_E_ge_g"] &= E >= g >= 1
            # (i) integer certificate with 3^{3O}
            rep["N1_i_integer"] &= 2 ** (Q + 5 * tau) * B**3 <= 8 * xs[e] ** 3 * 3 ** (3 * O) * A**3
            # (ii) 5E + cO < 3(log2 x_e + 1 + eta): integer form
            #      2^{5E+5O} B^3 < 8 x_e^3 3^{3O} A^3
            rep["N1_ii"] &= 2 ** (5 * tau) * B**3 < 8 * xs[e] ** 3 * 3 ** (3 * O) * A**3
            if all(xs[k] >= 6 for k in range(e, j_star)):
                rep["tail6_windows"] += 1
                rep["N1_iii_integer"] &= 2 ** (5 * tau) * 6 ** (3 * O) < 8 * xs[e] ** 3 * 19 ** (3 * O)
                rep["N1_even_budget"] &= 32**E < 8 * xs[e] ** 3
                rep["N1_gap_budget"] &= 32**g < 8 * xs[e] ** 3
                if E > rep["max_E"]:
                    rep["max_E"] = E
                    rep["max_E_over_bound"] = [E, xs[e], 32**E, 8 * xs[e] ** 3]
    # Mutation battery on the even-step budget: weaken the exponent 3 -> 2 -> 1
    # and the coefficient 3/5 -> 1/5, and record which mutations actually FIRE on
    # this domain.  A mutation that does not fire is reported as such: it means
    # the domain leaves slack, so the computation is consistent-with rather than
    # discriminating-for the displayed constant.
    fires = {"exp3_to_2": False, "exp3_to_1": False, "coeff_3_5_to_1_5": False,
             "drop_factor_8": False}
    for n in range(1, 900):
        xs = orbit_to_one(n)
        prof, ancs = d3_profile(xs), anchors(xs)
        for r in ancs:
            d = v(xs[r])
            e = r + d
            if e >= len(xs) - 1 or prof[e] <= 0:
                continue
            later = [(3 * v(xs[rho]) - 2 * (rho - e), rho) for rho in ancs if rho > r]
            if not later:
                continue
            best = max(val for val, _ in later)
            j_star = min(rho for val, rho in later if val == best)
            O = sum(1 for k in range(e, j_star) if xs[k] % 2)
            E = (j_star - e) - O
            if not all(xs[k] >= 6 for k in range(e, j_star)):
                continue
            fires["exp3_to_2"] |= not 32**E < 8 * xs[e] ** 2
            fires["exp3_to_1"] |= not 32**E < 8 * xs[e]
            fires["coeff_3_5_to_1_5"] |= not 32 ** (3 * E) < 8 * xs[e] ** 3
            fires["drop_factor_8"] |= not 32**E < xs[e] ** 3
    rep["mutations_that_fire"] = fires
    return rep


# ------------------------------------ S8 the score-identity walls


def s8(seed_hi: int = 500) -> dict:
    """W1: the cut criterion cannot be met by a positive-integer orbit.

    Exact statement checked: with P_J = prod_{odd k < t_J}(1 + 1/(3 x_k)),
        x_{t_J} = x_0 P_J 2^{-H_J}   (H_J = t_J - L3 J, integer form below),
    so the quantity (19) needs to vanish equals x_0 2^{-H_J}(P_J - 1) and
        (3^J/2^{t_J}) S_J + x_0 3^J/2^{t_J} = x_{t_J} >= 1.
    Hence (19)(ii) forces P_J -> 1, impossible once one odd step has occurred.
    Integer form of the floor: 2^{t_J} <= x_0 3^J prod(1+1/(3x)) i.e.
        2^{t_J} * prod(3 x_k) <= x_0 3^J prod(3 x_k + 1).

    W3: the record-drop currency has a free linear budget --
        sum_{n=a}^{b-1}(S_n - S_{n+1}) = 2 (p_b - p_a) + 3 delta_a - 3 delta_b
    identically, while the demand (23) charges at most c < 2 per step; and (23)
    is satisfied identically whenever 3 delta_{n+1} <= (5-c6) delta_n +
    (2-c6) tau_n + 3 log2 m_n + 3, which slow depth growth always gives.
    """
    ok_floor = ok_cut = True
    minval = None
    for n in range(1, seed_hi):
        xs = orbit_to_one(n)
        ones = [k for k in range(len(xs)) if xs[k] % 2]
        for J in range(1, min(len(ones), 30)):
            tJ = ones[J]
            A = B = 1
            for k in range(tJ):
                if xs[k] % 2:
                    A *= 3 * xs[k] + 1
                    B *= 3 * xs[k]
            # exact floor, integers only
            ok_floor &= 2**tJ * B <= n * 3**J * A
            # exact value identity, integers only:  x_{t_J} * 2^{t_J} * B = n * 3^J * A
            ok_cut &= xs[tJ] * 2**tJ * B == n * 3**J * A
            val = Fraction(n * 3**J * A, 2**tJ * B)
            if minval is None or val < minval[0]:
                minval = (val, n, J)
    # W3: the record-drop telescope on real orbits (pd anchors only)
    ok_tele, ok_vacuous, blocks = True, True, 0
    for n in range(1, seed_hi):
        xs = orbit_to_one(n)
        prof, ancs = d3_profile(xs), anchors(xs)
        pdanc = [r for r in ancs if prof[r] == 3 * v(xs[r]) and r + v(xs[r]) < len(xs) - 1]
        for pn, pn1 in zip(pdanc, pdanc[1:]):
            dn, dn1 = v(xs[pn]), v(xs[pn1])
            S_n, S_n1 = 3 * dn - 2 * pn, 3 * dn1 - 2 * pn1
            Q = prof[pn + dn]
            tau = pn1 - (pn + dn)
            # The telescope identity S_n - S_{n+1} = 5 d_n - Q_n needs Q_n > 0
            # (with Q_n = 0 the attaining witness is not the next pd anchor).
            if Q <= 0:
                continue
            ok_tele &= (S_n - S_n1) == 5 * dn - Q == 2 * (dn + tau) + 3 * dn - 3 * dn1
            # (23) is identically satisfied when depth growth is slow:
            #   3 d_{n+1} <= 5 d_n + 2 tau  <=>  Q_n <= 5 d_n  (which A1 gives at pd)
            ok_vacuous &= (3 * dn1 <= 5 * dn + 2 * tau) == (Q <= 5 * dn)
            blocks += 1
    return {
        "W1_floor_identity_integers": ok_floor,
        "W1_value_identity_integers": ok_cut,
        "W1_min_of_vanishing_quantity": [str(minval[0])[:16], {"seed": minval[1], "J": minval[2]}],
        "W1_min_is_at_least_one": minval[0] >= 1,
        "W3_record_drop_telescope_identity": ok_tele,
        "W3_slow_growth_makes_23_vacuous": ok_vacuous,
        "W3_pd_blocks": blocks,
        "W3_c_less_than_two_certificate": 3**3 > 2**3,  # L3 > 1 <=> c = 5-3L3 < 2
    }


# ------------------------------- S9 the pd-clock pacing law


def s9(seed_hi: int = 3000) -> dict:
    """N2: the pd-anchor clock is paced by the depth sequence.

    (a) tau_n < (3/2) delta_{n+1}          (from Q_n > 0)
    (b) p_{n+1} - p_n = delta_n + tau_n < delta_n + (3/2) delta_{n+1},
        hence p_N - p_0 < (5/2) sum_{n<=N} delta_n
    (c) with the LOCK 2^{delta_n} | x_{p_n}+1:
        sum log2(x_{p_n}+1) >= sum delta_n > (2/5)(p_N - p_0)
    All checked in integers: (a) as 2*tau < 3*delta_{n+1}; (c) as
    2^{sum delta} <= prod (x_{p_n}+1) and 5*sum delta > 2*(p_N - p_0).
    """
    rep = {k: True for k in ("N2_a_tau_bound", "N2_b_clock_pacing", "N2_c_lock_mass")}
    rep.update(pairs=0, chains=0)
    for n in range(1, seed_hi):
        xs = orbit_to_one(n)
        prof, ancs = d3_profile(xs), anchors(xs)
        L = len(xs)
        pdanc = [r for r in ancs if prof[r] == 3 * v(xs[r]) and r + v(xs[r]) < L - 1]
        # keep only the positive-clearance prefix chain (Q_n > 0 is (a)'s hypothesis)
        chain = []
        for r in pdanc:
            if prof[r + v(xs[r])] > 0:
                chain.append(r)
            elif chain:
                break
        if len(chain) < 2:
            continue
        rep["chains"] += 1
        sum_delta, prod_val = 0, 1
        for pn, pn1 in zip(chain, chain[1:]):
            dn, dn1 = v(xs[pn]), v(xs[pn1])
            tau = pn1 - (pn + dn)
            rep["N2_a_tau_bound"] &= 2 * tau < 3 * dn1
            # 2 (p_{n+1} - p_n) = 2 delta_n + 2 tau < 2 delta_n + 3 delta_{n+1}
            rep["N2_b_clock_pacing"] &= (pn1 - pn) == dn + tau and (
                2 * (pn1 - pn) < 2 * dn + 3 * dn1
            )
            rep["pairs"] += 1
            sum_delta += dn
            prod_val *= xs[pn] + 1
        sum_delta += v(xs[chain[-1]])
        prod_val *= xs[chain[-1]] + 1
        span = chain[-1] - chain[0]
        rep["N2_b_clock_pacing"] &= 2 * span < 5 * sum_delta
        rep["N2_c_lock_mass"] &= 2**sum_delta <= prod_val and 5 * sum_delta > 2 * span
    return rep


def main() -> int:
    out = {
        "S2_route_and_targets": s2(3000, [2**60 - 1, 2**101 - 1, 27, 703, 26623]),
        "S3_defects_D1": s3(),
        "S4_frontier_C1": s4(),
        "S5_frontier_C6": s5(),
        "S6_deficit_identity": s6(),
        "S7_eo_sharpening": s7(),
        "S8_score_identity_walls": s8(),
        "S9_pd_clock_pacing": s9(),
        "mutations": mutations(),
    }
    bad = []

    # Mutation-fire dictionaries report WHICH controls discriminate on this
    # domain; a False there is a fact about the domain's slack, not a failed
    # check, so they are reported in the JSON and excluded from the verdict.
    fire_keys = ("mutations_that_fire", "M4_A2_certificate_mutations_that_fire")

    def walk(prefix, o):
        if isinstance(o, dict):
            for k, val in o.items():
                if k in fire_keys:
                    continue
                walk(f"{prefix}.{k}" if prefix else k, val)
        elif isinstance(o, bool) and not o:
            bad.append(prefix)

    walk("", out)
    # A1_nonpd_seen is a witness flag, not a check: it must be True.
    if out["S2_route_and_targets"]["A1_nonpd_seen"] is not True:
        bad.append("A1_nonpd_seen(no non-pd anchor with Q>5d found)")
    print(json.dumps(out, indent=2, sort_keys=True, default=str))
    print()
    for line in (
        f"S2 orbits={out['S2_route_and_targets']['orbits']} "
        f"times={out['S2_route_and_targets']['times']} "
        f"anchors={out['S2_route_and_targets']['anchors']} "
        f"A1={out['S2_route_and_targets']['A1_windows']} "
        f"A2={out['S2_route_and_targets']['A2_windows']} "
        f"A3={out['S2_route_and_targets']['A3_windows']}",
        f"S4 C1 cases={out['S4_frontier_C1']['cases']} "
        f"mutation_caught={out['S4_frontier_C1']['mutation_depth_at_least_only']}",
        f"S6 min of the orbit value x_(t_J) ((19)'s quantity plus "
        f"x_0 3^J/2^(t_J)) over real orbits = "
        f"{out['S6_deficit_identity']['min_value_seen'][0]}",
    ):
        print(line)
    print()
    if bad:
        print("FAILED CHECKS:")
        for b in bad:
            print("  -", b)
        return 1
    print(
        "ALL INDEPENDENT CHECKS PASS.  Mutation controls: see the "
        "`mutations_that_fire` maps -- a False there means that control does NOT "
        "discriminate on this domain and is reported as such, never as a control."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
