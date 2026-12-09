#!/usr/bin/env python3
r"""Exact first probe for the Hecke-diagonal G1 transport pattern.

Scope
-----
This is a finite diagnostic of the *transported hypothesis pattern*, not
evidence for G1 and not evidence about a divergent Collatz orbit.  It uses the
shortcut map

    T(x) = x/2                 (x even),
           (3*x + 1)/2         (x odd).

The named seed family is fixed below.  HIGH_EXCURSION_SEEDS are the five
enemy-shaped proxies required by the lead's first-probe contract.  LARGE_SAMPLE
is an explicit twelve-member deterministic list of 2**40-scale odd seeds.
SMALL_CONTROLS are generic finite controls.  Every orbit is cut (i) just before
the first occurrence of its global pre-1 peak (the transitions reaching that
peak), and (ii) at the first hit of 1.

All decisions use integers or fractions.Fraction.  Shannon entropy values are
computed from exact block counts and converted with math.log2 only when
formatting display strings.  The exact threshold H_L/L >= q is decided by the
equivalent integer-power comparison

    M**(M*d) >= 2**(M*L*n) * (product c_w**c_w)**d,  q=n/d.

The four finite kill conditions are frozen here:

ENTROPY_DEGENERATE
    Every qualifying required high-excursion ascent word has, at L=12, either
    fewer than eight distinct blocks or exact normalized empirical Shannon
    entropy h_12 < 1/8.

Q2_RETURN_THIN
    Every required high-excursion ascent has either fewer than 1/8 of the
    states in its final quarter returning to v2(x+1) <= 2, or a return gap
    longer than 3/4 of the ascent sample.

DRIFT_NO_SEPARATION
    None of the required high-excursion seeds simultaneously has (a) ascent
    odd density at least the L31 shortcut-side enemy floor 1/log_2(3), tested
    exactly by 3**odd >= 2**steps; (b) full-to-1 density in [3/8,5/8]; and
    (c) ascent-minus-full density at least 1/20.

LATTICE_QUOTIENT_COLLAPSE
    This is a structural kill, not a numerical threshold.  For every prefix,

      g_k = [[3**a_k/2**k, rho_k/2**k], [0,1]]

    belongs to GL_2(Z[1/6]); hence under the diagonal embedding its class in
    PGL_2(Z[1/6])\PGL_2(R x Q_2 x Q_3) is the identity coset.  Equivalently,
    g_k Z[1/6]^2 = Z[1/6]^2.  For the plan's local sup norm, the global shortest
    nonzero vector is exactly 1 at every k.  The finite search box is the
    pullback by g_k^{-1} of {-1,0,1}^2\{0}; it contains a minimizer, while the
    product formula certifies the lower bound 1 outside the box.

Each leg has a synthetic mutation tooth.  Mutation files, where used, live
only in a system TemporaryDirectory.  A detected mathematical KILL is a
successful execution of this diagnostic and therefore does not produce a
nonzero process status; internal check failures do.

Usage:
    python hecke_g1_probe.py [OUTPUT_DIRECTORY]

The output destination defaults to a fresh temporary directory (printed on
completion); pass an explicit path to keep the report.  Outputs never land
inside ``evidence/`` — committed outputs carry no evidentiary weight.
"""

from __future__ import annotations

import argparse
import json
import math
import tempfile
from collections import Counter
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Any

HIGH_EXCURSION_SEEDS = (27, 703, 26623, 626331, 837799)
SMALL_CONTROLS = (3, 7, 19, 25, 65, 97, 871, 6171)
BLOCK_MAX = 12
LARGE_SAMPLE = (
    1162245013835,
    2110408307415,
    1554201293567,
    1350431781481,
    1421508141767,
    1981394911605,
    1845965050171,
    1729833577077,
    1407985840013,
    1974847683619,
    1665941135625,
    1252436646211,
)


@dataclass(frozen=True)
class Orbit:
    """Recorded shortcut orbit states, parity word, and peak index."""

    seed: int
    family: str
    states: tuple[int, ...]  # includes terminal 1
    word: tuple[int, ...]  # transition-source parities, stops before terminal 1
    peak_index: int  # earliest global pre-1 peak state index

    @property
    def full_steps(self) -> int:
        """Return total shortcut steps to reach 1."""
        return len(self.word)

    @property
    def ascent_steps(self) -> int:
        """Return shortcut steps up to the global pre-1 peak."""
        return self.peak_index

    def word_for(self, phase: str) -> tuple[int, ...]:
        """Return parity word for the requested orbit phase."""
        if phase == 'ascent':
            return self.word[: self.peak_index]
        if phase == 'full':
            return self.word
        raise ValueError(phase)

    def sampled_states_for(self, phase: str) -> tuple[int, ...]:
        """Return sampled states for the requested orbit phase."""
        # Empirical samples are transition sources.  For the ascent, the peak
        # itself is also retained for the recurrence/lattice read.
        if phase == 'ascent':
            return self.states[: self.peak_index + 1]
        if phase == 'full':
            return self.states[:-1]
        raise ValueError(phase)


class Checks:
    """Lightweight named pass/fail check accumulator."""

    def __init__(self) -> None:
        """Initialize check counter and failure list."""
        self.total = 0
        self.failures: list[str] = []

    def check(self, condition: bool, name: str) -> None:
        """Record one named check."""
        self.total += 1
        if not condition:
            self.failures.append(name)


def shortcut_step(x: int) -> int:
    """Return one shortcut Collatz step T(x) for positive integer x."""
    if x <= 0:
        raise ValueError('positive integers only')
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit_to_one(seed: int, family: str, step_cap: int = 100_000) -> Orbit:
    """Trace shortcut orbit of seed until 1 and return an Orbit record."""
    x = seed
    states = [x]
    word: list[int] = []
    for _ in range(step_cap):
        if x == 1:
            break
        word.append(x & 1)
        x = shortcut_step(x)
        states.append(x)
    else:
        raise RuntimeError(f'step cap reached for seed {seed}')
    if states[-1] != 1:
        raise AssertionError('unreachable')
    peak = max(states[:-1] or states)
    peak_index = states.index(peak)
    return Orbit(seed, family, tuple(states), tuple(word), peak_index)


def v_p_int(n: int, p: int) -> int:
    """Return p-adic valuation of nonzero integer n."""
    if n == 0:
        raise ValueError('v_p(0) is not used')
    n = abs(n)
    ans = 0
    while n % p == 0:
        ans += 1
        n //= p
    return ans


def v_p_fraction(q: Fraction, p: int) -> int:
    """Return p-adic valuation of nonzero rational q."""
    if q == 0:
        raise ValueError('v_p(0) is infinite')
    return v_p_int(q.numerator, p) - v_p_int(q.denominator, p)


def p_abs(q: Fraction, p: int) -> Fraction:
    """Return exact p-adic absolute value |q|_p as a Fraction."""
    if q == 0:
        return Fraction(0)
    val = v_p_fraction(q, p)
    return Fraction(1, p**val) if val >= 0 else Fraction(p ** (-val), 1)


def arch_abs(q: Fraction) -> Fraction:
    """Return Archimedean absolute value |q|."""
    return abs(q)


def strip_primes(n: int, primes: Sequence[int] = (2, 3)) -> int:
    """Divide out all factors of the given primes from |n|."""
    n = abs(n)
    for p in primes:
        while n and n % p == 0:
            n //= p
    return n


def is_s_integer(q: Fraction) -> bool:
    """Return whether q lies in Z[1/6]."""
    return strip_primes(q.denominator) == 1


def is_s_unit(q: Fraction) -> bool:
    """Return whether q is a unit in Z[1/6]."""
    return (
        q != 0 and strip_primes(q.numerator) == 1 and strip_primes(q.denominator) == 1
    )


@dataclass(frozen=True)
class AffineMatrix:
    """Upper-triangular affine matrix [[a, b], [0, 1]]."""

    a: Fraction
    b: Fraction

    def apply(self, u: Fraction, v: Fraction) -> tuple[Fraction, Fraction]:
        """Return matrix action on column vector (u, v)."""
        return self.a * u + self.b * v, v

    def inverse_apply(self, r: Fraction, s: Fraction) -> tuple[Fraction, Fraction]:
        """Return inverse matrix action on column vector (r, s)."""
        return (r - self.b * s) / self.a, s

    def in_gl2_sintegers(self) -> bool:
        """Return whether this matrix and its inverse lie in GL_2(Z[1/6])."""
        # [[a,b],[0,1]] and its inverse have S-integral entries exactly under
        # these checks; determinant a must be an S-unit.
        return (
            is_s_integer(self.a)
            and is_s_integer(self.b)
            and is_s_unit(self.a)
            and is_s_integer(1 / self.a)
            and is_s_integer(-self.b / self.a)
        )


def affine_prefix_records(orbit: Orbit, checks: Checks) -> list[dict[str, Any]]:
    """Return exact L146-style shortcut recoding records at every state."""
    records: list[dict[str, Any]] = []
    a_count = 0
    rho = 0
    for k, x in enumerate(orbit.states):
        denom = 1 << k
        checks.check(
            denom * x == pow(3, a_count) * orbit.seed + rho,
            f'affine_identity_seed_{orbit.seed}_k_{k}',
        )
        g = AffineMatrix(Fraction(pow(3, a_count), denom), Fraction(rho, denom))
        checks.check(g.in_gl2_sintegers(), f'gl2R_seed_{orbit.seed}_k_{k}')
        records.append(
            {
                'k': k,
                'a': a_count,
                'rho': str(rho),
                'g_a': fraction_string(g.a),
                'g_b': fraction_string(g.b),
                'gl2_Z_1_6': g.in_gl2_sintegers(),
            }
        )
        if k == len(orbit.word):
            break
        bit = orbit.word[k]
        if bit:
            rho = 3 * rho + denom  # the +1 sign-site
            a_count += 1
    return records


def block_counts(word: Sequence[int], length: int) -> Counter[str]:
    """Return sliding-window block counts of given length in word."""
    if length <= 0:
        raise ValueError(length)
    if len(word) < length:
        return Counter()
    return Counter(
        ''.join(str(bit) for bit in word[i : i + length])
        for i in range(len(word) - length + 1)
    )


def entropy_rate_ge(
    counts: Counter[str], block_length: int, threshold: Fraction
) -> bool:
    """Decide H(counts)/block_length >= threshold by exact integer powers."""
    if not counts:
        return False
    m = sum(counts.values())
    prod = 1
    for c in counts.values():
        prod *= pow(c, c)
    n, d = threshold.numerator, threshold.denominator
    lhs = pow(m, m * d)
    rhs = pow(2, m * block_length * n) * pow(prod, d)
    return lhs >= rhs


def entropy_display(counts: Counter[str], block_length: int) -> tuple[str, str]:
    """Return formatted display strings for Shannon entropy and rate."""
    if not counts:
        return 'NA', 'NA'
    m = sum(counts.values())
    h = 0.0
    for c in counts.values():
        p = c / m
        h -= p * math.log2(p)
    return f'{h:.12f}', f'{h / block_length:.12f}'


def v2_x_plus_one(x: int) -> int:
    """Return v_2(x + 1)."""
    return v_p_int(x + 1, 2)


def longest_nonreturn_gap(depths: Sequence[int], bound: int) -> int:
    """Return the longest contiguous run of depths strictly exceeding bound."""
    longest = 0
    current = 0
    for depth in depths:
        if depth <= bound:
            current = 0
        else:
            current += 1
            longest = max(longest, current)
    return longest


def final_quarter(depths: Sequence[int]) -> tuple[int, ...]:
    """Return the final ceil(len(depths)/4) entries of depths."""
    if not depths:
        return ()
    size = max(1, (len(depths) + 3) // 4)
    return tuple(depths[-size:])


def recurrence_proxy_ok(depths: Sequence[int]) -> bool:
    """Return whether depths pass the Q2 recurrence proxy condition."""
    if not depths:
        return False
    tail = final_quarter(depths)
    returns = sum(d <= 2 for d in tail)
    enough_tail_returns = returns * 8 >= len(tail)
    controlled_gap = longest_nonreturn_gap(depths, 2) * 4 <= 3 * len(depths)
    return enough_tail_returns and controlled_gap


def drift_proxy_ok(ascent: Sequence[int], full: Sequence[int]) -> bool:
    """Return whether ascent and full words satisfy the drift separation proxy."""
    if not ascent or not full:
        return False
    a_odd = sum(ascent)
    f_odd = sum(full)
    # L31's shortcut-side floor beta >= log(2)/log(3), tested exactly.
    above_enemy_floor = pow(3, a_odd) >= pow(2, len(ascent))
    full_near_half = 8 * f_odd >= 3 * len(full) and 8 * f_odd <= 5 * len(full)
    separated = 20 * (a_odd * len(full) - f_odd * len(ascent)) >= (
        len(ascent) * len(full)
    )
    return above_enemy_floor and full_near_half and separated


def vector_height(r: Fraction, s: Fraction) -> Fraction:
    """Return the max of Archimedean, 2-adic, and 3-adic sup norms of (r, s)."""
    local = (
        max(arch_abs(r), arch_abs(s)),
        max(p_abs(r, 2), p_abs(s, 2)),
        max(p_abs(r, 3), p_abs(s, 3)),
    )
    return max(local)


def certified_lattice_box(g: AffineMatrix) -> dict[str, Any]:
    r"""Search the pullback of {-1,0,1}^2\{0}; product formula is the bound."""
    candidates: list[dict[str, str]] = []
    minimum: Fraction | None = None
    for r_int in (-1, 0, 1):
        for s_int in (-1, 0, 1):
            if r_int == 0 and s_int == 0:
                continue
            r, s = Fraction(r_int), Fraction(s_int)
            u, v = g.inverse_apply(r, s)
            if not (is_s_integer(u) and is_s_integer(v)):
                raise AssertionError(f'pullback not S-integral: {(u, v)}')
            rr, ss = g.apply(u, v)
            if (rr, ss) != (r, s):
                raise AssertionError(
                    f'inverse roundtrip failed: {(rr, ss)} != {(r, s)}'
                )
            height = vector_height(rr, ss)
            minimum = height if minimum is None else min(minimum, height)
            candidates.append(
                {
                    'u': fraction_string(u),
                    'v': fraction_string(v),
                    'image_r': fraction_string(rr),
                    'image_s': fraction_string(ss),
                    'height': fraction_string(height),
                }
            )
    if minimum is None:
        raise AssertionError('lattice box search produced no candidates')
    return {
        'box': 'g^-1({-1,0,1}^2 minus {(0,0)})',
        'candidate_count': len(candidates),
        'searched_minimum': fraction_string(minimum),
        'certified_global_minimum': '1',
        'certificate': (
            'g in GL2(Z[1/6]) is bijective on R^2; for nonzero q in R, '
            '|q|_infty*|q|_2*|q|_3 is a positive integer, so one local '
            'absolute value is >=1; g^-1(1,0) attains 1'
        ),
        'candidates': candidates,
    }


def fraction_string(q: Fraction) -> str:
    """Format Fraction q as 'n' or 'n/d'."""
    return str(q.numerator) if q.denominator == 1 else f'{q.numerator}/{q.denominator}'


def phase_statistics(orbit: Orbit, phase: str) -> dict[str, Any]:
    """Compute block entropy, recurrence, and density statistics for one phase."""
    word = orbit.word_for(phase)
    sampled_states = orbit.sampled_states_for(phase)
    blocks: dict[str, Any] = {}
    for length in range(1, BLOCK_MAX + 1):
        counts = block_counts(word, length)
        h, h_rate = entropy_display(counts, length)
        blocks[str(length)] = {
            'windows': sum(counts.values()),
            'support': len(counts),
            'counts': dict(sorted(counts.items())),
            'H_bits_display': h,
            'h_per_symbol_display': h_rate,
            'h_ge_1_8_exact': entropy_rate_ge(counts, length, Fraction(1, 8)),
        }
    depths = tuple(v2_x_plus_one(x) for x in sampled_states)
    recurrence: dict[str, Any] = {
        'sample_count': len(depths),
        'depths': list(depths),
        'return_frequencies': {
            str(v): fraction_string(Fraction(sum(d <= v for d in depths), len(depths)))
            for v in range(4)
        }
        if depths
        else {},
        'max_nonreturn_gap_depth_le_2': longest_nonreturn_gap(depths, 2),
        'final_quarter': list(final_quarter(depths)),
        'final_quarter_return_frequency_depth_le_2': fraction_string(
            Fraction(
                sum(d <= 2 for d in final_quarter(depths)),
                len(final_quarter(depths)),
            )
        )
        if depths
        else 'NA',
        'recurrence_proxy_ok': recurrence_proxy_ok(depths),
    }
    odd = sum(word)
    return {
        'steps': len(word),
        'word': ''.join(str(b) for b in word),
        'odd_steps': odd,
        'odd_density': fraction_string(Fraction(odd, len(word))) if word else 'NA',
        'blocks': blocks,
        'recurrence': recurrence,
    }


def mutation_controls(checks: Checks) -> dict[str, Any]:
    """Run synthetic mutation controls in a temporary directory."""
    results: dict[str, Any] = {}
    with tempfile.TemporaryDirectory(prefix='hecke_g1_mutation_') as td:
        tmp = Path(td)

        constant = tuple(1 for _ in range(96))
        counts = block_counts(constant, BLOCK_MAX)
        entropy_mutant_killed = len(counts) < 8 or not entropy_rate_ge(
            counts, BLOCK_MAX, Fraction(1, 8)
        )
        checks.check(entropy_mutant_killed, 'mutation_entropy_constant_word_caught')
        (tmp / 'entropy_mutant.txt').write_text('1' * 96 + '\n')
        results['ENTROPY_DEGENERATE'] = 'CAUGHT' if entropy_mutant_killed else 'MISSED'

        escaped_depths = tuple(9 for _ in range(64))
        recurrence_mutant_killed = not recurrence_proxy_ok(escaped_depths)
        checks.check(recurrence_mutant_killed, 'mutation_recurrence_escape_caught')
        (tmp / 'recurrence_mutant.json').write_text(json.dumps(escaped_depths))
        results['Q2_RETURN_THIN'] = 'CAUGHT' if recurrence_mutant_killed else 'MISSED'

        alternating = (0, 1) * 40
        drift_mutant_killed = not drift_proxy_ok(alternating, alternating)
        checks.check(drift_mutant_killed, 'mutation_drift_no_separation_caught')
        (tmp / 'drift_mutant.txt').write_text('01' * 40 + '\n')
        results['DRIFT_NO_SEPARATION'] = 'CAUGHT' if drift_mutant_killed else 'MISSED'

        bad = AffineMatrix(Fraction(1), Fraction(1, 5))
        lattice_mutant_killed = not bad.in_gl2_sintegers()
        checks.check(lattice_mutant_killed, 'mutation_non_S_entry_caught')
        (tmp / 'lattice_mutant.txt').write_text('b=1/5\n')
        results['LATTICE_NON_S_ENTRY'] = 'CAUGHT' if lattice_mutant_killed else 'MISSED'

        # Sign-site tooth: replacing +2^k by -2^k at the first odd step
        # must break the actual positive-orbit affine identity.
        sample = orbit_to_one(27, 'mutation')
        k = sample.word.index(1)
        wrong_rho = -(1 << k)
        wrong_identity = (1 << (k + 1)) * sample.states[k + 1] == (
            3 * sample.seed + wrong_rho
        )
        sign_mutant_killed = not wrong_identity
        checks.check(sign_mutant_killed, 'mutation_plus_one_sign_caught')
        results['PLUS_ONE_TO_MINUS_ONE'] = 'CAUGHT' if sign_mutant_killed else 'MISSED'

        results['scratch_policy'] = (
            'mutation files created under TemporaryDirectory and removed on exit'
        )
    return results


def run(output_dir: Path) -> int:
    """Run all Hecke-diagonal G1 transport probe legs and write outputs."""
    output_dir.mkdir(parents=True, exist_ok=True)
    checks = Checks()

    family_specs: list[tuple[str, Iterable[int]]] = [
        ('high_excursion', HIGH_EXCURSION_SEEDS),
        ('large_deterministic', LARGE_SAMPLE),
        ('small_control', SMALL_CONTROLS),
    ]
    orbits = [
        orbit_to_one(seed, family) for family, seeds in family_specs for seed in seeds
    ]

    data: dict[str, Any] = {
        'schema': 'hecke-g1-probe-v1',
        'scope': (
            'finite transported-pattern diagnostic; not evidence for G1 and '
            'not evidence about divergent Collatz orbits'
        ),
        'map': 'shortcut T(even x)=x/2, T(odd x)=(3x+1)/2',
        'sign_site': (
            '+1 enters rho_{k+1}=3*rho_k+2^k at an odd shortcut step; '
            'the affine identity is checked at every sampled state'
        ),
        'seed_families': {
            'high_excursion': list(HIGH_EXCURSION_SEEDS),
            'large_deterministic': list(LARGE_SAMPLE),
            'large_sample_recipe': 'explicit fixed twelve-member 2^40-scale odd list',
            'small_control': list(SMALL_CONTROLS),
        },
        'orbits': [],
    }

    high_entropy_nondegenerate: list[int] = []
    high_recurrent: list[int] = []
    high_drift_separated: list[int] = []
    lattice_records_checked = 0
    representative_boxes: dict[str, Any] = {}

    for orbit in orbits:
        records = affine_prefix_records(orbit, checks)
        lattice_records_checked += len(records)
        phases = {phase: phase_statistics(orbit, phase) for phase in ('ascent', 'full')}

        if orbit.family == 'high_excursion':
            block12 = phases['ascent']['blocks'][str(BLOCK_MAX)]
            if block12['support'] >= 8 and block12['h_ge_1_8_exact']:
                high_entropy_nondegenerate.append(orbit.seed)
            if phases['ascent']['recurrence']['recurrence_proxy_ok']:
                high_recurrent.append(orbit.seed)
            if drift_proxy_ok(orbit.word_for('ascent'), orbit.word_for('full')):
                high_drift_separated.append(orbit.seed)

        # The structural lattice certificate applies at every k.  Store three
        # explicit finite boxes per orbit while checking group membership at
        # every state above.
        selected = sorted(
            {
                0,
                orbit.peak_index,
                len(orbit.word),
            }
        )
        boxes: dict[str, Any] = {}
        for k in selected:
            rec = records[k]
            g = AffineMatrix(Fraction(rec['g_a']), Fraction(rec['g_b']))
            box = certified_lattice_box(g)
            checks.check(
                box['searched_minimum'] == '1',
                f'lattice_box_min_seed_{orbit.seed}_k_{k}',
            )
            boxes[str(k)] = box
        representative_boxes[str(orbit.seed)] = boxes

        data['orbits'].append(
            {
                'seed': orbit.seed,
                'family': orbit.family,
                'states': [str(x) for x in orbit.states],
                'full_steps': orbit.full_steps,
                'peak_index': orbit.peak_index,
                'peak_value': str(orbit.states[orbit.peak_index]),
                'phases': phases,
                'affine_record_count': len(records),
                'all_affine_matrices_in_GL2_Z_1_6': all(
                    rec['gl2_Z_1_6'] for rec in records
                ),
            }
        )

    entropy_kill = not high_entropy_nondegenerate
    recurrence_kill = not high_recurrent
    drift_kill = not high_drift_separated

    # The prescribed diagonal local-norm formula applies the same rational
    # matrix at infinity, 2, and 3.  Membership at every prefix therefore
    # makes every quotient point Gamma*g_k equal Gamma.
    lattice_collapse = all(
        row['all_affine_matrices_in_GL2_Z_1_6'] for row in data['orbits']
    )
    checks.check(lattice_collapse, 'diagonal_lattice_collapse_all_prefixes')

    mutations = mutation_controls(checks)
    checks.check(
        all(
            value == 'CAUGHT'
            for key, value in mutations.items()
            if key != 'scratch_policy'
        ),
        'all_mutation_controls_caught',
    )

    data['leg_verdicts'] = {
        'entropy': {
            'condition': 'ENTROPY_DEGENERATE',
            'verdict': 'KILL' if entropy_kill else 'PASS',
            'nondegenerate_required_seeds': high_entropy_nondegenerate,
        },
        'q2_recurrence': {
            'condition': 'Q2_RETURN_THIN',
            'verdict': 'KILL' if recurrence_kill else 'PASS',
            'recurrent_required_seeds': high_recurrent,
        },
        'drift': {
            'condition': 'DRIFT_NO_SEPARATION',
            'verdict': 'KILL' if drift_kill else 'PASS',
            'separated_required_seeds': high_drift_separated,
            'theorem_source': (
                'L31 tier 0 supplies the shortcut-side divergent floor '
                'liminf beta >= log(2)/log(3); this driver does not rederive it'
            ),
        },
        'moving_lattice': {
            'condition': 'LATTICE_QUOTIENT_COLLAPSE',
            'verdict': 'KILL' if lattice_collapse else 'FAIL',
            'prefix_matrices_checked': lattice_records_checked,
            'shortest_vector_norm': '1 at every prefix (product-formula certificate)',
            'scope': (
                'diagonal embedding dictated by applying the displayed rational '
                'coordinate at all three local norms; an asymmetric local tuple '
                'is a different, currently unpriced construction'
            ),
        },
    }
    data['representative_lattice_boxes'] = representative_boxes
    data['mutation_controls'] = mutations
    data['checks'] = {
        'count': checks.total,
        'failures': checks.failures,
    }
    data['overall'] = (
        'FAIL_INTERNAL'
        if checks.failures
        else 'KILL_TRANSPORT_PATTERN_DIAGONAL_COLLAPSE'
        if lattice_collapse
        else 'PASS_NO_FINITE_KILL'
    )

    json_path = output_dir / 'probe_data.json'
    json_path.write_text(json.dumps(data, indent=2, sort_keys=True) + '\n')

    lines = [
        'HECKE G1 TRANSPORTED-PATTERN FIRST PROBE',
        f'OUTPUT_DATA {json_path}',
        'SCOPE finite proxy diagnostic only; not evidence for G1',
        f'SEEDS high={list(HIGH_EXCURSION_SEEDS)}',
        f'SEEDS large={list(LARGE_SAMPLE)}',
        f'SEEDS controls={list(SMALL_CONTROLS)}',
        '',
    ]
    for row in data['orbits']:
        ascent = row['phases']['ascent']
        full = row['phases']['full']
        lines.append(
            'ORBIT '
            f'family={row["family"]} seed={row["seed"]} '
            f'peak_index={row["peak_index"]} peak={row["peak_value"]} '
            f'full_steps={row["full_steps"]} '
            f'ascent_density={ascent["odd_density"]} '
            f'full_density={full["odd_density"]} '
            f'ascent_h12={ascent["blocks"]["12"]["h_per_symbol_display"]} '
            f'ascent_R2={ascent["recurrence"]["return_frequencies"].get("2", "NA")}'
        )
    lines.extend(
        [
            '',
            'LEG ENTROPY '
            f'RESULT {data["leg_verdicts"]["entropy"]["verdict"]} '
            'CONDITION ENTROPY_DEGENERATE '
            f'NONDEGENERATE_REQUIRED_SEEDS {high_entropy_nondegenerate}',
            'LEG Q2_RECURRENCE '
            f'RESULT {data["leg_verdicts"]["q2_recurrence"]["verdict"]} '
            'CONDITION Q2_RETURN_THIN '
            f'RECURRENT_REQUIRED_SEEDS {high_recurrent}',
            'LEG DRIFT '
            f'RESULT {data["leg_verdicts"]["drift"]["verdict"]} '
            'CONDITION DRIFT_NO_SEPARATION '
            f'SEPARATED_REQUIRED_SEEDS {high_drift_separated}',
            'LEG MOVING_LATTICE '
            f'RESULT {data["leg_verdicts"]["moving_lattice"]["verdict"]} '
            'KILL LATTICE_QUOTIENT_COLLAPSE '
            f'PREFIX_MATRICES {lattice_records_checked} SHORTEST_NORM 1',
            '',
        ]
    )
    for name, verdict in mutations.items():
        if name != 'scratch_policy':
            lines.append(f'MUTATION {name} {verdict}')
    lines.extend(
        [
            f'CHECKS {checks.total}',
            f'FAILURES {len(checks.failures)}',
            *[f'FAILURE {name}' for name in checks.failures],
            f'RESULT {data["overall"]}',
        ]
    )
    report_path = output_dir / 'probe_report.txt'
    report_path.write_text('\n'.join(lines) + '\n')
    print(report_path.read_text(), end='')
    return 1 if checks.failures else 0


def parse_args() -> argparse.Namespace:
    """Parse CLI arguments for the probe output directory."""
    default = Path(tempfile.mkdtemp(prefix='hecke_probe_'))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        'output',
        nargs='?',
        type=Path,
        default=default,
        help='output directory (default: a fresh temporary directory)',
    )
    return parser.parse_args()


if __name__ == '__main__':
    raise SystemExit(run(parse_args().output.resolve()))
