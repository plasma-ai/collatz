"""Exact first tests for the remaining fixed-source proposals.

All retained checks use explicit exceptions and survive Python optimization.
Decimal tail endpoints are displays of recomputed rational bounds, not
outward-rounded certificates. No cached outputs or private paths are read.

No finite sample asserts divergence or an infinite pd property. Infinite pd
claims for the completed words use their explicit power-of-two tails.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction as Q
from itertools import pairwise
from math import isqrt, log2
from typing import Any


def require(condition: bool, message: str) -> None:
    """Keep exact checks active under optimized Python."""
    if not condition:
        raise RuntimeError(message)


def v2(n: int) -> int:
    """Return the two-adic valuation of a nonzero integer."""
    require(n != 0, 'two-adic valuation requires a nonzero integer')
    return (abs(n) & -abs(n)).bit_length() - 1


def step(n: int, a: int = 3, c: int = 1) -> int:
    """Apply one exact positive integer shortcut step."""
    return n // 2 if n % 2 == 0 else (a * n + c) // 2


def affine(word: list[int]) -> tuple[int, int, int]:
    """Return A, B and length in the identity 2^L*x_L=A*n+B."""
    B, A = (0, 1)
    for t, bit in enumerate(word):
        if bit:
            B = 3 * B + (1 << t)
            A *= 3
    return (A, B, len(word))


def fourth_moment(xs: list[int]) -> int:
    """Count all joint time and spatial additive quadruples."""
    sums = Counter(((i + j, x + y) for i, x in enumerate(xs) for j, y in enumerate(xs)))
    return sum(m * m for m in sums.values())


def repaired_kick_test() -> dict[str, Any]:
    """Check the fixed seed and both defect conventions on six runs."""
    lengths = [2, 3, 8, 16, 64, 128]
    xs, ends = ([], [])
    for j, ell in enumerate(lengths):
        run = [(4 * j + 5) << i for i in range(ell, -1, -1)]
        require(
            fourth_moment(run) == 2 * (ell + 1) ** 2 - (ell + 1),
            'halving run has the exact binary fourth moment',
        )
        xs += run
        ends.append(len(xs))
    defects = [t for t in range(len(xs) - 1) if step(xs[t]) != xs[t + 1]]
    require(
        xs[0] == 20 and len(set(xs)) == len(xs),
        'xs[0] == 20 and len(set(xs)) == len(xs)',
    )
    require(
        defects == [e - 1 for e in ends[:-1]], 'defects == [e - 1 for e in ends[:-1]]'
    )
    rows = []
    for j, cut in enumerate(ends[:-1]):
        internal = sum(t < cut - 1 for t in defects)
        including_terminal = sum(t < cut for t in defects)
        require(
            internal == j and including_terminal == j + 1,
            'internal == j and including_terminal == j + 1',
        )
        rows.append(
            {
                'cut': cut,
                'internal_defects': internal,
                'defects_t_less_than_cut': including_terminal,
            }
        )
    for t, x in enumerate(xs):
        if x % 4 == 0:
            require(
                all((v2(y + 1) <= 2 * h // 3 for h, y in enumerate(xs[t:]))),
                'all((v2(y + 1) <= 2 * h // 3 for h, y in enumerate(xs[t:])))',
            )
    return {
        'fixed_seed': 20,
        'lengths': lengths,
        'cuts': rows,
        'pd_scope': 'finite prefix; infinite argument uses depths <= 1',
    }


def continuity_test() -> dict[str, Any]:
    """Check quadratic-tape moments and actual-source quadrature majorants."""
    rows = []
    for N in [3, 8, 20, 64]:
        xs = [4 * (t + 5) ** 2 + 1 for t in range(N)]
        require(all(v2(x + 1) == 1 for x in xs), 'all((v2(x + 1) == 1 for x in xs))')
        require(
            all((2 * (y + 1) <= 3 * (x + 1) for x, y in pairwise(xs))),
            'all((2 * (y + 1) <= 3 * (x + 1) for x, y in pairwise(xs)))',
        )
        fourth = fourth_moment(xs)
        require(fourth == 2 * N * N - N, 'fourth == 2 * N * N - N')
        rows.append(
            {
                'N': N,
                'fourth_moment': fourth,
                'sum_exponents': sum(xs),
                'maximum_exponent': max(xs),
            }
        )
    require(
        step(101) == 152 and 4 * 6**2 + 1 == 145,
        'step(101) == 152 and 4 * 6 ** 2 + 1 == 145',
    )
    for n in [1, 3, 5, 27, 101, 2**40]:
        x, total = (n, 0)
        for N in range(1, 81):
            total += x
            require(
                total < 2 * (n + 1) * Q(3, 2) ** N, 'total < 2 * (n + 1) * Q(3, 2) ** N'
            )
            x = step(x)
    return {
        'quadratic_tape_seed': 101,
        'wrong_successor': 145,
        'actual_successor': 152,
        'exact_moments': rows,
        'quadrature_error': '<= pi * sum(x_t) / 2^q',
        'ternary_q_equals_N_error': '< 2*pi*(n+1)*(3/4)^N',
        'quinary_bound_factor': '(5/4)^N; no decay from this bound',
    }


def complete_word(word: list[int]) -> tuple[int, list[int], int, int, int]:
    """Construct and verify a prefix ending at a power of two."""
    A, B, ell = affine(word)
    require(A % 3 == 0 and B % 3 != 0, 'A % 3 == 0 and B % 3 != 0')
    power = pow(2, ell, A)
    period = 2 * A // 3
    r = 0
    while power != B % A:
        power = 2 * power % A
        r += 1
        require(r <= period, 'r <= period')
    if r == 0:
        r += period
    n = ((1 << r + ell) - B) // A
    require(n > 0 and A * n + B == 1 << r + ell, 'n > 0 and A * n + B == 1 << r + ell')
    x, xs = (n, [])
    for bit in word:
        require(x % 2 == bit, 'x % 2 == bit')
        xs.append(x)
        x = step(x)
    require(x == 1 << r, 'x == 1 << r')
    return (n, xs, r, A, B)


def second_depth_test() -> list[dict[str, Any]]:
    """Check four complete basins with large secondary depth at time four."""
    rows = []
    for k in [2, 3, 4, 5]:
        word = [1, 1, 0, 0] + [1, 1, 0] * k
        n, xs, r, A, B = complete_word(word)
        depths = [v2(x + 1) for x in xs]
        secondary = [v2(x + 5) // 3 for x in xs]
        require(
            max(depths) == 2 and depths[0] == 2, 'max(depths) == 2 and depths[0] == 2'
        )
        require(
            secondary[0] == 1 and secondary[4] == k,
            'secondary[0] == 1 and secondary[4] == k',
        )
        rows.append(
            {
                'k': k,
                'word': '1100(110)^k',
                'tail_power': r,
                'seed_formula': f'(2^({r + len(word)})-{B})/{A}',
                'seed_bit_length': n.bit_length(),
                'initial_depth': depths[0],
                'maximum_whole_orbit_depth': 2,
                'secondary_depth_at_0': secondary[0],
                'secondary_depth_at_4': secondary[4],
                'proposed_slope_2_over_3_bound_at_4': 3,
                'violates_proposed_secondary_pd_bound': k > 3,
            }
        )
    return rows


def stage(j: int, family: str) -> dict[str, Any]:
    """Build one exact formal stage and its affine tail parameters."""
    if family.startswith('L4901'):
        D = j + 8
        count = 1 if family.endswith('k1') else 2
        head = ([1] * D + [0]) * count
        base = head + [1, 1, 0] * (D + 1)
        e, stride = (1, 1)
    else:
        D = 8 + isqrt(j)
        head = []
        for d in [D, D + 1, D + 2, D + 3]:
            head += [1] * d + [0]
        base = head + [1, 1, 0] * (D + 1)
        e, stride = (2, 6)
    odd = sum(base)
    while 3 ** (odd + 1) >= 4 * 2 ** (len(base) + e + stride):
        e += stride
    word = base + [0] * e
    A, B, ell = affine(word)
    lam, W = (Q(A, 1 << ell), Q(B, A))
    require(lam >= Q(4, 3) and 0 < W < Q(7, 5), 'lam >= Q(4, 3) and 0 < W < Q(7, 5)')
    return {
        'word': word,
        'anchor': len(head),
        'A': A,
        'B': B,
        'ell': ell,
        'lambda': lam,
        'W': W,
    }


def reconstruction_and_places() -> dict[str, Any]:
    """Recompute formal residues, rational tail bounds and actual seeds."""
    families = ['L4901_k1', 'L4901_k2', 'L4902']
    reports = []
    for family in families:
        stages = [stage(j, family) for j in range(64)]
        lo, hi = (Q(0), Q(6))
        tails = {}
        for j in range(len(stages) - 1, -1, -1):
            st = stages[j]
            lo = st['W'] + lo / st['lambda']
            hi = st['W'] + hi / st['lambda']
            if j < 8:
                tails[j] = (lo, hi)
        A, B, t = (1, 0, 0)
        anchors, residues = ([], [])
        old_residue, old_t = (None, None)
        for j, st in enumerate(stages[:8]):
            a, b, ell = affine(st['word'][: st['anchor']])
            tl, th = tails[j]
            tl = Q(a, 1 << ell) * tl - Q(b, 1 << ell)
            th = Q(a, 1 << ell) * th - Q(b, 1 << ell)
            require(tl >= Q(1, 3), 'current odd contribution is at least one third')
            for local, bit in enumerate(st['word']):
                if local == st['anchor']:
                    numerator = 3 * A + B
                    require(
                        v2(numerator) == 2 and numerator % 3 != 0,
                        'v2(numerator) == 2 and numerator % 3 != 0',
                    )
                    anchors.append(
                        {
                            'stage': j,
                            'time': t,
                            'v2_formal_real_state': 2 - t,
                            'v3_formal_real_state': 0,
                            'tau_lower_display': float(tl),
                            'tau_upper_display': float(th),
                            'log2_place_product_lower_display': log2(float(tl)) + t - 2,
                            'log2_place_product_upper_display': log2(float(th)) + t - 2,
                        }
                    )
                if bit:
                    B = 3 * B + (1 << t)
                    A *= 3
                t += 1
            modulus = 1 << t
            residue = -B * pow(A, -1, modulus) % modulus
            if old_residue is not None:
                require(
                    residue % (1 << old_t) == old_residue,
                    'residue % (1 << old_t) == old_residue',
                )
            residues.append(
                {
                    'stage': j,
                    'length': t,
                    'residue_bit_length': residue.bit_length(),
                    'new_bits_since_last_stage': residue != old_residue,
                }
            )
            old_residue, old_t = (residue, t)
        reports.append(
            {
                'family': family,
                'residues': residues,
                'formal_real_place_products': anchors,
            }
        )
    actual = []
    for n in [1, 3, 27, (4**8 - 1) // 3, 2**30]:
        x, bits = (n, [])
        for _ in range(128):
            bits.append(x % 2)
            x = step(x)
        A, B, ell = affine(bits)
        residue = -B * pow(A, -1, 1 << ell) % (1 << ell)
        require(residue == n, 'residue == n')
        actual.append({'seed': n, 'length': ell, 'residue_equals_seed': True})
    return {
        'formal': reports,
        'complete_actual_reconstruction_tests': actual,
        'scope': 'formal residue growth is finite evidence only',
    }


def controls() -> dict[str, Any]:
    """Accept complete ternary basins and a signed cycle; retain a finite quinary test."""
    for n in [1, 3, 27] + [(4**j - 1) // 3 for j in range(1, 9)]:
        seen, x = (set(), n)
        for _ in range(10000):
            if x in seen:
                break
            seen.add(x)
            x = step(x)
        else:
            raise RuntimeError('Control did not close in its finite budget')
        require(x in {1, 2}, 'x in {1, 2}')
    x = 5
    signed = []
    for _ in range(3):
        signed.append(x)
        x = step(x, c=-1)
    require(signed == [5, 7, 10] and x == 5, 'signed == [5, 7, 10] and x == 5')
    quinary, x = ([], 7)
    for _ in range(24):
        quinary.append(x)
        x = step(x, a=5)
    require(x == 68354, 'x == 68354')
    return {
        'complete_ternary_controls_passed': True,
        'signed_cycle': signed,
        'quinary_endpoint_after_24_steps': x,
        'quinary_scope': 'finite trajectory only',
    }


def dyadic_transfer_controls() -> int:
    """Compare every coefficient, with both endpoints, on declared controls."""
    count = 0
    sources = [(3, 1, n) for n in (1, 3, 27, (4**8 - 1) // 3)]
    sources += [(3, -1, 5), (5, 1, 7)]
    for a, c, seed in sources:
        for length in (1, 2, 3, 8, 24):
            x, xs = seed, []
            for _ in range(length):
                xs.append(x)
                x = step(x, a, c)
            coefficients = Counter()
            coefficients[(0, 2 * seed)] -= 2
            coefficients[(length, 2 * x)] += 2
            for t, y in enumerate(xs):
                coefficients[(t, 2 * y)] += 2
                coefficients[(t + 1, y)] -= 1 + (-1) ** y
                coefficients[(t + 1, a * y + c)] -= 1 - (-1) ** y
            require(
                all(v == 0 for v in coefficients.values()),
                'finite dyadic transfer keeps its source and terminal',
            )
            count += 1
    return count


def run_checks() -> dict[str, Any]:
    """Run the declared exact finite domain without cached inputs."""
    return {
        'kick_quantifiers': repaired_kick_test(),
        'continuity_and_dyadic_quadrature': continuity_test(),
        'secondary_depth': second_depth_test(),
        'reconstruction_and_places': reconstruction_and_places(),
        'dyadic_transfer_identities': dyadic_transfer_controls(),
        'controls': controls(),
    }
