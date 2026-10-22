"""Exact finite controls for the chronological rectangle supplier.

Author checker for L849. The default runs all checks in a few seconds.
All arithmetic is Python integer/Fraction; no threads or external inputs.
Tests the deficit area, actual continuous maxima, the finite integer box
on an ordered logarithmic-depth prefix, and a literal-zero signed control.
The universal existence statement is proved separately, not by these tests.
"""

from __future__ import annotations

from bisect import bisect_right
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, pairwise
from math import comb, prod
from random import Random

from tools import Checker, evidence_parser

K = F(3, 5)
ETA = F(1, 200)


def require(condition: bool, message: str) -> None:
    """Reject an invalid construction without an optimization-sensitive assert."""
    if not condition:
        raise ValueError(message)


@dataclass
class PL:
    """A continuous rational piecewise linear function on its knot interval."""

    knots: list[F]
    values: list[F]

    def __call__(self, t: F) -> F:
        """Evaluate by exact interpolation."""
        require(self.knots[0] <= t <= self.knots[-1], 'profile domain')
        i = min(bisect_right(self.knots, t) - 1, len(self.knots) - 2)
        x, xx = self.knots[i : i + 2]
        y, yy = self.values[i : i + 2]
        return y + (yy - y) * (t - x) / (xx - x)

    def integral(self, left: F, right: F) -> F:
        """Integrate exactly, splitting at every interior knot."""
        xs = [left, *(x for x in self.knots if left < x < right), right]
        return sum((b - a) * (self(a) + self(b)) / 2 for a, b in pairwise(xs))


def envelope_integral(lines: list[tuple[F, F]], left: F, right: F) -> F:
    """Integrate the upper envelope of affine functions exactly."""
    cuts = {left, right}
    for (a, b), (aa, bb) in combinations(lines, 2):
        if a != aa:
            crossing = (bb - b) / (a - aa)
            if left < crossing < right:
                cuts.add(crossing)
    xs = sorted(cuts)
    total = F(0)
    for x, xx in pairwise(xs):
        mid = (x + xx) / 2
        a, b = max(lines, key=lambda line: line[0] * mid + line[1])
        total += (xx - x) * (a * (x + xx) / 2 + b)
    return total


def exact_row_area(profile: PL, u: F, r: F, B: F, L: F, d: F) -> F:
    """Integrate A(h)+max_b[min(B+db,L)-U(b+h)]."""
    constants_a = sorted({F(0), u, *(x for x in profile.knots if 0 < x < u)})
    constants_b = [F(0), r, u]
    cuts = {F(0), r}
    for x in profile.knots:
        for y in [*profile.knots, F(0), r, u]:
            if 0 < x - y < r:
                cuts.add(x - y)
    total = F(0)
    xs = sorted(cuts)
    for lo, hi in pairwise(xs):
        mid = (lo + hi) / 2
        moving = [x for x in profile.knots if 0 < x - mid < u]
        h1, h2 = (2 * lo + hi) / 3, (lo + 2 * hi) / 3
        for mode, constants in [('a', constants_a), ('b', constants_b)]:
            lines = []
            for shift, value in [(False, x) for x in constants] + [
                (True, x) for x in moving
            ]:
                ys = []
                for h in (h1, h2):
                    b = value - h if shift else value
                    if mode == 'a':
                        ys.append(profile(b + h) - profile(b))
                    else:
                        ys.append(min(B + d * b, L) - profile(b + h))
                slope = (ys[1] - ys[0]) / (h2 - h1)
                lines.append((slope, ys[0] - slope * h1))
            total += envelope_integral(lines, lo, hi)
    return total


def parameters(d: F, eta: F = ETA) -> tuple[F, F, F, F]:
    """Return the rectangle endpoint, row interval, ramp intercept and cap."""
    denominator = F(29, 5) - 3 * d
    r = (1 + d) / denominator
    u = 1 - r
    cap = r - eta
    B = cap - d * r
    return u, r, B, cap


def profile_from_deficit(d: F, deficit: PL) -> PL:
    """Recover U(t)=dt-V(t) on the same exact knots."""
    return PL(deficit.knots, [d * x - y for x, y in zip(deficit.knots, deficit.values)])


def check_profile(checks: Checker, label: str, d: F, deficit: PL, full: bool) -> None:
    """Check admissibility, the deficit bound and optionally both actual prices."""
    u, r, B, cap = parameters(d)
    a = K - d
    profile = profile_from_deficit(d, deficit)
    slopes = [
        (yy - y) / (xx - x)
        for x, xx, y, yy in zip(
            deficit.knots, deficit.knots[1:], deficit.values, deficit.values[1:]
        )
    ]
    valid = (
        deficit.values[0] == deficit.values[-1] == 0
        and all(0 <= v <= d * t for t, v in zip(deficit.knots, deficit.values))
        and all(-a <= slope <= 1 + d for slope in slopes)
    )
    checks.check(f'{label}: admissible contact profile', valid)
    H = max(deficit.values)
    area = deficit.integral(F(0), u)
    checks.check(f'{label}: correlated deficit area', area - r * H >= -a * r * r)
    if full:
        row_area = exact_row_area(profile, u, r, B, cap, d)
        ramp_area = B * r + d * r * r / 2 + cap * (u - r)
        f_area = ramp_area - profile.integral(F(0), u)
        surplus = f_area - row_area
        checks.check(f'{label}: actual continuous box surplus', surplus >= F(79, 23200))
        checks.check(
            f'{label}: simultaneous positive height margin',
            cap + ETA == r and cap > d * u,
        )
        print(f'profile {label}: surplus={surplus}, margin={ETA}')


def finite_profiles(checks: Checker) -> None:
    """Test linear profiles, boundary peaks and varying exact deficit shapes."""
    for d in [F(0), F(1, 5), F(2, 5), F(19, 40), F(3, 5)]:
        check_profile(checks, f'linear {d}', d, PL([F(0), F(1)], [F(0), F(0)]), True)
    d = F(2, 5)
    u, r, _, _ = parameters(d)
    a, b = K - d, 1 + d
    H = a * r
    peak = PL([F(0), u - H / b, u, F(1)], [F(0), F(0), H, F(0)])
    check_profile(checks, 'peak before column endpoint', d, peak, True)
    checks.check(
        'half-price mutation fails', peak.integral(F(0), u) - r * H < -a * r * r / 2
    )
    p = u + a * r / (a + b)
    tail = PL([F(0), u, p, F(1)], [F(0), F(0), a * b * r / (a + b), F(0)])
    check_profile(checks, 'pulse after column endpoint', d, tail, True)
    random = Random(527849)
    for i in range(24):
        d = F(1 + random.randrange(29), 50)
        xs = [F(j, 8) for j in range(9)]
        raw = [F(0), *[F(random.randrange(1, 30), 30) for _ in range(7)], F(0)]
        ratios = [F(1)]
        for t, v in zip(xs[1:-1], raw[1:-1]):
            ratios.append(d * t / v)
        for x, xx, y, yy in zip(xs, xs[1:], raw, raw[1:]):
            slope = (yy - y) / (xx - x)
            if slope > 0:
                ratios.append((1 + d) / slope)
            elif slope < 0:
                ratios.append((K - d) / (-slope))
        scale = min(ratios)
        check_profile(
            checks, f'bounded profile {i}', d, PL(xs, [scale * v for v in raw]), False
        )
    checks.check('rational upper slope covers the Collatz slope', 3**5 < 2**8)
    checks.check('uniform surplus constant', F(39, 4640) - ETA == F(79, 23200))
    checks.check('strict cap feasibility constant', F(39, 2320) - ETA == F(137, 11600))


def word_prefix(length: int) -> list[int]:
    """Build the ordered logarithmic-depth prefix from its literal choices."""
    word = []
    j = 0
    while len(word) < length:
        depth = (j + 1).bit_length() - 1 + 6
        choice = 1 + (j.bit_count() & 1)
        gap = (3**depth).bit_length() - 1 - depth - choice
        require(gap >= 1, 'literal positive gap')
        word.extend([1] * depth + [0] * gap)
        j += 1
    return word[:length]


def finite_box(checks: Checker) -> None:
    """Check exact domain and image counts against the same weighted norm."""
    N = 1024
    word = word_prefix(N)
    d = F(1, 5)
    u0, _, B, L = parameters(d, F(1, 40))
    u = int(u0 * N)
    r = N - u
    odd = [0]
    values = [F(1)]
    for bit in word:
        odd.append(odd[-1] + bit)
        values.append((3 * values[-1] + 1) / 2 if bit else values[-1] / 2)
    widths = []
    for b in range(1, u + 1):
        cap = min(N * B + d * b, N * L)
        exponent = cap.numerator // cap.denominator
        allowed = F(2**exponent) / values[b]
        widths.append(allowed.numerator // allowed.denominator)
    require(min(widths) >= 1, 'positive exact box widths')
    input_count = prod(H + 1 for H in widths)
    image_count = 1
    for h in range(r):
        active = [b for b in range(1, u + 1) if word[b + h]]
        if not active:
            continue
        Lh = max(odd[b + h + 1] - odd[b] for b in active)
        image_count *= 1 + sum(
            3 ** (Lh - odd[b + h + 1] + odd[b]) * widths[b - 1] for b in active
        )
    weighted = sum(widths[b - 1] * values[b] for b in range(1, u + 1))
    checks.check(
        'ordered finite box: exact image count collision', input_count > image_count
    )
    checks.check(
        'ordered finite box: weighted price with linear margin',
        weighted**400 <= F(2 ** (400 * r - N)),
    )
    checks.check(
        'ordered finite box: nonuniform actual widths', min(widths) < max(widths)
    )
    print(
        f'finite box: N={N},u={u},r={r},input_bits={input_count.bit_length()},image_bits={image_count.bit_length()}'
    )


def signed_control(checks: Checker) -> None:
    """Distinguish a nonzero evaluated pair from a nonzero literal form."""
    N, u = 32, 20
    word = [1, 1, 1, 0] * 8
    odd = [0]
    X = [F(1)]
    y = [F(-19, 11)]
    for bit in word:
        odd.append(odd[-1] + bit)
        X.append((3 * X[-1] + 1) / 2 if bit else X[-1] / 2)
        y.append((3 * y[-1] + 1) / 2 if bit else y[-1] / 2)
    W = {1: -1, 5: 1}
    Q = [0] * u
    for b, weight in W.items():
        Q[u - b] = 3 ** odd[b] * weight
    series = [F(bit, 3 ** odd[i + 1]) for i, bit in enumerate(word)]
    coeff = [
        sum(Q[j] * series[n - j] for j in range(min(n, u - 1) + 1)) for n in range(N)
    ]
    P = coeff[:u]
    val = lambda poly: sum(F(v) * 2**i for i, v in enumerate(poly))
    checks.check(
        'signed control: nonzero integer polynomials and contact',
        any(Q) and all(x.denominator == 1 for x in P) and not any(coeff[u:]),
    )
    checks.check(
        'signed control: evaluated pair is nonzero', val(P) != 0 and val(Q) != 0
    )
    checks.check(
        'signed control: literal equality survives',
        11 * val(P) - 19 * val(Q) == 0 and y[4] == y[0],
    )
    weighted = X[1] + X[5]
    checks.check(
        'signed control: affordable weighted norm',
        weighted == F(109, 16) and weighted**400 < 2 ** (400 * (N - u) - N),
    )
    checks.check(
        'signed control: positive-sign row and rational-zero are distinct',
        val(P) * val(Q) > 0,
    )


def multiply(left: list[int], right: list[int]) -> list[int]:
    """Multiply integer polynomials without dropping their ordered coefficients."""
    out = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            out[i + j] += x * y
    return out


def cancellation_controls(checks: Checker) -> None:
    """Price common-root division against direct coefficients and affine heights."""
    word = [1, 1, 1, 0] * 16
    odd, X = [0], [F(1)]
    for bit in word:
        odd.append(odd[-1] + bit)
        X.append((3 * X[-1] + 1) / 2 if bit else X[-1] / 2)
    base_u = 20
    base_Q = [0] * base_u
    base_Q[base_u - 1] = -(3 ** odd[1])
    base_Q[base_u - 5] = 3 ** odd[5]
    series = [F(bit, 3 ** odd[i + 1]) for i, bit in enumerate(word)]
    base_P = [
        sum(base_Q[j] * series[n - j] for j in range(n + 1)) for n in range(base_u)
    ]
    require(all(x.denominator == 1 for x in base_P), 'base numerator integral')
    for g in (1, 2, 3):
        u = base_u + g
        factor = [1]
        for _ in range(g):
            factor = multiply(factor, [-2, 1])
        new_Q = [3**g * x for x in base_Q]
        new_P = [3**g * int(x) for x in base_P]
        old_Q = multiply(factor, new_Q)
        old_P = multiply(factor, new_P)
        old_W = {b: F(old_Q[u - b], 3 ** odd[b]) for b in range(1, u + 1)}
        new_W = {b: F(new_Q[base_u - b], 3 ** odd[b]) for b in range(1, base_u + 1)}
        checks.check(
            f'root division {g}: both weight vectors integral',
            all(x.denominator == 1 for x in [*old_W.values(), *new_W.values()]),
        )
        transformed = {
            b: (-1) ** g
            * sum(
                comb(c - b - 1, g - 1)
                * F(3 ** (odd[c] - odd[b]), 2 ** (c - b))
                * old_W[c]
                for c in range(b + g, u + 1)
            )
            for b in range(1, base_u + 1)
        }
        checks.check(
            f'root division {g}: exact triangular transform', transformed == new_W
        )
        contact = True
        for P, Q, width in [(old_P, old_Q, u), (new_P, new_Q, base_u)]:
            for n in range(len(word)):
                coefficient = sum(
                    Q[j] * series[n - j] for j in range(min(n + 1, width))
                )
                contact = contact and coefficient == (P[n] if n < len(P) else 0)
        checks.check(f'root division {g}: both literal ordered contacts', contact)
        old_norm = sum(abs(x) * X[b] for b, x in old_W.items())
        new_norm = sum(abs(x) * X[b] for b, x in new_W.items())
        checks.check(
            f'root division {g}: binomial weighted price',
            new_norm <= comb(u - 1, g) * old_norm,
        )
    m = 16
    u = m + 2
    R = [3**u * 2 ** (m - 1 - j) for j in range(m)]
    new_Q = multiply([3, -1], R)
    old_Q = multiply([-2, 1], new_Q)

    def norm(poly: list[int], width: int) -> F:
        total = F(0)
        for j, value in enumerate(poly):
            b = width - j
            weight = F(value, 3**b)
            require(weight.denominator == 1, 'all-one weight integral')
            total += abs(weight) * (2 * F(3, 2) ** b - 1)
        return total

    before, after = norm(old_Q, u), norm(new_Q, u - 1)
    checks.check(
        'free root cancellation mutation fails at the literal size price',
        after > 2 * before,
    )
    checks.check(
        'free root cancellation: retained exact witness ratio',
        after / (2 * before) == F(602654094, 559476301),
    )


def main() -> int:
    """Run every finite control and propagate any failed check to the exit code."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    finite_profiles(checks)
    finite_box(checks)
    signed_control(checks)
    cancellation_controls(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
