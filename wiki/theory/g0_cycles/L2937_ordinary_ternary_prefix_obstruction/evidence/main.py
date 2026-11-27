"""Exact ordinary ternary-prefix obstruction; --quick has identical coverage."""

from fractions import Fraction as F

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)


def need(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise RuntimeError(label)


def step(x, multiplier=3, forcing=1):
    z = multiplier * x + forcing
    need(z != 0, 'nonzero native numerator')
    magnitude = abs(z)
    e = (magnitude & -magnitude).bit_length() - 1
    need(e >= 1, 'odd native input')
    return z // 2**e, e


def family(n):
    b = 3**n + 1
    power, denominator = 2**(b - 1) + 1, 3**(n + 1)
    need(power % denominator == 0, 'three-power divisibility')
    t = power // denominator
    need(t % 2 == 1 and t % 3 != 0, 'exact three-power valuation')
    y = 2**(n + 1) * t - 1
    x = 3 * y + 2
    xs, ys, source, target = [x], [y], [], []
    for _ in range(2 * n):
        nxt, e = step(xs[-1])
        xs.append(nxt)
        source.append(e)
    for _ in range(n + 1):
        nxt, e = step(ys[-1])
        ys.append(nxt)
        target.append(e)
    need(source == [1] * n + [2] * n, 'exact ordinary source prefix')
    need(target == [1] * n + [b] and ys[-1] == 1, 'exact quotient word to one')
    need(all(z > x for z in xs[1:]), 'strict source minimum guard')
    need(3**n * (xs[-1] - x) == 2**(b - 2 * n) * (9**n - 8**n)
         + 2 * 3**n - 2**(n + 1), 'exact positive difference')
    for k in range(n + 1):
        need(ys[k] == 3**k * 2**(n + 1 - k) * t - 1, 'initial quotient formula')
        need(xs[k] == 3 * ys[k] + 2, 'initial balanced quotient')
        need([r for r in (-2, 0, 2) if (xs[k] + r) % 3 == 0] == [-2],
             'unique balanced correction')
        need(xs[n + k] == 3**k * 2**(b - 2 * k) + 1, 'complete contracting tail')
    return x, y


def word_data(word):
    a, rho = 0, 0
    for e in word:
        rho, a = 3 * rho + 2**a, a + e
    return a, rho, 2**a - 3**len(word)


def rational_lap(x, length):
    total = 0
    for _ in range(length):
        z = 3 * x.numerator + x.denominator
        need(z > 0, 'positive rational step')
        e = (z & -z).bit_length() - 1
        need(e > 0, 'exact odd rational step')
        x, total = F(z // 2**e, x.denominator), total + e
    return x, total


def synchronized_controls():
    labels = {
        'S1': (1, 0, 2, 1, 1, 1, 2, 1, 2, 2, 1, 2, 2, 1, 2, 2, 1),
        'S2': (0, 1, 0, 2, 1, 2, 1, 2, 2, 2, 2, 2, 1, 2, 2, 1, 1),
        'V7': (1, 1, 1, 2, 2, 0, 1, 1, 2, 2, 1, 1, 2, 2, 1, 2, 2),
    }
    fixtures = {name: tuple(e for s in row for e in (1,) * s + (2, 2))
                for name, row in labels.items()}
    fixtures.update(q59=(1, 2, 1, 2, 1, 3),
                    affine9=(3, 2, 1, 1, 1, 1, 4, 1, 1),
                    module8=(1, 1, 1, 1, 2, 3, 1, 3))
    for name, word in fixtures.items():
        a, rho, delta = word_data(word)
        x = start = F(rho, delta)
        count = closed = same_total = 0
        for source_e in word:
            for depth in (1, 2, 3):
                modulus = 3**depth
                r = (-x.numerator * pow(x.denominator, -1, modulus)) % modulus
                if r % 2:
                    r -= modulus
                y = (x + r) / modulus
                need(abs(r) < modulus and r % 2 == 0, 'balanced depth correction')
                need(y.denominator == x.denominator and y.numerator % 2 == 1,
                     'complete quotient denominator and oddness')
                if y <= 0:
                    continue
                end, weight = rational_lap(y, len(word))
                count += 1
                closed += end == y
                same_total += weight == a
            x = (3 * x + 1) / 2**source_e
        need(x == start, 'retained rational source closure')
        if name in labels:
            need((len(word), a, count, closed, same_total) == (58, 92, 174, 0, 0),
                 'complete three-depth synchronized failure')
        elif name == 'q59':
            need(closed == 1, 'working rational quotient return')
        else:
            need(closed == 0 and same_total == {'affine9': 2, 'module8': 4}[name],
                 'correct counts need not close the endpoint')
    need(rational_lap(F(133, 59), 6) == (F(133, 59), 10), 'explicit q59 target')
    source, target = (1,) * 7 + (2, 8) + (1,) * 3, (1,) * 7 + (4, 1, 1, 2, 5)
    a, rho, delta = word_data(source)
    at, rt, dt = word_data(target)
    need((len(source), a) == (12, 20) and (len(target), at, dt) == (12, 20, delta),
         'negative-correction separate counts')
    need(3 * rt == rho - 2 * delta, 'negative correction gives a literal return')


def main():
    evidence_parser(__doc__).parse_args()
    examples = [family(n) for n in range(1, 9)]
    need(examples[:3] == [(11, 3), (455, 151), (79536431, 26512143)], 'small exact examples')
    for predecessor in range(1, 1000, 2):
        x, previous = step(predecessor)
        nxt, current = step(x)
        c, cn = 2 * (-1)**previous, 2 * (-1)**current
        need((x + c) % 3 == 0 and (nxt + cn) % 3 == 0, 'ordinary quotient divisibility')
        y, yn = (x + c) // 3, (nxt + cn) // 3
        need(y > 0 and y % 2 == 1 and yn > 0 and yn % 2 == 1, 'positive odd quotients')
        forcing = (1 + 2 * (-2)**current - 6 * (-1)**previous) // 3
        need(2**current * yn == 3 * y + forcing, 'general exact quotient forcing')
        if previous in (1, 2) and current in (1, 2):
            p, s = int(previous == 2), int(current == 2)
            need(forcing == 1 + 4 * (s - p), 'binary derivative forcing')
            u, un = (x - (2 * p - 1)) // 6, (nxt - (2 * s - 1)) // 6
            need(6 * u + 2 * p - 1 == x and 6 * un + 2 * s - 1 == nxt,
                 'integer sign coordinates')
            need(2**current * un == 3 * u + p - s, 'exact small-carry row')
    for un in (3, 4, 33, 1000):
        for previous in (0, 1):
            for current in (0, 1):
                for f in range(1, 12):
                    equation = (2**f - 2**(1 + current)) * un == 1 - previous + current
                    need(equation == (f == 1 + current and previous == 1 and current == 0),
                         'same-endpoint unit repair obstruction')
    controls = (
        (3, 1, (1,)), (3, -1, (5, 7)),
        (3, -1, (17, 25, 37, 55, 41, 61, 91)),
        (3, 1, (-1,)), (3, 1, (-5, -7)),
        (3, 1, (-17, -25, -37, -55, -41, -61, -91)),
        (5, 1, (13, 33, 83)), (5, 1, (17, 43, 27)),
    )
    for multiplier, forcing, states in controls:
        for i, x in enumerate(states):
            need(step(x, multiplier, forcing)[0] == states[(i + 1) % len(states)],
                 'retained native control cycle')
    synchronized_controls()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
