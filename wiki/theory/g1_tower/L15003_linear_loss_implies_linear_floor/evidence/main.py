"""Check the constants and the finite steps of the passage from linear loss to a floor.

Run from the repository root with uv run --no-sync python and the path of this file.

Allow a few seconds in either mode. The arithmetic is by
integers and fractions, and every logarithm is an enclosure of width 2^-64
with integer ends. The hypothesis is open. For the tested prefixes of each
orbit the program uses an upper bound for the least nonnegative B covering
the chains from the first anchor. Both modes test the starts to 2^20.
The quick mode takes fewer orbits for the inequalities.
"""

from __future__ import annotations

from fractions import Fraction
from functools import cache
from itertools import pairwise
from typing import NamedTuple

from tools import Checker, evidence_parser
from tools.core.exactlog import log2_enclosure, sign_log2_form

BITS = 64
ONE = 1 << BITS
# Pairs (epsilon, A) in thousandths. The last two rows have A below log2(3).
GRID = [(e, a) for e in (10, 100, 300, 600) for a in (1700, 2000, 2600)]
GRID += [(300, 1400), (600, 800)]


class Anchor(NamedTuple):
    """The start of a maximal odd run, with its depth and its odd part."""

    time: int
    depth: int
    bank: int


@cache
def log2_ends(n: int) -> tuple[int, int]:
    """Return integers lo, hi with lo <= 2^64 log2(n) <= hi."""
    lo, hi = log2_enclosure(n, BITS)
    return int(lo * ONE), int(hi * ONE)


def step(x: int) -> int:
    """Apply the shortcut map."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def anchor_at(time: int, x: int) -> Anchor:
    """Split x + 1 into a power of two and an odd part."""
    y = x + 1
    depth = (y & -y).bit_length() - 1
    return Anchor(time, depth, y >> depth)


def orbit(n: int, extra: int) -> tuple[list[int], int]:
    """Return the states up to extra steps past the first repeat, and its time."""
    seen: set[int] = set()
    states = []
    x = n
    while x not in seen:
        seen.add(x)
        states.append(x)
        x = step(x)
    repeat = len(states)
    for _ in range(extra):
        states.append(x)
        x = step(x)
    return states, repeat


def find_anchors(states: list[int]) -> list[Anchor]:
    """List the starts of the maximal odd runs."""
    return [
        anchor_at(t, x)
        for t, x in enumerate(states)
        if x % 2 and (t == 0 or states[t - 1] % 2 == 0)
    ]


def check_constants(checker: Checker) -> None:
    """Check the gap lemma, the coefficients and the example at 1/100."""
    checker.check(
        'gap lemma to 400, equality at 1 and 2 only',
        [g for g in range(1, 401) if 2**g - 1 == 3 ** (g - 1)] == [1, 2]
        and all(2**g - 1 <= 3 ** (g - 1) for g in range(1, 401)),
    )
    # A - delta(2) <= 2(A-1) reads log2(3) <= A.
    checker.check('gap lemma fails at A = 3/2', sign_log2_form(Fraction(-3, 2), 1) > 0)
    checker.check('denominator is positive', sign_log2_form(-3, 2) > 0)
    # log2(3) > 1.584 and 2(log2(3)-1) < 1.172 give a margin at every epsilon
    # below 1/log2(3) < 0.632.
    checker.check(
        'enclosure of log2(3)',
        sign_log2_form(Fraction(-1584, 1000), 1) > 0
        and sign_log2_form(Fraction(-1585, 1000), 1) < 0
        and Fraction(1584, 1000) - Fraction(1172, 1000) * Fraction(632, 1000) > 0,
    )
    for thousandths in (10, 100, 200):
        eps = Fraction(thousandths, 1000)
        a = 2 * (1 - eps)
        # Forms u + v log2(3): twice the numerator equals the denominator.
        numerator = (Fraction(1), -eps)
        denominator = (a + 2 * eps, -2 * eps)
        checker.check(
            f'constant is 1/2 at epsilon = {eps}',
            (2 * numerator[0], 2 * numerator[1]) == denominator
            and sign_log2_form(a, -1) > 0,
        )
    # At epsilon = 1/100, theta = (99/100) log2(3) - (log2(3) - 1) A.
    lo, hi = (Fraction(v, ONE) for v in log2_ends(3))
    share, small, large = Fraction(99, 100), Fraction(2682, 1000), Fraction(2683, 1000)
    checker.check(
        'theta at 1/100: A = 2.682 passes 2^-20, A = 2.683 is negative',
        share * lo - (hi - 1) * small > Fraction(1, 2**20)
        and share * hi - (lo - 1) * large < 0,
    )
    # With x = log2(3), the constant of (a) exceeds 1 - 1/x exactly when
    # x - epsilon x^2 + 2 epsilon (x-1)^2 > (x-1) A.
    eps, small, large = Fraction(1, 100), Fraction(26782, 10000), Fraction(26783, 10000)
    checker.check(
        'constant of (a) at 1/100: above c_0 at A = 2.6782, below at A = 2.6783',
        lo - eps * hi**2 + 2 * eps * (lo - 1) ** 2 > (hi - 1) * small
        and hi - eps * lo**2 + 2 * eps * (hi - 1) ** 2 < (lo - 1) * large,
    )
    # 3 ln(3/2) > 1, from ln((1+z)/(1-z)) > 2z at z = 1/5.
    checker.check('least element bound', 3 * 2 * Fraction(1, 5) > 1)


def check_small_starts(checker: Checker) -> None:
    """Every start from 2 to 2^20 goes below itself, so it reaches 1."""
    limit = 2**20
    late = []
    for n in range(3, limit + 1, 4):
        x = n
        for _ in range(1000):
            x = step(x)
            if x < n:
                break
        else:
            late.append(n)
    # Even n drops at once and n = 1 (mod 4) above 1 drops in two steps.
    drops = all((3 * r + 1) // 2 % 2 == 0 for r in range(1, 400, 4))
    checker.check('starts to 2^20 reach 1', not late and drops, str(late[:3]))


def check_identities(checker: Checker, starts: list[int]) -> None:
    """Check the chain identities by integers on consecutive anchors."""
    bad = []
    for n in starts:
        states, repeat = orbit(n, 12)
        anchors = find_anchors(states)
        first = anchors[0]
        end = anchors[-1]
        # Reset of every hop, whose toll is 2^g - 1.
        for p, q in pairwise(anchors):
            gap = q.time - p.time - p.depth
            if 2 ** (gap + q.depth) * q.bank != 3**p.depth * p.bank + 2**gap - 1:
                bad.append(('reset', n, p.time))
        # X = 3^D m_0 times the product of (1 + 1/y) over the even steps.
        clock = end.time + end.depth - first.time - first.depth
        above, below = 2**clock * end.bank, first.bank
        for x in states[first.time : end.time]:
            if x % 2:
                below *= 3
            else:
                above *= x + 1
                below *= x + 2
        if above != below:
            bad.append(('height', n, end.time))
        # Before a repeat the product of (1+1/y)^2 is at most 2E+1.
        above, below, evens = 1, 1, 0
        for x in states[:repeat]:
            if x % 2 == 0:
                above, below, evens = above * (x + 2), below * (x + 1), evens + 1
        if above**2 > (2 * evens + 1) * below**2:
            bad.append(('distinct', n, repeat))
    checker.check(f'chain identities on {len(starts)} orbits', not bad, str(bad[:2]))


def check_inequalities(checker: Checker, starts: list[int]) -> None:
    """Check displays (6), (7), (8) and (15) with the measured loss of each orbit."""
    alpha_lo, alpha_hi = log2_ends(3)
    failures = []
    tests = 0
    late_floor = 0
    low_slope = 0
    wrong_sign = 0
    for n in starts:
        states, repeat = orbit(n, 40)
        anchors = find_anchors(states)
        bits = n.bit_length()
        # For each chain length: the clock, log2(m_0) + sum log2(w_l) from
        # below, and log2(X) from below.
        chains = []
        # deltas[k] is the sum of g - log2(2^g - 1) over the first k gaps, from
        # above, so that A k - deltas[k] is the hop sum of (6) from below.
        deltas = [0]
        toll = log2_ends(anchors[0].bank)[0]
        clock = 0
        for p, q in pairwise(anchors):
            gap = q.time - p.time - p.depth
            clock += gap + q.depth
            toll += log2_ends(2**gap - 1)[0]
            deltas.append(deltas[-1] + gap * ONE - log2_ends(2**gap - 1)[0])
            chains.append((clock * ONE, toll, clock * ONE + log2_ends(q.bank)[0]))
        # Prefix data: odd steps, runs begun, even steps, log2 product below.
        rows = [(0, 0, 0, 0)]
        for t, x in enumerate(states):
            odd, runs, even, height = rows[-1]
            if x % 2:
                runs += t == 0 or states[t - 1] % 2 == 0
                odd += 1
            else:
                even += 1
                height += log2_ends(x + 2)[0] - log2_ends(x + 1)[1]
            rows.append((odd, runs, even, height))
        for e, a in GRID:
            # All quantities below carry the factor 1000 * 2^64.
            loss = 0
            for k, (span, tolls, size) in enumerate(chains, 1):
                loss = max(loss, 1000 * (span - tolls) - e * size - a * k * ONE)
            top = max(a * ONE, 1000 * alpha_lo)
            rate = 1000 * ONE - e * alpha_lo
            weight = top - 2 * e * (alpha_hi - ONE)
            # The terms d_0 + (1 + epsilon) log2(m_0) that (6) bounds by 2 b(n).
            start = 1000 * anchors[0].depth * ONE
            start += (1000 + e) * log2_ends(anchors[0].bank)[0]
            if start > 2000 * bits * ONE:
                failures.append(('start', n, 0, e, a))
            for t, (odd, runs, even, height) in enumerate(rows):
                room = 2000 * bits * ONE + loss
                tests += 1
                if runs:
                    hops = a * (runs - 1) * ONE - 1000 * deltas[runs - 1]
                    exact = hops + e * height + start + loss
                    if rate * odd > exact:
                        failures.append(('hops', n, t, e, a))
                    # Controls: a slope lower by 1/10, or -J_t for J_t, must fail.
                    low_slope += rate * odd > exact - 100 * (runs - 1) * ONE
                    wrong_sign += rate * odd > exact - 2 * e * height
                if rate * odd > (top - 1000 * ONE) * even + e * height + room:
                    failures.append(('split', n, t, e, a))
                if rate * t > weight * even + room:
                    failures.append(('floor', n, t, e, a))
                if t <= repeat and rate * odd > a * runs * ONE + e * height + room:
                    failures.append(('slope', n, t, e, a))
                # Control: a floor constant above 1/2 must fail on a long prefix.
                late_floor += 100 * even < 51 * t - 100
    # Alpha and the height are rounded so that each test is the stronger one. The
    # loss alone is rounded up, by less than 2^-40 on these orbits.
    checker.check(
        f'hops, floor, split and slope at {tests} rows',
        not failures,
        str(failures[:2]),
    )
    checker.check('hops fail with A lowered by 1/10', low_slope > 0)
    checker.check('hops fail with the sign of J_t reversed', wrong_sign > 0)
    checker.check('a floor constant 0.51 fails on these orbits', late_floor > 0)


def check_trivial_cycle(checker: Checker) -> None:
    """Check the chains of the cycle 1, 2 and the equality of (14) on it."""
    ok = True
    states = [1, 2] * 60
    anchors = find_anchors(states)
    clock = 0
    for k, (p, q) in enumerate(pairwise(anchors), 1):
        gap = q.time - p.time - p.depth
        clock += gap + q.depth
        ok &= (p.depth, p.bank, gap, q.bank, clock) == (1, 1, 1, 1, 2 * k)
    checker.check('chains of the cycle 1, 2', ok and step(1) == 2 and step(2) == 1)
    # One turn has U = 1 odd step, and J_c = log2(1 + 1/3) is the form 2 - log2(3).
    product = Fraction(2 + 2, 2 + 1)
    checker.check('J_c on the cycle 1, 2', product == Fraction(2**2, 3))
    for thousandths in (10, 100, 200):
        eps = Fraction(thousandths, 1000)
        a = 2 * (1 - eps)
        # theta = log2(3) (1 - epsilon) - (log2(3) - 1) A as a form u + v log2(3).
        theta = (a, 1 - eps - a)
        factor = a - 1 + eps
        checker.check(
            f'(14) is an equality at epsilon = {eps}, and 1/theta > 2',
            theta == (2 * factor, -factor)
            and sign_log2_form(*theta) > 0
            and sign_log2_form(2 * theta[0] - 1, 2 * theta[1]) < 0,
        )


def main() -> int:
    """Run the finite checks and state their limit."""
    args = evidence_parser(
        'Check the passage from linear loss to a floor.'
    ).parse_args()
    checker = Checker()
    count = 150 if args.quick else 2500
    starts = [*range(1, count + 1), *(2**m - 1 for m in range(20, 61, 8))]
    print(
        f'Orbits of 1 to {count} and of six starts 2^m - 1, '
        f'{len(GRID)} pairs (epsilon, A)'
    )
    check_constants(checker)
    check_trivial_cycle(checker)
    check_small_starts(checker)
    check_identities(checker, starts)
    check_inequalities(checker, starts)
    print('No instance of the hypothesis is tested.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
