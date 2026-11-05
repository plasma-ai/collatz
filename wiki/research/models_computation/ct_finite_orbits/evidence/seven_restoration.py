"""Author checks for two proposed restoration quotients.

The same-orientation witness uses the explicit two-prime source fixture
and stores its enormous mask by set positions. The opposite-orientation
checks concern exact partial-scan identities and a small repeating macro.
They do not rule out other guards, coordinate changes, or seven generators.
Every check remains active under optimized Python.
"""

from __future__ import annotations

import json
from fractions import Fraction
from math import isqrt


def require(value: object, subject: object) -> None:
    """Fail explicitly rather than relying on removable assertions."""
    if not value:
        raise RuntimeError(subject)


def valuation(value: int, prime: int) -> int:
    """Read a positive integer's valuation at the indicated prime."""
    require(value > 0, ('positive valuation input', value))
    count = 0
    while value % prime == 0:
        value //= prime
        count += 1
    return count


def same_orientation_cycle() -> dict[str, object]:
    """Check the dirty-mask interface of the seven-step doubling cycle."""
    p, q, n, D = 5711, 5167, 15, 2
    for phase_prime in (p, q):
        require(
            all(phase_prime % k for k in range(2, isqrt(phase_prime) + 1)),
            ('prime phase base', phase_prime),
        )
    d = D * p ** (n - 1) * q
    mc, mh, mw = D * p**n, 9 * q**n, 4 * p**8 * q**7
    ell, H, rw = mc - d, mh - d, mw - d
    delta = H - ell
    require(0 < delta + 1 < rw < ell, 'wrong candidate order')
    require(H - rw + 1 < ell, 'false shadows below every genuine bit')
    require(Fraction(mw, d) == 2 * Fraction(q, p) ** 6, 'wrong slope')
    require(1 < Fraction(mw, d) < Fraction(mc, d), 'wrong step precedes copy')

    real_mask = {ell, H}
    initial_mask = real_mask | {delta}
    false_mask = real_mask | {r - rw + 1 for r in initial_mask if r >= rw}
    require(
        false_mask == real_mask | {ell - rw + 1, H - rw + 1},
        'false-acceptance recurrence',
    )
    require(
        all((d + r) % p for r in false_mask - real_mask),
        'false shadows require fourteen p factors',
    )
    require(
        (d + delta) % p and (d + delta) % q, 'ordinary shadow needs fifteen factors'
    )

    # Any sufficiently large cofactor coprime to pq may be inserted.
    # It preserves these phase valuations and supplies N above the mask.
    N = p**14
    require(N * mw % d == 0, 'wrong fraction applicable')
    false_output = N * mw // d
    require(false_output == 2 * p**8 * q**6, 'wrong fraction phase and data')
    require(
        all(false_output * (d + r) % d for r in false_mask - real_mask),
        'no forced false shadow',
    )

    mask = false_mask
    N = false_output
    for step in range(6):
        require(N * mc % d == 0, ('copy applicability', step))
        require(all(N * (d + r) % d for r in mask if r < ell), ('no earlier bit', step))
        N = N * mc // d
        # At ell the accepted low one disappears without a borrow.
        mask = real_mask | {r - ell for r in mask if r > ell}
        require(mask == initial_mask, ('copy clears false shadows', step))
        require(valuation(N, p) + valuation(N, q) == 14, ('phase total', step))
    require(2 * p**14 == N, 'net data doubling')
    require(mask == initial_mask, 'mask returns exactly')
    return {
        'macro_cycle_length': 7,
        'net_data_multiplier': 2,
        'phase_total': 14,
        'wrong_fraction': str(Fraction(mw, d)),
        'false_shadow_p_residues': sorted((d + r) % p for r in false_mask - real_mask),
    }


def same_orientation_aliases() -> int:
    """Check the complete counter identity behind a false acceptance."""
    # Order: D,Y,Z,W,Q,U,V,B,K,E,T.
    kernel = (-1, 1, -1, 1, 1, 0, 0, -1, 2, -2, 0)
    count = 0
    M, d = 80, 5
    for suffix in range(1, M + 1):
        s = suffix + 1
        N, gain = 2 * M + 10, 17
        before = (N - s, s, 0, s, gain + s, d - 1, 0, M + 1 - s, M + 2 * s, 1000, 0)
        after = tuple(
            value - s * delta for value, delta in zip(before, kernel, strict=True)
        )
        expected = (N, 0, s, 0, gain, d - 1, 0, M + 1, M, 1000 + 2 * s, 0)
        require(after == expected, ('same-orientation alias', suffix))
        require(all(value >= 0 for value in before + after), 'nonnegative aliases')
        require(M + 2 * (s - 1) == M + 2 * suffix, 'false restart mask')
        count += 1
    return count


def opposite_orientation_cycle() -> dict[str, object]:
    """Check a small repeating macro in the complete opposite quotient.

    The program mask has numerators 9 and 11 over denominator 5. The
    selected partial scan lengths produce gain 100 each time. This is a
    fixed finite witness, not a claim about arbitrary batch parameters.
    """
    d, ell, H, gain = 5, 4, 6, 100
    M = 2**ell + 2**H
    stable_mask = M + 2 ** (H - ell)
    A = M
    N = d * gain + M + 20
    tested = 0
    lengths = []
    for repeat in range(10):
        residual, Q, V, total = A, 0, 0, 0
        macro_lengths = []
        for r in range(ell):
            epsilon = (residual + 1) % 2
            z = (residual + 1) // 2
            require(epsilon or V, ('earlier true acceptance', repeat, r))
            if r == ell - 1:
                w = d * gain - total
                next_V = 0
            else:
                next_V = 1
                w = z + 1
                w += (next_V - V - w) % d
            require(z < w <= N, ('legal partial length', repeat, r, z, w, N))
            extra, new_V = divmod(V + w, d)
            require(new_V == next_V, ('selected remainder', repeat, r))

            # First apply w scans/wraps, then add z(mask+restore).
            # The five coordinates are D,Y,Z,W,Q.
            at_copy = (N - w, epsilon, z, w, Q + w + extra)
            alias = (
                at_copy[0] + z,
                at_copy[1] + z,
                0,
                at_copy[3] - z,
                at_copy[4] - z,
            )
            require(alias[3] >= 1 and alias[4] >= alias[3], 'restore guard')
            require(epsilon + z <= M + 1, 'complement-counter bound')
            restored = (
                alias[0] + alias[3],
                alias[1],
                0,
                0,
                alias[4] - alias[3],
            )
            require(restored == (N, epsilon + z, 0, 0, Q + extra), 'literal endpoint')
            require(epsilon + z - 1 == residual // 2, 'next mask')
            residual //= 2
            Q += extra
            V = new_V
            total += w
            macro_lengths.append(w)
            tested += 1
        require(residual % 2 == 1 and V == 0 and gain == Q, 'selected acceptance')
        A = M + residual - 1
        require(stable_mask == A, 'mask returns')
        N += gain
        if repeat < 2:
            lengths.append(macro_lengths)
    require(lengths == [[41, 25, 15, 419], [46, 25, 15, 414]], 'explicit scan choices')
    return {
        'partial_scan_macros': 10,
        'literal_alias_checks': tested,
        'growth_per_macro': gain,
        'mask_after_first_macro': A,
        'first_two_scan_schedules': lengths,
    }


def run_checks() -> dict[str, object]:
    """Run the finite author checks for these two specific quotients."""
    return {
        'same_orientation': same_orientation_cycle(),
        'same_orientation_counter_aliases': same_orientation_aliases(),
        'opposite_orientation': opposite_orientation_cycle(),
    }


def main() -> int:
    """Run and print the finite exact checks for the two restoration proposals."""
    print(json.dumps(run_checks(), sort_keys=True))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
