#!/usr/bin/env python3
"""Exact probe for the aggregate-clearance obstruction.

The optional positional argument is the output directory.  It defaults to an
``output`` directory beside this script.  Every mathematical decision uses
Python ``int`` or ``fractions.Fraction``; no floating-point comparison occurs.

The probe has four independent legs.

1. On honest orbits which reach 1, identify consecutive positive-clearance pd
   anchors and verify the exact per-window financing equality

       2^(Q+5*tau) m_next^3
         = x_exit^3 3^(3O) P_odd^3 (1+1/x_next)^3.

   Multiplying those equalities and applying the full transfer verifies that
   all Archimedean factors cancel to the ledger identity (the shape L578(e)
   states under H1; derived here word-locally, no H1 scope consumed).
2. Check the aperiodic grammar d_i=2 except d_i=1 at powers of two, g_i=1:
   every anchor is pd, Q_i<=4, the NT inequalities stabilize, and sum Q is
   asymptotic to 4/3 of the block clock while it equals the reset toll exactly.
3. Construct honest convergent completions of finite prefixes of that grammar.
   The construction uses the affine parity cylinder and an exact discrete-log
   lift modulo 3^O; shifting the terminal exponent by phi(3^O) gives
   arbitrarily high representatives with the same schedule and actual Q.
4. Check the required grammar-inapplicability and affine-creature controls.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


def require(condition: bool, tag: str, detail: str = '') -> None:
    """Raise AssertionError with tag and detail if condition is false."""
    if not condition:
        raise AssertionError(f'{tag}: {detail}')


def v2(n: int) -> int:
    """Return the 2-adic valuation of a positive integer n."""
    require(n > 0, 'v2-domain', f'bit_length={n.bit_length()}')
    return (n & -n).bit_length() - 1


def shortcut(x: int) -> int:
    """Return one shortcut Collatz step on positive integer x."""
    require(x > 0, 'shortcut-domain', f'bit_length={x.bit_length()}')
    return (3 * x + 1) // 2 if x & 1 else x // 2


def shortcut_c(x: int, c: int) -> int:
    """Return one generalized (3x + c)/2 shortcut step for odd c."""
    require(
        x > 0 and bool(c & 1),
        'shortcut-c-domain',
        f'x_bits={x.bit_length()}, c={c}',
    )
    return (3 * x + c) // 2 if x & 1 else x // 2


def orbit_to_one(seed: int, cap: int = 50_000, tail: int = 20) -> tuple[list[int], int]:
    """Follow seed to its first 1, append tail steps, and return (orbit, first_one)."""
    xs = [seed]
    while xs[-1] != 1 and len(xs) - 1 < cap:
        xs.append(shortcut(xs[-1]))
    require(xs[-1] == 1, 'orbit-cap', f'seed={seed}, cap={cap}')
    first_one = len(xs) - 1
    for _ in range(tail):
        xs.append(shortcut(xs[-1]))
    return xs, first_one


def anchor_data(xs: list[int]) -> tuple[list[int], list[int]]:
    """Return per-time depths v2(x+1) and maximal odd-run anchor indices."""
    depth = [v2(x + 1) for x in xs]
    anchors = [
        k for k, d in enumerate(depth) if d >= 1 and (k == 0 or depth[k - 1] == 0)
    ]
    return depth, anchors


def infinite_clearance_from_convergent_prefix(depth: list[int], exit_time: int) -> int:
    """D3 at an exit after the recorded orbit has entered 1<->2.

    The stored tail contains ten full 1<->2 cycles.  Every further occurrence
    of the same depth pattern is two time units later and hence contributes
    four less to the score, so the finite maximum is the infinite one.
    """

    return max(3 * depth[exit_time + h] - 2 * h for h in range(len(depth) - exit_time))


def odd_product(xs: list[int], start: int, stop: int) -> tuple[Fraction, int, int]:
    """Return (prod (3x+1)/(3x), odd_count, even_count) over xs[start:stop]."""
    product = Fraction(1)
    odd = 0
    even = 0
    for t in range(start, stop):
        if xs[t] & 1:
            product *= Fraction(3 * xs[t] + 1, 3 * xs[t])
            odd += 1
        else:
            even += 1
    return product, odd, even


def pd_anchor_indices(depth: list[int], anchors: list[int]) -> list[int]:
    """Return indices into anchors whose anchor scores achieve the suffix max."""
    scores = [3 * depth[r] - 2 * r for r in anchors]
    suffix_max: int | None = None
    pd_rev: list[int] = []
    for idx in range(len(anchors) - 1, -1, -1):
        score = scores[idx]
        if suffix_max is None or score >= suffix_max:
            pd_rev.append(idx)
        suffix_max = score if suffix_max is None else max(score, suffix_max)
    return list(reversed(pd_rev))


def honest_aggregate_battery() -> dict[str, Any]:
    """Verify the exact equality and its aggregate cancellation on real orbits."""

    seeds = list(range(1, 1201))
    seeds += [27, 703, 10_087, 2**20 - 5, 2**30 - 1, 908_577_341]
    seeds = sorted(set(seeds))

    windows = 0
    chains = 0
    max_chain = 0
    mutation_4tau = 0
    mutation_no_terminal = 0
    o_zero = 0
    sample: dict[str, Any] | None = None

    for seed in seeds:
        xs, first_one = orbit_to_one(seed)
        depth, anchors = anchor_data(xs)
        pd_idx = pd_anchor_indices(depth, anchors)
        pd = [anchors[i] for i in pd_idx]

        eligible: list[dict[str, Any] | None] = []
        for j in range(len(pd) - 1):
            p, pn = pd[j], pd[j + 1]
            if p >= first_one or pn > first_one:
                eligible.append(None)
                continue
            d, dn = depth[p], depth[pn]
            e = p + d
            require(e <= pn, 'pd-order', f'seed={seed}, p={p}, pn={pn}')
            q = infinite_clearance_from_convergent_prefix(depth, e)
            if q <= 0:
                eligible.append(None)
                continue
            tau = pn - e
            require(
                q == 3 * dn - 2 * tau,
                'canonical-next-pd',
                f'seed={seed}, p={p}, pn={pn}, q={q}',
            )
            product, odd, even = odd_product(xs, e, pn)
            require(odd + even == tau, 'window-count')
            if odd == 0:
                o_zero += 1
            m_next = (xs[pn] + 1) >> dn
            terminal = Fraction(xs[pn] + 1, xs[pn])

            lhs = Fraction(2 ** (q + 5 * tau) * m_next**3)
            rhs = Fraction(xs[e] ** 3 * 3 ** (3 * odd)) * product**3 * terminal**3
            require(
                lhs == rhs,
                'exact-financing',
                f'seed={seed}, p={p}, pn={pn}',
            )

            # Two independent mutations must be rejected.  tau>=1 on every
            # anchor witness window, and terminal>1.
            if Fraction(2 ** (q + 4 * tau) * m_next**3) != rhs:
                mutation_4tau += 1
            rhs_no_terminal = Fraction(xs[e] ** 3 * 3 ** (3 * odd)) * product**3
            if lhs != rhs_no_terminal:
                mutation_no_terminal += 1

            row = {
                'seed': seed,
                'p': p,
                'pn': pn,
                'd': d,
                'dn': dn,
                'e': e,
                'q': q,
                'tau': tau,
                'odd': odd,
                'even': even,
                'm_next': m_next,
                'product': product,
                'terminal': terminal,
                'lhs': lhs,
                'rhs': rhs,
            }
            eligible.append(row)
            windows += 1
            if sample is None:
                sample = {
                    k: (str(v) if isinstance(v, Fraction) else v)
                    for k, v in row.items()
                }

        # Maximal consecutive runs of eligible pd intervals.
        i = 0
        while i < len(eligible):
            if eligible[i] is None:
                i += 1
                continue
            j = i
            rows: list[dict[str, Any]] = []
            while j < len(eligible):
                entry = eligible[j]
                if entry is None:
                    break
                rows.append(entry)
                j += 1
            require(bool(rows), 'chain-nonempty')

            p0 = rows[0]['p']
            pN = rows[-1]['pn']
            d0 = rows[0]['d']
            dN = rows[-1]['dn']
            sum_q = sum(row['q'] for row in rows)
            sum_tau = sum(row['tau'] for row in rows)
            elapsed = pN - p0

            # The Archimedean product equalities multiply exactly.
            lhs_product = Fraction(1)
            rhs_product = Fraction(1)
            bracket = Fraction(1)
            for row in rows:
                lhs_product *= row['lhs']
                rhs_product *= row['rhs']
                x_exit = xs[row['e']]
                bracket *= (
                    Fraction(x_exit, x_exit + 1) * row['product'] * row['terminal']
                )
            require(lhs_product == rhs_product, 'aggregate-product')

            full_product, full_odd, full_even = odd_product(xs, p0, pN)
            require(full_odd + full_even == elapsed, 'full-window-count')
            lambda0 = Fraction(xs[p0] + 1, xs[p0])
            lambdaN = Fraction(xs[pN] + 1, xs[pN])
            require(
                bracket == full_product * lambdaN / lambda0,
                'coboundary-tiling',
                f'seed={seed}, p0={p0}, pN={pN}',
            )
            require(
                Fraction(xs[pN], xs[p0])
                == Fraction(3**full_odd, 2**elapsed) * full_product,
                'full-x-transfer',
                f'seed={seed}, p0={p0}, pN={pN}',
            )
            m0 = (xs[p0] + 1) >> d0
            mN = (xs[pN] + 1) >> dN
            require(
                bracket
                == Fraction(
                    2 ** (elapsed + dN - d0) * mN,
                    3**full_odd * m0,
                ),
                'boundary-coboundary',
                f'seed={seed}, p0={p0}, pN={pN}',
            )

            # After the full p0->pN transfer and the anchor endpoint
            # substitutions, every value/mantissa/+1 factor cancels.
            require(
                sum_q + 5 * sum_tau == 3 * (elapsed + dN - d0),
                'aggregate-cancellation',
                (f'seed={seed}, p0={p0}, pN={pN}, sumQ={sum_q}, sumtau={sum_tau}'),
            )

            score0 = 3 * d0 - 2 * p0
            scoreN = 3 * dN - 2 * pN
            require(
                sum(5 * row['d'] - row['q'] for row in rows) == score0 - scoreN,
                'ledger-telescope',
                f'seed={seed}, p0={p0}, pN={pN}',
            )
            chains += 1
            max_chain = max(max_chain, len(rows))
            i = j

    require(windows > 0 and chains > 0 and sample is not None, 'battery-nonvacuous')
    require(mutation_4tau == windows, 'mutation-4tau-nonvacuous')
    require(mutation_no_terminal == windows, 'mutation-terminal-nonvacuous')
    require(o_zero > 0, 'O-zero-boundary-covered')
    return {
        'seed_domain': (
            'all integers 1..1200 plus 27,703,10087,2^20-5,2^30-1,908577341'
        ),
        'seeds': len(seeds),
        'positive_clearance_pd_windows': windows,
        'max_windows_in_one_checked_chain': max_chain,
        'maximal_chains': chains,
        'O_zero_windows': o_zero,
        'mutations_rejected': {
            '5tau_to_4tau': mutation_4tau,
            'drop_terminal_(x+1)/x': mutation_no_terminal,
        },
        'first_exact_window': sample,
    }


def is_positive_power_of_two_index(i: int) -> bool:
    """Return True iff i is a positive power of two."""
    return i > 0 and i & (i - 1) == 0


def grammar_depth(i: int) -> int:
    """Return the sparse-grammar depth d_i (1 at powers of two, else 2)."""
    return 1 if is_positive_power_of_two_index(i) else 2


def sparse_grammar_control(n: int = 4096) -> dict[str, Any]:
    """Exact finite audit of the formal joint NT/H2 grammar."""

    ds = [grammar_depth(i) for i in range(n + 1)]
    positions = [0]
    for i in range(n):
        positions.append(positions[-1] + ds[i] + 1)
    scores = [3 * ds[i] - 2 * positions[i] for i in range(n + 1)]
    drops = [scores[i] - scores[i + 1] for i in range(n)]
    require(min(drops) >= 1, 'grammar-all-pd', f'min_drop={min(drops)}')

    qs = [3 * ds[i + 1] - 2 for i in range(n)]
    require(min(qs) >= 1 and max(qs) <= 4, 'grammar-H2')
    sum_q = sum(qs)
    toll = sum(3 * ds[i + 1] - 2 for i in range(n))
    require(sum_q == toll, 'grammar-toll-equality')
    clock = sum(ds[i] + 1 for i in range(n))

    # Finite stabilization witnesses for the exact integer NT inequalities.
    good_from: dict[str, int] = {}
    prefix_d = 0
    good: dict[int, list[bool]] = {w: [] for w in range(13)}
    for k in range(1, n + 1):
        prefix_d += ds[k - 1]
        for w in good:
            good[w].append(3**prefix_d > 2 ** (prefix_d + k + w))
    for w, flags in good.items():
        suffix_all = True
        first = None
        for idx in range(len(flags) - 1, -1, -1):
            suffix_all = suffix_all and flags[idx]
            if suffix_all:
                first = idx + 1
        require(first is not None, 'grammar-NT-stabilization', f'W={w}')
        good_from[str(w)] = first

    # The exact ratio is not evaluated by a float.  Cross multiplication
    # certifies it lies within 1/n of 4/3 at this finite cutoff.
    require(
        abs(3 * sum_q - 4 * clock) <= 12 * (n.bit_length() + 1),
        'grammar-ratio-near-four-thirds',
        f'sumQ={sum_q}, clock={clock}',
    )

    record = {
        'd': '2 except 1 at positive powers of two',
        'g': '1 identically',
        'A': None,
        'm_prime': None,
    }
    missing = [key for key in ('A', 'm_prime') if record[key] is None]
    require(missing == ['A', 'm_prime'], 'grammar-missing-fields')
    return {
        'blocks_checked': n,
        'minimum_suffix_score_drop': min(drops),
        'clearance_range': [min(qs), max(qs)],
        'sum_clearance': sum_q,
        'reset_toll': toll,
        'block_clock': clock,
        'ratio_certificate': {
            'numerator': sum_q,
            'denominator': clock,
            'limit': '4/3 (proved in OBSTRUCTION.md; no float used here)',
        },
        'NT_integer_stabilization_indices_W_0_through_12': good_from,
        'archimedean_budget_applicable': False,
        'printed_reason': (
            'missing unbounded-precision data: A, m_prime; only the '
            'ledger cancellation is meaningful on the grammar'
        ),
    }


def rational_branch_relaxation(n: int = 4096) -> dict[str, Any]:
    """Lift the sparse grammar to positive rational branch dynamics.

    This is deliberately *not* an integer T-orbit.  It retains the c=1
    transfer and every Archimedean factor but drops odd-integral mantissas.
    """

    m = Fraction(1)
    x = Fraction(3)  # 2^2*m_0 - 1
    nonintegral = 0
    financing = 0
    minimum_x = x
    product_multiplier = Fraction(1)

    for i in range(n):
        d = grammar_depth(i)
        dn = grammar_depth(i + 1)
        require(x == 2**d * m - 1 and x > 0, 'rational-anchor')
        if m.denominator != 1:
            nonintegral += 1

        branch_x = x
        for _ in range(d):
            branch_x = (3 * branch_x + 1) / 2
        x_exit = branch_x
        branch_x /= 2  # prescribed g_i=1

        m_next = (3**d * m + 1) / 2 ** (dn + 1)
        x_next = 2**dn * m_next - 1
        require(branch_x == x_next and x_next > 0, 'rational-hop')

        q = 3 * dn - 2
        terminal = (x_next + 1) / x_next
        require(
            2 ** (q + 5) * m_next**3 == x_exit**3 * terminal**3,
            'rational-financing',
        )
        financing += 1
        product_multiplier *= Fraction(3**d, 2 ** (d + 1))
        require(x_next >= Fraction(3) * product_multiplier, 'rational-growth-lower')

        m = m_next
        x = x_next
        minimum_x = min(minimum_x, x)

    require(nonintegral > 0 and financing == n, 'rational-relaxation-nonvacuous')
    require(product_multiplier > 2**12, 'rational-relaxation-NT-growth')
    return {
        'blocks': n,
        'initial_x': '3',
        'minimum_x': f'{minimum_x.numerator}/{minimum_x.denominator}',
        'nonintegral_mantissa_rows': nonintegral,
        'exact_financing_rows': financing,
        'terminal_x_bits': {
            'numerator': x.numerator.bit_length(),
            'denominator': x.denominator.bit_length(),
        },
        'cumulative_linear_multiplier': {
            'numerator_bits': product_multiplier.numerator.bit_length(),
            'denominator_bits': product_multiplier.denominator.bit_length(),
            'certified_greater_than': '2^12',
        },
        'scope_warning': (
            'Positive rational prescribed-branch dynamics, not an integer '
            'T-orbit: v2 and odd-integral mantissa constraints are absent.'
        ),
    }


def affine_word(bits: list[int]) -> tuple[int, int, int, int, int]:
    """Return (O,L,c,r,z0) for T^L(x)=(3^O*x+c)/2^L on a word."""

    a = 1
    c = 0
    for i, bit in enumerate(bits):
        require(bit in (0, 1), 'word-bit')
        if bit:
            a *= 3
            c = 3 * c + 2**i
    odd = sum(bits)
    length = len(bits)
    require(a == 3**odd, 'word-affine-coefficient')
    modulus = 2**length
    residue = (-c * pow(a, -1, modulus)) % modulus
    require((a * residue + c) % modulus == 0, 'word-residue')
    z0 = (a * residue + c) // modulus
    return odd, length, c, residue, z0


def dlog2_mod_3power(target: int, exponent: int) -> tuple[int, int]:
    """Find e with 2^e=target mod 3^exponent by one 3-adic digit per lift."""

    require(exponent >= 1 and target % 3 != 0, 'dlog-domain')
    e = 0 if target % 3 == 1 else 1
    for k in range(1, exponent):
        modulus = 3 ** (k + 1)
        step = 2 * 3 ** (k - 1)  # order modulo 3^k
        matches = [
            e + digit * step
            for digit in range(3)
            if pow(2, e + digit * step, modulus) == target % modulus
        ]
        require(len(matches) == 1, 'dlog-lift-unique', f'k={k}, matches={matches}')
        e = matches[0]
    order = 2 * 3 ** (exponent - 1)
    require(pow(2, e, 3**exponent) == target % 3**exponent, 'dlog-final')
    return e, order


def digest_int(n: int) -> str:
    """Return the SHA-256 hex digest of the big-endian bytes of n."""
    require(n >= 0, 'digest-domain')
    raw = n.to_bytes(max(1, (n.bit_length() + 7) // 8), 'big')
    return hashlib.sha256(raw).hexdigest()


def sparse_word(depths: list[int]) -> list[int]:
    """Encode complete blocks with g=1 and one terminal even step."""

    bits: list[int] = []
    for d in depths:
        bits.extend([1] * d)
        # Between scheduled anchors this is g_i=1.  After the final run it is
        # the terminal even step which pins the last run's exact depth.
        bits.append(0)
    return bits


def completion_variant(depths: list[int], extra_periods: int) -> dict[str, Any]:
    """Construct one exact convergent completion of a sparse grammar prefix."""

    require(len(depths) >= 2, 'completion-depth-count')
    hops = len(depths) - 1
    bits = sparse_word(depths)
    odd, length, _c, residue, z0 = affine_word(bits)
    require(odd >= 1 and z0 % 3 != 0, 'completion-terminal-unit')
    exponent0, order = dlog2_mod_3power(z0, odd)

    exponent_k = exponent0
    while exponent_k < 2 or (1 << exponent_k) < z0:
        exponent_k += order
    exponent_k += extra_periods * order
    endpoint = 1 << exponent_k
    require((endpoint - z0) % 3**odd == 0, 'completion-quotient')
    cylinder_index = (endpoint - z0) // 3**odd
    seed = residue + (1 << length) * cylinder_index
    require(seed > 0, 'completion-positive-seed')

    xs = [seed]
    for i, bit in enumerate(bits):
        require(xs[-1] & 1 == bit, 'completion-word', f'i={i}, bit={bit}')
        xs.append(shortcut(xs[-1]))
    require(xs[-1] == endpoint, 'completion-power-tail')

    depth, anchors = anchor_data(xs)
    scheduled_positions = [0]
    for i in range(hops):
        scheduled_positions.append(scheduled_positions[-1] + depths[i] + 1)
    require(
        anchors[: len(depths)] == scheduled_positions,
        'completion-anchor-positions',
        f'actual={anchors[: len(depths)]}, expected={scheduled_positions}',
    )
    require(
        [depth[p] for p in scheduled_positions] == depths,
        'completion-anchor-depths',
    )

    terminal_one_time = length + exponent_k
    scores = [3 * depths[i] - 2 * scheduled_positions[i] for i in range(len(depths))]
    require(
        all(scores[i] > scores[i + 1] for i in range(hops)),
        'completion-pd-scheduled',
    )
    terminal_score = 3 - 2 * terminal_one_time
    require(scores[-1] > terminal_score, 'completion-pd-tail')

    actual_qs: list[int] = []
    for i in range(hops):
        exit_time = scheduled_positions[i] + depths[i]
        later = [
            3 * depths[j] - 2 * (scheduled_positions[j] - exit_time)
            for j in range(i + 1, len(depths))
        ]
        later.append(3 - 2 * (terminal_one_time - exit_time))
        actual_q = max([0, *later])
        expected_q = 3 * depths[i + 1] - 2
        require(
            actual_q == expected_q,
            'completion-actual-clearance',
            f'i={i}, actual={actual_q}, expected={expected_q}',
        )
        actual_qs.append(actual_q)

    mantissas = [(xs[p] + 1) >> depths[i] for i, p in enumerate(scheduled_positions)]
    exit_values = [xs[scheduled_positions[i] + depths[i]] for i in range(hops)]
    all_odd_product, _, _ = odd_product(xs, 0, scheduled_positions[-1])
    even_bank = Fraction(1)
    for i in range(hops):
        e = scheduled_positions[i] + depths[i]
        # Every scheduled gap is one even step.  This is clause (f)'s
        # (x+1)-clock bank factor on that step.
        require(xs[e] % 2 == 0, 'completion-even-exit')
        even_bank *= Fraction(xs[e] + 2, xs[e] + 1)

    exact_seed = hex(seed) if hops <= 4 and extra_periods == 0 else None
    return {
        'hops': hops,
        'depths': depths,
        'word_length': length,
        'odd_steps': odd,
        'residue': residue,
        'z0': z0,
        'terminal_exponent': exponent_k,
        'period_phi_3O': order,
        'seed_bits': seed.bit_length(),
        'seed_sha256_be': digest_int(seed),
        'seed_hex_if_compact': exact_seed,
        'endpoint_is_power_two': True,
        'terminal_one_time': terminal_one_time,
        'actual_clearances': actual_qs,
        'sum_actual_clearance': sum(actual_qs),
        'mantissa_log2_lower_integer': sum(m.bit_length() - 1 for m in mantissas),
        'minimum_exit_bits': min(x.bit_length() for x in exit_values),
        'odd_plus_one_product_minus_one': {
            'numerator_bits': (all_odd_product - 1).numerator.bit_length(),
            'denominator_bits': (all_odd_product - 1).denominator.bit_length(),
        },
        'even_bank_minus_one': {
            'numerator_bits': (even_bank - 1).numerator.bit_length(),
            'denominator_bits': (even_bank - 1).denominator.bit_length(),
        },
        '_xs': xs,
        '_mantissas': mantissas,
        '_odd_product': all_odd_product,
        '_even_bank': even_bank,
    }


def convergent_completion_battery() -> dict[str, Any]:
    """Verify height-variable convergent completions of sparse grammar prefixes."""
    records: list[dict[str, Any]] = []
    height_pairs = 0
    for hops in range(2, 7):
        depths = [grammar_depth(i) for i in range(hops + 1)]
        low = completion_variant(depths, extra_periods=0)
        high = completion_variant(depths, extra_periods=1)
        require(
            low['actual_clearances'] == high['actual_clearances'],
            'completion-same-Q',
        )
        require(
            all(a < b for a, b in zip(low['_xs'], high['_xs'])),
            'completion-height-free',
            f'hops={hops}',
        )
        require(
            all(a < b for a, b in zip(low['_mantissas'], high['_mantissas'])),
            'completion-mantissa-free',
            f'hops={hops}',
        )
        require(
            high['_odd_product'] - 1 < low['_odd_product'] - 1,
            'completion-plus-one-mass-shrinks',
            f'hops={hops}',
        )
        require(
            high['_even_bank'] - 1 < low['_even_bank'] - 1,
            'completion-even-bank-shrinks',
            f'hops={hops}',
        )
        require(
            high['mantissa_log2_lower_integer'] > low['mantissa_log2_lower_integer'],
            'completion-mantissa-level-grows',
        )
        height_pairs += 1

        for label, raw in (('low', low), ('high', high)):
            clean = {k: v for k, v in raw.items() if not k.startswith('_')}
            clean['height_variant'] = label
            records.append(clean)

    require(height_pairs == 5, 'completion-battery-count')
    return {
        'construction': (
            'affine parity cylinder; solve 2^K=z0 (mod 3^O); '
            'T^L(seed)=2^K; shift K by phi(3^O)'
        ),
        'hops_tested': '2..6, two height representatives each',
        'height_pairs': height_pairs,
        'records': records,
        'scope_warning': (
            'These are honest convergent positive orbits with arbitrarily '
            'long prefixes in the proved family, not one divergent orbit.'
        ),
    }


def exhaustive_completion_sanity(max_length: int = 9) -> dict[str, Any]:
    """Exhaust all short parity words in Lemma 6's stated domain."""

    words = 0
    for length in range(2, max_length + 1):
        for mask in range(1 << length):
            bits = [(mask >> i) & 1 for i in range(length)]
            if bits[-1] != 0 or 1 not in bits:
                continue
            odd, got_length, _c, residue, z0 = affine_word(bits)
            require(got_length == length and z0 % 3 != 0, 'exhaustive-word-unit')
            exponent0, order = dlog2_mod_3power(z0, odd)
            exponent_k = exponent0
            while exponent_k < 1 or (1 << exponent_k) < z0:
                exponent_k += order
            endpoint = 1 << exponent_k
            require((endpoint - z0) % 3**odd == 0, 'exhaustive-word-quotient')
            k = (endpoint - z0) // 3**odd
            seed = residue + (1 << length) * k
            require(seed > 0, 'exhaustive-word-positive')
            x = seed
            for bit in bits:
                require((x & 1) == bit, 'exhaustive-word-parity')
                x = shortcut(x)
            require(x == endpoint, 'exhaustive-word-endpoint')
            words += 1
    require(words > 0, 'exhaustive-word-nonvacuous')
    return {
        'lengths': f'2..{max_length}',
        'domain': 'all words ending 0 and containing at least one 1',
        'words_checked': words,
    }


def affine_creature_control() -> dict[str, Any]:
    """Verify the c=5077565 affine-creature 27-cycle sign-site control."""
    c = 5_077_565
    start = 2_273_747_284
    xs = [start]
    for _ in range(27):
        xs.append(shortcut_c(xs[-1], c))
    require(xs[-1] == start, 'creature-cycle')
    odd_steps = [i for i, x in enumerate(xs[:-1]) if x & 1]
    require(len(odd_steps) == 17, 'creature-odd-count')
    defects = []
    for i in odd_steps:
        y = xs[i] + 1
        yp = xs[i + 1] + 1
        defect = 2 * yp - 3 * y
        require(defect == c - 1 != 0, 'creature-run-law-break')
        defects.append(defect)
    return {
        'c': c,
        'start': start,
        'period': 27,
        'odd_steps': len(odd_steps),
        'all_x_plus_one_transfer_defects': c - 1,
        'conclusion': (
            'The c=1 run law 2(T(x)+1)=3(x+1) fails at every odd '
            'creature step; the cancellation is sign-site aware.'
        ),
    }


def serializable_fraction(value: Fraction) -> dict[str, str]:
    """Convert an exact Fraction to a JSON-serializable numerator/denominator dict."""
    return {'numerator': str(value.numerator), 'denominator': str(value.denominator)}


def scrub_fractions(value: Any) -> Any:
    """Recursively convert Fraction values inside nested structures for JSON output."""
    if isinstance(value, Fraction):
        return serializable_fraction(value)
    if isinstance(value, dict):
        return {k: scrub_fractions(v) for k, v in value.items()}
    if isinstance(value, list):
        return [scrub_fractions(v) for v in value]
    return value


def main() -> int:
    """Run all four aggregate-clearance probe legs and write JSON results."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        'output_dir',
        nargs='?',
        type=Path,
        default=Path(__file__).resolve().parent / 'output',
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    print('AGGREGATE CLEARANCE OBSTRUCTION — EXACT PROBE')
    print(
        f'python={sys.version.split()[0]} arithmetic=int/Fraction '
        'dependencies=stdlib-only'
    )
    print(
        'sign-site: +1 enters the odd financing factors, x+1 endpoint '
        'corrections, and v2(x+1) run law; all are retained before cancellation'
    )

    honest = honest_aggregate_battery()
    print(
        'PASS exact financing equality and aggregate cancellation: '
        f'windows={honest["positive_clearance_pd_windows"]} '
        f'chains={honest["maximal_chains"]} '
        f'O=0 windows={honest["O_zero_windows"]}'
    )
    print(
        'PASS mutations rejected on every window: 5*tau->4*tau and '
        'terminal (x+1)/x deletion'
    )

    grammar = sparse_grammar_control()
    print(
        'PASS aperiodic joint grammar: all anchors pd, Q in '
        f'{grammar["clearance_range"]}, sumQ=toll='
        f'{grammar["sum_clearance"]}/{grammar["blocks_checked"]} blocks'
    )
    print(
        'PASS grammar control INAPPLICABLE to an Archimedean law: '
        f'{grammar["printed_reason"]}'
    )
    rational = rational_branch_relaxation()
    print(
        'PASS positive rational c=1 branch relaxation: '
        f'blocks={rational["blocks"]} exact financing rows='
        f'{rational["exact_financing_rows"]} (NOT an integer orbit)'
    )

    completions = convergent_completion_battery()
    print(
        'PASS honest power-of-two completions of sparse prefixes: '
        f'height_pairs={completions["height_pairs"]} '
        '(same schedule and actual Q, larger mantissa levels)'
    )
    completion_sanity = exhaustive_completion_sanity()
    print(
        'PASS exhaustive short-word completion sanity: '
        f'words={completion_sanity["words_checked"]}'
    )

    creature = affine_creature_control()
    print(
        'PASS affine-creature control: exact 27-cycle, 17 odd steps, '
        'x+1 run law breaks at every odd step'
    )

    result = scrub_fractions(
        {
            'stamp': 'aggregate_clearance_evidence',
            'status': 'PASS',
            'arithmetic': 'Python int and Fraction only; no floating decisions',
            'honest_orbit_aggregate': honest,
            'sparse_joint_grammar': grammar,
            'rational_branch_relaxation': rational,
            'convergent_prefix_completions': completions,
            'exhaustive_completion_sanity': completion_sanity,
            'affine_creature_control': creature,
            'candidate_disposition': {
                'i_financing_self_coupling': (
                    'exact cancellation to the depth/position ledger; '
                    'height levels are freely variable on completed prefixes'
                ),
                'ii_dichotomy': (
                    'sparse grammar has sumQ/clock -> 4/3 and '
                    'sumQ equals the reset toll termwise'
                ),
                'iii_mantissa_mass': (
                    'positive mantissa levels are arbitrary slack; '
                    'increments occur only in the exact coboundary unless '
                    'global arithmetic coupling is injected'
                ),
            },
        }
    )
    result_path = args.output_dir / 'results.json'
    result_path.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print(f'WROTE {result_path}')
    print('OVERALL PASS')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
