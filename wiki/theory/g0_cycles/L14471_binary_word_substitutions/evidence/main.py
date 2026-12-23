"""Check binary word substitutions, the two obstructions and all cells through 23.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L14471_binary_word_substitutions/evidence/main.py

Both modes check the same integer identities and census in a few seconds.
Only the standard library and the repository checker are required.
"""

from __future__ import annotations

from itertools import combinations, pairwise
from math import comb, gcd
from pathlib import Path

from tools import Checker, evidence_parser

Word = tuple[int, ...]

# Source, target, numerator and denominator of the slope.
BLOCKS = (
    ('112222', '121114', 7, 9),
    ('12112222', '11221114', 7, 9),
    ('11222122', '12111313', 7, 9),
    ('11221222', '11121124', 5, 9),
    ('11222', '12131', 37, 27),
    ('11212222', '12113212', 37, 27),
    ('11122222', '11113114', 19, 27),
)


def numerator(word: Word) -> int:
    """Evaluate the formal sum over prefix exponents."""
    total = result = 0
    for i, letter in enumerate(word):
        result += 3 ** (len(word) - i - 1) << total
        total += letter
    return result


def core(n: int) -> int:
    """Remove factors of two and three from a positive integer."""
    if n <= 0:
        raise ValueError('nonpositive source difference')
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n


def failures(checker: Checker) -> None:
    """Test all rotations against every nonbinary target in the first four-one cell."""
    d = (1 << 16) - 3**10
    admitted = set()
    targets = []
    for cuts in combinations(range(1, 16), 9):
        w = tuple(b - a for a, b in pairwise((0, *cuts, 16)))
        if max(w) >= 3:
            targets.append(numerator(w) - d)
        else:
            admitted.add(min(w[j:] + w[:j] for j in range(10)))
    checker.check('necklaces and targets', (len(admitted), len(targets)) == (22, 4795))

    excluded = set()
    for w in admitted:
        parts = {core(numerator(w[j:] + w[:j]) - d) for j in range(10)}
        if not any(t % c == 0 for c in parts for t in targets):
            excluded.add((''.join(map(str, w)), gcd(numerator(w), d)))
    checker.check(
        'exact exceptions', excluded == {('1122122122', 1), ('1122122212', 1)}
    )


def sources(k: int) -> set[tuple[int, int, int]]:
    """List every source class by growing binary prefixes beginning with one."""
    minimum = (3**k).bit_length()
    classes = set()
    counts = [0] * (2 * k)

    def visit(left: int, total: int, n: int) -> None:
        if not left:
            counts[total] += 1
            classes.add((k, total, gcd(n, (1 << total) - 3**k)))
            return
        x = 3 * n + (1 << total)
        if total + 2 * left > minimum:
            visit(left - 1, total + 1, x)
        visit(left - 1, total + 2, x)

    visit(k - 1, 1, 1)
    for a in range(minimum, 2 * k):
        if counts[a] != comb(k - 1, a - k):
            raise ArithmeticError('incomplete binary enumeration')
    return classes


def main() -> int:
    """Verify the block equations, failure classification and all target gcds."""
    evidence_parser(
        'Check the substitutions and exact gcds through length 23.'
    ).parse_args()
    checker = Checker()
    for source, target, p, q in BLOCKS:
        w = tuple(map(int, source))
        t = tuple(map(int, target))
        d = (1 << sum(w)) - 3 ** len(w)
        valid = len(t) == len(w) and sum(t) == sum(w) and max(t) >= 3 and min(t) >= 1
        identity = q * (numerator(t) - d) == p * (numerator(w) - d)
        checker.check(f'substitution for {source}', valid and identity)
    failures(checker)

    classes = set()
    for k in range(3, 24):
        classes.update(sources(k))
    checker.check(
        'cells and classes', (len({c[:2] for c in classes}), len(classes)) == (103, 297)
    )
    checker.check('length 23 witness class', (23, 37, 272927) in classes)
    path = Path(__file__).parent / 'assets' / 'targets.txt'
    rows = path.read_text(encoding='ascii').splitlines()
    targets = set()
    for row in rows:
        t = tuple(map(int, row.split()))
        if min(t) < 1 or max(t) < 3:
            raise ValueError('invalid target')
        k, a = len(t), sum(t)
        targets.add((k, a, gcd(numerator(t), (1 << a) - 3**k)))
    checker.check(
        'exact target gcd for each source class',
        len(rows) == 297 and classes == targets,
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
