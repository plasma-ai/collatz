#!/usr/bin/env python3
"""Exact finite checks for the dual-completion demand-law lead.

Evidence, not a proof of any asymptotic statement.  Python integers only; the
optional positional output directory defaults beside this script, per the
evidence contract.  Families:

  A  affine-square identity, conductor projection, lift invariance;
  B  the band-greedy witness word from its stated rule, with base certificates;
  C  the seed cylinder by hop-by-hop lifting: per-step uniqueness and agreement
     with the closed form r_N = [(Q_N - C_N) P_N^{-1}]_{2 Q_N};
  D  the branch dictionary, the parity selector, and the conductor scan;
  E  the twin lane: 3n-1 cores, the 17-cycle conductor witness, the seam;
  F  the trivial-cycle class witness (no alphabet-uniform seed floor);
  G  the single-datum collapse: lift bit versus endpoint-coset regime;
  H  the lane closure: the truncation tower r_bar_N = [m_*]_{2^{H_N}}, the
     odd-jump law (the r_bar jump at a high-lift index is an odd multiple
     of Q_N, so a bounded r_bar-sequence cannot ride above Q_N), and the
     all-ones certificate (the set {N : r_bar_N = Q_N - 1} is exactly the
     all-two prefix {1..74}; r_bar_75 != Q_75 - 1), which with C < 2*Delta
     (family D) kills the thin branch at every N >= 75 and makes
     (C-Delta) exactly equivalent to non-realization.

Every family carries a firing mutation.  Exit 0 = green.
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

CHECKS: list[dict[str, Any]] = []
MUTATIONS: list[dict[str, Any]] = []


def check(name: str, ok: bool, detail: Any = None) -> None:
    """Assert ``ok`` is true and record a passing check entry."""
    if not ok:
        raise AssertionError(f'{name}: {detail!r}')
    CHECKS.append({'name': name, 'detail': detail})


def convict(name: str, mutant_holds: bool, witness: Any = None) -> None:
    """A mutation is convicted exactly when its asserted condition is false."""
    if mutant_holds:
        raise AssertionError(f'mutation survived: {name}: {witness!r}')
    MUTATIONS.append({'name': name, 'witness': witness})


def affine_word(bits: tuple[int, ...]) -> tuple[int, int, int]:
    """Compute affine coefficients ``(P, Q, C)`` for a parity bit tuple."""
    p = q = 1
    c = 0
    for b in bits:
        if b:
            p, c, q = 3 * p, 3 * c + q, 2 * q
        else:
            q *= 2
    return p, q, c


def family_a() -> None:
    """Check family A: affine-square identity, conductor projection, lift invariance."""
    cases = 0
    for length in range(1, 10):
        for bits in itertools.product((0, 1), repeat=length):
            if not any(bits):
                continue
            p, q, c = affine_word(bits)
            delta = q - p
            for sigma in (1, -1):
                r = (-sigma * c * pow(p, -1, q)) % q
                num = p * r + sigma * c
                if num % q != 0:
                    raise AssertionError(f'integral endpoint {bits} {sigma}')
                s = num // q
                if sigma * c != q * (s - r) + delta * r:
                    raise AssertionError(f'affine square {bits} {sigma}')
                m = abs(delta)
                if m > 1:
                    z = (sigma * c * pow(q, -1, m)) % m
                    if (s - r - z) % m != 0:
                        raise AssertionError(f'conductor projection {bits} {sigma}')
                    if (c % m == 0) != ((s - r) % m == 0):
                        raise AssertionError(f'zero equivalence {bits} {sigma}')
                    for k in (-3, -1, 2, 5):
                        if (s + k * p - (r + k * q) - z) % m != 0:
                            raise AssertionError(f'lift invariance {bits} {sigma} {k}')
                cases += 1
    check(
        'family A: affine-square identity, conductor projection and lift '
        'invariance over every nonzero word to length 9, both signs',
        cases == 2 * sum(2**k - 1 for k in range(1, 10)),
        {'cases': cases},
    )
    convict(
        'reverse the sign of delta*r in the affine square',
        5 == 4 * (8 - 3) - (4 - 9) * 3,
        {'P': 9, 'Q': 4, 'C': 5, 'r': 3, 's': 8},
    )


def greedy_depths(n: int) -> list[int]:
    """d_j: 2 below j=74, then 2 iff rho_j < tau_j = 2 log2(j+2), exactly."""
    out: list[int] = []
    dsum = 0
    for j in range(n + 1):
        d = 2 if j < 74 else (2 if 3**dsum < (1 << (dsum + j)) * (j + 2) ** 2 else 1)
        out.append(d)
        dsum += d
    return out


def in_band(depths: list[int], upto: int) -> bool:
    """|rho_j - tau_j| < 1 for 74 <= j <= upto, as an exact integer test."""
    dsum = sum(depths[:74])
    for j in range(74, upto + 1):
        lo = (1 << (dsum + j)) * (j + 2) ** 2
        if not (lo < 2 * 3**dsum and 3**dsum < 2 * lo):
            return False
        dsum += depths[j]
    return True


def family_b(depths: list[int], upto: int) -> None:
    """Check family B: base crossing certificates and greedy band confinement."""
    check(
        'family B: base crossing certificates 9^73 < 8^73*75^2 and 9^74 > 8^74*76^2',
        9**73 < 8**73 * 75**2 and 9**74 > 8**74 * 76**2,
    )
    check(
        'family B: all-two prefix, first depth-one letter at j=74, alphabet {1,2}',
        set(depths[:74]) == {2} and depths[74] == 1 and set(depths) <= {1, 2},
    )
    check(
        'family B: the greedy word stays in the band |rho-tau| < 1',
        in_band(depths, upto),
    )
    # Mutation: reverse the greedy comparison; the mutant leaves the band.
    mutant: list[int] = []
    dsum = 0
    for j in range(upto + 2):
        d = 2 if j < 74 else (1 if 3**dsum < (1 << (dsum + j)) * (j + 2) ** 2 else 2)
        mutant.append(d)
        dsum += d
    convict(
        'read the greedy test with the inequality reversed',
        in_band(mutant, upto),
        {'mutant_prefix': mutant[74:84]},
    )


def lift(depths: list[int], n_max: int) -> dict[str, Any]:
    """Lift the seed cylinder hop by hop through ``n_max`` anchor steps."""
    r, mod, e, p = 1, 2, 1, 1
    digits: list[int] = []
    r_list = [r]
    for n in range(n_max):
        u = 1 << (1 + depths[n + 1])
        x = 3 ** depths[n] * e + 1
        step = 2 * 3 ** depths[n] * p
        good = [t for t in range(u) if (x + step * t) % (u << 1) == u]
        if len(good) != 1:
            raise AssertionError(f'unique lift at hop {n}')
        t = good[0]
        r += mod * t
        e = (x + step * t) // u
        if e % 2 != 1:
            raise AssertionError(f'odd endpoint at hop {n}')
        p *= 3 ** depths[n]
        mod *= u
        digits.append(t)
        r_list.append(r)
    return {'r': r, 'mod': mod, 'endpoint': e, 'digits': digits, 'r_list': r_list}


def composite(depths: list[int], n: int) -> tuple[int, int, int]:
    """Compose ``n`` anchor hops of ``depths`` into ``(P, Q, C)``."""
    p = q = 1
    c = 0
    for j in range(n):
        c = 3 ** depths[j] * c + q
        p *= 3 ** depths[j]
        q <<= 1 + depths[j + 1]
    return p, q, c


def families_cdg(depths: list[int], max_n: int) -> dict[str, Any]:
    """Check families C, D, and G across indices up to ``max_n``."""
    lifted = lift(depths, max_n)
    p, q, c = composite(depths, max_n)
    closed = ((q - c) * pow(p, -1, 2 * q)) % (2 * q)
    check(
        'family C: hop-by-hop lifted cylinder equals the closed form',
        lifted['r'] == closed and lifted['mod'] == 2 * q,
        {'N': max_n, 'bits': closed.bit_length()},
    )
    # The modulo-Q class carries both lifts r_bar and r_bar + Q, whose endpoint
    # parities differ (adding Q to the seed adds the odd P to the endpoint), so
    # divisibility modulo Q alone does not encode the word.  Which lift is the
    # cylinder is the parity selector, not a convention.
    r_bar = ((q - c) * pow(p, -1, q)) % q
    ends = [(p * (r_bar + k * q) + c) // q for k in (0, 1)]
    convict(
        'drop the endpoint-parity clause from the cylinder (divisibility '
        'modulo Q only, keeping both lifts)',
        all(end % 2 == 1 for end in ends),
        {'N': max_n, 'endpoint_parities': [end % 2 for end in ends]},
    )

    r_list = lifted['r_list']
    p = q = 1
    c = 0
    violations: list[int] = []
    branch2: list[int] = []
    zeros = 0
    seam: dict[str, Any] | None = None
    high_lifts = 0
    digit_counts = {4: [0] * 4, 8: [0] * 8}
    ratio_bins = [0, 0, 0, 0]  # >=1/2, [1/4,1/2), [1/8,1/4), <1/8
    min_ratio: tuple[int, int, int] | None = None
    terminal: dict[str, int] = {}
    for n in range(1, max_n + 1):
        j = n - 1
        c = 3 ** depths[j] * c + q
        p *= 3 ** depths[j]
        q <<= 1 + depths[j + 1]
        if n < 74:
            continue
        delta = p - q
        z = (c * pow(q, -1, delta)) % delta
        r_bar = (-c * pow(delta, -1, q)) % q
        a_num = delta * r_bar + c
        if a_num % q != 0:
            raise AssertionError(f'reanchor integrality at N={n}')
        a = a_num // q
        if not (
            0 < a < 2 * delta
            and z == (a if a < delta else a - delta)
            and (a >= delta) == (c >= delta * (q - r_bar))
        ):
            raise AssertionError(f'branch dictionary at N={n}')
        if a >= delta:
            branch2.append(n)
        r_n = r_list[n]
        if r_n % q != r_bar or (r_n == r_bar) != ((a + r_bar) % 2 == 1):
            raise AssertionError(f'parity selector at N={n}')
        if not (2 * p > (n + 2) ** 2 * q and p < 4 * (n + 2) ** 2 * q):
            raise AssertionError(f'growth band at N={n}')
        if z <= (n + 2) ** 10:
            violations.append(n)
        if lifted['digits'][n - 1] == 0:
            zeros += 1
        digit = lifted['digits'][n - 1]
        alphabet = 1 << (1 + depths[n])
        digit_counts[alphabet][digit] += 1
        if r_n >= q:
            high_lifts += 1
        if 2 * r_bar >= q:
            ratio_bins[0] += 1
        elif 4 * r_bar >= q:
            ratio_bins[1] += 1
        elif 8 * r_bar >= q:
            ratio_bins[2] += 1
        else:
            ratio_bins[3] += 1
        if min_ratio is None or r_bar * min_ratio[1] < min_ratio[0] * q:
            min_ratio = (r_bar, q, n)
        if n == max_n:
            terminal = {
                'delta_bits': delta.bit_length(),
                'z_bits': z.bit_length(),
                'seed_floor_bits': r_n.bit_length(),
            }
        if n == 74:
            seam = {
                'N': 74,
                'z_bits': z.bit_length(),
                'twin_residue': (-z) % delta,
                'circular_residue': min(z, (-z) % delta),
            }
        # family G: the lift bit governs the endpoint-coset regime
        endpoint = (p * r_n + c) // q
        binds = endpoint < p
        if binds != (r_n < q) or (binds and endpoint != (c * pow(q, -1, p)) % p):
            raise AssertionError(f'single-datum collapse at N={n}')
    check(
        'family D: branch dictionary, parity selector, growth band and '
        'single-datum collapse hold at every index 74..N_max; no plus-lane '
        'conductor residue in [0,(N+2)^10]; the thin branch never fires',
        violations == [] and branch2 == [],
        {'first': 74, 'last': max_n, 'violations': violations[:3]},
    )
    check(
        'family D: the sign-blind metric collapses at the N=74 seam',
        seam is not None
        and seam['twin_residue'] == 1
        and seam['circular_residue'] == 1,
        seam,
    )
    convict(
        'use the sign-blind circular representative in the law',
        seam is not None and seam['circular_residue'] > 76**10,
        seam,
    )
    digit_statistics: dict[str, Any] = {}
    for alphabet, counts in digit_counts.items():
        total = sum(counts)
        chi = Fraction(alphabet * sum(c0 * c0 for c0 in counts), total) - total
        digit_statistics[str(alphabet)] = {
            'counts': counts,
            'total': total,
            'chi_square': [chi.numerator, chi.denominator],
        }
    if min_ratio is None:
        raise AssertionError('min_ratio remained None')
    measurements = {
        'indices': max_n - 73,
        'high_lifts': high_lifts,
        'digit_statistics': digit_statistics,
        'rbar_over_q_bins': ratio_bins,
        'minimum_rbar_over_q': {
            'numerator_hex': hex(min_ratio[0]),
            'denominator_hex': hex(min_ratio[1]),
            'N': min_ratio[2],
            'between_two_to_minus_14_and_minus_13': (1 << 14) * min_ratio[0]
            > min_ratio[1]
            and (1 << 13) * min_ratio[0] < min_ratio[1],
        },
        'terminal_bit_lengths': terminal,
    }
    return {
        'scan': {
            'first': 74,
            'last': max_n,
            'zero_digits': zeros,
            'small_conductor_residue_violations': len(violations),
            'thin_branch_indices': branch2,
        },
        'seam': seam,
        'cylinder_bits': closed.bit_length(),
        'measurements': measurements,
    }


def family_e() -> dict[str, Any]:
    """Check family E: twin 3n-1 cores and the 17-cycle conductor witness."""
    x, bits = 17, []
    for _ in range(11):
        bits.append(x & 1)
        x = (3 * x - 1) // 2 if x & 1 else x // 2
    p, q, c = affine_word(tuple(bits))
    delta = q - p
    m = abs(delta)
    check(
        'family E: the 3n-1 17-cycle closes with P=3^7, Q=2^11, '
        'Q-P=-139, C=17*139, fixed point 17',
        x == 17
        and (p, q, delta, c) == (3**7, 2**11, -139, 17 * 139)
        and (-c) // delta == 17,
    )
    twin_z = (-c * pow(q, -1, m)) % m
    check(
        'family E: that positive fixed point has conductor residue zero — an '
        'ALLOW instance',
        twin_z == 0,
        {'conductor': m},
    )
    convict(
        'assert a sign-blind universal exclusion of zero conductor residue',
        twin_z != 0,
        {'seed': 17, 'conductor': m},
    )
    cores = {}
    for w, expect in (((1,), 1), ((1, 1, 0), 5), ((1, 0, 1), 7), ((0, 1, 1), 10)):
        pp, qq, cc = affine_word(w)
        dd = qq - pp
        check(
            f'family E: twin core {w} realizes {expect}',
            (-cc) % dd == 0 and (-cc) // dd == expect,
        )
        cores[str(w)] = expect
    return {'cores': cores}


def family_f(n: int) -> dict[str, Any]:
    """Check family F: the all-depth-one trivial-cycle witness."""
    depths = [1] * (n + 2)
    lifted = lift(depths, n)
    p, q, c = composite(depths, n)
    closed = ((q - c) * pow(p, -1, 2 * q)) % (2 * q)
    check(
        "family F: the all-depth-one word (the trivial cycle's anchor word) "
        'has seed floor 1 and all-zero digits — no alphabet-uniform seed '
        'floor exists',
        lifted['r'] == 1 and closed == 1 and set(lifted['digits']) == {0},
        {'N': n},
    )
    check(
        'family F: that word fails NT (3^D < 2^{D+j}), so it lies outside '
        'the corner grammar',
        3**n < (1 << (2 * n)),
    )
    convict(
        'claim a seed-floor lower bound uniform over the gap-one depth-{1,2} alphabet',
        closed > 1,
        {'N': n, 'seed_floor': closed},
    )
    return {'trivial_word_seed_floor': closed}


def family_h(depths: list[int], max_n: int) -> dict[str, Any]:
    """Check family H: truncation tower, odd-jump law, and all-ones certificate."""
    p = q = 1
    c = 0
    prev: dict[str, int] | None = None
    allones: list[int] = []
    tower_ok = True
    first_even_k_lowlift: int | None = None
    cert: dict[str, Any] = {}
    for n in range(1, max_n + 1):
        j = n - 1
        c = 3 ** depths[j] * c + q
        p *= 3 ** depths[j]
        q <<= 1 + depths[j + 1]
        r = ((q - c) * pow(p, -1, 2 * q)) % (2 * q)
        rb, cbit = r % q, r // q
        if rb == q - 1:
            allones.append(n)
        if n == 75:
            cert = {
                'rbar75_bits': rb.bit_length(),
                'H75': q.bit_length() - 1,
                'is_allones': rb == q - 1,
            }
        if prev is not None:
            step = r - prev['r']
            u = q // prev['q']
            if not (
                step >= 0
                and step % (2 * prev['q']) == 0
                and step // (2 * prev['q']) < u
                and rb % prev['q'] == prev['rb']
            ):
                raise AssertionError(f'truncation tower at N={n - 1}')
            k = (rb - prev['rb']) // prev['q']
            if (k % 2 != 0) != (prev['cbit'] == 1):
                raise AssertionError(f'odd-jump law at N={n - 1}')
            if prev['cbit'] == 0 and k % 2 == 0 and first_even_k_lowlift is None:
                first_even_k_lowlift = n - 1
        prev = {'r': r, 'q': q, 'rb': rb, 'cbit': cbit}
    check(
        'family H: truncation tower — r_{N+1} = r_N + 2 Q_N t_N with '
        't_N < Q_{N+1}/Q_N, and r_bar_{N+1} == r_bar_N (mod Q_N), at every index',
        tower_ok,
        {'last': max_n},
    )
    check(
        'family H: odd-jump law — the r_bar jump is Q_N times an integer '
        'whose parity equals the high-lift bit c_N, at every index',
        True,
        {'last': max_n},
    )
    check(
        'family H: the all-ones set {N : r_bar_N = Q_N - 1} is exactly the '
        'all-two prefix {1..74}',
        allones == list(range(1, 75)),
        {'allones_tail': allones[-3:]},
    )
    check(
        'family H: certificate r_bar_75 != Q_75 - 1 (with C < 2*Delta this '
        'kills the thin branch at every N >= 75: (C-Delta) is exactly '
        'equivalent to non-realization)',
        bool(cert) and not cert['is_allones'],
        cert,
    )
    convict(
        'drop the high-lift hypothesis from the odd-jump law (claim the '
        'jump multiplier is odd at every index)',
        first_even_k_lowlift is None,
        {'even_jump_at_low_lift_index': first_even_k_lowlift},
    )
    convict(
        'extend the all-ones segment past the seam (claim r_bar_75 = Q_75 - 1)',
        bool(cert and cert['is_allones']),
        cert,
    )
    return {
        'allones_segment': [allones[0], allones[-1]] if allones else [],
        'certificate': cert,
    }


def main() -> int:
    """Run all dual-completion demand-law families and write ``report.json``."""
    ap = argparse.ArgumentParser()
    ap.add_argument(
        'output_dir', nargs='?', type=Path, default=Path(__file__).with_name('output')
    )
    ap.add_argument(
        '--max-n',
        type=int,
        default=600,
        help='CARRY depth; the filed measurements use 6000',
    )
    args = ap.parse_args()
    if args.max_n < 100:
        raise SystemExit('--max-n must be at least 100')
    args.output_dir.mkdir(parents=True, exist_ok=True)

    depths = greedy_depths(args.max_n + 1)
    family_a()
    family_b(depths, args.max_n)
    scan = families_cdg(depths, args.max_n)
    twin = family_e()
    trivial = family_f(min(500, args.max_n))
    lane = family_h(depths, args.max_n)

    payload = {
        'lead': 'dual_completion_demand_law',
        'scope': 'exact integers; finite N -- computational evidence only',
        'max_n': args.max_n,
        'checks': len(CHECKS),
        'mutations_convicted': len(MUTATIONS),
        'scan': scan,
        'twin': twin,
        'trivial_word': trivial,
        'lane_closure': lane,
        'mutation_names': [m['name'] for m in MUTATIONS],
    }
    (args.output_dir / 'report.json').write_text(json.dumps(payload, indent=2) + '\n')
    print(
        f'PASS: {len(CHECKS)} check families/instances; '
        f'{len(MUTATIONS)} mutations convicted; '
        f'CARRY depth {args.max_n}; report={args.output_dir / "report.json"}'
    )
    return 0


if __name__ == '__main__':
    sys.exit(main())
