#!/usr/bin/env python3
"""Independent exact probe for the event-stream run-cluster quotient.

The program uses only Python integer arithmetic.  It reconstructs the
cylinder carry, pin q_N, quotient h_N, event deficit k_N, pd-event windows,
and two cluster quotients without importing any corpus implementation.

Usage:
    python main.py [--output-dir DIR]

The output directory defaults to ``output`` beside this file.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from itertools import pairwise
from pathlib import Path
from typing import Any

GENUINE_SEEDS = (27, 703, 26623, 3397045351)


def v2(n: int) -> int:
    """2-adic valuation of a nonzero rational integer."""
    if n == 0:
        raise AssertionError('v2 expects a nonzero integer')
    n = abs(n)
    return (n & -n).bit_length() - 1


def shortcut(x: int) -> int:
    """Return one shortcut Collatz step on nonnegative integer x."""
    if x < 0:
        raise AssertionError(f'shortcut expects x >= 0, got {x}')
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit_to_cycle(seed: int, cap: int = 10_000_000) -> tuple[list[int], int, int]:
    """Return distinct states, cycle start, and period for a tested seed."""
    seen: dict[int, int] = {}
    xs: list[int] = []
    x = seed
    while x not in seen:
        if len(xs) >= cap:
            raise RuntimeError(f'cycle not found below cap for {seed}')
        seen[x] = len(xs)
        xs.append(x)
        x = shortcut(x)
    return xs, seen[x], len(xs) - seen[x]


def make_word(
    depths: Sequence[int], gaps: Sequence[int] | None = None
) -> tuple[list[int], list[int]]:
    """Encode odd-run depths and following even gaps as a parity prefix."""
    if gaps is None:
        gaps = [1] * len(depths)
    if len(gaps) != len(depths):
        raise AssertionError(f'gaps length {len(gaps)} != depths length {len(depths)}')
    bits: list[int] = []
    starts: list[int] = []
    for d, g in zip(depths, gaps):
        if not (d >= 1 and g >= 1):
            raise AssertionError(f'expected d >= 1 and g >= 1, got d={d}, g={g}')
        starts.append(len(bits))
        bits.extend([1] * d)
        bits.extend([0] * g)
    return bits, starts


def carry_arrays(bits: Sequence[int]) -> tuple[list[int], list[int]]:
    """C_N and O_N at every prefix boundary, independently rebuilt."""
    Cs = [0]
    Os = [0]
    C = 0
    odd_count = 0
    for N, omega in enumerate(bits):
        if omega not in (0, 1):
            raise AssertionError(f'bit must be 0 or 1, got {omega}')
        if omega:
            C = 3 * C + (1 << N)
            odd_count += 1
        Cs.append(C)
        Os.append(odd_count)
    return Cs, Os


def canonical_realizer(bits: Sequence[int], C: int, odd_count: int) -> int:
    """Least nonnegative seed realizing a finite parity prefix."""
    L = len(bits)
    modulus = 1 << L
    return (-C * pow(3**odd_count, -1, modulus)) % modulus


def realize_prefix(seed: int, bits: Sequence[int]) -> list[int]:
    """Run shortcut steps from seed and verify parity matches bits."""
    xs: list[int] = []
    x = seed
    for omega in bits:
        if (x & 1) != omega:
            raise AssertionError(f'parity mismatch: x={x}, expected {omega}')
        xs.append(x)
        x = shortcut(x)
    return xs


@dataclass(frozen=True)
class State:
    """Exact orbit state, pin q_N, Euclidean quotient h_N, and deficit k_N."""

    N: int
    x: int
    omega: int
    odd_count: int
    C: int
    q: int
    h: int
    k: int
    a: int
    is_pd: bool

    @property
    def y(self) -> int:
        """Return shifted supply value 2^N * k_N."""
        return self.k << self.N

    @property
    def window(self) -> tuple[int, int]:
        """Return the event coordinate interval [N, N + a)."""
        return (self.N, self.N + self.a)


def pin_quotient(N: int, C: int, odd_count: int) -> tuple[int, int]:
    """Least pin q_N and Euclidean quotient h_N."""
    M = 3**odd_count
    q = 0 if M == 1 else ((C + (1 << N)) * pow(1 << N, -1, M)) % M
    numerator = C + (1 << N) - (1 << N) * q
    if numerator % M != 0:
        raise AssertionError(f'Euclidean division failed at N={N}, odd={odd_count}')
    h = numerator // M
    return q, h


def pd_flags_for_eventual_cycle(xs: Sequence[int]) -> list[bool]:
    """Exact pd flags on the distinct preperiod+one-cycle state list.

    B_N = 3 a_N - 2N.  Every later repeat of the detected cycle has the
    same depth and a strictly smaller B, so a suffix maximum over this list
    is the true infinite-future maximum.
    """
    depths = [v2(x + 1) if x & 1 else 0 for x in xs]
    scores = [3 * a - 2 * N for N, a in enumerate(depths)]
    suffix: list[int] = [0] * len(scores)
    maximum = -(10**100)
    for N in range(len(scores) - 1, -1, -1):
        maximum = max(maximum, scores[N])
        suffix[N] = maximum
    return [depths[N] > 0 and scores[N] == suffix[N] for N in range(len(xs))]


def build_states(
    seed: int, bits: Sequence[int], xs: Sequence[int], pd: Sequence[bool]
) -> list[State]:
    """Build exact State records along a realized parity prefix."""
    if not (len(bits) == len(xs) == len(pd)):
        raise AssertionError('bits, xs, and pd must have equal lengths')
    Cs, Os = carry_arrays(bits)
    states: list[State] = []
    # q_0=0 and h_0=1 follow from Euclidean division modulo 3^0=1.
    # Thereafter use the exact one-step lift; this avoids thousands of
    # redundant extended-gcd calls on the long adversarial words.
    q = 0
    h = 1
    for N, (omega, x, is_pd) in enumerate(zip(bits, xs, pd)):
        odd_count = Os[N]
        C = Cs[N]
        if (1 << N) * x != 3**odd_count * seed + C:
            raise AssertionError(f'affine orbit identity failed at N={N}')
        M = 3**odd_count
        # Direct Euclidean-definition cross-checks at the small boundary,
        # every 257th clock, and both load-bearing depth-144 clocks.
        if (N < 16 or N % 257 == 0 or N in (239, 240)) and (q, h) != pin_quotient(
            N, C, odd_count
        ):
            raise AssertionError(f'pin_quotient cross-check failed at N={N}')
        if (x + 1 - q) % M != 0:
            raise AssertionError(f'(x + 1 - q) not divisible by 3^O at N={N}')
        k = (x + 1 - q) // M
        a = v2(x + 1) if omega else 0
        if (1 << N) * k != seed + h:
            raise AssertionError(
                f'supply ledger identity 2^N k == seed + h failed at N={N}'
            )
        states.append(State(N, x, omega, odd_count, C, q, h, k, a, is_pd))
        if omega:
            if q & 1:
                q = 3 * (q + M) // 2
                h -= 1 << N
            else:
                q = 3 * q // 2
            # The modulus becomes 3M after an odd letter.
            if not (0 <= q < 3 * M):
                raise AssertionError(f'odd-step pin out of range at N={N}')
        else:
            if q & 1:
                q = (q + 1) // 2
            else:
                lifted = (q + 1 + M) // 2
                if lifted == M:
                    # The unique exceptional wrap q_N=M-1: the canonical
                    # next pin is 0, and h jumps upward.  This is the exact
                    # carry-feedback site the cluster law must price.
                    q = 0
                    h += 1 << N
                else:
                    q = lifted
                    h -= 1 << N
            if not (0 <= q < M):
                raise AssertionError(f'even-step pin out of range at N={N}')
    # The quotient exists at the terminal prefix boundary as well.
    qL, hL = pin_quotient(len(bits), Cs[-1], Os[-1])
    if (q, h) != (qL, hL):
        raise AssertionError('terminal pin/quotient mismatch')
    if seed + hL != ((seed + 1) >> len(bits)) << len(bits):
        raise AssertionError('terminal fixed-tail identity failed')
    return states


def exact_event_checks(state: State) -> tuple[int, int]:
    """Return (correct checks, wrong-sign failures) through a_N+1."""
    if state.a <= 0:
        raise AssertionError(f'expected positive depth a, got {state.a}')
    correct = 0
    wrong_sign_failures = 0
    for lam in range(1, state.a + 2):
        modulus = 1 << lam
        lhs = (state.x + 1) % modulus == 0
        inv3 = pow(3**state.odd_count, -1, modulus)
        rhs = (state.k - ((-state.q * inv3) % modulus)) % modulus == 0
        if lhs != rhs:
            raise AssertionError(f'event congruence mismatch at N={state.N}, lam={lam}')
        correct += 1
        wrong = (state.k - ((state.q * inv3) % modulus)) % modulus == 0
        if wrong != lhs:
            wrong_sign_failures += 1
    return correct, wrong_sign_failures


def assert_step_laws(
    seed: int, bits: Sequence[int], states: Sequence[State]
) -> dict[str, int]:
    """Check both ordinary clearing and exceptional carry-feedback steps."""
    ledger_checks = 0
    odd_dichotomy = 0
    even_dichotomy = 0
    downward_clears = 0
    upward_wraps = 0
    unchanged = 0
    fixed_tail_matches = 0
    max_wrap_carry_reach = 0
    particle_loss = 0
    lossless_wraps = 0
    lossy_wraps = 0
    Cs, Os = carry_arrays(bits)
    y_next = seed + 1
    for st in states:
        N = st.N
        if not (st.y == seed + st.h == st.k << N):
            raise AssertionError(f'supply identity failed at N={N}')
        if st.y == ((seed + 1) >> N) << N:
            fixed_tail_matches += 1
        ledger_checks += 1

        if len(states) > N + 1:
            h_next = states[N + 1].h
        else:
            _, h_next = pin_quotient(N + 1, Cs[N + 1], Os[N + 1])
        delta = h_next - st.h
        y_next = seed + h_next
        if y_next < 0:
            raise AssertionError(f'negative y_next at N={N}: {y_next}')
        if st.omega:
            expected = -(1 << N) if st.q & 1 else 0
            if delta != expected:
                raise AssertionError(f'odd step dichotomy failed at N={N}')
            odd_dichotomy += 1
        else:
            M = 3**st.odd_count
            if st.q & 1:
                expected = 0
            elif st.q == M - 1:
                expected = 1 << N
            else:
                expected = -(1 << N)
            if delta != expected:
                raise AssertionError(f'even step dichotomy failed at N={N}')
            even_dichotomy += 1
        if delta < 0:
            downward_clears += 1
            if y_next.bit_count() != st.y.bit_count() - 1:
                raise AssertionError(f'bit count drop != 1 on downward clear at N={N}')
            particle_loss += 1
        elif delta > 0:
            upward_wraps += 1
            if not (not st.omega and st.q == 3**st.odd_count - 1 and st.k & 1):
                raise AssertionError(f'upward wrap precondition failed at N={N}')
            # y -> y+2^N; k is odd.  The carry traverses the trailing
            # one-run of k and creates the first fresh higher one.
            reach = v2(st.k + 1)
            max_wrap_carry_reach = max(max_wrap_carry_reach, reach)
            if y_next.bit_count() != st.y.bit_count() + 1 - reach:
                raise AssertionError(f'upward wrap bit-count law failed at N={N}')
            particle_loss += reach - 1
            if reach == 1:
                lossless_wraps += 1
            else:
                lossy_wraps += 1
        else:
            unchanged += 1
            if y_next != st.y:
                raise AssertionError(f'y changed on delta == 0 step at N={N}')
    if particle_loss != (seed + 1).bit_count() - y_next.bit_count():
        raise AssertionError('total binary particle conservation failed')
    return {
        'supply_ledger_checks': ledger_checks,
        'odd_step_dichotomy_checks': odd_dichotomy,
        'even_step_dichotomy_checks': even_dichotomy,
        'downward_bit_clears': downward_clears,
        'exceptional_upward_wraps': upward_wraps,
        'unchanged_steps': unchanged,
        'fixed_n_plus_1_tail_matches': fixed_tail_matches,
        'max_wrap_carry_reach': max_wrap_carry_reach,
        'total_binary_particle_loss': particle_loss,
        'lossless_upward_wraps': lossless_wraps,
        'lossy_upward_wraps': lossy_wraps,
    }


def scheduled_pd_flags(
    depths: Sequence[int], starts: Sequence[int], total: int
) -> list[bool]:
    """Return pd flags certified by the generated future run-start scores.

    The last generated run is withheld because its continuation is not in the
    finite prefix.  The tested families have a finite warm-up followed by
    strictly decreasing run-start scores, and their stated recurrence keeps
    decreasing after the withheld run.  Hence the largest later score in the
    generated list is the true future obstruction for every earlier run.
    """
    flags = [False] * total
    scores = [3 * d - 2 * r for d, r in zip(depths, starts)]
    if not (scores[-2] > scores[-1]):
        raise AssertionError('expected strictly decreasing final run scores')
    for i in range(len(depths) - 1):
        r = starts[i]
        later_max = max(scores[i + 1 :])
        for j in range(depths[i]):
            if scores[i] - 5 * j >= later_max:
                flags[r + j] = True
    return flags


def schedule_states(
    depths: Sequence[int], gaps: Sequence[int] | None = None
) -> tuple[list[State], list[int], int, list[int]]:
    """Realize a scheduled depth/gap word and return (states, starts, seed, bits)."""
    bits, starts = make_word(depths, gaps)
    Cs, Os = carry_arrays(bits)
    seed = canonical_realizer(bits, Cs[-1], Os[-1])
    xs = realize_prefix(seed, bits)
    flags = scheduled_pd_flags(depths, starts, len(bits))
    states = build_states(seed, bits, xs, flags)
    # The next zero in the encoded word makes every asserted run depth exact.
    for i, (d, r) in enumerate(zip(depths, starts)):
        if v2(xs[r] + 1) != d:
            raise AssertionError(
                f'scheduled depth mismatch at run {i}: got {v2(xs[r] + 1)}, expected {d}'
            )
        if i + 1 < len(depths):
            expected_next = r + d + (gaps[i] if gaps is not None else 1)
            if starts[i + 1] != expected_next:
                raise AssertionError(f'run start spacing mismatch at run {i}')
    return states, starts, seed, bits


def event_states(states: Sequence[State]) -> list[State]:
    """Filter states to positive-depth present-dominated events."""
    return [s for s in states if s.is_pd and s.a > 0]


def bit(value: int, position: int) -> int:
    """Return bit at position of nonnegative integer value."""
    if not (value >= 0 and position >= 0):
        raise AssertionError(
            f'bit requires value >= 0 and position >= 0, got {value}, {position}'
        )
    return (value >> position) & 1


def interval_overlap(a: tuple[int, int], b: tuple[int, int]) -> int:
    """Return overlap length of half-open integer intervals a and b."""
    return max(0, min(a[1], b[1]) - max(a[0], b[0]))


def interval_union_length(intervals: Iterable[tuple[int, int]]) -> int:
    """Return total length of the union of half-open integer intervals."""
    ordered = sorted(intervals)
    if not ordered:
        return 0
    total = 0
    lo, hi = ordered[0]
    for nlo, nhi in ordered[1:]:
        if nlo > hi:
            total += hi - lo
            lo, hi = nlo, nhi
        else:
            hi = max(hi, nhi)
    return total + hi - lo


def clusters(events: Sequence[State], mode: str) -> list[list[State]]:
    """Constant-h clusters (opening candidate) or whole pd-run clusters."""
    if mode not in {'constant_h', 'run_tail'}:
        raise AssertionError(f'unexpected cluster mode: {mode!r}')
    out: list[list[State]] = []
    for event in events:
        join = False
        if out and event.N == out[-1][-1].N + 1:
            join = mode == 'run_tail' or event.h == out[-1][-1].h
        if join:
            out[-1].append(event)
        else:
            out.append([event])
    return out


def cluster_metrics(groups: Sequence[Sequence[State]]) -> dict[str, Any]:
    """Compute representative overlap and resupply transition metrics across clusters."""
    max_overlap = 0
    transitions: list[dict[str, int]] = []
    total_changed = 0
    total_next_bits = 0
    full_resupply = 0
    max_fraction_num = 0
    max_fraction_den = 1
    for left, right in pairwise(groups):
        a = left[0]
        b = right[0]
        overlap = interval_overlap(a.window, b.window)
        max_overlap = max(max_overlap, overlap)
        reused = sum(bit(a.y, p) == bit(b.y, p) for p in range(*b.window))
        changed = b.a - reused
        total_changed += changed
        total_next_bits += b.a
        if changed == b.a:
            full_resupply += 1
        if changed * max_fraction_den > max_fraction_num * b.a:
            max_fraction_num, max_fraction_den = changed, b.a
        transitions.append(
            {
                'left_N': a.N,
                'left_depth': a.a,
                'right_N': b.N,
                'right_depth': b.a,
                'representative_overlap': overlap,
                'next_window_reused_bits': reused,
                'next_window_changed_bits': changed,
                'delta_h_v2': v2(b.h - a.h) if b.h != a.h else -1,
            }
        )
    return {
        'cluster_count': len(groups),
        'max_representative_overlap': max_overlap,
        'changed_next_window_bits': total_changed,
        'total_next_window_bits': total_next_bits,
        'full_resupply_boundaries': full_resupply,
        'max_resupplied_fraction': f'{max_fraction_num}/{max_fraction_den}',
        'transitions': transitions,
    }


def genuine_case(seed: int) -> dict[str, Any]:
    """Run step-law, event, and cluster audits for one genuine Collatz seed."""
    xs, cycle_start, period = orbit_to_cycle(seed)
    bits = [x & 1 for x in xs]
    pd = pd_flags_for_eventual_cycle(xs)
    states = build_states(seed, bits, xs, pd)
    law_counts = assert_step_laws(seed, bits, states)
    events = event_states(states)
    event_checks = 0
    wrong_sign = 0
    for event in events:
        good, bad = exact_event_checks(event)
        event_checks += good
        wrong_sign += bad
    zero_tail_events = [e for e in events if e.k == 0]
    if not zero_tail_events:
        raise AssertionError(f'expected zero-tail events for seed {seed}')
    absorption_clock = next(i for i, st in enumerate(states) if st.k == 0)
    if not all(st.k == 0 for st in states[absorption_clock:]):
        raise AssertionError(f'k_N did not stay 0 after absorption for seed {seed}')
    return {
        'seed': seed,
        'distinct_states_to_cycle': len(xs),
        'cycle_start': cycle_start,
        'cycle_period': period,
        'positive_depth_pd_events_in_distinct_state_list': len(events),
        'event_identity_checks': event_checks,
        'wrong_sign_failures': wrong_sign,
        'bit_length_n_plus_1': (seed + 1).bit_length(),
        'supply_absorption_clock': absorption_clock,
        'zero_tail_pd_events_in_distinct_state_list': len(zero_tail_events),
        'first_zero_tail_event': {
            'N': zero_tail_events[0].N,
            'depth': zero_tail_events[0].a,
            'q': zero_tail_events[0].q,
        },
        'laws': law_counts,
        'constant_h_clusters': {
            k: v
            for k, v in cluster_metrics(clusters(events, 'constant_h')).items()
            if k != 'transitions'
        },
        'run_tail_clusters': {
            k: v
            for k, v in cluster_metrics(clusters(events, 'run_tail')).items()
            if k != 'transitions'
        },
    }


def borrowing_witness() -> dict[str, Any]:
    """Re-derive the quoted 2->6->13 chain without reading its output."""
    x = 3397045351
    depths = [3, 4, 5]
    odd_mass = 19
    pins: list[int] = []
    deficits: list[int] = []
    starts: list[int] = []
    clock = 0
    for d in depths:
        if v2(x + 1) != d:
            raise AssertionError(f'witness depth mismatch at clock={clock}')
        p = (x + 1) >> d
        pins.append(p)
        deficits.append((3**odd_mass).bit_length() - p.bit_length())
        starts.append(clock)
        for _ in range(d + 1):  # d odd shortcut steps, then the gap-one even step
            x = shortcut(x)
            clock += 1
        odd_mass += d
    if pins != [424630669, 358282127, 453450817]:
        raise AssertionError(f'unexpected witness pins: {pins}')
    if deficits != [2, 6, 13]:
        raise AssertionError(f'unexpected witness deficits: {deficits}')
    return {
        'anchor': 3397045351,
        'inherited_odd_mass': 19,
        'run_starts': starts,
        'depths': depths,
        'pins': pins,
        'deficits': deficits,
    }


def absorption_exhaust(limit: int = 65535) -> dict[str, Any]:
    """Exhaust the exact k-recurrence for every positive seed <= limit."""
    max_clock = -1
    max_seed = -1
    total_steps = 0
    exceptional_wraps = 0
    for seed in range(1, limit + 1):
        x = seed
        M = 1
        q = 0
        k = seed + 1
        N = 0
        while k != 0:
            if x + 1 != q + M * k:
                raise AssertionError(f'x + 1 != q + M*k at seed={seed}, N={N}')
            omega = x & 1
            old_k = k
            if omega:
                if q & 1:
                    q = 3 * (q + M) // 2
                    k = (k - 1) // 2
                else:
                    q = 3 * q // 2
                    k //= 2
                M *= 3
            else:
                if q & 1:
                    q = (q + 1) // 2
                    k //= 2
                elif q == M - 1:
                    q = 0
                    k = (k + 1) // 2
                    exceptional_wraps += 1
                else:
                    q = (q + 1 + M) // 2
                    k = (k - 1) // 2
            if k > (old_k + 1) // 2:
                raise AssertionError(f'k bound exceeded at seed={seed}, N={N}')
            if old_k >= 2 and k >= old_k:
                raise AssertionError(
                    f'k failed to strictly decrease at seed={seed}, N={N}'
                )
            x = shortcut(x)
            N += 1
            total_steps += 1
            if (seed + 1).bit_length() + 2 < N:
                raise AssertionError(f'absorption clock bound exceeded at seed={seed}')
        if x + 1 != q:
            raise AssertionError(f'terminal x + 1 != q at seed={seed}')
        if max_clock < N:
            max_clock = N
            max_seed = seed
    return {
        'seed_range': [1, limit],
        'seeds_checked': limit,
        'total_recurrence_steps': total_steps,
        'max_absorption_clock': max_clock,
        'first_seed_at_max_clock': max_seed,
        'exceptional_wraps_seen': exceptional_wraps,
        'bound_checked': 'N_absorb <= bit_length(n+1)+2',
    }


def finite_word_step_exhaust(max_length: int = 11) -> dict[str, Any]:
    """Independent direct-Euclidean audit of every short parity prefix."""
    words = 0
    transitions = 0
    row_counts = {
        'odd_even_pin': 0,
        'odd_odd_pin': 0,
        'even_odd_pin': 0,
        'even_ordinary_even_pin': 0,
        'even_maximal_pin_wrap': 0,
    }
    for L in range(1, max_length + 1):
        for mask in range(1 << L):
            bits = [(mask >> N) & 1 for N in range(L)]
            Cs, Os = carry_arrays(bits)
            seed = canonical_realizer(bits, Cs[-1], Os[-1])
            xs = realize_prefix(seed, bits)
            words += 1
            for N, (omega, x) in enumerate(zip(bits, xs)):
                q, h = pin_quotient(N, Cs[N], Os[N])
                q1, h1 = pin_quotient(N + 1, Cs[N + 1], Os[N + 1])
                M = 3 ** Os[N]
                if not (x + 1 >= q and (x + 1 - q) % M == 0):
                    raise AssertionError(
                        f'pin divisibility failed at L={L}, mask={mask}, N={N}'
                    )
                k = (x + 1 - q) // M
                if seed + h != (1 << N) * k:
                    raise AssertionError(
                        f'supply identity failed at L={L}, mask={mask}, N={N}'
                    )
                if omega:
                    if q & 1:
                        if q1 != 3 * (q + M) // 2:
                            raise AssertionError(f'odd_odd q1 mismatch at N={N}')
                        if h1 - h != -(1 << N):
                            raise AssertionError(f'odd_odd h1 mismatch at N={N}')
                        row_counts['odd_odd_pin'] += 1
                    else:
                        if q1 != 3 * q // 2:
                            raise AssertionError(f'odd_even q1 mismatch at N={N}')
                        if h1 != h:
                            raise AssertionError(f'odd_even h1 mismatch at N={N}')
                        row_counts['odd_even_pin'] += 1
                else:
                    if q & 1:
                        if not (q1 == (q + 1) // 2 and h1 == h):
                            raise AssertionError(f'even_odd lift mismatch at N={N}')
                        row_counts['even_odd_pin'] += 1
                    elif q == M - 1:
                        if not (q1 == 0 and h1 - h == 1 << N):
                            raise AssertionError(f'even_wrap lift mismatch at N={N}')
                        row_counts['even_maximal_pin_wrap'] += 1
                    else:
                        if q1 != (q + 1 + M) // 2:
                            raise AssertionError(f'even_ordinary q1 mismatch at N={N}')
                        if h1 - h != -(1 << N):
                            raise AssertionError(f'even_ordinary h1 mismatch at N={N}')
                        row_counts['even_ordinary_even_pin'] += 1
                transitions += 1
    if row_counts['even_maximal_pin_wrap'] <= 0:
        raise AssertionError('expected at least one even_maximal_pin_wrap')
    return {
        'max_word_length': max_length,
        'words_checked': words,
        'transitions_checked': transitions,
        'step_table_row_counts': row_counts,
    }


def fibonacci_case() -> tuple[dict[str, Any], int, list[int], list[State]]:
    """Run the Fibonacci gap-one calibration and depth-144 boundary audit."""
    fib = [0, 1]
    for _ in range(20):
        fib.append(fib[-1] + fib[-2])
    depths = [fib[i + 3] for i in range(14)]
    states, starts, seed, bits = schedule_states(depths)
    events = event_states(states)
    law_counts = assert_step_laws(seed, bits, states)

    # Exact score-drop formula on every fully tested run.
    drops = []
    for i in range(len(depths) - 1):
        drop = 5 * depths[i] + 2 - 3 * depths[i + 1]
        expected = (fib[i - 1] if i >= 1 else 1) + 2
        if drop != expected:
            raise AssertionError(
                f'Fibonacci score drop mismatch at i={i}: {drop} != {expected}'
            )
        drops.append(drop)

    first_ten = [e for e in events if starts[10] > e.N]
    if len(first_ten) != 21:
        raise AssertionError(f'expected 21 first-ten pd events, got {len(first_ten)}')
    if sum(e.a for e in first_ten) != 1361:
        raise AssertionError(
            f'expected 1361 pinned-bit occurrences, got {sum(e.a for e in first_ten)}'
        )
    if interval_union_length(e.window for e in first_ten) != 374:
        raise AssertionError('expected raw coordinate union length 374')

    byN = {s.N: s for s in states}
    e239 = byN[239]
    e240 = byN[240]
    if not (e239.is_pd and e240.is_pd):
        raise AssertionError('expected both clocks 239 and 240 to be pd')
    if not (e239.a == 144 and e240.a == 143):
        raise AssertionError(f'expected depths 144 and 143, got {e239.a}, {e240.a}')
    if not (e239.q & 1):
        raise AssertionError('expected odd pin q at clock 239')
    if e240.h - e239.h != -(1 << 239):
        raise AssertionError('unexpected h_240 - h_239 difference')
    if v2(e240.h - e239.h) != 239:
        raise AssertionError('expected v2(h_240 - h_239) == 239')
    if interval_overlap(e239.window, e240.window) != 143:
        raise AssertionError('expected window overlap 143 at 239/240')

    event_checks = 0
    wrong_sign = 0
    for event in events:
        good, bad = exact_event_checks(event)
        event_checks += good
        wrong_sign += bad

    hc = cluster_metrics(clusters(events, 'constant_h'))
    rt = cluster_metrics(clusters(events, 'run_tail'))
    if hc['max_representative_overlap'] < 143:
        raise AssertionError('expected constant_h overlap >= 143')
    if rt['max_representative_overlap'] != 0:
        raise AssertionError('expected run_tail overlap == 0')
    if not all(t['next_window_changed_bits'] == 0 for t in rt['transitions']):
        raise AssertionError('expected all run_tail next-window bits reused')
    return (
        {
            'depths': depths,
            'run_starts': starts,
            'canonical_prefix_realizer_bit_length': seed.bit_length(),
            'tested_prefix_length': len(bits),
            'score_drops': drops,
            'first_ten_runs': {
                'selected_pd_events': 21,
                'pinned_bit_occurrences': 1361,
                'raw_coordinate_union': 374,
            },
            'depth_144_boundary': {
                'N': 239,
                'next_N': 240,
                'depth': 144,
                'next_depth': 143,
                'q_parity': e239.q & 1,
                'h_difference': str(e240.h - e239.h),
                'difference_v2': 239,
                'window_overlap': 143,
            },
            'event_identity_checks': event_checks,
            'wrong_sign_failures': wrong_sign,
            'laws': law_counts,
            'constant_h_clusters': {
                'cluster_count': hc['cluster_count'],
                'max_representative_overlap': hc['max_representative_overlap'],
                'max_resupplied_fraction': hc['max_resupplied_fraction'],
            },
            'run_tail_clusters': {
                'cluster_count': rt['cluster_count'],
                'max_representative_overlap': rt['max_representative_overlap'],
                'max_resupplied_fraction': rt['max_resupplied_fraction'],
                'all_next_window_bits_reused': True,
            },
        },
        seed,
        bits,
        states,
    )


def adversarial_case(D: int) -> dict[str, Any]:
    """H1-extendable q=3 reset ladder with an arbitrary initial depth D."""
    if D < 6:
        raise AssertionError(f'expected D >= 6, got {D}')
    depths = [1, D + 1]
    while len(depths) < 6:
        depths.append((3 * depths[-1]) // 2)
    states, starts, seed, bits = schedule_states(depths)
    events = event_states(states)
    assert_step_laws(seed, bits, states)
    byN = {s.N: s for s in states}
    if starts[1] != 2:
        raise AssertionError(f'expected starts[1] == 2, got {starts[1]}')
    if not (byN[3].is_pd and byN[4].is_pd):
        raise AssertionError('expected clocks 3 and 4 to be pd')
    if not (byN[3].a == D and byN[3].q == 3 and byN[3].h == -1):
        raise AssertionError('unexpected state at clock 3')
    if not (byN[4].q == 18 and byN[4].h == -9):
        raise AssertionError('unexpected state at clock 4')
    if interval_overlap(byN[3].window, byN[4].window) != D - 1:
        raise AssertionError(f'expected overlap {D - 1} at 3/4')

    # q/M alternates 1/3, 2/3 along this long odd run, so a constant-h
    # boundary recurs every other step.  Verify the entire finite run.
    for j in range(D):
        st = byN[3 + j]
        M = 3**st.odd_count
        if j % 2 == 0:
            if not (3 * st.q == M and st.q & 1):
                raise AssertionError(f'expected 3*q == M and odd q at j={j}')
        elif not (3 * st.q == 2 * M and not (st.q & 1)):
            raise AssertionError(f'expected 3*q == 2*M and even q at j={j}')

    hc = cluster_metrics(clusters(events, 'constant_h'))
    rt = cluster_metrics(clusters(events, 'run_tail'))
    if hc['max_representative_overlap'] < D - 1:
        raise AssertionError(f'expected constant_h overlap >= {D - 1}')
    if rt['max_representative_overlap'] != 0:
        raise AssertionError('expected run_tail overlap == 0')
    if not all(t['next_window_changed_bits'] == 0 for t in rt['transitions']):
        raise AssertionError('expected all run_tail next-window bits reused')

    drops = [5 * depths[i] + 2 - 3 * depths[i + 1] for i in range(1, len(depths) - 1)]
    if not all(drop > 0 for drop in drops):
        raise AssertionError(f'expected positive score drops, got {drops}')
    # For the infinite recurrence d' = floor(3d/2), these positive drops
    # make run-start scores strictly decrease, while every pd depth is at
    # least d-floor(drop/5) -> infinity.  The finite list is its probe.
    min_pd_depths = [depths[i] - (drops[i - 1] // 5) for i in range(1, len(depths) - 1)]
    if not all(
        min_pd_depths[i] < min_pd_depths[i + 1] for i in range(len(min_pd_depths) - 1)
    ):
        raise AssertionError(
            f'expected strictly increasing min_pd_depths: {min_pd_depths}'
        )
    return {
        'D': D,
        'depths': depths,
        'run_starts': starts,
        'tested_prefix_length': len(bits),
        'canonical_prefix_realizer_bit_length': seed.bit_length(),
        'N3_pin': {'q': 3, 'h': -1, 'depth': D},
        'N4_pin': {'q': 18, 'h': -9, 'depth': D - 1},
        'constant_h_boundary_overlap': D - 1,
        'q_over_modulus_alternates': ['1/3 (odd)', '2/3 (even)'],
        'constant_h_clusters': {
            'cluster_count': hc['cluster_count'],
            'max_representative_overlap': hc['max_representative_overlap'],
            'max_resupplied_fraction': hc['max_resupplied_fraction'],
        },
        'run_tail_clusters': {
            'cluster_count': rt['cluster_count'],
            'max_representative_overlap': rt['max_representative_overlap'],
            'max_resupplied_fraction': rt['max_resupplied_fraction'],
            'all_next_window_bits_reused': True,
        },
        'h1_tail_certificate': {
            'recurrence': 'd_next=floor(3*d/2), gap=1',
            'score_drops_tested': drops,
            'minimum_pd_depths_tested': min_pd_depths,
        },
    }


def carry_feedback_case(L: int) -> dict[str, Any]:
    """A gap-two wrap that manufactures an arbitrary zero event window.

    The prefix is ``1,0,0,1^(L-1),0``.  At clock 2 the pin is the maximal
    residue q=3-1.  The exceptional even-step lift sends h -> h+2^2;
    its carry traverses L one-bits and supplies the following depth-(L-1)
    event with an all-zero window.  A ratio-3/2 tail makes the word H1.
    """
    if L < 8:
        raise AssertionError(f'expected L >= 8, got {L}')
    depths = [1, L - 1]
    while len(depths) < 6:
        depths.append((3 * depths[-1]) // 2)
    gaps = [2, *([1] * (len(depths) - 1))]
    states, starts, seed, bits = schedule_states(depths, gaps)
    laws = assert_step_laws(seed, bits, states)
    byN = {s.N: s for s in states}
    before = byN[2]
    after = byN[3]
    if not (before.omega == 0 and before.odd_count == 1):
        raise AssertionError('unexpected pre-wrap state at clock 2')
    if not (before.q == 2 == 3**before.odd_count - 1):
        raise AssertionError(f'expected maximal wrap pin q=2, got {before.q}')
    if after.h - before.h != 1 << 2:
        raise AssertionError('expected h jump of +4 at clock 2->3')
    if v2(before.k + 1) != L:
        raise AssertionError(f'expected carry reach {L}, got {v2(before.k + 1)}')
    if not (starts[1] == 3 and after.a == L - 1 and after.is_pd):
        raise AssertionError('unexpected post-wrap pd event at clock 3')
    local_modulus = 1 << (L + 3)
    if seed % local_modulus != (1 << (L + 2)) - 3:
        raise AssertionError('local seed residue mismatch')
    next_window = range(after.N, after.N + after.a)
    before_bits = [bit(before.y, p) for p in next_window]
    after_bits = [bit(after.y, p) for p in next_window]
    if before_bits != [1] * (L - 1):
        raise AssertionError('expected all-one window before wrap')
    if after_bits != [0] * (L - 1):
        raise AssertionError('expected all-zero window after wrap')

    events = event_states(states)
    for event in events:
        exact_event_checks(event)
    rt = cluster_metrics(clusters(events, 'run_tail'))

    scores = [3 * d - 2 * r for d, r in zip(depths, starts)]
    if not all(scores[i] > scores[i + 1] for i in range(1, len(scores) - 1)):
        raise AssertionError('expected strictly decreasing run scores')
    drops = [scores[i] - scores[i + 1] for i in range(1, len(scores) - 1)]
    min_pd_depths = [depths[i] - drops[i - 1] // 5 for i in range(1, len(depths) - 1)]
    if not all(
        min_pd_depths[i] < min_pd_depths[i + 1] for i in range(len(min_pd_depths) - 1)
    ):
        raise AssertionError('expected strictly increasing min_pd_depths')
    return {
        'L': L,
        'depths': depths,
        'gaps': gaps,
        'run_starts': starts,
        'tested_prefix_length': len(bits),
        'local_seed_residue': str((1 << (L + 2)) - 3),
        'wrap_clock': 2,
        'wrap_pin_q': before.q,
        'wrap_modulus': 3**before.odd_count,
        'h_jump': after.h - before.h,
        'carry_reach': v2(before.k + 1),
        'following_event_clock': 3,
        'following_event_depth': after.a,
        'following_event_window_bits_before': '1' * (L - 1),
        'following_event_window_bits_after': '0' * (L - 1),
        'resupplied_window_fraction': '1/1',
        'laws': laws,
        'run_tail_clusters': {
            'cluster_count': rt['cluster_count'],
            'max_representative_overlap': rt['max_representative_overlap'],
            'max_resupplied_fraction': rt['max_resupplied_fraction'],
        },
        'h1_tail_certificate': {
            'recurrence': 'd_next=floor(3*d/2), gap=1 after the opening gap-two',
            'score_drops_tested': drops,
            'minimum_pd_depths_tested': min_pd_depths,
        },
    }


def mutation_controls(
    fib_seed: int, fib_bits: Sequence[int], fib_states: Sequence[State]
) -> dict[str, Any]:
    """Verify wrong-sign and shuffled-schedule mutation controls fail loudly."""
    wrong_sign = 0
    for event in event_states(fib_states):
        _, failures = exact_event_checks(event)
        wrong_sign += failures
    if wrong_sign <= 0:
        raise AssertionError('expected wrong-sign control to produce failures')

    # Shuffle two Fibonacci run depths but deliberately keep the original
    # seed.  The original seed/prefix coupling is load-bearing, so the parity
    # realization must reject this corrupted schedule.
    fib = [0, 1]
    for _ in range(20):
        fib.append(fib[-1] + fib[-2])
    depths = [fib[i + 3] for i in range(14)]
    depths[8], depths[9] = depths[9], depths[8]
    shuffled_bits, _ = make_word(depths)
    x = fib_seed
    first_mismatch = None
    for N, omega in enumerate(shuffled_bits):
        if (x & 1) != omega:
            first_mismatch = N
            break
        x = shortcut(x)
    if first_mismatch is None:
        raise AssertionError('shuffled schedule unexpectedly matched original seed')
    return {
        'wrong_sign_variant_failures': wrong_sign,
        'shuffled_schedule_first_parity_mismatch': first_mismatch,
        'shuffled_depth_indices': [8, 9],
    }


def render_report(data: dict[str, Any]) -> str:
    """Render the Markdown summary report from probe results."""
    lines = [
        '# Exact event-stream / run-cluster probe',
        '',
        'All arithmetic below was executed with Python integers; no floating-point',
        'logarithm or third-party package is used.',
        '',
        '## Principal finding',
        '',
        'The opening constant-h quotient is false, and the exact exceptional',
        'even-step lift exhibits the missing carry feedback.  With',
        '`M_N=3^{O_N}` the supply step is',
        '',
        '```text',
        'y_N := n+h_N = 2^N k_N,',
        'y_{N+1}=y_N-2^N  (ordinary occupied-bit clearing),',
        'y_{N+1}=y_N+2^N  (exactly when omega_N=0 and q_N=M_N-1).',
        '```',
        '',
        'At the exceptional lift, `k_N` is odd and addition carries through its',
        'entire trailing one-run.  The explicit gap-two family below makes that',
        'run arbitrarily long and turns the whole following event window from',
        'ones to zeros.  Hence whole-run quotienting does not restore monotone',
        'supply transport.  More decisively, the exact quotient recurrence is',
        '`k_{N+1}=floor(k_N/2)` except at that wrap, where it is',
        '`ceil(k_N/2)`.  Since a `k=1` wrap cannot repeat after odd mass has',
        'entered, every positive integer orbit reaches the absorbing state',
        '`k_N=0` by `bit_length(n+1)+2`.  Every sufficiently late event window',
        'is therefore all zero: occurrence alone has no storage cost.',
        '',
        '## Genuine orbit cases',
        '',
        '| seed | states | pd events | event checks | wrong-sign failures | zero-residue pd events |',
        '|---:|---:|---:|---:|---:|---:|',
    ]
    for row in data['genuine_orbits']:  # type: ignore[index]
        lines.append(
            f'| {row["seed"]} | {row["distinct_states_to_cycle"]} | '
            f'{row["positive_depth_pd_events_in_distinct_state_list"]} | '
            f'{row["event_identity_checks"]} | {row["wrong_sign_failures"]} | '
            f'{row["zero_tail_pd_events_in_distinct_state_list"]} |'
        )
    fib = data['fibonacci']  # type: ignore[index]
    lines.extend(
        [
            '',
            '## Fibonacci gap-one calibration',
            '',
            f'The first ten runs give {fib["first_ten_runs"]["selected_pd_events"]} '
            f'selected pd events, {fib["first_ten_runs"]["pinned_bit_occurrences"]} '
            f'pinned-bit occurrences, and raw union '
            f'{fib["first_ten_runs"]["raw_coordinate_union"]}.  The depth-144 '
            f'boundary is at 239/240, overlaps in '
            f'{fib["depth_144_boundary"]["window_overlap"]} coordinates, and has '
            f'`v2(h_240-h_239)={fib["depth_144_boundary"]["difference_v2"]}`.',
            '',
            '## Adversarial reset ladders',
            '',
            '| D | constant-h overlap at 3/4 | constant-h clusters | run-tail overlap |',
            '|---:|---:|---:|---:|',
        ]
    )
    for row in data['adversarial_schedules']:  # type: ignore[index]
        lines.append(
            f'| {row["D"]} | {row["constant_h_boundary_overlap"]} | '
            f'{row["constant_h_clusters"]["cluster_count"]} | '
            f'{row["run_tail_clusters"]["max_representative_overlap"]} |'
        )
    lines.extend(
        [
            '',
            '## Exceptional carry-feedback schedules',
            '',
            '| L | wrap clock | carry reach | following depth | window resupplied |',
            '|---:|---:|---:|---:|---:|',
        ]
    )
    for row in data['carry_feedback_schedules']:  # type: ignore[index]
        lines.append(
            f'| {row["L"]} | {row["wrap_clock"]} | {row["carry_reach"]} | '
            f'{row["following_event_depth"]} | {row["resupplied_window_fraction"]} |'
        )
    mutations = data['mutation_controls']  # type: ignore[index]
    lines.extend(
        [
            '',
            '## Mutation controls',
            '',
            f'- Wrong-sign congruence failures: {mutations["wrong_sign_variant_failures"]}.',
            f'- Shuffled-schedule first parity mismatch: clock '
            f'{mutations["shuffled_schedule_first_parity_mismatch"]}.',
            f'- Supply-absorption exhaust: all {data["absorption_exhaust"]["seeds_checked"]} '
            f'seeds reached `k_N=0`; maximum clock '
            f'{data["absorption_exhaust"]["max_absorption_clock"]}.',
            f'- Short-word direct-Euclidean audit: '
            f'{data["finite_word_step_exhaust"]["words_checked"]} words and '
            f'{data["finite_word_step_exhaust"]["transitions_checked"]} transitions; '
            'all five step-table rows exercised.',
            '',
            '## Verdict',
            '',
            '`DEAD-READING`: constant-h clusters have unbounded nested overlap;',
            'the corrected whole-run quotient is broken by maximal-pin even-step',
            'wraps, which can re-supply an arbitrarily long following event window',
            'at one gap; and for every finite seed the supply quotient then absorbs',
            'at zero, so all late windows are free zeros.  The surviving obligation',
            'is to rule out H1 in the zero-supply sector `k_N=0`, equivalently to',
            'control the maximal address `q_N=x_N+1<3^{O_N}`.  That is the incumbent',
            'pin-deficit/address lane, not a new digit-cap consequence.',
            '',
        ]
    )
    return '\n'.join(lines)


def main() -> None:
    """Run all event-stream probe cases and write JSON, Markdown, and manifest."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        '--output-dir',
        type=Path,
        default=Path(__file__).resolve().parent / 'output',
        help='output destination (default: output beside this script)',
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    genuine = [genuine_case(seed) for seed in GENUINE_SEEDS]
    absorption = absorption_exhaust()
    word_exhaust = finite_word_step_exhaust()
    witness = borrowing_witness()
    fib, fib_seed, fib_bits, fib_states = fibonacci_case()
    adversarial = [adversarial_case(144), adversarial_case(257)]
    carry_feedback = [carry_feedback_case(145), carry_feedback_case(258)]
    mutations = mutation_controls(fib_seed, fib_bits, fib_states)

    data: dict[str, object] = {
        'arithmetic': 'exact Python integers',
        'genuine_orbits': genuine,
        'absorption_exhaust': absorption,
        'finite_word_step_exhaust': word_exhaust,
        'borrowing_witness': witness,
        'fibonacci': fib,
        'adversarial_schedules': adversarial,
        'carry_feedback_schedules': carry_feedback,
        'mutation_controls': mutations,
        'verdict': 'DEAD-READING',
    }
    report_json = args.output_dir / 'report.json'
    report_md = args.output_dir / 'report.md'
    report_json.write_text(
        json.dumps(data, indent=2, sort_keys=True) + '\n', encoding='utf-8'
    )
    report_md.write_text(render_report(data), encoding='utf-8')
    manifest = {
        path.name: hashlib.sha256(path.read_bytes()).hexdigest()
        for path in (report_json, report_md)
    }
    (args.output_dir / 'manifest.json').write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + '\n', encoding='utf-8'
    )
    print(
        json.dumps(
            {
                'output_dir': str(args.output_dir),
                'verdict': data['verdict'],
                **manifest,
            },
            sort_keys=True,
        )
    )


if __name__ == '__main__':
    main()
