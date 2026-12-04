from .checks import require

"""Exact unconstrained inverse-word counts by ternary class, no orbit claim."""
import json
import math
from array import array
from fractions import Fraction

def table(multiplier, sign, depth):
    old = array('I', [1])
    out = []
    for t in range(1, depth + 1):
        mod = len(old)
        new = array('I', (old[2 * p % mod] + (old[(2 * p - sign) // multiplier % mod] if (2 * p - sign) % multiplier == 0 else 0) for p in range(multiplier * mod)))
        require(sum(new) == (multiplier + 1) ** t, 'exact obligation failed')
        maximum = max(new)
        out.append({'depth': t, 'max': maximum, 'first_class': new.index(maximum), 'log2_max_per_depth': math.log2(maximum) / t})
        if t <= 7:
            for r in range(len(new)):
                p = r + multiplier ** t
                vertices = {p}
                for _ in range(t):
                    previous = {2 * x for x in vertices}
                    previous.update(((2 * x - sign) // multiplier for x in vertices if (2 * x - sign) % multiplier == 0))
                    require(all((x > 0 for x in previous)), 'exact obligation failed')
                    vertices = previous
                require(len(vertices) == new[r], 'exact obligation failed')
        old = new
    return (out, old)

def certificate():
    plus, plus_array = table(3, 1, 12)
    minus, minus_array = table(3, -1, 12)
    require([row['max'] for row in plus] == [2, 3, 5, 7, 10, 14, 20, 26, 36, 48, 64, 84], 'exact obligation failed')
    require(all((plus_array[r] == minus_array[-r % len(plus_array)] for r in range(len(plus_array)))), 'exact obligation failed')
    five, _ = table(5, 1, 5)
    require([row['max'] for row in five] == [2, 3, 4, 5, 7], 'complete five-map control maxima')
    require(84 ** 5 < 2 ** 32, 'exact obligation failed')

    def cycle_clock(start, multiplier, sign):
        x, clock, seen = (start, Fraction(1), set())
        while x not in seen:
            seen.add(x)
            clock *= Fraction(multiplier if x & 1 else 1, 2)
            x = (multiplier * x + sign) // 2 if x & 1 else x // 2
        require(x == start, 'exact obligation failed')
        return (sorted(seen), clock)
    minus_cycle, minus_clock = cycle_clock(5, 3, -1)
    five_cycle, five_clock = cycle_clock(1, 5, 1)
    require(minus_cycle == [5, 7, 10] and minus_clock ** 2 == Fraction(81, 64), 'exact obligation failed')
    require(five_cycle == [1, 2, 3, 4, 8] and five_clock == Fraction(25, 32), 'exact obligation failed')
    require(Fraction(1, 4) + Fraction(25, 4) * Fraction(1, 5) == Fraction(3, 2), 'exact obligation failed')
    return {'three_plus_blocks': plus, 'three_minus_maxima': [row['max'] for row in minus], 'five_blocks': five, 'rational_exponent_check': [84 ** 5, 2 ** 32], 'minus_cycle': minus_cycle, 'minus_squared_clock': str(minus_clock ** 2), 'five_cycle': five_cycle, 'five_clock': str(five_clock), 'five_squared_haar_diagonal': '3/2'}
