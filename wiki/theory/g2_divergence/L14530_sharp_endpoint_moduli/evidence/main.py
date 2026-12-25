"""Check the partial moduli and the mass 17 example.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L14530_sharp_endpoint_moduli/evidence/main.py

Allow a few seconds with the standard library and repository harness.
Use integer arithmetic for masses 1 to 16 through width six, or four
with --quick. Both modes check the width eight boundary and the orbit from 4331.
The finite grid does not cover arbitrary widths.
"""

from __future__ import annotations

from itertools import pairwise

from tools import Checker, evidence_parser


def predicted(n: int, m: int, p: int, q: int) -> bool:
    """Return whether the endpoint criterion forces every digit to vanish."""
    if p + q < n:
        return False
    forward = 0
    for _ in range(p):
        forward = (9 * forward + m) // 8
    backward = min(n - p, max(0, m - 8))
    return 9 ** (p + q - n) > forward + backward


def weighted_sums(n: int, m: int) -> tuple[bytes, int]:
    """Mark sums attained at least once and at least twice by lists in [0,m]."""
    once, twice = 1, 0
    for i in range(n):
        step = 8**i * 9 ** (n - 1 - i)
        seen, repeated = 0, 0
        for digit in range(m + 1):
            offset = step * digit
            shifted = once << offset
            repeated |= (twice << offset) | (seen & shifted)
            seen |= shifted
        once, twice = seen, repeated
    return once.to_bytes((once.bit_length() + 7) // 8, 'little'), twice


def check_moduli(checker: Checker, limit: int) -> None:
    """Compare all exponent pairs with a direct count of weighted sums."""
    count = 0
    failures = []
    for n in range(1, limit + 1):
        total = 9**n - 8**n
        for m in range(1, 17):
            sums, twice = weighted_sums(n, m)
            # A constant list already attains c * total. Any second list
            # there gives a nonzero digit vector of weighted sum zero.
            duplicate = any((twice >> (c * total)) & 1 for c in range(m + 1))
            for p in range(n + 1):
                for q in range(n + 1):
                    modulus = 8**p * 9**q
                    # Reflecting each digit and c about m/2 reverses the sign.
                    hit = duplicate or any(
                        sums[s // 8] & (1 << (s % 8))
                        for c in range(m + 1)
                        for s in range(c * total + modulus, m * total + 1, modulus)
                    )
                    if predicted(n, m, p, q) == hit:
                        failures.append((n, m, p, q))
                    count += 1
    checker.check('exponent grid size', count == (864 if limit == 4 else 2224))
    checker.check(
        f'criterion on {count} parameter choices', not failures, str(failures[:1])
    )


def check_examples(checker: Checker) -> None:
    """Realize the width eight boundary and read the mass 17 shortcut parities."""
    # Row j has a one in column i exactly when j is below the target sum.
    digits = range(16, 8, -1)
    tape = [int(j < d) for j in range(16) for d in digits]
    length = len(tape)
    weight = sum(e * 8**i * 9 ** (length - 1 - i) for i, e in enumerate(tape))
    start = weight * pow(9**length, -1, 8**length) % 8**length
    states = [start]
    for _ in tape:
        states.append(states[-1] + states[-1] // 8)
    checker.check(
        'finite binary tape', start >= 2 and [v % 8 for v in states[:-1]] == tape
    )
    entrance = sum(states[:-1:8])
    terminal = sum(states[8::8])
    checker.check('width eight endpoints', entrance % 16 == 8 and terminal % 9**8 == 0)
    checker.check(
        'width eight difference', 9**8 * entrance - 8**8 * terminal == 8 * 9**8
    )

    x = 4331
    states = [(x + 7) // 2]
    words = []
    for _ in range(4):
        word = ''
        for _ in range(3):
            word += str(x % 2)
            x = x // 2 if x % 2 == 0 else (3 * x + 1) // 2
        words.append(word)
        states.append((x + 7) // 2)
    checker.check(
        'shortcut blocks', words == ['110', '101', '110', '101'] and x % 2 == 1
    )
    checker.check('binary states', states == [2169, 2440, 2745, 3088, 3474])
    values = [8 * states[i] + 9 * states[i + 2] - 9 for i in range(3)]
    checker.check('mass 17 endpoints', values == [657 * 64, 47303, 657 * 81])
    checker.check(
        'mass 17 digits', [9 * a - 8 * b for a, b in pairwise(values)] == [8, -9]
    )


def main() -> int:
    """Run the finite checks and report the width limit."""
    args = evidence_parser('Check the endpoint divisibility bounds.').parse_args()
    checker = Checker()
    limit = 4 if args.quick else 6
    print(f'Widths 1 to {limit}, masses 1 to 16, both exponents 0 to the width')
    check_moduli(checker, limit)
    check_examples(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
