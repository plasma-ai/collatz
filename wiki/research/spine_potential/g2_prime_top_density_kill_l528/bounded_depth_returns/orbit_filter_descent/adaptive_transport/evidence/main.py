"""Exact evidence for L4534--L4536 and scoped transport counterexamples.

Run from the repository root. Runtime is normally under a minute. The default
reconstructs every integer, replays the retained long finite certificate, and
checks the exact shadow bounds. No search history or cached verdict is read.
"""

from fractions import Fraction as Q
import json
from pathlib import Path

from tools import Checker, evidence_parser
from util.exact import (
    A,
    B,
    BASE,
    bounds,
    branch,
    coefficients,
    orbit,
    order,
    replay,
    require,
    rough_ancestor,
    shadow,
    source,
    step,
)


def shadow_barriers() -> None:
    """Recompute all-real-slope bounds, including the finite-grid witness."""
    expected = {
        12: (4, 61, Q(-206741456104707628583, 339341692059217112936)),
        24: (4, 62, None),
        100: (5, 64, Q(-5780904835593414645143, 7297461626878266859216)),
    }
    for width, (extra, crossing, expected_lower) in expected.items():
        depths = BASE + (2,) * extra
        n, m, word = source(depths)
        lo, hi = shadow(depths)
        require(lo < hi < -1, 'negative input shadow interval')
        rmax = Q(m + 1 + width, n + 1)
        require(rmax > A, 'rmax decreases along the source cylinder')
        eta = rmax * (lo + 1) - width - 1
        y = m
        bits = ''
        for s in range(crossing):
            require(eta <= -1, 'first lower crossing')
            bit = y % 2
            bits += str(bit)
            eta, y = branch(eta, bit), step(y)
        require(eta > -1, 'all real initial slopes cross')
        if expected_lower is not None:
            require(eta == expected_lower, 'exact lower-shadow value')
        require(len(bits) <= len(word) + 5, 'forced output cylinder length')
        n2 = n + 6561 * 2 ** len(word)
        m2 = m + 544 * 2 ** len(word)
        replay(n2, word)
        replay(m2, bits)
        require(order(m2) < order(n2), 'second positive paid representative')
        require(Q(m2 + 1 + width, n2 + 1) <= rmax, 'uniform source bound')
        if width == 12:
            require(n == 1357366768236868451743, 'width12 input representative')
            require(m == 112544965999216039891, 'width12 output representative')
            require(lo == -Q(47791004701585, 22876792454961), 'input lower endpoint')

    depths = BASE + (2,) * (61 - len(BASE))
    n, m, word = source(depths + (2,))
    require(sum(d + 1 for d in depths) == 187, 'finite grid horizon')
    require(
        n == 8232263077227891087882224391324623256271741270770132285963679,
        'finite full-grid input',
    )
    require(
        m == 682571424174969174181973794982562879349463077472786459924435,
        'finite full-grid output',
    )
    lo, _ = shadow(depths)
    eta = Q(m + 13, n + 1) * (lo + 1) - 13
    for y, _ in orbit(m, 61)[:-1]:
        eta = branch(eta, y % 2)
    require(eta > -1, 'finite-grid lower shadow crosses by output61')
    # A finite shadow with a chosen D23 continuation is negative throughout
    # the forced input word. This does not assign that future to the integer.
    xi = lo
    for x, _ in orbit(n, 187)[:-1]:
        require(xi < -1, 'negative finite input shadow')
        xi = branch(xi, x % 2)
    require(xi < -1 and len(word) == 190, 'terminal input shadow and lookahead')


def real_component_repair() -> None:
    """A literal one-point reset repairs the all-real-slope crossing."""
    n, m, word = source(BASE + (2,) * 4)
    x, px = orbit(n, len(word))[-1]
    y, py = orbit(m, 61)[-1]
    c0 = Q(m + 1 + Q(1, 4), n + 1)
    c1, _ = bounds((x, px), (y, py))
    old_gap = y + 1 - c0 * py * (x + 1) / px
    reset = -(c1 - c0) * py * (x + 1) / px
    require(
        (x, y) == (57254239798719086420932, 7325908814549306276),
        'actual crossing endpoints',
    )
    require(c1 > c0 and c1 < 2 * A, 'bounded monotone normalized reset')
    require(
        old_gap == Q(1355849745457379617398073, 1172764887756654342306816),
        'old positive gap',
    )
    require(
        reset == -Q(1649040967396543202974777, 1172764887756654342306816),
        'negative reset',
    )
    require(old_gap + reset == -Q(1, 4), 'restored pole gap')


def eventual_zero_and_controls() -> None:
    """Check the rational shadow mechanism and the cousin-map distinctions."""
    xi = -Q(47791004701585, 22876792454961)
    eta = A * xi + B
    require(eta == -Q(559965519248906941, 150094635296999121), 'eventual-zero shadow')
    word = '1100111011111011101101101101101101101101101101010011001'
    p, c, q = coefficients(word)
    require((p, c, q) == (3**36, 559965519248906941, 2**55), 'exact zero word')
    require(p * eta + c == 0, 'shadow reaches zero')
    for bit in word:
        require(
            eta.denominator % 2 == 1 and eta.numerator % 2 == int(bit),
            'literal odd-denominator rational word',
        )
        eta = branch(eta, int(bit))
    require(eta == 0, 'zero endpoint')
    for d in (2, 3):
        scale = Q(2 ** (d + 1), 3**d)
        lo, hi = -Q(4), -Q(8, 11)
        require(
            lo <= scale * (lo - Q(1, 2)) <= scale * (hi - Q(1, 2)) <= hi,
            'D23 invariant shadow interval',
        )
        n, m, _ = source(BASE + (d,))
        low, high = shadow(BASE + (d,))
        low, high = A * low + B, A * high + B
        for y, _ in orbit(m, 53)[:-1]:
            low, high = branch(low, y % 2), branch(high, y % 2)
        require(-1 < low <= high, 'fixed rational slope crosses on both next depths')
        require(
            low == (-Q(2, 3) if d == 2 else -Q(469, 729)), 'fixed-slope lower endpoint'
        )
    n, m, _ = source(BASE + (2,) * 4)
    for mult, add in ((3, 1), (3, -1), (5, 1)):
        for initial in (n, m):
            code = ''
            x = initial
            for _ in range(2):
                code += str(x % 2)
                x = step(x, mult, add)
            require(
                code == ('11' if (mult, add) == (3, 1) else '10'),
                'literal control words differ',
            )
    signed = [5, 7, 10, 5]
    require(
        all(step(a, 3, -1) == b for a, b in zip(signed, signed[1:])),
        'positive signed cycle',
    )
    require(Q(3**2, 2**3) > 1, 'signed cycle has expanding multiplier')
    require(Q(1 - 3, 2) + 1 == 0, 'positive ternary shifted odd deposit')
    for mult, add in ((3, -1), (5, 1)):
        require(Q(add - mult, 2) + 1 == -1, 'negative cousin shifted odd deposit')


def long_run_certificate() -> None:
    """Reconstruct one fixed paid pair, its obstruction, and its L8 repair."""
    data = json.loads((Path(__file__).parent / 'assets' / 'long_run.json').read_text())
    require(
        (
            data['source_modulus'],
            data['source_residue'],
            data['output_numerator'],
            data['output_constant'],
        )
        == (6561, 658, 544, -23341),
        'asset source formula',
    )
    require(
        (
            data['input_horizon'],
            data['output_run_start'],
            data['output_depth'],
            data['strip_width'],
            Q(data['strip_epsilon']),
            Q(data['normalized_slope_cap']),
            data['output_edge_cap'],
            data['first_output_edge_cap'],
            data['output_lead_cap'],
        )
        == (3682, 1156, 19, 12, Q(1, 4), 2 * A, 8, 32, 64),
        'asset bounds',
    )
    depths = tuple(map(int, data['return_depths']))
    require(depths[: len(BASE)] == BASE and set(depths[1:]) <= {2, 3}, 'D23 word')
    require(len(depths) == 1172 and sum(d + 1 for d in depths) == 3682, 'input horizon')
    n, m, word = source(depths + (data['lookahead_depth'],))
    advances = tuple(map(int, data['output_advances']))
    require(len(advances) == len(depths), 'one edge per input return')
    require(
        1 <= advances[0] <= 32 and all(1 <= v <= 8 for v in advances[1:]),
        'finite output edge bounds',
    )
    ts, ss = [0], [0]
    for d, advance in zip(depths, advances):
        ts.append(ts[-1] + d + 1)
        ss.append(ss[-1] + advance)
    require(all(s - j <= 64 for j, s in enumerate(ss)), 'retained output lead band')
    require(ss[-1] <= len(word) + 5, 'output stays inside forced cylinder')
    xs, ys = orbit(n, ts[-1]), orbit(m, max(ss[-1], 1176))
    require(order(ys[1156][0])[1] == 19, 'actual output depth19 at time1156')
    require(all(y % 2 for y, _ in ys[1156:1172]), 'first16 forced odd steps')
    require(Q(3, 2) ** 10 == Q(59049, 1024) > 48, 'L4 obstruction inequality')
    current = Q(0)
    negatives = 0
    for t, s in zip(ts, ss):
        lo, hi = bounds(xs[t], ys[s])
        new = max(current, lo)
        require(new <= min(2 * A, hi), 'finite monotone strip feasibility')
        x, px = xs[t]
        y, py = ys[s]
        delta = y + 1 - new * py * (x + 1) / px
        require(-12 <= delta <= -Q(1, 4), 'actual finite pole strip')
        if t:
            g = -(new - current) * py * (x + 1) / px
            require(g <= 0, 'all reset contributions nonpositive')
            negatives += g < 0
        current = new
    require(len(ts) == 1173 and negatives == 540, 'retained finite repair')
    # This is a bounded consistency check, never certification of an infinite
    # counterexample minimum. Include all stated even-ancestor powers.
    initial_order = order(n)
    for x, _ in xs:
        for j in range(25):
            require(
                rough_ancestor(x << j) >= initial_order,
                'finite rough-ancestor consistency check',
            )


def source_clock_tests() -> None:
    """Recompute the fixed-source interval failures and the B calibration."""
    n, m = 136420887149983, 11311227344851
    require(Q(m) == A * n + B and order(m) < order(n), 'small paid source')
    xs, ys = orbit(n, 365), orbit(m, 2000)
    for t in range(51):
        x, px = xs[t]
        y, py = ys[t]
        slope = A * py / px
        offset = y - slope * x
        gap = offset + 1 - slope
        if t < 50:
            require(
                abs(offset) <= 12 and -12 <= gap <= -Q(1, 4),
                'finite raw synchronous strip',
            )
        else:
            require(gap == -Q(188, 2187) > -Q(1, 4), 'raw strip failure at50')
    lo, hi = Q(0), None
    first_failure = None
    for t in range(64):
        low, high = bounds(xs[t], ys[t])
        lo, hi = max(lo, low), high if hi is None else min(hi, high)
        if lo > hi:
            first_failure = t
            break
    require(first_failure == 53, 'synchronous all-real-slope failure')
    require(lo == Q(83772719284339, 1010354432398056), 'incompatible lower endpoint')
    require(hi == Q(132381581091301, 1596609473419150), 'incompatible upper endpoint')
    require(xs[103][0] == 5132265425072, 'first stated minimum-violation value')
    require(rough_ancestor(xs[103][0]) == (570251713897, 2), 'cheaper joined source')

    def returns(rows: list[tuple[int, Q]], horizon: int) -> list[int]:
        times, t = [0], 0
        while t < horizon:
            while t < len(rows) - 1 and rows[t][0] % 2:
                t += 1
            while t < len(rows) - 1 and rows[t][0] % 2 == 0:
                t += 1
            if t > horizon:
                break
            times.append(t)
        return times

    for width, edge, failure in ((12, 4, 187), (100, 8, 289)):
        states = {0: [bounds(xs[0], ys[0], width)]}
        found = None
        for j, t in enumerate(returns(xs, 300)[1:], 1):
            candidates: dict[int, list[tuple[Q, Q]]] = {}
            for old_s, intervals in states.items():
                for s in range(old_s + 1, old_s + (32 if j == 1 else edge) + 1):
                    low, high = bounds(xs[t], ys[s], width)
                    for left, right in intervals:
                        start, end = max(left, low), min(right, high)
                        if start <= end:
                            candidates.setdefault(s, []).append((start, end))
            states = {}
            for s, intervals in candidates.items():
                merged: list[tuple[Q, Q]] = []
                for left, right in sorted(intervals):
                    if merged and left <= merged[-1][1]:
                        merged[-1] = (merged[-1][0], max(right, merged[-1][1]))
                    else:
                        merged.append((left, right))
                states[s] = merged
            if not states:
                found = t
                break
        require(found == failure, 'variable-clock constant-slope failure')

    xs = orbit(699370840571295, 100)
    ys = orbit(2087559600937087, 130)
    for t in returns(xs, 46):
        if t < 9:
            continue
        x, px = xs[t]
        y, py = ys[t + 12]
        a = Q(2176, 729) * py / px
        require(a == Q(17, 32) and order(x)[1] in (2, 3), 'known B alignment')
        require(y + 1 - a * (x + 1) in (-Q(15, 8), -Q(5, 4)), 'known B pole gap')


def main() -> int:
    """Report exact evidence scopes with the repository checker."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker()
    for name, check in (
        ('all-real-slope and finite-grid shadow barriers', shadow_barriers),
        ('same-source one-point repair', real_component_repair),
        (
            'eventual-zero mechanism and signed/quinary controls',
            eventual_zero_and_controls,
        ),
        ('forced long run and exact finite L8 certificate', long_run_certificate),
        ('fixed-source real intervals and B calibration', source_clock_tests),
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
