"""Replay symbolic odd-run productions and their stated infinite-family guards.

Run from the repository root:
  uv run --no-sync python wiki/theory/models_computation/L5833_symbolic_odd_run_capture/evidence/main.py

Inputs are embedded. Finite checks support the written all-parameter proof;
they do not test coverage of every tail or every original integer.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser


def require(condition: bool, message: str) -> None:
    """Keep mathematical guard checks active under optimization."""
    if not condition:
        raise ValueError(message)


def step(x: int) -> int:
    """Apply the literal index map."""
    return (3 * x + 1) // 2 if x % 2 else 3 * x // 4 if x % 4 == 0 else (x - 2) // 4


def forward(x: int, word: str) -> int:
    """Replay a forward word with every parity guard."""
    for letter in word:
        actual = 'o' if x % 2 else 'u' if x % 4 == 0 else 'p'
        require(actual == letter, 'literal forward guard')
        x = step(x)
    return x


def inverse(x: int, word: str) -> int:
    """Replay nonnegative inverse edges with every divisibility guard."""
    for letter in word:
        before = x
        if letter == 'P':
            x = 4 * x + 2
        elif letter == 'U':
            require(x % 3 == 0, 'integer U guard')
            x = 4 * x // 3
        else:
            require(letter == 'V' and x % 3 == 2, 'integer V guard')
            x = (2 * x - 1) // 3
        require(x >= 0 and step(x) == before, 'nonnegative inverse edge')
    return x


def shadow_forward(v: Fraction, word: str) -> Fraction:
    """Apply formal forward letters in the v coordinate."""
    for letter in word:
        if letter == 'o':
            v = 3 * v / 2
        elif letter == 'u':
            v = (3 * v - 1) / 4
        else:
            require(letter == 'p', 'shadow forward alphabet')
            v = (v - 1) / 4
    return v


def shadow_inverse(v: Fraction, word: str) -> Fraction:
    """Apply inverse letters to dyadics with exact modulo-three guards."""
    for letter in word:
        residue = v.numerator * pow(v.denominator, -1, 3) % 3
        if letter == 'P':
            v = 4 * v + 1
        elif letter == 'U':
            require(residue == 2, 'dyadic U guard')
            v = (4 * v + 1) / 3
        else:
            require(letter == 'V' and residue == 0, 'dyadic V guard')
            v = 2 * v / 3
        require(v.denominator & (v.denominator - 1) == 0, 'dyadic denominator')
    return v


def counts(word: str) -> tuple[int, int]:
    """Return the trit and binary costs of a word."""
    return (
        sum(letter in 'ouUV' for letter in word),
        sum(1 if letter in 'oV' else 2 for letter in word),
    )


def valuation_two(x: int) -> int:
    """Return the valuation of a positive integer."""
    require(x > 0, 'valuation input')
    return (x & -x).bit_length() - 1


def cofactor_residue(h: int, bits: int) -> int:
    """Compute the cofactor modulo a power of two without its full value."""
    modulus = 1 << (h + 3 + bits)
    return ((pow(9, 1 << h, modulus) - 1) % modulus) >> (h + 3)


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


def first_integers(v: Fraction) -> set[int]:
    """Enumerate every first integer using denominator descent."""
    if v.denominator == 1:
        return {v.numerator}
    residue = v.numerator * pow(v.denominator, -1, 3) % 3
    values = [4 * v + 1]
    if residue == 0:
        values.append(2 * v / 3)
    if residue == 2:
        values.append((4 * v + 1) / 3)
    out: set[int] = set()
    for value in values:
        require(value.denominator < v.denominator, 'first-integer denominator rank')
        out.update(first_integers(value))
    return out


def common_future(meeting: int, m: int, word: str) -> bool:
    """Check the forward return from a certified inverse endpoint."""
    for _ in word:
        m = step(m)
    return m == meeting


def main() -> int:
    """Check the embedded identities, certificates, and controls."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    check = Checker(quiet=True)
    templates = [
        ('p', 'U', -1, 'P'),
        ('uoppu', 'PVUVVP', -1, 'P'),
        ('uoppu', 'PVUVVU', -2, 'UPV'),
        ('uooppppu', 'PVPUVVVVVP', -3, 'PU'),
    ]
    for tail, reset, defect, finish in templates:
        ag, bg = counts(tail)
        ah, bh = counts(reset)
        aj, bj = counts(finish)
        check.check(f'defect {tail},{reset}', (bh - ah) - (bg - ag) == defect)
        check.check(
            f'zero head {tail},{reset}',
            shadow_inverse(shadow_forward(Fraction(0), tail), reset) == 0,
        )
        check.check(
            f'finish {defect}', shadow_inverse(Fraction(2) ** (defect - 1), finish) == 2
        )
        for t in [max(ah - ag, 0), max(ah - ag, 0) + 1, 40, 80]:
            word = 'op' + 'o' * t + tail
            head = reset + 'V' * (t + ag - ah) + finish
            af, bf = counts(word)
            aa, bb = counts(head)
            check.check(
                f'symbolic head {tail},{reset},{t}',
                shadow_inverse(shadow_forward(Fraction(2), word), head) == 2,
            )
            check.check(
                f'charge identity {tail},{reset},{t}',
                2 * (bb - bf) - 3 * (aa - af) == 2 * defect + 2 * bj - 3 * aj - 3 < 0,
            )
    v = shadow_forward(Fraction(0), 'p' * 6 + 'u')
    check.check('finishing counterexample shadow', v == Fraction(-8191, 16384))
    for head, aa in [('PVVPUVVPP', 5), ('PVVPUVVPU', 6)]:
        check.check(f'alternative zero head {head}', counts(head) == (aa, 14))
        check.check(f'alternative zero guard {head}', shadow_inverse(v, head) == 0)
    check.check(
        'smaller trit count has a finish', shadow_inverse(Fraction(1, 32), 'UVP') == 2
    )
    check.check(
        'larger trit count has no finish',
        first_integers(Fraction(1, 64)) == {8, 22, 5, 15},
    )
    captured = 0
    for r in range(1, 257):
        h = valuation_two(r + 1)
        unit = (r + 1) >> h
        t = h + 2
        n = 12 * 8**r - 3
        peak = forward(12 * 9**r - 3, 'op' + 'o' * t)
        expected = ((-1) ** h * unit) % 4 == 3
        check.check(f'first peak guard {r}', (peak % 4 == 2) == expected)
        if expected:
            meeting = forward(peak, 'p')
            word = 'U' + 'V' * (t - 1) + 'P' + 'UV' * (r + 1)
            m = inverse(meeting, word)
            check.check(f'first peak endpoint {r}', m == 8 ** (r + 1) - 3 < n)
            check.check(
                f'first peak common future {r}', common_future(meeting, m, word)
            )
            captured += 1
    check.check('first peak finite count', captured == 128)
    for r in range(1, 64, 2):
        meeting = forward(60 * 9**r - 3, 'opop')
        word = 'UP' + 'UV' * (r + 1)
        m = inverse(meeting, word)
        check.check(f'odd q60 endpoint {r}', m == 40 * 8**r - 3 < 60 * 8**r - 3)
        check.check(f'odd q60 common future {r}', common_future(meeting, m, word))
    for h in range(12):
        aa = (9 ** (1 << h) - 1) >> (h + 3)
        bb = (9 ** (1 << (h + 1)) - 1) >> (h + 4)
        check.check(f'cofactor recurrence {h}', bb == aa + (1 << (h + 2)) * aa * aa)
    check.check('cofactor stable residue', cofactor_residue(7, 9) == 61)
    check.check('binary exponent period', pow(3, 128, 512) == 1)
    for h in [42, 170, 298, 426, 554]:
        check.check(f'cofactor lift {h}', cofactor_residue(h, 9) == 61)
        peak = (pow(3, h + 2, 512) * 61 - 1) % 512
        check.check(
            f'even h tail guard {h}', peak == 236 and forward(peak, 'uoppu') == 12
        )
    for r in [117, 308, 323]:
        t = valuation_two(r + 1) + 2
        meeting = forward(12 * 9**r - 3, 'op' + 'o' * t + 'uoppu')
        word = 'PVUVVU' + 'V' * (t - 2) + 'UPV' + 'UV' * r
        m = inverse(meeting, word)
        check.check(f'stronger actual endpoint {r}', m == 4 * 8**r - 3 < 12 * 8**r - 3)
        check.check(f'stronger common future {r}', common_future(meeting, m, word))
    check.check('delayed period', pow(8, 18, 81) == 1)
    for r in [5, 23, 41]:
        numerator = 64 * 60 * 8**r - 237
        require(numerator % 81 == 0, 'delayed original integrality')
        original = numerator // 81
        packet = forward(original, 'oouu')
        check.check(f'delayed packet {r}', packet == 60 * 8**r - 3)
        check.check(
            f'delayed valuations {r}',
            (
                valuation_two(original + 1),
                original % 3 != 0,
                valuation_two(original + 3),
            )
            == (2, True, 1),
        )
        meeting = forward(packet, 'ou' * r + 'opop')
        word = 'UP' + 'UV' * (r + 1)
        m = inverse(meeting, word)
        check.check(
            f'delayed original threshold {r}',
            m == 40 * 8**r - 3 < original and 81 * (original - m) == 600 * 8**r + 6,
        )
        check.check(f'delayed common future {r}', common_future(meeting, m, word))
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
