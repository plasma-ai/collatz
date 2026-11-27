"""Exact evidence for L4529 and L4530; run from the repository root.

Recompute the finite shadow reduction, final short words, guarded affine
identity, ordinary witnesses and cousin controls. The all-length conclusion
uses the written analytic reduction. No cached success or external data is read.
"""

from __future__ import annotations

from fractions import Fraction as Q

from tools import Checker, evidence_parser

A = Q(4131, 2048)
R = Q(9, 8)
CORES = {'000': 35, '001': 13, '011': 5, '100': 12, '111': 2}
SOURCE_WORD = '111111111011111000100011010001011110010'
SIGNED_CYCLES = {
    frozenset({Q(1)}),
    frozenset({Q(5), Q(7), Q(10)}),
    frozenset(map(Q, (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34))),
}


def require(condition: bool, message: str) -> None:
    """Preserve every check under python -O."""
    if not condition:
        raise ValueError(message)


def step(n: int, multiplier: int = 3, carry: int = 1) -> int:
    """Evaluate one literal integer shortcut step."""
    return (multiplier * n + carry) // 2 if n % 2 else n // 2


def depth(n: int) -> int:
    """Return the depth of a positive integer."""
    return ((n + 1) & -(n + 1)).bit_length() - 1


def height(n: int) -> int:
    """Evaluate the proper source height exactly."""
    d = depth(n)
    return 2**d * ((n + 1) // 2**d) ** 9


def coefficients(word: str) -> tuple[int, int, int]:
    """Compose the affine branches of one word."""
    p, c = 1, 0
    for i, bit in enumerate(word):
        if bit == '1':
            p *= 3
            c = 3 * c + 2**i
    return p, c, 2 ** len(word)


def residue(word: str) -> int:
    """Compute a word's ordinary binary residue."""
    p, c, den = coefficients(word)
    return -c * pow(p, -1, den) % den


def replay(n: int, word: str) -> int:
    """Reject any nonliteral or nonpositive ordinary replay."""
    for bit in word:
        require(n > 0 and n % 2 == int(bit), 'nonliteral positive word')
        n = step(n)
    return n


def phase_b(n: int, multiplier: int = 3, carry: int = 1) -> int:
    """Evaluate B from actual iterates."""
    values = [n]
    for _ in range(5):
        values.append(step(values[-1], multiplier, carry))
    return values[0] + values[1] + values[2] - values[4] - values[5]


def signed_step(u: Q) -> Q:
    """Evaluate the exact signed rational map."""
    require(u.denominator % 2 == 1, 'shadow outside the 2-adic integers')
    return (3 * u - 1) / 2 if u.numerator % 2 else u / 2


def constants_check() -> None:
    """Recompute the connector and coefficient bounds."""
    all_connectors = ('000', '001', '010', '011', '100', '101', '110', '111')
    other = {'010': Q(-37, 3), '101': Q(-14, 3), '110': Q(-40, 9)}
    for word in all_connectors:
        p, c, den = coefficients(word)
        value = (Q(-35, 8) * den - c) / p
        expected = Q(-CORES[word]) if word in CORES else other[word]
        require(value == expected, 'connector shadow')
    squares = []
    for word, v in CORES.items():
        q = word.count('1')
        eta = Q(8, 9) if v == 2 else Q(1)
        for s in range(4):
            factor = 2 * Q(2, 3) ** s / (1 + Q(2, 3) ** s)
            square = (8 * A * factor * eta / (3**q * v)) ** 2 * R ** (q + s - 5)
            require(square > Q(1, 64), 'uniform shadow coefficient lower bound')
            squares.append(square)
    require(min(squares) == Q(2601, 156800), 'minimum of twenty exact constants')
    require(Q(26, 27) ** 2 > Q(8, 9), 'large integer correction')
    require(Q(20, 21) ** 2 > Q(8, 9), 'seven correction')
    require(Q(14, 15) * Q(20, 21) == Q(8, 9), 'complete five-cycle correction')
    require(2**74 > 288**9 and 15**9 * 2**40 > 288**9, 'finite box bounds')


def shadows_check() -> None:
    """Replay all candidates and retain every relevant core visit."""
    expected = {
        (Q(17, 9), 2, Q(51, 128), Q(-391, 384)),
        (Q(41, 9), 5, Q(51, 32), Q(-103, 96)),
        (Q(67, 27), 2, Q(17, 32), Q(-1141, 864)),
        (Q(43, 27), 2, Q(17, 64), Q(-583, 576)),
        (Q(107, 27), 2, Q(17, 16), Q(-709, 432)),
        (Q(91, 27), 5, Q(17, 16), Q(-151, 144)),
        (Q(475, 27), 2, Q(17, 2), Q(53, 54)),
        (Q(923, 27), 2, Q(17), Q(80, 27)),
    }
    count = longest = 0
    found = set()
    cycles = set()
    for s in range(4):
        for r in range(34):
            for z in range(1, 14, 2):
                if s and z % 3 == 0:
                    continue
                u = 1 + Q(2**r * z, 3**s)
                cost = (Q(3, 32) * u) ** 9 * Q(2) ** (8 * (5 - r))
                if u < 1 + Q(2, 3) ** s or cost >= 1:
                    continue
                count += 1
                require(s > 0, 'candidate denominator is nontrivial')
                x, word, odd = u, '', 0
                seen: dict[Q, int] = {}
                values: list[Q] = []
                while x not in seen:
                    require(len(values) < 1000, 'uncompleted rational replay')
                    for connector, v in CORES.items():
                        if x != v or '0' not in word:
                            continue
                        length = len(word) + 3
                        total_odd = odd + connector.count('1')
                        twice_k = total_odd - 2 - s
                        if twice_k % 2:
                            continue
                        k = twice_k // 2
                        a = A * R**k * Q(2) ** length / Q(3) ** total_odd
                        b = a * Q(59, 27) - u
                        require(b.denominator % 3 == 0, 'nondyadic affine constant')
                        found.add((u, v, a, b))
                    seen[x] = len(values)
                    values.append(x)
                    bit = x.numerator % 2
                    word += str(bit)
                    odd += bit
                    x = signed_step(x)
                cycle = frozenset(values[seen[x] :])
                require(cycle in SIGNED_CYCLES, 'complete disjoint signed cycle')
                cycles.add(cycle)
                longest = max(longest, len(values))
    require(count == 65 and longest == 245, 'complete finite candidate box')
    require(found == expected and cycles == SIGNED_CYCLES, 'complete core table')


def short_words_check() -> None:
    """Check all remaining depth-mismatch and short words at the threshold."""
    words = ('', '0', '1', '00', '01', '11', '000', '001', '1001', '011', '100', '111')
    expected_depths = (3, 0, 4, 0, 0, 5, 0, 0, 1, 0, 1, 6)
    prefix = '111110' + '110' * 10
    n = residue(prefix + '111011011')
    y = phase_b(replay(n, prefix))
    for word, d in zip(words, expected_depths, strict=True):
        p, c, den = coefficients(word)
        m = Q(den * y - c, p)
        require(m.denominator == 1 and m > 0, 'short word integrality')
        require(depth(int(m)) == d and replay(int(m), word) == y, 'actual source depth')
        a = A * R**10 * den / p
        b = a * Q(59, 27) + (Q(-35, 8) * den - c) / p
        lower = min(a, (31 * a + b + 1) / 32)
        require(lower > 0, 'positive pointwise ratio')
        require(lower**9 * Q(2) ** (8 * (5 - d)) > 1, 'all-n short-word exclusion')


def source_check() -> None:
    """Verify the whole guarded identity and ordinary fixed-source witnesses."""
    require(
        len(SOURCE_WORD) == 39 and SOURCE_WORD.count('1') == 24, 'source word counts'
    )
    prefix = '111110' + '110' * 3 + '11'
    require(residue(prefix) == 48543 and len(prefix) == 17, 'input binary cylinder')
    p, c, den = coefficients(SOURCE_WORD)
    a, b = Q(570425344, 3**17), Q(-490489795, 3**17)
    require(p * a / den == Q(37179, 16384), 'whole source slope identity')
    require((p * b + c) / den == Q(-677, 16384), 'whole source carry identity')
    require((570425344 * 98382046 - 490489795) % 3**17 == 0, 'original ternary guard')
    require(570425344 % 3 != 0, 'guard is the unique class')
    require(b + 1 < a and 6000 * a**9 < 2**32, 'uniform strict height bound')
    base, modulus = 2352903011743, 6**17
    require(base % 2**17 == 48543 and base % 3**17 == 98382046, 'joint source residue')
    for lift in (0, 1, 2, 7, 53, 211):
        n = base + modulus * lift
        m = a * n + b
        require(m.denominator == 1 and m > 0, 'positive integral source')
        m = int(m)
        replay(n, prefix)
        y = phase_b(replay(n, '111110110'))
        require(replay(m, SOURCE_WORD) == y, 'literal guarded join')
        require(depth(n) == 5 and depth(m) == 9, 'guarded source depths')
        require(6000 * height(m) < height(n), 'pointwise original price')
    n, m = 53132881345951, 234693385972223
    long_prefix = '111110' + '110' * 10
    replay(n, long_prefix + '111011011')
    require(a * n + b == m and n % 3 == 1, 'tenth-delay allowed-class witness')
    long_word = SOURCE_WORD + '110' * 8 + '011'
    require(len(long_word) == 66 and long_word.count('1') == 42, 'exit word counts')
    require(
        replay(m, long_word) == phase_b(replay(n, long_prefix)), 'same source at exit'
    )


def controls_check() -> None:
    """Check the signed cycle and failure of the quinary B slope."""
    for n in (5, 7, 10):
        require(phase_b(n, 3, -1) == n, 'B fixes the signed positive cycle')
    require(
        1 + Q(5, 2) + Q(25, 4) - Q(125, 16) - Q(625, 32) == Q(-563, 32), 'quinary slope'
    )


def main() -> int:
    """Run every declared exact leg and propagate failures."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker()
    for name, check in (
        ('connectors, twenty coefficient bounds and finite box', constants_check),
        ('all 65 shadows and eight nondyadic core visits', shadows_check),
        ('all twelve short and depth-mismatch words', short_words_check),
        ('whole guarded identity and seven ordinary sources', source_check),
        ('signed positive cycle and quinary slope', controls_check),
    ):
        try:
            check()
        except (ArithmeticError, ValueError) as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
