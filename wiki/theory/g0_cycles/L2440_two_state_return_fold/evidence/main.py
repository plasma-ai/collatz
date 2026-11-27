"""Check L2440's complete six-row fold and finite fixed-map comparison.

Run from the repository root with uv run --no-sync python -O and this path.
Default and --quick perform the same complete checks, in a few seconds.
No independent verification or arbitrary-source coverage is claimed.
"""

from __future__ import annotations

from fractions import Fraction as F
from functools import cache
from itertools import combinations

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
U = (1, 2, 1, 2, 2)
V = (1, 2, 1, 2, 1, 2, 2)
J = (1, 1, 2, 2, 2, 1, 2, 1, 2, 2)
Z = (1, 2, 1, 2, 2, 2, 1, 1, 2, 2)
MAPS = ((F(79, 54), F(-115, 54)), (F(79, 96), F(-85, 96)))
ROWS = (
    (0, 0, U, (1, 3, 1, 1, 2), 1),
    (0, 0, V, (1, 3, 1, 2, 1, 1, 2), 1),
    (1, 1, U, (1, 1, 2, 1, 3), 1),
    (1, 1, V, (1, 2, 1, 1, 2, 1, 3), 1),
    (0, 1, J, (2, 2, 1, 2, 1, 2, 1, 1, 1, 1, 3, 3), 0),
    (1, 0, Z, (1, 1, 3, 1, 1, 1, 3, 1), 4),
)


def require(condition: bool, label: str) -> None:
    """Keep every mathematical check active under optimized Python."""
    if not CHECK.check(label, bool(condition)):
        raise RuntimeError(label)


def numerator(word: tuple[int, ...], multiplier: int = 3) -> int:
    """Build the integer numerator by chronological composition."""
    n, p = 0, 1
    for a in word:
        n, p = multiplier * n + p, p << a
    return n


def exits(word: tuple[int, ...]) -> int:
    """Count the exponents strictly greater than one."""
    return sum(a > 1 for a in word)


def word_map(word: tuple[int, ...], sign: int = 1) -> tuple[F, F]:
    """Compose branch maps independently of the numerator routine."""
    c, d = F(1), F(0)
    for a in word:
        c, d = 3 * c / 2**a, (3 * d + sign) / 2**a
    return c, d


def compose(outer: tuple[F, F], inner: tuple[F, F]) -> tuple[F, F]:
    """Compose two affine coefficient pairs in the displayed order."""
    a, b = outer
    c, d = inner
    return a * c, a * d + b


def identities() -> None:
    """Check every row, its phase drift, and the sign twin."""
    for source, destination, w, target, saving in ROWS:
        require(all(a >= 1 for a in target), 'positive target exponents')
        require(exits(w) - exits(target) == saving, 'exact row exit decrease')
        us, vs = MAPS[source]
        ut, vt = MAPS[destination]
        require(
            ut / us == F(3) ** (len(target) - len(w)) * F(2) ** (sum(w) - sum(target)),
            'exact target phase drift',
        )
        require(
            numerator(target)
            == 2 ** sum(target) * vt
            + F(3) ** (len(target) - len(w)) * us * numerator(w)
            - 3 ** len(target) * vs,
            'exact bridge constant',
        )
        for sign in (1, -1):
            hs, ht = (us, sign * vs), (ut, sign * vt)
            require(
                compose(word_map(target, sign), hs) == compose(ht, word_map(w, sign)),
                'both affine coefficients, including sign twin',
            )


@cache
def targets(k: int, total: int) -> dict[int, tuple[int, ...]]:
    """Enumerate all positive compositions in one fixed length-total cell."""
    result = {}
    for cuts in combinations(range(1, total), k - 1):
        boundaries = (0, *cuts, total)
        w = tuple(boundaries[i + 1] - boundaries[i] for i in range(k))
        n = numerator(w)
        require(n not in result, 'unique target numerator in the fixed cell')
        result[n] = w
    return result


def fixed_map_classification() -> None:
    """Reconstruct the complete interpolation and its five survivors."""
    ns = [numerator(w) for w in (U, V, J, Z)]
    ds = [2 ** sum(w) - 3 ** len(w) for w in (U, V, J, Z)]
    det = ns[0] * ds[1] - ns[1] * ds[0]
    require((ns[:2], ds[:2], det) == ([319, 3767], [13, -139], -93312), 'basis data')
    one, two, extra = targets(5, 8), targets(7, 11), targets(10, 16)
    require(
        (len(one), len(two), len(extra)) == (35, 210, 5005), 'complete target counts'
    )
    tested, survive_j, survivors = 0, 0, set()
    for n1, t1 in one.items():
        for n2, t2 in two.items():
            tested += 1
            u = F(n1 * ds[1] - n2 * ds[0], det)
            v = F(ns[0] * n2 - ns[1] * n1, det)
            require(u > 0, 'positive interpolated slope')
            nj, nz = u * ns[2] + v * ds[2], u * ns[3] + v * ds[3]
            if nj.denominator != 1 or nj.numerator not in extra:
                continue
            survive_j += 1
            if nz.denominator != 1 or nz.numerator not in extra:
                continue
            output = (t1, t2, extra[nj.numerator], extra[nz.numerator])
            require(
                all(
                    exits(a) == exits(b)
                    for a, b in zip((U, V, J, Z), output, strict=True)
                ),
                'every surviving common map preserves all exits',
            )
            survivors.add((u, v))
    expected = {
        (F(1), F(0)),
        (F(32, 27), F(-23, 27)),
        (F(4, 3), F(-1, 3)),
        (F(3, 2), F(1, 2)),
        (F(16, 9), F(-7, 9)),
    }
    require((tested, survive_j) == (7350, 35), 'complete fixed-map reduction')
    require(survivors == expected, 'exact five-map classification')


def points(word: tuple[int, ...], sign: int = 1, multiplier: int = 3) -> list[F]:
    """Follow all literal branches from their exact rational fixed point."""
    delta = 2 ** sum(word) - multiplier ** len(word)
    value = sign * F(numerator(word, multiplier), delta)
    first, result = value, []
    for a in word:
        result.append(value)
        value = (multiplier * value + sign) / 2**a
    require(value == first, 'literal rational word closure')
    return result


def closed_walks() -> None:
    """Check every closed grammar walk through six atoms, without sampling."""
    checked, positive = 0, 0
    for initial in (0, 1):
        stack = [(initial, (), (), 0, 0, 0, 0, 0)]
        while stack:
            state, w, t, nu, nv, nj, nz, depth = stack.pop()
            if depth and state == initial:
                checked += 1
                require(nj == nz, 'closed grammar walk balances phase changes')
                require(
                    (len(w), sum(w)) == (len(t), sum(t)),
                    'global length and sum preserved',
                )
                require(
                    exits(w) - exits(t) == nu + nv + 4 * nj,
                    'global exact exit decrease',
                )
                require(
                    sum(w) < 2 * len(w), 'target cannot be the trivial positive word'
                )
                if 2 ** sum(w) > 3 ** len(w):
                    positive += 1
                    x, y = points(w), points(t)
                    u, v = MAPS[initial]
                    require(y[0] == u * x[0] + v, 'whole-walk affine transfer')
                    require(
                        min(x) > 0 and min(y) > 0, 'positive source and target words'
                    )
            if depth == 6:
                continue
            for start, end, source, target, _ in ROWS:
                if start == state:
                    stack.append(
                        (
                            end,
                            w + source,
                            t + target,
                            nu + (source == U),
                            nv + (source == V),
                            nj + (source == J),
                            nz + (source == Z),
                            depth + 1,
                        )
                    )
    require(
        checked == sum(3**n + 1 for n in range(1, 7)),
        'all closed walks through six atoms',
    )
    require(positive > 0, 'positive-conductor grammar witnesses are present')
    print(f'Closed-walk coverage: {checked} walks, {positive} with positive conductor.')


def controls() -> None:
    """Retain the signed cycles and the explicit grammar limitations."""
    require(points((1, 2), -1) == [F(5), F(7)], 'minus cycle through five')
    require(points((1, 1, 1, 2, 1, 1, 4), -1)[0] == 17, 'minus cycle through seventeen')
    require(
        points((1, 1, 5), multiplier=5) == [F(13), F(33), F(83)],
        'five-map cycle through thirteen',
    )
    require(
        points((1, 3, 3), multiplier=5) == [F(17), F(43), F(27)],
        'five-map cycle through seventeen',
    )
    require(
        all(
            any(w[i : i + 2] == (2, 2) for i in range(len(w) - 1)) for w in (U, V, J, Z)
        ),
        'every source atom has consecutive twos, excluding repetitions of the minus five control',
    )
    require(
        all(max(w) == 2 for w in (U, V, J, Z)),
        'the other controls retain their nonbinary letters',
    )
    require(
        all(w[-1] == 2 and w[0] == 1 for w in (U, V, J, Z))
        and all(
            w[i : i + 3] != (1, 1, 1) for w in (U, V, J, Z) for i in range(len(w) - 2)
        ),
        'the restricted grammar omits every triple-one source',
    )


def main() -> int:
    """Run every check and propagate the evidence verdict."""
    evidence_parser(__doc__).parse_args()
    identities()
    fixed_map_classification()
    closed_walks()
    controls()
    print(
        'Coverage: six complete rows; 7350 common-map candidates; signed and multiplier controls.'
    )
    print(
        'Ordinary integrality and the unbounded grammar follow the written composition proof.'
    )
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
