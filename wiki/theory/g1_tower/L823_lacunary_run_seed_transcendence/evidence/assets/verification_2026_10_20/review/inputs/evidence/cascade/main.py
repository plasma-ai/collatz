"""Exact finite controls for the cascade seed irrationality argument.

Run from the repository root with uv run --no-sync python and this path.
Default and --quick both check nine literal blocks at 16384 bits and 128
compressed blocks. Runtime is a few seconds; no files are written.

Checks the literal recurrence, finite seed telescope, last-three-run offset,
and conservative rational-height margin. Constant and offset mutations must
be detected. These are convention checks, not an irrationality algorithm or
a verification of the infinite source theorem.
"""

from __future__ import annotations

from itertools import pairwise

from tools import Checker, evidence_parser


def cascade(index: int) -> tuple[int, int, list[int]]:
    """Generate one finite cascade in generation order."""
    length = 2 ** (index + 4)
    cutoff = 25 * (index + 1)
    headroom = 3 * length
    generated = []
    while headroom > cutoff:
        depth = (headroom - 3) // 5
        if depth <= 0:
            raise ValueError('nonpositive cascade depth')
        generated.append(depth)
        headroom -= 2 * depth + 2
    return length, headroom, generated


def geometry(checks: Checker) -> list[int]:
    """Check compressed integer geometry and retain the first nine blocks."""
    position = ones = zeros = 0
    word: list[int] = []
    identities = []
    offsets = []
    mutations = []
    valuation_orders = []
    margins = []
    for index in range(1, 129):
        length, terminal, generated = cascade(index)
        start_block = position
        runs = []
        for depth in [*reversed(generated), length]:
            position += 1
            start, prior = position, ones
            position += depth
            ones += depth
            runs.append((start, position, prior, ones))
            if index <= 9:
                word.extend([0] + [1] * depth)
        anchor_start = runs[-1][0]
        zeros += len(runs)
        identities.append(
            2 * sum(generated) == 3 * length - terminal - 2 * len(generated)
            and anchor_start - start_block == (3 * length - terminal) // 2 + 1
            and position - start_block == (5 * length - terminal) // 2 + 1
            and position - ones == zeros
        )
        if len(generated) >= 2:
            start, endpoint, prior, _ = runs[-3]
            first, second = generated[:2]
            offsets.append(start == anchor_start - first - second - 2)
            mutations.append(start != anchor_start - first - second - 1)
            valuation_orders.append(endpoint < runs[-2][1] < runs[-1][1])
            # Five times the binary logarithmic height bounds. The fixed
            # rational-value-dependent additive constant is not computed.
            tail_height_scaled = 8 * prior
            tuple_height_scaled = tail_height_scaled + 8 * sum(
                item[1] for item in runs[-3:]
            )
            margin_scaled = (
                5000 * position - 1000 * tail_height_scaled - tuple_height_scaled
            )
            if index >= 16:
                margins.append(margin_scaled > 0)
    checks.check(
        '128 exact compressed block and zero-count identities', all(identities)
    )
    checks.check('last-three-run start offsets', bool(offsets) and all(offsets))
    checks.check('offset +1 mutations detected', bool(mutations) and all(mutations))
    checks.check('strict order of selected valuations', all(valuation_orders))
    checks.check('conservative sampled margins on blocks 16..128', all(margins))
    checks.check('nine-block length is 40302', len(word) == 40302)
    checks.check('literal word begins with zero', word[0] == 0)
    checks.check('all zeros isolated', all(a or b for a, b in pairwise(word)))
    return word


def telescope(checks: Checker, word: list[int]) -> None:
    """Compare the direct per-one sum and every finite run-end identity."""
    precision = 16384
    modulus = 1 << precision
    modulus_inverse_mod3 = pow(modulus, -1, 3)
    inverse_power = 1
    literal = 0
    run_start = None
    endpoints = []
    terms = []
    identities = []
    mutations = []
    for position, bit in enumerate([*word, 0]):
        if bit:
            if run_start is None:
                run_start = position
            # Division by 3 modulo 2^precision with a small correction
            # avoids a full-size modular product at every odd letter.
            correction = (-inverse_power * modulus_inverse_mod3) % 3
            inverse_power = (inverse_power + correction * modulus) // 3
            if position < precision:
                literal = (literal + (inverse_power << position)) % modulus
        elif run_start is not None:
            term = (
                ((1 << position) * inverse_power) % modulus
                if position < precision
                else 0
            )
            endpoints.append(position)
            terms.append(term)
            rhs = (2 + sum(terms[:-1]) - terms[-1]) % modulus
            identities.append(rhs == literal)
            mutations.append((rhs + 1) % modulus != literal)
            run_start = None
    checks.check('55 one-runs in the literal sample', len(endpoints) == 55)
    checks.check('all run-end telescopes at 16384 bits', all(identities))
    checks.check('seed constant +1 mutations detected', all(mutations))
    checks.check(
        'unique least valuation ordering',
        all(a < b for a, b in pairwise(endpoints)),
    )


def main() -> int:
    """Run the complete declared finite sample and return a strict status."""
    evidence_parser(__doc__ or '').parse_args()
    checks = Checker()
    word = geometry(checks)
    telescope(checks, word)
    checks.check('rational logarithm certificate', 3**5 < 2**8)
    checks.check('positive asymptotic height margin', 5 * 125 - 8 * 76 == 17)
    checks.check('three-run ratio exceeds 8/5', 125 * 5 > 76 * 8)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
