"""Check the nested long-run crossing family, with every literal guard.

Run from the repository root:
  uv run --no-sync python wiki/theory/models_computation/L5834_nested_run_crossing_capture/evidence/main.py

Inputs are embedded. The base certificate uses a 6908269-bit integer.
The double-exponential subfamily is checked through its exact modular
identities; the written proof supplies the unbounded implications.
"""

from __future__ import annotations

from collections.abc import Iterator
from fractions import Fraction

from tools import Checker, evidence_parser

HEAD = 'PVPPUVVVPPVPUVVVU'
R_BASE = 2302755
R_PERIOD = 28697814
H_BASE = 1257892
H_PERIOD = 9565938


def require(condition: bool, message: str) -> None:
    """Keep mathematical guard checks active under optimization."""
    if not condition:
        raise ValueError(message)


def step(x: int) -> int:
    """Apply the literal index map."""
    return (3 * x + 1) // 2 if x % 2 else 3 * x // 4 if x % 4 == 0 else (x - 2) // 4


def inverse(x: int, word: str) -> int:
    """Replay integer inverse edges with exact guards."""
    for letter in word:
        before = x
        if letter == 'P':
            x = 4 * x + 2
        elif letter == 'U':
            require(x % 3 == 0, 'U guard')
            x = 4 * x // 3
        else:
            require(letter == 'V' and x % 3 == 2, 'V guard')
            x = (2 * x - 1) // 3
        require(step(x) == before, 'literal inverse edge')
    return x


def affine(word: str) -> tuple[Fraction, Fraction]:
    """Compose the inverse word as a rational affine map."""
    slope, offset = Fraction(1), Fraction(0)
    for letter in word:
        if letter == 'P':
            slope *= 4
            offset = 4 * offset + 2
        elif letter == 'U':
            slope *= Fraction(4, 3)
            offset *= Fraction(4, 3)
        else:
            require(letter == 'V', 'affine alphabet')
            slope *= Fraction(2, 3)
            offset = (2 * offset - 1) / 3
    return slope, offset


def affine_tails(divisions: int, binary_bound: int) -> Iterator[tuple[int, int, str]]:
    """Enumerate all tails at the given costs, retaining their exact offsets.

    A state (a,b,c) represents (2**b*y+c)/3**a. Every division needs
    at least one additional binary factor. P remains available after
    the final division while the binary bound permits it.
    """
    pending = [(0, 0, 0, '')]
    while pending:
        a, b, c, word = pending.pop()
        if b + divisions - a > binary_bound:
            continue
        if a == divisions:
            yield b, c, word
        if b + 2 + divisions - a <= binary_bound:
            pending.append((a, b + 2, 4 * c + 2 * 3**a, word + 'P'))
        if a < divisions:
            pending.append((a + 1, b + 1, 2 * c - 3**a, word + 'V'))
            if b + 1 + divisions - a <= binary_bound:
                pending.append((a + 1, b + 2, 4 * c, word + 'U'))


def cofactor_residue(h: int, bits: int) -> int:
    """Compute the stabilized cofactor residue using modular powers."""
    modulus = 1 << (h + 3 + bits)
    return ((pow(9, 1 << h, modulus) - 1) % modulus) >> (h + 3)


def intersect_even(
    c: int, bits: int, base: int = H_BASE, period: int = H_PERIOD
) -> int:
    """Intersect an even binary class with the given exponent progression."""
    modulus = 1 << bits
    require(c % 2 == 0, 'even CRT class')
    k = ((base - c) // 2) * pow(modulus // 2, -1, period // 2) % (period // 2)
    h = c + modulus * k
    if h < base + bits + 10:
        h += modulus * (period // 2)
    require(h % modulus == c % modulus and (h - base) % period == 0, 'CRT output')
    return h


def native_minimum(x: int, a: int, b: int) -> int:
    """Return an explicitly completed native cycle minimum."""
    seen: dict[int, int] = {}
    path: list[int] = []
    while x not in seen:
        require(len(path) < 10000, 'unresolved native trajectory')
        seen[x] = len(path)
        path.append(x)
        x = x // 2 if x % 2 == 0 else (a * x + b) // 2
    return min(path[seen[x] :])


def main() -> int:
    """Check the literal captures and their modular parameter families."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    check = Checker(quiet=True)
    direct = 'PVPVVUVVVVV'
    # Recover the successful post-reserve tail from its finite cost bound.
    # Here H=PV has a_H=1,b_H=3,t=0, so strict slope improvement at
    # e=8 allows exactly b<=11: 2**(3+b)<3**9.
    candidates = list(affine_tails(8, 11))
    check.check(
        'full-tail compiler retains witness', (11, -5313, 'PVVUVVVVV') in candidates
    )
    matching = [
        word
        for b, c, word in candidates
        if ((2**b * 7 - c) * pow(2 ** (3 + b), -1, 3**8)) % 3**8 == 3371
    ]
    check.check('full-tail compiler actual unit', 'PVVUVVVVV' in matching)
    check.check('direct representative', inverse(10110, direct) == 8415)
    check.check(
        'direct counts',
        (sum(letter != 'P' for letter in direct), len(direct)) == (9, 11),
    )
    check.check(
        'direct affine formula',
        affine(direct) == (Fraction(16384, 19683), Fraction(-9795, 19683)),
    )
    check.check('direct unit', 4 * pow(8, 249, 3**8) % 3**8 == 3371)
    check.check('direct r period', pow(8, 1458, 3**8) == 1)
    check.check('direct h base', pow(2, 70, 3**6) == 250)
    check.check('direct h period', pow(2, 486, 3**6) == 1)
    check.check('direct first extra division differs', inverse(-3, 'PVP') % 3 != 2)
    for r in [249, 249 + 1458]:
        original = 12 * 8**r - 3
        small = inverse(original, direct)
        check.check(
            f'direct literal endpoint {r}',
            0 <= small < original and 19683 * small == 16384 * original - 9795,
        )
        y = small
        for _ in direct:
            y = step(y)
        check.check(f'direct common future {r}', y == original)
    check.check(
        'head counts', (sum(letter != 'P' for letter in HEAD), len(HEAD)) == (11, 17)
    )
    check.check(
        'binary head count', sum(1 if letter == 'V' else 2 for letter in HEAD) == 26
    )
    check.check('guarded negative head', inverse(-3, HEAD) == -908)
    check.check('first extra guard not transferable', -908 % 3 != 2)
    check.check('ternary unit', 4 * pow(8, R_BASE - 5, 3**17) % 3**17 == 2203735)
    check.check('actual extra guards', (2**26 * 2203735 - 907) % 3**17 == 0)
    check.check('r period', pow(8, R_PERIOD, 3**17) == 1)
    word = HEAD + 'V' * 17
    slope, offset = affine(word)
    packet_slope = Fraction(9, 8) ** 5
    check.check(
        'affine original identity',
        (slope * packet_slope, slope * (3 * packet_slope - 3) + offset)
        == (Fraction(268435456, 387420489), Fraction(61238967, 387420489)),
    )
    n = (12 << (3 * R_BASE)) - 3
    x = n
    for letter in 'ou' * 5:
        require(
            ('o' if x % 2 else 'u' if x % 4 == 0 else 'p') == letter, 'packet guard'
        )
        x = step(x)
    m = inverse(x, word)
    check.check('original size', n.bit_length() == 6908269)
    check.check(
        'literal smaller endpoint',
        0 <= m < n and 387420489 * m == 268435456 * n + 61238967,
    )
    y = m
    for _ in word:
        y = step(y)
    check.check('literal common future', y == x)
    check.check('h base', pow(2, H_BASE, 3**15) == R_BASE + 1)
    check.check('h period', pow(2, H_PERIOD, 3**15) == 1)
    for h in [H_BASE, H_BASE + H_PERIOD, H_BASE + 2 * H_PERIOD]:
        check.check(f'h to r {h}', (pow(2, h, R_PERIOD) - 1 - R_BASE) % R_PERIOD == 0)
    for bits in range(2, 13):
        for c in range(0, 1 << bits, 2):
            h = intersect_even(c, bits)
            check.check(
                f'binary h intersection {bits},{c}',
                h % (1 << bits) == c
                and (pow(2, h, R_PERIOD) - 1 - R_BASE) % R_PERIOD == 0,
            )
            h = intersect_even(c, bits, 70, 486)
            check.check(
                f'direct binary h intersection {bits},{c}',
                h % (1 << bits) == c and (pow(2, h, 1458) - 1 - 249) % 1458 == 0,
            )
    root, modulus = 0, 2
    for s in range(1, 25):
        bits = s + 2
        stable = cofactor_residue(s, bits)
        if s > 1:
            good = [
                h
                for h in [root, root + modulus]
                if (pow(3, h + 3, 1 << bits) * stable + 1) % (1 << bits) == 0
            ]
            require(len(good) == 1, 'unique even binary root lift')
            root = good[0]
            modulus *= 2
        check.check(
            f'nested run residue {s}',
            modulus == 1 << s
            and (pow(3, root + 3, 1 << bits) * stable + 1) % (1 << bits) == 0,
        )
        h = intersect_even(root, s)
        check.check(
            f'captured nested run {s}',
            h >= s
            and (pow(3, h + 3, 1 << bits) * stable + 1) % (1 << bits) == 0
            and (pow(2, h, R_PERIOD) - 1 - R_BASE) % R_PERIOD == 0,
        )
        h = intersect_even(root, s, 70, 486)
        check.check(
            f'direct captured nested run {s}',
            h >= s
            and (pow(3, h + 3, 1 << bits) * stable + 1) % (1 << bits) == 0
            and (pow(2, h, 1458) - 1 - 249) % 1458 == 0,
        )
    check.check('literal section identity', inverse(6, 'UV') == 5)
    check.check(
        'native controls',
        (
            native_minimum(20, 3, -1),
            native_minimum(17, 3, -1),
            native_minimum(20, 5, 1),
            native_minimum(17, 5, 1),
        )
        == (5, 17, 13, 17),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
