"""Check the exponents and the finite steps behind uniform prices.

Run from the repository root with the repository Python environment. The
evidence page beside this program gives the command.

The exponents in clauses (b) to (e) are compared as fractions or integer
powers. The three steps of clause (a), its two final bounds and the rank
bound are tested on actual orbits with the constants measured on each
orbit, in exact rational arithmetic. For d = 1 a live repeat needs a cycle
other than 1, 2, so the removal of laps is tested on the maps with 3x + d
for d > 1. Clauses (b), (d) and (e) assume estimates for all starts that
are open or not effective, so no check reaches them as a whole.

The full run takes a few seconds. The option --quick uses smaller ranges.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser

ALIGN = Fraction(27, 8)


def step(x: int, d: int = 1) -> int:
    """Return the shortcut image of x for the map with 3x + d."""
    return (3 * x + d) // 2 if x % 2 else x // 2


def live_prefix(m: int, d: int = 1) -> tuple[list[int], list[Fraction], int | None]:
    """Return the live states, their coefficients and the first repeat time.

    The repeat time is None if no live state repeats an earlier one.
    """
    states, coefficients = [m], [Fraction(1)]
    seen, repeat = {m}, None
    while True:
        x = states[-1]
        coefficient = coefficients[-1] * (Fraction(3, 2) if x % 2 else Fraction(1, 2))
        if coefficient < 1:
            return states, coefficients, repeat
        x = step(x, d)
        if repeat is None and x in seen:
            repeat = len(states)
        seen.add(x)
        states.append(x)
        coefficients.append(coefficient)


def exponent(b: Fraction, t: Fraction, source: Fraction) -> Fraction:
    """Return the exponent (B + b t)/(1 - b t) of clause (b)."""
    return (source + b * t) / (1 - b * t)


def check_exponents(chk: Checker) -> None:
    """Check the numerical statements of clauses (b) to (e)."""
    # compare eta with 1/20 through a lower rational value of log_3 2
    a, n = 306, 485
    chk.check('306/485 < log_3 2', 3**a < 2**n)
    chk.check('306/485 > 1/2', 2 * a > n)
    lhs = n ** (20 * n)
    rhs = 2 ** (19 * n) * (a**a * (n - a) ** (n - a)) ** 20
    chk.check('entropy at 306/485 is below 19/20', lhs < rhs)

    # evaluate the exponents obtained from the two occupation bounds
    calibrated = Fraction(41, 40)
    b, s = Fraction(19, 20), Fraction(89926, 100000)
    chk.check('threshold 20/19 from b = 19/20', b * Fraction(20, 19) == 1)
    chk.check('L8989 with b = 19/20', exponent(b, Fraction(1), Fraction(1)) == 39)
    value = exponent(b, calibrated, Fraction(1))
    chk.check('L8996 with b = 19/20', value == Fraction(1579, 21) < 76)
    value = 2 * b / (1 - b * calibrated)
    chk.check('length under L8996 with b = 19/20', value == Fraction(1520, 21))
    value = exponent(b, calibrated, calibrated)
    chk.check('L8995 with b = 19/20', value == Fraction(533, 7) < 77)
    chk.check('t = 10/9 with b = 0.89926', s * Fraction(10, 9) < 1)
    value = exponent(s, Fraction(1), Fraction(1))
    chk.check('L8989 with b = 0.89926', 18 < value < 19)
    value = exponent(s, calibrated, Fraction(1))
    chk.check('L8996 with b = 0.89926', 24 < value < 25)
    value = exponent(s, calibrated, calibrated)
    chk.check('L8995 with b = 0.89926', 24 < value < 25)

    # bound r = ln(3/2)/ln(16/15) and the size of the constant for L8996
    low = Fraction(3, 2) ** 100 > Fraction(16, 15) ** 628
    high = Fraction(3, 2) ** 100 < Fraction(16, 15) ** 629
    chk.check('6.28 < r < 6.29', low and high)
    power = Fraction(200, 3) * b * calibrated / (1 - b * calibrated)
    chk.check('power of e in the constant for L8996', power > 2473)
    chk.check('e^2473 > 10^1000', 2718**2473 > 10 ** (1000 + 3 * 2473))


def check_orbits(chk: Checker, limit: int) -> None:
    """Check the steps and the two bounds of clause (a) on orbits."""
    identity = aligned = True
    bounds = {'(1,1/2)': True, '(1,2/3)': True, '(1/2,2/3)': True}
    dropped = {'source': 0, 'alignment': 0, 'exponent': 0}
    attained = repeats = 0
    largest = Fraction(0)
    for m in range(1, limit + 1):
        states, lam, repeat = live_prefix(m)
        repeats += repeat is not None
        product = Fraction(1)
        for j, x in enumerate(states):
            # compare the state with its product formula and the alignment
            if m <= 2000:
                identity &= x == m * lam[j] * product
                product *= 1 + Fraction(x % 2, 3 * x)
            jump = lam[j] / lam[j - j % 4]
            aligned &= jump <= ALIGN
            attained += jump == ALIGN
        # measure the constants of the hypotheses on this live prefix
        count, top = len(states), max(lam)
        ratio = max(x / (m * value) for x, value in zip(states, lam, strict=True))
        largest = max(largest, ratio)
        price = max(lam[v] / (v + 1) for v in range(0, count, 4))
        price_sq = max(lam[v] ** 2 / (v + 1) for v in range(0, count, 4))
        high, square, cube = 0, Fraction(0), Fraction(0)
        for u, x in enumerate(states):
            high = max(high, x)
            square = max(square, Fraction((u + 1) ** 2, high))
            cube = max(cube, Fraction((u + 1) ** 3, high**2))
        # compare both conclusions with the constants just measured
        reach, gain, gain_sq = ratio * m, ALIGN * price, ALIGN**2 * price_sq
        bounds['(1,1/2)'] &= top <= square * reach * gain**2
        bounds['(1,1/2)'] &= count <= square * reach * gain
        bounds['(1,2/3)'] &= top <= cube * reach**2 * gain**3
        bounds['(1,2/3)'] &= count <= cube * (reach * gain) ** 2
        bounds['(1/2,2/3)'] &= top**4 <= cube * reach**2 * gain_sq**3
        bounds['(1/2,2/3)'] &= count**2 <= cube * reach**2 * gain_sq
        # count the starts that violate a formula with one factor removed
        dropped['source'] += top > square * ratio * gain**2
        dropped['alignment'] += top > square * reach * price**2
        dropped['exponent'] += top**2 > square * reach * gain**2
    chk.check('product formula through start 2000', identity)
    chk.check('alignment costs at most 27/8', aligned)
    chk.check('the factor 27/8 is attained', attained > 0)
    chk.check('m = 7, u = 3 attains 27/8', live_prefix(7)[1][3] == ALIGN)
    chk.check('x_u <= 2^66 m lambda_u, and 2^66 < e^(200/3)', largest <= 2**66)
    for name, ok in bounds.items():
        chk.check(f'both bounds of (a) at (t,b) = {name}', ok)
    print('  largest x_u/(m lambda_u) is about', float(largest))
    print('  starts violating a changed formula', dropped)
    for name, number in dropped.items():
        chk.check(f'the formula fails without its {name} term', number > 0)
    chk.check('no live repeat for d = 1 in the range', repeats == 0)


def check_laps(chk: Checker, limit: int) -> None:
    """Check that complete laps can be removed from live prefixes."""
    cases, reduced, contracting = 0, True, True
    for d in (5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 35, 37):
        for m in range(1, limit + 1):
            states, lam, repeat = live_prefix(m, d)
            if repeat is None:
                continue
            period = repeat - states.index(states[repeat])
            lap = lam[repeat] / lam[repeat - period]
            contracting &= lap < 1
            for u in range(repeat, len(states)):
                # drop laps until the time precedes the first repeat
                early = u - period * ((u - repeat) // period + 1)
                reduced &= 0 <= early < repeat and lam[early] > lam[u]
                reduced &= lam[u] == lam[u - period] * lap
                reduced &= states[early] == states[u]
                cases += 1
    print('  live times at or after a repeat', cases)
    chk.check('repeated live times occur for some d > 1', cases > 0)
    chk.check('laps contract for d > 1', contracting)
    chk.check('removing laps raises the coefficient', reduced)
    # the cycle 5, 7, 10 of the map with 3x - 1 expands
    lap = [5, 7, 10]
    closed = [step(x, -1) for x in lap] == [7, 10, 5]
    odd = sum(x % 2 for x in lap)
    chk.check('the lap for d = -1 expands', closed and 3**odd > 2 ** len(lap))


def check_core_price(chk: Checker, limit: int) -> None:
    """Check that the price of L8995 is a power of the source."""
    ok = True
    for source in range(2, limit + 2):
        a = b = 0
        core = source
        while core % 2 == 0:
            core, a = core // 2, a + 1
        while core % 3 == 0:
            core, b = core // 3, b + 1
        # compare fortieth powers
        lhs = 3 ** (40 * a) * ((b + 1) * (core + 1)) ** 41
        ok &= lhs <= 2 ** (40 * a + 41) * source**41
    chk.check('L8995 right side is at most (2(m+1))^(41/40)', ok)


def check_rank(chk: Checker, limit: int) -> None:
    """Check the rank argument for clause (e) below a height limit."""
    # every edge ending at z starts below z
    rank = [0] * (limit + 1)
    live = {}
    for n in range(1, limit + 1):
        states, lam, _ = live_prefix(n)
        live[n] = (states, lam)
        lowest = None
        for x, value in zip(states[1:], lam[1:], strict=True):
            if lowest is None or value < lowest:
                lowest = value
                if x <= limit:
                    rank[x] = max(rank[x], rank[n] + 1)
    base, gap = Fraction(8, 5), Fraction(16, 15)
    constant = max(base ** rank[z] / (z + 1) for z in range(1, limit + 1))
    chk.check('rank price holds with C = 1 in the range', constant <= 1)
    powers = {k: Fraction(3, 2) ** k for k in range(max(rank) + 1)}
    gaps = {k: gap**k for k in range(max(rank) + 1)}
    record = paid = True
    for m, (states, lam) in live.items():
        ratio = max(x / (m * value) for x, value in zip(states, lam, strict=True))
        for x, value in zip(states, lam, strict=True):
            if x <= limit:
                record &= value <= powers[rank[x]]
                paid &= gaps[rank[x]] <= constant * (x + 1) / value
                paid &= gaps[rank[x]] <= constant * ratio * (m + 1)
    print('  largest rank', max(rank))
    chk.check('lambda_u <= (3/2)^D(x_u)', record)
    chk.check('(16/15)^D(x_u) <= C R (m+1)', paid)


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__ or 'Check uniform prices.').parse_args()
    chk = Checker()
    check_exponents(chk)
    check_orbits(chk, 2000 if args.quick else 30000)
    check_laps(chk, 200 if args.quick else 2000)
    check_core_price(chk, 2000 if args.quick else 50000)
    check_rank(chk, 2000 if args.quick else 30000)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
