"""Finite exact evidence for L828, from the repository root.

uv run --no-sync python \
wiki/theory/g1_tower/L828_single_run_companion_cover_bound/evidence/main.py

All seeds through 10000; all potentially smaller single-block inverses.
Default and --quick have identical coverage. Expected time: a few seconds.
Dependencies: stdlib and tools; no files written. H1 is not tested.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def least_q(k: int) -> int:
    q = 1
    while 3**q <= 2**(q + k + 1):
        q += 1
    return q


def iterate(n: int, length: int) -> tuple[int, str]:
    bits = []
    for _ in range(length):
        bit = n % 2
        bits.append(str(bit))
        n = (3 * n + 1) // 2 if bit else n // 2
    return n, ''.join(bits)


def reduced_hits(n: int) -> list[tuple[int, int, int]]:
    hits = []
    for k in range(max(0, n.bit_length() - 2)):
        q = least_q(k)
        if 2**q > n:
            continue
        numerator = 2**q * (2**k * (2 * n + 1) + 1)
        quotient, remainder = divmod(numerator, 3**q)
        if remainder == 0:
            hits.append((q, k, quotient - 1))
    return hits


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    q_values = [least_q(k) for k in range(20)]
    checks.check(
        'minimal odd counts and their lower bound',
        q_values == [2, 4, 6, 7, 9, 11, 12, 14, 16, 18,
                     19, 21, 23, 24, 26, 28, 30, 31, 33, 35]
        and all(q >= k + 2 for k, q in enumerate(q_values)),
    )
    checks.check(
        'first three residue classes',
        all(
            (2**k * (2 * residue + 1) + 1) % 3**least_q(k) == 0
            for k, residue in enumerate((8, 60, 455))
        ),
    )

    membership_ok = guards_ok = slope_ok = True
    successes = []
    inverse_count = 0
    for n in range(1, 10001):
        reduced = reduced_hits(n)
        full_hits = []
        for q in range(1, n.bit_length()):
            for k in range(max(0, q - 1)):
                numerator = 2**q * (2**k * (2 * n + 1) + 1)
                quotient, remainder = divmod(numerator, 3**q)
                if remainder:
                    continue
                inverse_count += 1
                z = quotient - 1
                guards_ok &= z > 0 and iterate(z, q + k) == (
                    2 * n + 1, '1' * q + '0' * k,
                )
                slope_ok &= (z < n) == (3**q > 2**(q + k + 1))
                if z < n:
                    full_hits.append((q, k, z))
        membership_ok &= bool(reduced) == bool(full_hits)
        membership_ok &= all(row in full_hits for row in reduced)
        if reduced:
            successes.append(n)
    checks.check('reduced criterion matches all smaller inverses', membership_ok)
    checks.check('actual parity word and endpoint of every integral case', guards_ok)
    checks.check('integer contraction equals the strict slope test', slope_ok)

    count_ok = True
    for limit in (1, 2, 3, 10, 100, 1000, 10000):
        error = max(0, limit.bit_length() - 2)
        for exponent in range(7):
            modulus = 2**exponent
            counts = [0] * modulus
            for n in successes:
                if n > limit:
                    break
                counts[n % modulus] += 1
            count_ok &= all(
                6 * modulus * count <= limit + 6 * modulus * error
                for count in counts
            )
    checks.check('finite counting bound in every tested binary class', count_ok)
    checks.check('whole finite success count', len(successes) == 1252)
    checks.check(
        'named complete nonavailability controls',
        all(not reduced_hits(n) for n in (9, 25839, 4670703)),
    )
    checks.check(
        'named successful companion inverses',
        reduced_hits(17) == [(2, 0, 15)]
        and reduced_hits(303) == [(4, 1, 239)]
        and reduced_hits(492783) == [(4, 1, 389359)],
    )
    print(f'Integral inverse cases checked: {inverse_count}')
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
