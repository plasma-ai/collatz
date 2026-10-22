"""Exact finite controls for L785; default and --quick agree.

From the repository root, use uv run --no-sync python with this path.
Only stdlib and tools are needed; no files are written. Literal parity
iteration, finite language enumeration and columnwise carry addition
are compared with the proof identities. No finite prefix is declared
an infinite survivor.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def prefix(x: int, length: int) -> tuple[int, ...]:
    """Return the literal shortcut parity prefix."""
    bits = []
    for _ in range(length):
        b = x % 2
        bits.append(b)
        x = (3 * x + 1) // 2 if b else x // 2
    return tuple(bits)


def avoids(word: tuple[int, ...], bound: int) -> bool:
    """Test avoidance of a run longer than the fixed ceiling."""
    run = 0
    for bit in word:
        run = run + 1 if bit else 0
        if run > bound:
            return False
    return True


def valuation(x: int) -> int:
    """Return the two-adic valuation of a positive integer."""
    return (x & -x).bit_length() - 1


def carries(a: int, b: int) -> int:
    """Count actual outgoing carries in binary column addition."""
    incoming = total = 0
    while a or b or incoming:
        incoming = ((a & 1) + (b & 1) + incoming) // 2
        total += incoming
        a >>= 1
        b >>= 1
    return total


def main() -> int:
    """Run the finite controls and propagate the explicit verdict."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    pinning = occupancy = True
    for j in range(13):
        words = [prefix(x, j) for x in range(2**j, 2 ** (j + 1))]
        pinning &= len(set(words)) == 2**j
        pinning &= all(prefix(x, j) == prefix(x + 2**j, j)
                       for x in range(2**j))
        for bound in range(1, 6):
            direct = sum(avoids(w, bound) for w in product((0, 1), repeat=j))
            occupancy &= sum(avoids(w, bound) for w in words) == direct
    checks.check('literal parity cylinders and one representative per block', pinning)
    checks.check('finite avoidance cover equals the binary language count', occupancy)

    mass = True
    for bound in range(1, 9):
        z = Fraction(1, 2)
        value = sum(z**k for k in range(bound + 1)) / (
            1 - sum(z**k for k in range(1, bound + 2)))
        mass &= value == 2 ** (bound + 2) - 2
        mass &= value < 2 ** (bound + 3) - 6
    checks.check('exact generating-function evaluation and stronger constant', mass)
    checks.check('strict rational comparison for the Cesaro gap', 2**317 > 3**200)

    ledger = growth = runs = True
    for x in range(1, 2**14, 2):
        t = valuation(x + 1)
        c = carries(2 * x, x + 1)
        y = (3 * x + 1) >> valuation(3 * x + 1)
        ledger &= y.bit_count() == 2 * x.bit_count() + 1 - t - c
        growth &= 2 * (y + 1) <= 3 * (x + 1)
        runs &= prefix(x, t + 1) == (1,) * t + (0,)
    checks.check('Kummer formula against columnwise carry simulation', ledger)
    checks.check('odd-step growth bound including x=1', growth)
    checks.check('depth equals consecutive odd shortcut run length', runs)

    telescope = True
    for seed in (1, 3, 7, 27, 255, 871):
        x = seed
        lhs = toll = 0
        for _ in range(100):
            t = valuation(x + 1)
            lhs += x.bit_count() - carries(2 * x, x + 1)
            toll += t - 1
            x = (3 * x + 1) >> valuation(3 * x + 1)
            telescope &= lhs == x.bit_count() - seed.bit_count() + toll
    checks.check('exact undiscounted carry telescope on reference prefixes', telescope)
    checks.check('mutation: current depth alone does not give a future ceiling',
                 valuation(9 + 1) == 1 and prefix(9, 3) == (1, 0, 1)
                 and valuation(7 + 1) == 3)
    checks.check('mutation: allowing B+1 ones changes the forbidden boundary',
                 not avoids((1, 1), 1) and avoids((1, 1), 2))
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
