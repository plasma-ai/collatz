"""Exact literal-word checks for L1061's bounded variable forcing.

Inputs are generated in this driver. Integer and Fraction arithmetic
verify the local recurrence and full-conductor parity directly. Constant
and alternating examples check the separate period-reduction inequalities;
they do not certify exclusion of the general two-type case.
"""

from __future__ import annotations

from fractions import Fraction as F

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(condition: object, label: str) -> None:
    """Record every obligation without optimization-sensitive assertions."""
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def rotations(
    word: list[int], multiplier: int = 3, offset: int = 1
) -> tuple[int, list[int]]:
    """Compute the full conductor and all exact rotated numerators."""
    r = a = 0
    for e in word:
        r = multiplier * r + offset * 2**a
        a += e
    delta = 2**a - multiplier ** len(word)
    require(delta != 0, 'nonzero conductor')
    rs = [r]
    for e in word[:-1]:
        n = multiplier * rs[-1] + offset * delta
        require(n % 2**e == 0, 'exact rotation division')
        rs.append(n // 2**e)
    require(
        multiplier * rs[-1] + offset * delta == rs[0] * 2 ** word[-1], 'cyclic closure'
    )
    require(all(n % 2 for n in rs), 'odd full numerators')
    return delta, rs


def literal_case(t: int, a: int, mode: str) -> None:
    """Build a changing-copy word and check every local or parity bound."""
    base = [((i + 1) * a) // t - (i * a) // t for i in range(t)]
    _, rb = rotations(base)
    u, c = F(3**t, 2**a), F(rb[0], 2**a)
    require(0 < u < 1 and c < F(t, 3), 'contracting mechanical base')
    bits = [
        int((j % 2 == 0 and (j // 2) % 4 == 0) or (j % 2 == 1 and (j // 2) % 5 == 0))
        for j in range(40)
    ]
    bits[0] = 0
    if mode == 'constant':
        bits = [0] * 40
    elif mode == 'alternating':
        bits = [j % 2 for j in range(40)]
    else:
        require(mode == 'defect', 'known mode')
    positions = [i for i in range(t - 2) if base[i + 1] >= 2]
    require(bool(positions), 'available interior carries')
    word, errors, constants = [], [], []
    for j, bit in enumerate(bits):
        changed = base.copy()
        i = positions[j % len(positions)]
        if j % 3:
            changed[i] += 1
            changed[i + 1] -= 1
        _, rc = rotations(changed)
        difference = F(rc[0] - rb[0], 2**a)
        require(0 <= difference < F(1, 3), 'one-carry numerator increment')
        if j % 3:
            p = i + 1
            expected = F(3 ** (t - 1 - p) * 2 ** ((p * a) // t), 2**a)
            require(difference == expected, 'exact one-prefix response')
        errors.append(2**bit * difference)
        constants.append(c + difference)
        changed[-1] += bits[(j + 1) % len(bits)] - bit
        require(min(changed) >= 1 and len(changed) == t, 'literal copy admissible')
        word.extend(changed)
    delta, ns = rotations(word)
    require(sum(word) == 40 * a and len(word) == 40 * t, 'full totals preserved')
    require(delta == 2 ** (40 * a) - 3 ** (40 * t), 'whole conductor retained')
    xs = [F(ns[t * j], delta) for j in range(40)]
    ys = [2**bit * x for bit, x in zip(bits, xs)]
    eta = max(errors)
    bound = (1 - u) * (c + eta) + eta
    loose = (1 - u) * (c + F(2, 3)) + F(2, 3)
    require(bound < loose < F(149, 150), 'uniform rational size bound')
    count = 0
    for j, s in enumerate(bits):
        j1, j2 = (j + 1) % 40, (j + 2) % 40
        require(
            ys[j1] == u * ys[j] + c * (1 + s) + errors[j], 'variable-forcing recurrence'
        )
        if bits[j1] == s and bits[j2] != s:
            residual = ys[j2] - 2 * ys[j1] + ys[j]
            require(
                residual == (u - 1) * (ys[j1] - ys[j]) + errors[j1] - errors[j],
                'exact residual identity',
            )
            n = residual * delta
            require(
                n.denominator == 1 and n.numerator % 2, 'odd full-conductor residual'
            )
            require(0 < abs(residual) <= bound < 1, 'nonzero strict certificate')
            count += 1
    if mode == 'defect':
        require(count == 8, 'all eight adaptive selections retained')
        require(
            loose < (F(764, 1000) if t == 5 else F(787, 1000)), 'reported exact bound'
        )
    elif mode == 'constant':
        width = max(constants) - min(constants)
        require(width < F(1, 3), 'constant forcing width')
        require(
            all(abs(xs[(j + 1) % 40] - xs[j]) <= width for j in range(40)),
            'constant period inequality',
        )
    else:
        for parity in (0, 1):
            ids = list(range(parity, 40, 2))
            forcing = [
                u * 2 ** bits[j] * constants[j]
                + 2 ** bits[(j + 1) % 40] * constants[(j + 1) % 40]
                for j in ids
            ]
            width = max(forcing) - min(forcing)
            require(
                width < ((u + 2) / 3 if parity == 0 else (2 * u + 1) / 3) < 1,
                'alternating forcing width',
            )
            require(
                all(abs(ys[(j + 2) % 40] - ys[j]) <= width for j in ids),
                'parity period inequality',
            )
    print('Literal case:', (t, a), mode, 'local selections:', count)


def controls() -> None:
    """Check odd-coefficient soundness on every required actual control."""
    cases = [
        (3, -1, [1, 2], 5),
        (3, -1, [1, 1, 1, 2, 1, 1, 4], 17),
        (3, 1, [1], -1),
        (3, 1, [1, 2], -5),
        (3, 1, [1, 1, 1, 2, 1, 1, 4], -17),
        (5, 1, [1, 1, 5], 13),
        (5, 1, [1, 3, 3], 17),
    ]
    for multiplier, offset, word, start in cases:
        delta, rs = rotations(word, multiplier, offset)
        xs = [F(n, delta) for n in rs]
        require(
            xs[0] == start and all(x.denominator == 1 and x.numerator % 2 for x in xs),
            'integer control reconstructed',
        )
        for j in range(len(xs)):
            for coefficients in ((1, -2, 2), (2, -4, 1)):
                value = sum(coefficients[i] * xs[(j + i) % len(xs)] for i in range(3))
                require(
                    value.denominator == 1 and value.numerator % 2 and abs(value) >= 1,
                    'odd local form preserves control',
                )
        if multiplier == 3:
            require(delta < 0, 'sign controls fail positive-conductor premise')


def main() -> int:
    """Run all literal examples and exact control checks."""
    evidence_parser('Exact author evidence for L1061.', quick=False).parse_args()
    for t, a in ((5, 8), (41, 65)):
        for mode in ('defect', 'constant', 'alternating'):
            literal_case(t, a, mode)
    controls()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
