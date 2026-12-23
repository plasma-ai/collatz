"""Check the gap classes and the cost on successful starts.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14209_moments_of_the_cost_on_successful_starts/evidence/main.py
Allow a few seconds. Use exact arithmetic on all gap words of total at
most 12 and three lifts per word. Check the shifted differences on a
finite probability law on odd starts below 128 through eight returns.
Use --quick for totals through 8 and odds below 32 through four returns.
Only the repository tools and standard library are needed. These finite
tests do not verify the limits or the infinite sums.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction as F
from itertools import pairwise, product
from math import comb, prod

from tools import Checker, evidence_parser, parity_word, syr_step, word_affine


def check_words(checker: Checker, limit: int) -> None:
    """Recover the least source by the shortcut congruence and replay odd steps."""
    count = 0
    hits = {}
    for s in range(1, limit + 1):
        spacing = 2 ** (s + 1)
        for tail in product((0, 1), repeat=s - 1):
            bits = (1, *tail)
            q, offset = word_affine(bits)
            least = ((2**s - offset) * pow(3**q, -1, spacing)) % spacing
            # The other lift keeps all s departures but misses the final odd bit.
            if parity_word(least + 2**s, s + 1) != (*bits, 0):
                checker.check(f'Opposite lift for {bits}', False)
                return

            cuts = [i for i, bit in enumerate((*bits, 1)) if bit]
            gaps = tuple(j - i for i, j in pairwise(cuts))
            for lift in range(3):
                b = least + lift * spacing
                x, factors, m = b, F(1), 0
                for gap in gaps:
                    if x != 1:
                        factors *= F(4 * x, 3 * x + 1)
                        m += 1
                    x, actual = syr_step(x)
                    if actual != gap:
                        checker.check(f'Gaps for {b} in class {gaps}', False)
                        return

                # The common factor c cancels. Stop the product at the first hit
                # but take the total number of halvings over the complete word.
                base = F(4**s, 16**q * b**2)
                if base * (x * factors) ** 2 != 1 or not (
                    F(6, 5) ** m <= factors <= F(4, 3) ** m
                ):
                    checker.check(f'Cost for {b} at depth {q}', False)
                    return
                if b in (1, 3) and q == 3:
                    hits[b] = gaps, x, m, base
                count += 1

    checker.check(
        f'Three lifts of each of {2**limit - 1} words of total at most {limit}',
        count == 3 * (2**limit - 1),
    )
    checker.check(
        'Costs at one and three after continuing at one',
        hits == {1: ((2, 2, 2), 1, 0, F(1)), 3: ((1, 4, 2), 1, 2, F(4, 9))},
    )


def check_differences(checker: Checker, bound: int, depth: int) -> None:
    """Test the power normalization and binomial identity with a finite law."""
    odds = range(1, bound, 2)
    c = 1 / sum(F(1, b**2) for b in odds)
    states = {b: b for b in odds}
    words: dict[int, tuple[int, ...]] = {b: () for b in odds}
    for q in range(1, depth + 1):
        masses: dict[tuple[int, ...], F] = defaultdict(F)
        for b in odds:
            states[b], gap = syr_step(states[b])
            words[b] += (gap,)
            masses[words[b]] += c / b**2

        # Evaluate the likelihood moments on grouped words under the gap law.
        moments = [F(0) for _ in range(9)]
        for word, mass in masses.items():
            p = prod(F(3, 4**r) for r in word)
            for v in range(1, 9):
                moments[v] += F(3, 16) ** (q * v) * p * (mass / p) ** (1 + v)

        # Evaluate the other side directly on the individual sources.
        scales = {b: F(4 ** sum(words[b]), 16**q) for b in odds}
        individual = sum((c / b**2) ** 2 * scales[b] for b in odds)
        checker.check(
            f'Replacement error at exponent one for q={q}',
            0 <= moments[1] - individual <= c / 3**q,
        )
        for u in (1, 2):
            powers = {b: (masses[words[b]] * scales[b]) ** u for b in odds}
            for k in (1, 2, 3):
                difference = sum(
                    (-1) ** j * comb(k, j) * moments[(j + 1) * u] for j in range(k + 1)
                )
                expected = sum(
                    c / b**2 * t * ((1 - t) / u) ** k for b, t in powers.items()
                )
                checker.check(
                    f'Shifted difference at q={q}, u={u}, k={k}, odd starts below {bound}',
                    difference / u**k == expected,
                )


def main() -> int:
    """Check the progression lifts and the finite differences in both modes."""
    args = evidence_parser('Check the cost on successful starts.').parse_args()
    checker = Checker()
    check_words(checker, 8 if args.quick else 12)
    check_differences(checker, 32 if args.quick else 128, 4 if args.quick else 8)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
