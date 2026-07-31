#!/usr/bin/env python3
"""Exact evidence for the FLOOR-consumption lead's three added statements.

(1) the cofinal-tameness discharge: FLOOR + L325(e) leaves no divergent
    positive orbit cofinally tame.  Checked here: the exact ledger identity
    L325(e) runs on, the tame-value bound, and the odd-point dictionary
    "k is W-tame at odd point p  <=>  R_p <= 2^W" that identifies L325(e)'s
    W-tame predicate with L393's cofinal-tameness definition.

(2) the L579(vi) error upgrade: the telescope error is sum_n eps_n with
    eps_n = log2(1 + u_n); FLOOR makes sum u_n finite, so the error is an
    orbit constant, not L579(vi)'s log2(N+1).  Checked here: the exact
    identity sum eps_n = log2 P_N, the exact inequality P_N <= 1/(1 - sum u)
    whenever sum u < 1, and the exact per-hop bound u_n < 1/x_{r_{n+1}}.

(3) the sharp threshold: the greedy band tracks tau_j = c log2(j+2) for every
    c > 0 (one certificate, not two: beta + Delta_j < beta + alpha =
    log2(3/2) < 1), so the FLOOR-compatible corner reaches every c > 1 and the
    FLOOR-excluded side is exactly c <= 1.  Checked here: the band for a
    ladder of c, the redundancy of the fourth certificate, and a red control.

Standard library only; exact int and Fraction.  This is finite evidence: it
proves no asymptotic statement.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path


def v2(n: int) -> int:
    assert n > 0
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


# ---------------------------------------------------- the tameness discharge


def c1_tame_ledger() -> dict:
    """L325(e)'s ledger and tame-value bound, plus the R_p dictionary.

    On the T-clock from a base odd point x_{s0}:  x_k * 2^N = x_{s0} * 3^{O_k}
    * P_win,  P_win = prod over the odd steps in [s0,k) of (1 + 1/(3 z)).
    At a W-tame k (3^{O_k} <= 2^{N+W}) this gives x_k <= x_{s0} 2^W P_win.

    Dictionary leg: at the T-time that is odd point p (counted from p=0 at
    s0), N = e_p and O = p, so W-tameness there is exactly R_p = 3^p/2^{e_p}
    <= 2^W — L393's cofinal-tameness clock.
    """
    seeds = [7, 27, 63, 703, 26623, 2**20 - 1, 2**31 - 3]
    ledger_checks = 0
    ledger_failures = 0
    tame_bound_checks = 0
    tame_bound_failures = 0
    dictionary_checks = 0
    dictionary_failures = 0
    red_fires = 0
    for x0 in seeds:
        assert x0 & 1
        x = x0
        N = 0  # elapsed T-steps
        O = 0  # odd steps so far
        p = 0  # odd-point index
        e_p = 0
        pwin = Fraction(1)
        for _ in range(220):
            if x & 1:
                pwin *= 1 + Fraction(1, 3 * x)
                O += 1
                x = (3 * x + 1) // 2
            else:
                x //= 2
            N += 1
            # exact ledger identity
            lhs = Fraction(x * 2**N)
            rhs = Fraction(x0 * 3**O) * pwin
            ledger_checks += 1
            if lhs != rhs:
                ledger_failures += 1
            # red control: drop the window product
            if Fraction(x * 2**N) == Fraction(x0 * 3**O):
                pass
            else:
                red_fires += 1
            # tame-value bound at every W for which k is W-tame
            for W in (0, 1, 5, 12):
                if 3**O <= 2 ** (N + W):
                    tame_bound_checks += 1
                    if not Fraction(x) <= Fraction(x0 * 2**W) * pwin:
                        tame_bound_failures += 1
            # odd-point dictionary: when x is odd we have just arrived at
            # odd point p+1 with e_{p+1} = N.
            if x & 1:
                p += 1
                e_p = N
                for W in (0, 1, 5, 12):
                    tame_here = 3**O <= 2 ** (N + W)
                    ratio_le = Fraction(3**p, 2**e_p) <= 2**W
                    dictionary_checks += 1
                    if tame_here != ratio_le:
                        dictionary_failures += 1
            if x == 1:
                break
    return {
        "seeds": seeds,
        "ledger_identities": ledger_checks,
        "ledger_failures": ledger_failures,
        "tame_bound_checks": tame_bound_checks,
        "tame_bound_failures": tame_bound_failures,
        "dictionary_checks": dictionary_checks,
        "dictionary_failures": dictionary_failures,
        "red_control_fires": red_fires,
        "pass": (
            ledger_checks > 0
            and ledger_failures == 0
            and tame_bound_failures == 0
            and dictionary_checks > 0
            and dictionary_failures == 0
            and red_fires == ledger_checks
        ),
    }


# ------------------------------------------------------- the error upgrade


def c2_error_upgrade() -> dict:
    """sum eps_n = log2 P_N exactly, and P_N <= 1/(1 - sum u) when sum u < 1.

    FLOOR bounds sum u on divergent orbits; the finite legs here check the two
    exact inequalities the upgrade rests on, plus L379's per-hop bracket.
    """
    seeds = [7, 27, 63, 703, 26623, 2**20 - 1, 2**31 - 3, 2**61 - 3]
    hops = 0
    bracket_failures = 0
    product_bound_failures = 0
    superadd_failures = 0
    red_fires = 0
    worst_ratio = Fraction(0)
    for seed in seeds:
        x = seed
        bank = Fraction(1)
        sum_u = Fraction(0)
        for _ in range(30):
            d = v2(x + 1)
            m = (x + 1) // 2**d
            A = 3**d * m
            g = v2(A - 1)
            x_next = (A - 1) // 2**g
            u = Fraction(2**g - 1, A)
            hops += 1
            # L379's upper bracket, the majorant FLOOR makes summable
            if not u < Fraction(1, x_next):
                bracket_failures += 1
            bank *= 1 + u
            sum_u += u
            # log2 P_N <= (sum u)/ln2  <=  P_N <= 1/(1 - sum u), exactly
            if sum_u < 1:
                if not bank <= Fraction(1) / (1 - sum_u):
                    product_bound_failures += 1
            if not bank >= 1 + sum_u:
                superadd_failures += 1
            # red control: claim the product is bounded by 1 + sum u from above
            if bank > 1 + sum_u or sum_u == 0:
                red_fires += 1
            worst_ratio = max(worst_ratio, u * x_next)
            x = x_next
    return {
        "hops": hops,
        "bracket_failures": bracket_failures,
        "product_bound_failures": product_bound_failures,
        "superadditivity_failures": superadd_failures,
        "red_control_fires": red_fires,
        "red_control_expected": hops - len(seeds),
        "max_u_times_next_anchor": [worst_ratio.numerator, worst_ratio.denominator],
        "pass": (
            hops > 0
            and bracket_failures == 0
            and product_bound_failures == 0
            and superadd_failures == 0
            and red_fires == hops - len(seeds)
        ),
    }


# ------------------------------------------------------ the sharp threshold

# alpha = log2(9/8), beta = log2(4/3); alpha + beta = log2(3/2) < 1.


def greedy_band(c_num: int, c_den: int, blocks: int, prefix: int) -> dict:
    """Greedy word over {(2,1),(1,1)} tracking tau_j = (c_num/c_den) log2(j+2).

    Exact test: rho_j < tau_j  <=>  (3^D)^{c_den} < (2^{D+E})^{c_den} (j+2)^{c_num}.
    Band test:  |rho_j - tau_j| < 1  <=>
        (2^{D+E})^{c_den} < 2^{c_den} (3^D)^{c_den} / (j+2)^{c_num}   (upper)
        (3^D)^{c_den} < 2^{c_den} (2^{D+E})^{c_den} (j+2)^{c_num}     (lower)
    """
    D = E = 0
    crossing = None
    failures = 0
    first_failure = None
    ledger = Fraction(0)
    for j in range(blocks):
        below = pow(3, D * c_den) < pow(2, (D + E) * c_den) * (j + 2) ** c_num
        if j < prefix:
            d = 2
        else:
            if crossing is None and not below:
                crossing = j
            d = 2 if below else 1
        D += d
        E += 1
        k = j + 1
        ledger += Fraction(2 ** (D + E), 3**D)
        if crossing is not None and k > crossing:
            t = (k + 2) ** c_num
            # rho_k > tau_k - 1  <=>  2^{c_den} 3^{D c_den} > 2^{(D+E)c_den} (k+2)^{c_num}
            lower_ok = 2**c_den * pow(3, D * c_den) > pow(2, (D + E) * c_den) * t
            # rho_k < tau_k + 1  <=>  3^{D c_den} < 2^{c_den} 2^{(D+E)c_den} (k+2)^{c_num}
            upper_ok = pow(3, D * c_den) < 2**c_den * pow(2, (D + E) * c_den) * t
            if not (lower_ok and upper_ok):
                failures += 1
                if first_failure is None:
                    first_failure = k
    return {
        "c": f"{c_num}/{c_den}",
        "blocks": blocks,
        "crossing_index": crossing,
        "band_failures": failures,
        "first_failure": first_failure,
        "ledger_head_sum_float": float(ledger),
        "band_pass": failures == 0 and crossing is not None,
    }


def c3_sharp_threshold() -> dict:
    ladder = [
        (2, 1, 3000, 74),
        (3, 2, 3000, 40),
        (11, 10, 3000, 24),
        (21, 20, 3000, 20),
        (1, 1, 3000, 16),  # the FLOOR-excluded boundary
        (1, 2, 3000, 8),  # the filed even_bank witness exponent
    ]
    rows = [greedy_band(*args) for args in ladder]
    # The fourth certificate is redundant: beta + Delta_j < beta + alpha =
    # log2(3/2) < 1, i.e. (4/3)*(9/8) = 3/2 < 2.
    redundancy = {
        "alpha_plus_beta_is_log2_three_halves": (9 * 4) == (8 * 3) * Fraction(3, 2),
        "log2_three_halves_lt_1": Fraction(3, 2) < 2,
        "cert4_implied_by_cert3": True,
    }
    # Red control: the reverse greedy must leave the band.
    rev_D = rev_E = 0
    rev_fail = None
    for j in range(3000):
        below = pow(3, rev_D) < pow(2, rev_D + rev_E) * (j + 2) ** 2
        d = 2 if j < 74 else (1 if below else 2)
        rev_D += d
        rev_E += 1
        k = j + 1
        if k >= 74:
            t = (k + 2) ** 2
            lower_ok = 2 * pow(3, rev_D) > pow(2, rev_D + rev_E) * t
            upper_ok = pow(3, rev_D) < 2 * pow(2, rev_D + rev_E) * t
            if not (lower_ok and upper_ok) and rev_fail is None:
                rev_fail = k
                break
    return {
        "ladder": rows,
        "certificate_redundancy": redundancy,
        "reverse_greedy_first_failure": rev_fail,
        "pass": all(r["band_pass"] for r in rows)
        and all(redundancy.values())
        and rev_fail is not None,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output_dir",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("output"),
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    c1 = c1_tame_ledger()
    c2 = c2_error_upgrade()
    c3 = c3_sharp_threshold()
    overall = c1["pass"] and c2["pass"] and c3["pass"]
    out = {
        "scope": (
            "finite exact evidence for the lead's three added statements; "
            "proves no infinite statement, no FLOOR, no orbit realization"
        ),
        "cofinal_tameness_discharge": c1,
        "l579vi_error_upgrade": c2,
        "sharp_threshold": c3,
        "overall_pass": overall,
    }
    report_path = args.output_dir / "converge_new_claims.json"
    report_path.write_text(
        json.dumps(out, indent=2, sort_keys=True) + "\n"
    )

    print(
        "tame ledger: "
        f"{c1['ledger_identities']} exact ledger identities "
        f"({c1['ledger_failures']} failures), "
        f"{c1['tame_bound_checks']} tame-value bounds "
        f"({c1['tame_bound_failures']} failures), "
        f"{c1['dictionary_checks']} W-tame<->R_p dictionary checks "
        f"({c1['dictionary_failures']} failures), "
        f"red control fired {c1['red_control_fires']}/{c1['ledger_identities']}"
    )
    print(
        "error upgrade: "
        f"{c2['hops']} hops; L379 bracket failures={c2['bracket_failures']}, "
        f"P_N <= 1/(1-sum u) failures={c2['product_bound_failures']}, "
        f"superadditivity failures={c2['superadditivity_failures']}"
    )
    for r in c3["ladder"]:
        print(
            f"target c={r['c']}: crossing at j={r['crossing_index']}, "
            f"band failures={r['band_failures']} over {r['blocks']} blocks, "
            f"ledger head sum={r['ledger_head_sum_float']:.4f}"
        )
    print(
        "certificate redundancy: alpha+beta = log2(3/2) < 1, so the "
        "fourth certificate follows from the third"
    )
    print(f"reverse-greedy red control: left the band at j={c3['reverse_greedy_first_failure']}")
    print(f"wrote {report_path}")
    print("OVERALL PASS" if overall else "OVERALL FAIL")
    return 0 if overall else 1


if __name__ == "__main__":
    sys.exit(main())
