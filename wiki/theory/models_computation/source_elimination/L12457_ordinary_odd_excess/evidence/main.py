"""Finite exact evidence for L12457, not a universal convergence check.

Run from the repository root with uv run --no-sync python -O and this path.
Checks the R328/Q86 witness, multiplier bounds on starts through 1000,
and complete 3x-1 and 5x+1 control cycles. No external inputs or cached
success are read. Expected runtime: a few seconds or less. The universal
criteria require the mathematical proof; these samples check arithmetic.
"""

from tools import Checker, evidence_parser


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def step(n, multiplier=3, constant=1):
    return (multiplier*n+constant)//2 if n % 2 else n//2


def orbit_to_one(n):
    values = [n]
    while values[-1] != 1:
        require(len(values) < 10000, 'fixture trajectory cap exhausted')
        values.append(step(values[-1]))
    return values


def paired_return():
    R, Q = 328, 86
    require(0 < Q < R and R % 2 == Q % 2 == 0
            and R % 3 and Q % 3, 'positive canonical original price')
    source = [327, 491, 737, 1106]
    require(all(n % 2 for n in source[:-1]), 'literal OOO source prefix')
    require(all(step(a) == b for a, b in zip(source, source[1:])),
            'full source prefix')
    require(Q-1 == 85 and step(85) == 128, 'literal O donor prefix')
    x, y = 128, 1106
    require(y == 9*x-46, 'original pair relation')
    tx = len(orbit_to_one(x))-1
    ty = len(orbit_to_one(y))-1
    require((tx, ty) == (7, 88) and (tx+1, ty+3) == (8, 91),
            'first hitting times and full clocks')
    ox = oy = 0
    rows = []
    for t in range(91):
        rows.append((t, x, y, 2+oy-ox))
        ox += x % 2
        oy += y % 2
        x, y = step(x), step(y)
    require([t for t, _, _, d in rows if d == 2] == [0, 1],
            'all initial-floor returns before cycle entry')
    require(rows[88][1:] == (2, 1, 10)
            and rows[89][1:] == (1, 2, 11)
            and rows[90][1:] == rows[88][1:],
            'exact eventual pair and transported count period')


def multiplier_bounds():
    for start in range(1, 1001):
        odds = 0
        for t, value in enumerate(orbit_to_one(start)):
            require(value*2**t <= start*4**odds, 'ordinary excess bound')
            odds += value % 2
    count = 0
    for start in range(3, 1001):
        x, odds, t = start, 0, 0
        while x >= 3:
            require(3**(odds+1)*2**t <= start*10**odds,
                    'exact pre-entry rate bound')
            count += 1
            odds += x % 2
            x = step(x)
            t += 1
            require(t <= 10000, 'pre-entry fixture cap exhausted')
    require(count == 38890, 'complete declared pre-entry coverage')


def controls():
    fixtures = [
        (3, -1, [5, 7, 10], 2, -5),
        (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34], 7, -2363),
        (5, 1, [13, 33, 83, 208, 104, 52, 26], 3, 39),
        (5, 1, [17, 43, 108, 54, 27, 68, 34], 3, 51),
    ]
    for multiplier, constant, values, odds, bias in fixtures:
        a, b, denominator = 1, 0, 1
        require(len(set(values)) == len(values), 'complete minimal cycle')
        require(sum(x % 2 for x in values) == odds, 'cycle odd count')
        for i, current in enumerate(values):
            following = values[(i+1) % len(values)]
            require(step(current, multiplier, constant) == following,
                    'literal control cycle')
            if current % 2:
                a, b = multiplier*a, multiplier*b+constant*denominator
                require((2*following-constant) % multiplier == 0
                        and (2*following-constant)//multiplier == current,
                        'own odd inverse divisor and value')
            else:
                require(2*following == current, 'own even inverse')
            denominator *= 2
        require(b == bias and a*values[0]+b == denominator*values[0],
                'full control affine equation')
        require((2*odds > len(values)) if multiplier == 3
                else (2*odds < len(values)), 'signed excess comparison')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for name, function in (
        ('canonical price, literal clocks and initial-floor counterexample', paired_return),
        ('1000 complete trajectories and 38890 exact pre-entry bounds', multiplier_bounds),
        ('four complete control cycles with their own affine letters', controls),
    ):
        try:
            function()
        except Exception as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
