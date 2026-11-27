"""Reconstruct the exact finite remainder and controls for L2439.

Run from the repository root using uv run --no-sync python -O and this path.
Default and --quick cover the same finite checks. Arithmetic is integer or
Fraction only. Expected runtime is under a minute, with well below 1 GiB.
The infinite reductions are in the proof. This does not rerun the inherited
L2920 large continued-fraction certificate or independently verify L2921.
"""

from __future__ import annotations

from fractions import Fraction as F
from functools import cache
from itertools import product

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)


def require(condition: bool, label: str) -> None:
    """Keep every mathematical check active under optimized Python."""
    if not CHECK.check(label, bool(condition)):
        raise RuntimeError(label)


def log_interval(base: int, n: int = 600) -> tuple[F, F]:
    """Enclose twice atanh(1/base), including the positive omitted tail."""
    total = sum((F(2, (2 * j + 1) * base ** (2 * j + 1)) for j in range(n)), F(0))
    tail = F(2, (2 * n + 1) * base ** (2 * n + 1)) * F(base * base, base * base - 1)
    return total, total + tail


L2, U2 = log_interval(3)
L3, U3 = log_interval(2)
TH_LO, TH_HI = L3 / U2, U3 / L2


def floor_theta(j: int) -> int:
    """Return an integer part only after the two enclosure endpoints agree."""
    lo, hi = (TH_LO * j).__floor__(), (TH_HI * j).__floor__()
    require(lo == hi, 'certified floor of j log_2(3)')
    return lo


@cache
def visits(n: int) -> int:
    """Largest closed 77/64 circle window, with every start covered."""
    points = sorted(F(3**j, 2 ** floor_theta(j)) for j in range(n))
    twice = points + [2 * x for x in points]
    best, right = 0, 0
    for left in range(n):
        while right < left + n and 64 * twice[right] <= 77 * twice[left]:
            right += 1
        best = max(best, right - left)
    return best


def p_bound(length: int) -> int:
    """Count phase cells, endpoint patterns and all eligible lift choices."""
    n = length + 1
    return 4 * n * 2 ** visits(n)


def length_for_width(width: F) -> int:
    """Find the first power of three strictly greater than a width bound."""
    length, power = 0, 1
    while power <= width:
        power *= 3
        length += 1
    require(power > width and (length == 0 or power // 3 <= width), 'spacing length')
    return length


@cache
def p_exact(length: int) -> int:
    """All positive-exponent contexts in the pure strip, without merging."""
    states = [(F(1), F(1), F(1))]
    for _ in range(length):
        following = []
        for value, low, high in states:
            for exponent in (1, 2):
                v = value * F(3, 2**exponent)
                lo, hi = min(low, v), max(high, v)
                if 32 * hi < 77 * lo:
                    following.append((v, lo, hi))
        states = following
    return len(states)


def minimum_descents() -> None:
    """Reconstruct the entire ordinary minimum exclusion used by the proof."""
    longest, checked = 0, 0
    for start in range(3, 65536, 2):
        value = start
        for count in range(1, 10001):
            value = 3 * value + 1
            value >>= (value & -value).bit_length() - 1
            if value < start:
                longest = max(longest, count)
                break
        else:
            require(False, 'ordinary first descent within the declared guard')
        require(value < start, 'ordinary minimum has a smaller later value')
        checked += 1
    require((checked, longest) == (32767, 85), 'complete ordinary minimum census')


def finite_constants() -> None:
    """Check the exact constants and small independent algorithm comparisons."""
    require(F(2, 3) < L2, 'lower log2 bound')
    require(F(19, 12) < TH_LO, 'lower slope bound')
    require(F(485, 306) - TH_HI > 0, 'upper approximant 485/306')
    require(F(485, 306) - TH_LO < F(1, 306**2), 'grid approximation error')
    require(77**306 < 2**1918, '306 times mask width below 82')
    require(F(12, 5) * F(385, 384) == F(77, 32), 'enlarged physical strip')
    require(F(77, 32) < F(8, 3), 'complete prefix tree needs only one and two')
    require(F(2, 3) / (2**32 + 2) > F(1, 2**33), 'inherited CF constant')
    require(385 * 2 * 256 < 3 * 2**256, 'middle-range perturbation guard')
    require(257**16 < 2 * 256**16, 'logarithmic middle-range induction')
    require(94 * 5168 < (5168 - 2115) * 256, 'middle-range spacing contradiction')
    d = 327680
    require(8 * d > 221302, 'infinite-range N below four d')
    require(385 * 4 * d < 3 * 2**d, 'infinite-range perturbation guard')
    require(d < 2**20 and d == 20 * 16384, 'infinite logarithmic base')
    require((17 * 16384 - 969) * d > 3286 * 969 * 16384, 'infinite contradiction')
    require(visits(306) <= 84, 'direct grid-count cross-check')
    for n in range(1, 18):
        points = [F(3**j, 2 ** floor_theta(j)) for j in range(n)]
        brute = max(
            sum(1 for p in points if 64 * (p if p >= s else 2 * p) <= 77 * s)
            for s in points
        )
        require(visits(n) == brute, 'two-pointer circle count agrees with all pairs')
    for length in range(1, 9):
        brute = 0
        for word in product((1, 2), repeat=length):
            values, value = [F(1)], F(1)
            for exponent in word:
                value *= F(3, 2**exponent)
                values.append(value)
            brute += 32 * max(values) < 77 * min(values)
        require(p_exact(length) == brute, 'prefix tree agrees with full small words')
        require(
            p_exact(length) <= p_bound(length), 'complete phase count on small words'
        )


def small_periods() -> None:
    """Cover every positive period below 65536, without assuming coprimality."""
    residual, tested = [], 0
    for k in range(1, 65536):
        a = floor_theta(k) + 1
        lower = a * L2 - k * U3
        require(lower > 0, 'positive certified small-period defect')
        cap = (F(k, 3) / lower).__floor__()
        if cap < 65537:
            continue
        length = length_for_width(F(7 * cap, 5))
        require(385 * length <= 3 * 65537, 'small-period perturbation guard')
        count = p_bound(length)
        tested += 1
        if count >= k:
            residual.append((k, a, cap, length, count))
            require(p_exact(length) < k, 'small residual complete context exclusion')
    expected = [
        (306, 485, 99780, 11, 768),
        (612, 970, 99780, 11, 768),
        (971, 1539, 330749, 12, 1664),
        (1277, 2024, 212745, 12, 1664),
        (1583, 2509, 174547, 12, 1664),
        (1636, 2593, 583287, 13, 1792),
        (2966, 4701, 1166399, 14, 3840),
        (3631, 5755, 1505448, 14, 3840),
        (15601, 24727, 285817586, 19, 20480),
    ]
    require(tested == 15756 and residual == expected, 'complete small-period remainder')
    require(
        [p_exact(n) for n in (11, 12, 13, 14, 19)] == [96, 136, 176, 240, 928],
        'complete strip-word counts',
    )


def nonconvergent_intervals() -> None:
    """Exclude all 240 dyadic period intervals for nonconvergent slopes."""
    checked = 0
    for d in range(16, 256):
        length = length_for_width(F(7 * 2 ** (2 * d + 2), 5))
        require(385 * length <= 3 * 2**d, 'nonconvergent perturbation guard')
        require(p_bound(length) < 2**d, 'nonconvergent interval excluded')
        checked += 1
    require(checked == 240, 'complete nonconvergent dyadic range')


def upper_convergents() -> None:
    """Reconstruct all upper convergents needed below the smaller cap."""
    lo, hi = TH_LO, TH_HI
    p2, p1, q2, q1 = 0, 1, 1, 0
    checked, residual = 0, []
    while True:
        a, b = lo.__floor__(), hi.__floor__()
        require(a == b, 'certified continued-fraction digit')
        p, q = a * p1 + p2, a * q1 + q2
        if q > 2**256:
            break
        lower, upper = p * L2 - q * U3, p * U2 - q * L3
        require(lower > 0 or upper < 0, 'certified convergent side')
        if lower > 0:
            checked += 1
            cap = (F(q, 3) / lower).__floor__()
            if cap >= 65537:
                length = length_for_width(F(7 * cap, 5))
                require(385 * length <= 3 * 65537, 'convergent perturbation guard')
                if p_bound(length) >= q:
                    residual.append((p, q))
                    require(p_exact(length) < q, 'convergent complete-context residual')
        lo, hi = 1 / (hi - a), 1 / (lo - a)
        p2, p1, q2, q1 = p1, p, q1, q
    require(q > 2**256, 'continued-fraction cap actually crossed')
    require(checked == 81, 'all small upper convergents covered')
    require(residual == [(485, 306), (24727, 15601)], 'convergent residual identity')


def orbit(word: tuple[int, ...], multiplier: int = 3, sign: int = 1) -> list[F]:
    """Construct a rational periodic point and verify every literal row."""
    carry, power = 0, 1
    for exponent in word:
        carry = multiplier * carry + power
        power <<= exponent
    value = F(sign * carry, power - multiplier ** len(word))
    values = []
    for exponent in word:
        values.append(value)
        value = (multiplier * value + sign) / 2**exponent
        require(
            value.numerator % 2 != 0 and value.denominator % 2 != 0, 'literal odd state'
        )
    require(value == values[0], 'literal control closes')
    return values


def controls() -> None:
    """Retain the signed, multiplier-five and rational-spacing controls."""
    require(orbit((1, 2), sign=-1) == [F(5), F(7)], '3x-1 five-cycle')
    negative = orbit((1, 1, 1, 2, 1, 1, 4), sign=-1)
    require(negative[0] == 17 and min(negative) == 17, '3x-1 seventeen-cycle')
    require(
        orbit((1, 1, 5), multiplier=5) == [F(13), F(33), F(83)], '5x+1 thirteen-cycle'
    )
    require(
        orbit((1, 3, 3), multiplier=5) == [F(17), F(43), F(27)], '5x+1 seventeen-cycle'
    )
    k, a = 306, 485
    word = tuple((j + 1) * a // k - j * a // k for j in range(k))
    values = orbit(word)
    low, high = min(values), max(values)
    require(low > 65537 and 5 * high < 12 * low, 'large rational strip control')
    require(all(v.denominator != 1 for v in values), 'rational control is not ordinary')
    length = length_for_width(high - low)
    factors = {}
    witness = None
    for j in range(k):
        context = tuple(word[(j + t) % k] for t in range(length))
        if context in factors:
            i = factors[context]
            difference = values[(j + length) % k] - values[(i + length) % k]
            witness = difference / 3**length
            break
        factors[context] = j
    require(
        witness is not None and witness != 0 and witness.denominator != 1,
        'repeated rational contexts lack the ordinary endpoint spacing',
    )


def main() -> int:
    """Run the complete local coverage and propagate the checker verdict."""
    evidence_parser(__doc__).parse_args()
    finite_constants()
    minimum_descents()
    small_periods()
    nonconvergent_intervals()
    upper_convergents()
    controls()
    print(
        'Coverage: all 32767 small minima; 65535 small periods; 240 dyadic intervals;'
    )
    print(
        '81 upper convergents; complete residual word trees; exact constants and controls.'
    )
    print('L2920 large CF certificate and L2921 remain explicitly inherited premises.')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
