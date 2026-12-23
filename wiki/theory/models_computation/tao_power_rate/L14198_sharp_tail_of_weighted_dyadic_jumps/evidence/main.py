"""Check the suffix arithmetic for the weighted dyadic jump tail.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14198_sharp_tail_of_weighted_dyadic_jumps/evidence/main.py
Allow a few seconds. Use --quick for lengths through 10 instead of 16.
Both modes enumerate all binary words and all cuts with integer arithmetic
and the repository harness. No data files are needed. The checks cover the
finite decoding and probability calculation, not the analytic tail bounds.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def check_suffixes(checker: Checker, limit: int) -> None:
    """Compare the predicted residue and the observed suffix at every hit."""
    # Bit zero is read first. Store P and the probability multiplied by 4^d.
    numerators = [[0]]
    masses = [[1]]
    for d in range(limit):
        values = numerators[d]
        numerators.append(values + [3 * value + 2**d for value in values])
        masses.append([3 * mass for mass in masses[d]] + masses[d])

    words = 0
    for j, values in enumerate(numerators):
        keys = {(u.bit_count(), value % 2**j) for u, value in enumerate(values)}
        if len(keys) != 2**j:
            checker.check(f'Injectivity at fixed count for length {j}', False)
            return
        words += len(values)
    checker.check(
        f'Fixed-count residue decoding for {words} words',
        words == 2 ** (limit + 1) - 1,
    )

    cuts = hits = 0
    witness = None
    for d in range(1, limit + 1):
        for j in range(d + 1):
            span = 2 ** (d - j)
            seen: set[tuple[int, int]] = set()
            for word, value in enumerate(numerators[d]):
                cuts += 1
                suffix, prefix = divmod(word, span)
                count = suffix.bit_count()
                base = 3**count * numerators[d - j][prefix]
                if value != base + span * numerators[j][suffix]:
                    checker.check(f'Concatenation at {(d, j, word)}', False)
                    return

                # Take the greatest integer strictly below the offset.
                x = (value - 1) // 2**d
                remainder = value - x * 2**d
                if x < 1 or remainder > span:
                    continue
                hits += 1
                predicted = (base - 1) % span + 1
                residue = ((predicted - base) // span) % 2**j
                key = prefix, count
                if (
                    remainder != predicted
                    or numerators[j][suffix] % 2**j != residue
                    or key in seen
                    or masses[j][suffix] != 3 ** (j - count)
                ):
                    checker.check(f'Suffix at {(d, j, word, x)}', False)
                    return
                seen.add(key)
                if (d, j, word) == (4, 2, 7):
                    witness = x, remainder, residue, masses[j][suffix]

    checker.check(
        f'Concatenation on {cuts} cuts and unique suffixes on {hits} hits',
        cuts == limit * 2 ** (limit + 1),
    )
    checker.check(
        'Word 1110 has offset 19/16 and suffix 10 of probability 3/16',
        witness == (1, 3, 1, 3),
    )


def main() -> int:
    """Run the finite checks at the requested maximum length."""
    args = evidence_parser('Check weighted dyadic jump suffixes.').parse_args()
    checker = Checker()
    check_suffixes(checker, 10 if args.quick else 16)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
