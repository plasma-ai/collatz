#!/usr/bin/env python3
"""Weakest-joint probe for the clearance_rate_path map: the reduction-to-price-board seam.

Domain
------
Every positive seed in [1, 5000), plus the engineered long odd-run seed
2**60 - 1.  Each shortcut-T orbit is followed exactly to its first 1.  The
subsequent 1,2 cycle cannot improve the future score at that first 1, so the
finite suffix computes D3 exactly.

What is checked
---------------
* the closed anchor formula for Q and an actual attaining later anchor;
* the pd-anchor cap Q <= 5d and the block minimum ceil(Q/5);
* B's exact witness accounting Q = 3D - 2*tau, witness pd status, and
  D = (Q + 2*tau)/3 > 2*tau/3;
* the canonical-witness fact (the attainer is the next pd anchor), the
  suffix-score drop ledger, and its mantissa/record-margin pinch;
* the exact T-window product identity;
* A2 in its exact-integer exponentiated form

      2**(Q+5*tau) B**3
          <= 8*x_e**3 * 3**(3*tau) * A**3,

  where A=prod(3*x+1), B=prod(3*x) over odd steps in [e,e+tau).
* the sharpened divergent-tail form whenever every odd window value is
  at least 6:

      2**(Q+5*tau) * 6**(3*tau)
          <= 8*x_e**3 * 19**(3*tau).

* the composed bank/record ledger over multi-pd windows (chains of up to
  six consecutive pd anchors): the exact increment ledger
  S_a - S_b - 3(M_b - M_a) = c*A + 5E - 3*eps in cross-multiplied integer
  form; the strict clock bound's conclusion
  2^(S_a - S_b) * m_a^3 * 3^(3L) > 2^(5L); the pd-indexed score-telescope
  substitution sum(5*delta_n - Q_n) = S_a - S_b, exact on chains whose
  every interval has POSITIVE clearance and counted (never hidden) on the
  zero-clearance boundary where it fails; and the summation-by-parts
  identity for bank LEVELS (the only legal endpoint substitution) in
  multiplicative integer form.

The probe cannot test H1 or divergence.  It checks only the finite,
per-block accounting used by the eventually-always implication.

Mutation controls
-----------------
The run is red unless it detects all of:
* replacing every sign-site factor 3*x+1 by 3*x-1 in the exact
  window identity;
* deleting the endpoint factor 2 from L521(e)'s exact integer
  inequality (the immediate source of A2);
* adding one to B's exact Q accounting;
* replacing the route's divisor 5 by 4 in the pd-block minimum;
* dropping the +1 from every hop carry in the increment ledger.

Standard library only, exact integers only, deterministic.  A positional output
path is accepted and defaults to ``results.json`` beside this script.
Exit 0 iff every base check passes and every mutation is detected.
"""

from __future__ import annotations

import argparse
import json
import platform
from pathlib import Path
from typing import Any

STEP_CAP = 100_000
SEEDS = [*range(1, 5000), 2**60 - 1]


def v2(n: int) -> int:
    """Return the 2-adic valuation of a positive integer n."""
    if n <= 0:
        raise AssertionError(f'v2 expects a positive integer, got {n}')
    return (n & -n).bit_length() - 1


def shortcut_t(n: int) -> int:
    """Return one shortcut Collatz step on integer n."""
    return (3 * n + 1) // 2 if n & 1 else n // 2


def orbit_to_one(seed: int) -> list[int]:
    """Follow the shortcut Collatz orbit from seed until it first reaches 1."""
    xs = [seed]
    while xs[-1] != 1:
        if len(xs) > STEP_CAP:
            raise RuntimeError(
                f'seed {seed} did not reach 1 within {STEP_CAP} exact steps'
            )
        xs.append(shortcut_t(xs[-1]))
    return xs


def ceil_div(a: int, b: int) -> int:
    """Return ceil(a / b) using exact integer division."""
    return -(-a // b)


def run_probe() -> dict[str, Any]:
    """Run all exact clearance-rate checks and mutation controls across SEEDS."""
    failures = {
        'closed_Q': 0,
        'pd_anchor_cap': 0,
        'pd_block_minimum': 0,
        'attainer_is_pd': 0,
        'attainer_is_next_pd_anchor': 0,
        'pd_score_drop_ledger': 0,
        'mantissa_record_margin_pinch': 0,
        'B_witness_accounting': 0,
        'B_two_thirds': 0,
        'window_identity': 0,
        'L521e_integer_inequality': 0,
        'A2_integer_inequality': 0,
        'A3_tail_floor_six': 0,
        'ledger_exact_increment': 0,
        'ledger_strict_clock': 0,
        'ledger_pd_substitution': 0,
        'ledger_summation_by_parts': 0,
    }
    mutation_hits = {
        'sign_site_plus_to_minus': 0,
        'A2_endpoint_factor_two_deleted': 0,
        'B_margin_plus_one': 0,
        'pd_divisor_five_to_four': 0,
        'ledger_carry_dropped': 0,
    }
    work = {
        'seeds': 0,
        'times': 0,
        'anchors': 0,
        'complete_blocks': 0,
        'pd_anchors': 0,
        'positive_Q_witnesses': 0,
        'A2_windows': 0,
        'tail_floor_six_windows': 0,
        'long_seed_steps': 0,
        'max_orbit_value_bits': 0,
        'multi_pd_windows': 0,
        'multi_pd_all_positive': 0,
        'ledger_zero_clearance_boundary': 0,
    }

    for seed in SEEDS:
        xs = orbit_to_one(seed)
        if seed == 2**60 - 1:
            work['long_seed_steps'] = len(xs) - 1
        work['seeds'] += 1
        work['times'] += len(xs)
        work['max_orbit_value_bits'] = max(
            work['max_orbit_value_bits'], max(xs).bit_length()
        )

        n = len(xs)
        dep = [v2(x + 1) for x in xs]
        score = [3 * dep[k] - 2 * k for k in range(n)]

        # D3 and pd directly from the defining future maximum.
        d3 = [0] * n
        best: int | None = None
        for k in range(n - 1, -1, -1):
            best = score[k] if best is None else max(best, score[k])
            d3[k] = best + 2 * k
        pd = [d3[k] == 3 * dep[k] for k in range(n)]

        anchors = [k for k in range(n) if dep[k] >= 1 and (k == 0 or dep[k - 1] == 0)]
        work['anchors'] += len(anchors)

        # Suffix maximum absolute anchor score, with an actual argmax.
        suffix_score = [0] * len(anchors)
        suffix_arg = [0] * len(anchors)
        running_score: int | None = None
        running_arg: int | None = None
        for h in range(len(anchors) - 1, -1, -1):
            r = anchors[h]
            if running_score is None or score[r] >= running_score:
                running_score, running_arg = score[r], r
            suffix_score[h] = running_score
            suffix_arg[h] = running_arg

        # Prefix products/counts let every witness window be checked without
        # floating point or repeated interval scans.
        pref_A = [1]
        pref_A_minus = [1]
        pref_B = [1]
        pref_O = [0]
        for k, x in enumerate(xs):
            if k == n - 1:  # no outgoing step at the truncated endpoint
                pref_A.append(pref_A[-1])
                pref_A_minus.append(pref_A_minus[-1])
                pref_B.append(pref_B[-1])
                pref_O.append(pref_O[-1])
            elif x & 1:
                pref_A.append(pref_A[-1] * (3 * x + 1))
                pref_A_minus.append(pref_A_minus[-1] * (3 * x - 1))
                pref_B.append(pref_B[-1] * (3 * x))
                pref_O.append(pref_O[-1] + 1)
            else:
                pref_A.append(pref_A[-1])
                pref_A_minus.append(pref_A_minus[-1])
                pref_B.append(pref_B[-1])
                pref_O.append(pref_O[-1])

        for h, r in enumerate(anchors):
            d = dep[r]
            e = r + d
            if e >= n:
                continue
            work['complete_blocks'] += 1

            if h + 1 < len(anchors):
                future_abs = suffix_score[h + 1]
                q_closed = max(0, future_abs + 2 * e)
            else:
                q_closed = 0
            q = d3[e]
            if q != q_closed:
                failures['closed_Q'] += 1

            next_anchor = anchors[h + 1] if h + 1 < len(anchors) else n
            if pd[r]:
                work['pd_anchors'] += 1
                if q > 5 * d:
                    failures['pd_anchor_cap'] += 1
                block_pd_depths = [dep[k] for k in range(r, next_anchor) if pd[k]]
                expected_min = 0 if q == 0 else ceil_div(q, 5)
                if not block_pd_depths or min(block_pd_depths) != expected_min:
                    failures['pd_block_minimum'] += 1
                mutated_min = 0 if q == 0 else ceil_div(q, 4)
                if block_pd_depths and min(block_pd_depths) != mutated_min:
                    mutation_hits['pd_divisor_five_to_four'] += 1

            if q <= 0 or h + 1 >= len(anchors):
                continue

            rho = suffix_arg[h + 1]
            tau = rho - e
            D = dep[rho]
            work['positive_Q_witnesses'] += 1

            if not pd[rho]:
                failures['attainer_is_pd'] += 1
            if pd[r]:
                next_pd_anchor = next((a for a in anchors[h + 1 :] if pd[a]), None)
                if rho != next_pd_anchor:
                    failures['attainer_is_next_pd_anchor'] += 1
                if score[r] - score[rho] != 5 * d - q:
                    failures['pd_score_drop_ledger'] += 1
            if q != 3 * D - 2 * tau or q + 2 * tau != 3 * D:
                failures['B_witness_accounting'] += 1
            if 2 * tau > 3 * D:
                failures['B_two_thirds'] += 1
            if q != 3 * D - 2 * tau + 1:
                mutation_hits['B_margin_plus_one'] += 1

            # The witness window is [e,rho); rho is the endpoint.
            A = pref_A[rho] // pref_A[e]
            A_minus = pref_A_minus[rho] // pref_A_minus[e]
            B = pref_B[rho] // pref_B[e]
            odd_steps = pref_O[rho] - pref_O[e]
            if xs[rho] * (2**tau) * B != xs[e] * (3**odd_steps) * A:
                failures['window_identity'] += 1
            if xs[rho] * (2**tau) * B != xs[e] * (3**odd_steps) * A_minus:
                mutation_hits['sign_site_plus_to_minus'] += 1

            l521_lhs = (2 ** (D + tau)) * B
            l521_rhs = 2 * xs[e] * (3**odd_steps) * A
            if l521_lhs > l521_rhs:
                failures['L521e_integer_inequality'] += 1
            if l521_lhs > xs[e] * (3**odd_steps) * A:
                mutation_hits['A2_endpoint_factor_two_deleted'] += 1

            lhs = (2 ** (q + 5 * tau)) * (B**3)
            rhs = 8 * (xs[e] ** 3) * (3 ** (3 * tau)) * (A**3)
            if lhs > rhs:
                failures['A2_integer_inequality'] += 1
            work['A2_windows'] += 1

            odd_window_values = [xs[k] for k in range(e, rho) if xs[k] & 1]
            if all(x >= 6 for x in odd_window_values):
                work['tail_floor_six_windows'] += 1
                tail_lhs = (2 ** (q + 5 * tau)) * (6 ** (3 * tau))
                tail_rhs = 8 * (xs[e] ** 3) * (19 ** (3 * tau))
                if tail_lhs > tail_rhs:
                    failures['A3_tail_floor_six'] += 1
                if pd[r]:
                    score_drop = score[r] - score[rho]
                    m_source = (xs[r] + 1) >> d
                    pinch_lhs = (2 ** (5 * (d + tau) - score_drop)) * (6 ** (3 * tau))
                    pinch_rhs = 8 * (m_source**3) * (3 ** (3 * d)) * (19 ** (3 * tau))
                    if pinch_lhs > pinch_rhs:
                        failures['mantissa_record_margin_pinch'] += 1

        # --- the composed bank/record ledger over multi-pd windows ---
        # Chains of consecutive pd anchors p_0 < ... < p_N (2 <= N+1 <= 6
        # pd anchors), every exit inside the harvested orbit.  Per chain:
        # the exact increment ledger (A2a) in cross-multiplied integer
        # form, the strict clock bound's conclusion (A2c with M_b >= 0
        # folded in), the pd-indexed substitution (A2b) exactly on chains
        # whose every interval has positive clearance -- with the
        # zero-clearance boundary counted, never hidden -- and the
        # summation-by-parts identity (the bank-LEVELS repair) in
        # multiplicative integer form.
        pd_anchor_idx = [
            h
            for h, r in enumerate(anchors)
            if pd[r] and r + dep[r] < n and h + 1 < len(anchors)
        ]
        for ci in range(len(pd_anchor_idx)):
            for cj in range(ci + 1, min(ci + 6, len(pd_anchor_idx))):
                hs = pd_anchor_idx[ci : cj + 1]
                ps = [anchors[hh] for hh in hs]
                # chain members must be consecutive pd anchors: no other
                # pd anchor strictly between successive members
                consecutive = all(
                    not any(pd[anchors[k]] for k in range(hs[t] + 1, hs[t + 1]))
                    for t in range(len(hs) - 1)
                )
                if not consecutive:
                    continue
                a_idx, b_idx = ps[0], ps[-1]
                L = b_idx - a_idx
                m_a = (xs[a_idx] + 1) >> dep[a_idx]
                m_b = (xs[b_idx] + 1) >> dep[b_idx]
                # all-anchor hops inside [a_idx, b_idx)
                hop_anchors = [
                    *(r2 for r2 in anchors if a_idx <= r2 < b_idx),
                    b_idx,
                ]
                A_depth = 0
                prod_num = 1
                prod_den = 1
                ok_hops = True
                for t in range(len(hop_anchors) - 1):
                    aa, bb = hop_anchors[t], hop_anchors[t + 1]
                    dh = dep[aa]
                    mh = (xs[aa] + 1) >> dh
                    gh = bb - (aa + dh)
                    if gh < 1:
                        ok_hops = False
                        break
                    A_depth += dh
                    den_h = (3**dh) * mh
                    prod_num *= den_h + (2**gh) - 1
                    prod_den *= den_h
                if not ok_hops:
                    continue
                work['multi_pd_windows'] += 1
                ds_ab = score[a_idx] - score[b_idx]
                # (A2a) exact increment ledger, cross-multiplied
                lhs_a2a = (m_a**3) * (3 ** (3 * A_depth)) * (prod_num**3)
                rhs_a2a = (m_b**3) * (prod_den**3)
                if ds_ab >= 0:
                    lhs_a2a *= 2**ds_ab
                else:
                    rhs_a2a *= 2 ** (-ds_ab)
                if lhs_a2a != rhs_a2a * (2 ** (5 * L)):
                    failures['ledger_exact_increment'] += 1
                # mutation: dropping the +1 from every hop's carry
                # (num -> den + 2^g - 2) must break the identity
                prod_num_mut = 1
                for t in range(len(hop_anchors) - 1):
                    aa, bb = hop_anchors[t], hop_anchors[t + 1]
                    dh = dep[aa]
                    mh = (xs[aa] + 1) >> dh
                    gh = bb - (aa + dh)
                    prod_num_mut *= (3**dh) * mh + (2**gh) - 2
                lhs_mut = (m_a**3) * (3 ** (3 * A_depth)) * (prod_num_mut**3)
                rhs_mut = (m_b**3) * (prod_den**3)
                if ds_ab >= 0:
                    lhs_mut *= 2**ds_ab
                else:
                    rhs_mut *= 2 ** (-ds_ab)
                if lhs_mut != rhs_mut * (2 ** (5 * L)):
                    mutation_hits['ledger_carry_dropped'] += 1
                # (A2c) strict clock bound's conclusion:
                # S_a - S_b - 3(M_b - M_a) > c*L, weakened by M_b >= 0 to
                # 2^{S_a - S_b} * m_a^3 * 3^{3L} > 2^{5L}
                lhs_a2c = (m_a**3) * (3 ** (3 * L))
                rhs_a2c = 1
                if ds_ab >= 0:
                    lhs_a2c *= 2**ds_ab
                else:
                    rhs_a2c = 2 ** (-ds_ab)
                if lhs_a2c <= rhs_a2c * (2 ** (5 * L)):
                    failures['ledger_strict_clock'] += 1
                # (A2b) the pd-indexed substitution: exact iff every
                # intervening pd interval has positive clearance
                qs = []
                deltas = []
                for t in range(len(ps) - 1):
                    r_t = ps[t]
                    e_t = r_t + dep[r_t]
                    qs.append(d3[e_t])
                    deltas.append(dep[r_t])
                subst = sum(5 * deltas[t] - qs[t] for t in range(len(qs)))
                if all(qv > 0 for qv in qs):
                    work['multi_pd_all_positive'] += 1
                    if subst != ds_ab:
                        failures['ledger_pd_substitution'] += 1
                elif subst != ds_ab:
                    work['ledger_zero_clearance_boundary'] += 1
                # (A2-w) summation by parts on the pd-anchor bank levels,
                # multiplicative integer form:
                #   prod m_n * prod m_{n+1}^{n+1} == m_N^N * prod m_n^{n+1}
                ms = [(xs[p] + 1) >> dep[p] for p in ps]
                N_int = len(ms) - 1
                lhs_w = 1
                rhs_w = ms[-1] ** N_int
                for t in range(N_int):
                    lhs_w *= ms[t] * (ms[t + 1] ** (t + 1))
                    rhs_w *= ms[t] ** (t + 1)
                if lhs_w != rhs_w:
                    failures['ledger_summation_by_parts'] += 1

    checks = {name: count == 0 for name, count in failures.items()}
    checks['domain_exact'] = (
        work['seeds'] == 5000
        and work['times'] > 100_000
        and work['complete_blocks'] > 10_000
        and work['positive_Q_witnesses'] > 100
        and work['A2_windows'] == work['positive_Q_witnesses']
        and work['tail_floor_six_windows'] > 100
        and work['long_seed_steps'] > 500
        and work['multi_pd_windows'] > 1000
        and work['multi_pd_all_positive'] > 100
        and work['ledger_zero_clearance_boundary'] > 0
    )
    controls = {
        f'mutation_{name}_detected': count > 0 for name, count in mutation_hits.items()
    }
    all_pass = all(checks.values()) and all(controls.values())
    return {
        'arithmetic': 'Python arbitrary-precision integers only; no floats',
        'python': platform.python_version(),
        'domain': {
            'ordinary_seeds': '[1,5000)',
            'engineered_seed': '2**60 - 1',
            'step_cap': STEP_CAP,
        },
        'checks': checks,
        'mutation_controls': controls,
        'base_failure_counts': failures,
        'mutation_detection_counts': mutation_hits,
        'work': work,
        'all_pass': all_pass,
    }


def main() -> int:
    """Parse CLI arguments, run the clearance probe, and write JSON results."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        'output',
        nargs='?',
        type=Path,
        default=Path(__file__).parent / 'output' / 'results.json',
        help='JSON output path (default: beside this script)',
    )
    args = parser.parse_args()

    result = run_probe()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')

    for name, good in result['checks'].items():
        print(f'{"PASS" if good else "FAIL"}  {name}')
    for name, good in result['mutation_controls'].items():
        print(f'{"PASS" if good else "FAIL"}  {name}')
    print('work:', json.dumps(result['work'], sort_keys=True))
    print(f'wrote {args.output}')
    return 0 if result['all_pass'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
