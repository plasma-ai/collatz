"""Finite basin, clock and inverse-pumping controls, using exact arithmetic.

The rational basin certificate is complete below its stated minimum.
Other finite grids corroborate the written identities, not cycle exclusion.
No output or private input files are used.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from .periodic_repair_checks import carry, guarded, inverse, literal


def offset_step(x: int, offset: int) -> int:
    """Apply the literal shortcut map on numerator coordinates."""
    return (3*x+offset)//2 if x % 2 else x//2


def eventual_cycle(n: int, offset: int) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Trace a finite control to its first repeated value, or fail explicitly."""
    values: list[int] = []
    seen: dict[int, int] = {}
    x = n
    while x not in seen:
        if x <= 0 or len(values) >= 1000:
            raise ValueError('finite basin control did not reach its declared cycle')
        seen[x] = len(values)
        values.append(x)
        x = offset_step(x, offset)
    return tuple(values), tuple(values[seen[x]:])


def v3(n: int) -> int:
    """The finite three-adic valuation; zero is handled separately by callers."""
    if n == 0:
        raise ValueError('zero has no finite valuation')
    n, result = abs(n), 0
    while n % 3 == 0:
        n //= 3
        result += 1
    return result


def first_one(n: int) -> tuple[int, int]:
    """Return first hitting time of one and the number of preceding odd steps."""
    x, length, odds = n, 0, 0
    while x != 1:
        if x <= 0 or length >= 1000:
            raise ValueError('finite clock control did not reach one')
        odds += x % 2
        x = offset_step(x, 1)
        length += 1
    return length, odds


def return_step(q: int) -> int:
    """Return the quotient at the next actual phase congruent to two mod three."""
    if q % 2:
        return (3*q+1)//2
    if q % 4 == 0:
        return 3*q//4
    return (q-2)//4


def basin_repair_checks() -> dict[str, bool]:
    """Reconstruct the controls and the finite identity grids in the account."""
    result: dict[str, bool] = {}

    groups = {
        (1, 2, 4): (1, 2, 4, 8, 9, 16, 18),
        (5, 10): (5, 10, 15, 20),
        (19, 31, 38, 49, 76): (3, 6, 7, 11, 12, 13, 14, 17, 19, 21, 22),
    }
    complete = sorted(n for group in groups.values() for n in group) == list(range(1, 23))
    disjoint = all(23 not in cycle for cycle in groups)
    all_paths = True
    for cycle, group in groups.items():
        for n in group:
            path, found = eventual_cycle(n, 5)
            all_paths &= tuple(sorted(found)) == cycle
            all_paths &= all(offset_step(a, 5) == b for a, b in zip(path, path[1:]))
            all_paths &= offset_step(path[-1], 5) == found[0]
    path, cycle = eventual_cycle(23, 5)
    result['rational basin certificate covers every positive numerator below 23'] = (
        complete and disjoint and all_paths
        and path == cycle == (23, 37, 58, 29, 46))
    word = (1, 1, 0, 1, 0)
    result['rational least basin control keeps literal plus one and full period'] = (
        carry(word) == 23 and 2**len(word)-3**sum(word) == 5
        and guarded(Fraction(23, 5), word*2)
        == [Fraction(x, 5) for x in (23, 37, 58, 29, 46, 23, 37, 58, 29, 46, 23)]
        and (0, 0) not in tuple(zip(word, word[1:]+word[:1])))
    result['basin minimum can precede the cycle minimum in the rational control'] = (
        min(eventual_cycle(3, 5)[1]) == 19
        and all(min(eventual_cycle(n, 5)[1]) == 1 for n in (1, 2)))

    clocks = {n: first_one(n) for n in range(1, 28)}
    lambdas = {n: 2*k-t for n, (t, k) in clocks.items()}
    xs, bits = literal(27, 59)
    result['27 needs the stated asynchronous clock surplus at every smaller coalescer'] = (
        clocks[27] == (70, 41) and lambdas[27] == 12
        and min(lambdas[n] for n in range(1, 27)) == -4
        and max(lambdas[n] for n in range(1, 27)) == 0)
    result['complete prefix replacement 15 to 23 meets 27 with surplus 14'] = (
        xs[-1] == offset_step(15, 1) == 23 and sum(bits) == 37
        and (1-59)-2*(1-37) == 14
        and lambdas[15]-lambdas[27] == 2*(1-37)-(1-59))
    # Common endpoint times can extend beyond the first hit of one.
    clock_identity = True
    for n, a in ((27, 15), (27, 1), (13, 3), (369, 368)):
        tn, kn = first_one(n)
        ta, ka = first_one(a)
        for extra_n in range(3):
            for extra_a in range(3):
                t, k = tn+2*extra_n, kn+extra_n
                b, ell = ta+2*extra_a, ka+extra_a
                clock_identity &= 2*ka-ta-(2*kn-tn) == 2*(ell-k)-(b-t)
                clock_identity &= literal(n, t)[0][-1] == literal(a, b)[0][-1] == 1
    result['clock identity retains independently repeated trivial tails'] = clock_identity

    simple = guards = finite_bound = True
    fixed_examples = 0
    total = 0
    for length in range(1, 7):
        for block in product((0, 1), repeat=length):
            ell = sum(block)
            if not ell:
                continue
            p, q, s = 2**length, 3**ell, carry(block)
            delta = p-q
            for z in (-17, -5, -1, 1, 2, 7, 23, 40):
                defect = delta*z-s
                for r in range(1, 5):
                    expected = Fraction(p**r*defect+s*q**r, delta*q**r)
                    actual = inverse(Fraction(z), block*r)
                    simple &= actual == expected
                    simple &= (actual.denominator == 1) == (defect % q**r == 0)
                    if actual.denominator == 1:
                        if z > 0:
                            guards &= actual > 0
                        if defect:
                            finite_bound &= r*ell <= v3(defect)
                        else:
                            fixed_examples += 1
                            finite_bound &= actual == z
                        if actual > 0:
                            values, observed = literal(int(actual), length*r)
                            guards &= observed == block*r and values[-1] == z
                    total += 1
    result['fixed inverse pumping formula and exact ternary criterion on finite grid'] = (
        simple and total == 3840)
    result['fixed pumping bound retains positive guards and zero-defect exceptions'] = (
        guards and finite_bound and fixed_examples > 0)

    stems = bound = True
    wrong_suffix_detected = False
    stem_count = 0
    heads = ((), (1,), (0, 1))
    tails = ((), (0,), (1,), (1, 0))
    for length in range(1, 5):
        for block in product((0, 1), repeat=length):
            ell = sum(block)
            if not ell:
                continue
            p, q, s = 2**length, 3**ell, carry(block)
            delta = p-q
            for head, tail in product(heads, tails):
                j = sum(tail)
                for z in (-17, -1, 1, 2, 7, 23):
                    y = 2**len(tail)*z-carry(tail)
                    defect = delta*y-3**j*s
                    for r in range(5):
                        numerator = 2**len(head)*p**r*defect
                        numerator += 3**j*q**r*(2**len(head)*s-delta*carry(head))
                        denominator = 3**(sum(head)+j)*delta*q**r
                        actual = inverse(Fraction(z), head+block*r+tail)
                        stems &= actual == Fraction(numerator, denominator)
                        if actual.denominator == 1:
                            bound &= defect % q**r == 0
                        if defect == 0:
                            stems &= actual == inverse(Fraction(z), head+tail)
                        wrong_defect = delta*y-s
                        wrong_numerator = numerator+2**len(head)*p**r*(wrong_defect-defect)
                        wrong_suffix_detected |= actual != Fraction(wrong_numerator, denominator)
                        stem_count += 1
    result['fixed prefix and suffix pumping retains the cleared tail address'] = (
        stems and bound and stem_count == 9360)
    result['mutation dropping the suffix three power changes an actual inverse'] = wrong_suffix_detected
    result['pure even pumping increases a positive origin at every tested clock'] = all(
        inverse(Fraction(z), (0,)*(b*r)) == 2**(b*r)*z > z
        for z in (1, 2, 7, 23) for b in range(1, 5) for r in range(1, 5))

    phases = (
        (Fraction(1), (1, 0)),
        (Fraction(2), (0, 1)),
        (Fraction(23, 5), (1, 1, 0, 1, 0)),
        (Fraction(-1), (1,)),
        (Fraction(-17), literal(-17, 11)[1]),
    )
    two_clocks = short_bounds = True
    offset_mutation = False
    for z, base in phases:
        p, q = 2**len(base), 3**sum(base)
        for r in range(3):
            for s in range(1, 6):
                for b in range(7):
                    y = Fraction(2**s, 3**s)*(2**b*z+1)-1
                    a = z+Fraction(p, q)**r*(y-z)
                    two_clocks &= a == inverse(z, base*r+(1,)*s+(0,)*b)
                    wrong_y = Fraction(2**(s+b), 3**s)*z-1
                    offset_mutation |= a != z+Fraction(p, q)**r*(wrong_y-z)
                    if z.denominator == 1 and z > 0 and a.denominator == 1 and 0 < a < z:
                        short_bounds &= y.denominator == 1 and 0 < y < z
                        short_bounds &= (2**b*int(z)+1) % 3**s == 0 and 2**s <= z
                        short_bounds &= (int(y)-int(z)) % q**r == 0
                        short_bounds &= q**r <= z-y < z
    result['two independent clocks retain both affine dilations and the literal offset'] = (
        two_clocks and short_bounds and offset_mutation)

    order_and_height = True
    for s in range(1, 7):
        modulus = 3**s
        period = 2*3**(s-1)
        z = (4**(1+3**s)-1)//3
        clock = 3**(s-1)
        order_and_height &= pow(2, period, modulus) == 1
        order_and_height &= all(pow(2, b, modulus) != 1 for b in range(1, period))
        order_and_height &= z % modulus == 1
        order_and_height &= (2**clock*z+1) % modulus == 0
        order_and_height &= all((2**b*z+1) % modulus for b in range(clock))
        y = Fraction(2**s*(2**clock*z+1), modulus)-1
        order_and_height &= y.denominator == 1 and y > z > 1
        order_and_height &= offset_step(z, 1) == 2**(2*(1+3**s)-1)
    result['fresh address can have exponentially costly clock on convergent odd integers'] = (
        order_and_height)

    short = []
    for s in (1, 2):
        b = 0
        while 2**s*(2**b*7+1) < 3**s*8:
            short.append((s, b, (2**b*7+1) % 3**s))
            b += 1
    result['every possible one-block smaller origin of seven fails its integer guard'] = (
        short == [(1, 0, 2), (2, 0, 8), (2, 1, 6)]
        and all(rem for _, _, rem in short))

    quotient = companions = bridge = True
    for q in range(257):
        u, x, h = return_step(q), 3*q+2, 2*q+1
        clock = 1 if q % 2 else 2
        values, _ = literal(x, clock)
        quotient &= values[-1] == 3*u+2
        quotient &= all(value % 3 != 2 for value in values[1:-1])
        if q % 2:
            companions &= offset_step(h, 1) == 2*u+1
        elif q % 4 == 0:
            companions &= literal(h, 2)[0][-1] == 2*u+1
            companions &= literal(q+1, 2)[0][-1] == u+1
        else:
            companions &= literal(h, 3)[0][-1] == offset_step(2*u+1, 1)
            bridge &= 2*u+1 == q//2
            bridge &= offset_step(q//2, 1) == literal(x, 2)[0][-1]
    result['ternary quotient is the literal first return with its physical clock'] = quotient
    result['basin companion and quarter-residue bridge retain their common endpoint'] = (
        companions and bridge)
    path, cycle = eventual_cycle(4, 1)
    result['smaller quotient and adjacent shadow fail their prescribed endpoint matches'] = (
        set(path) == {1, 2, 4} and set(cycle) == {1, 2}
        and return_step(4) == 3 not in path
        and return_step(3)+1 == 6 not in path)

    resets = True
    for r in range(1, 33):
        q = 3**(2*r)-1
        u = return_step(q)
        resets &= q % 4 == 0 and u+1 == (3**(2*r+1)+1)//4
        resets &= v3(q+1) == 2*r and v3(u+1) == 0
    result['ternary potential credit resets and rejects every nonincreasing coefficient'] = (
        resets and Fraction(7, 9)*Fraction(3, 2)**2 == Fraction(7, 4) > 1
        and tuple(return_step(q) for q in (3, 5, 8, 6, 1, 2)) == (5, 8, 6, 1, 2, 0))
    rational_q = tuple(Fraction(n, 5) for n in (9, 16, 12))
    rational_returns = True
    for q, u, word in zip(rational_q, rational_q[1:]+rational_q[:1],
                          ((1,), (0, 1), (0, 1)), strict=True):
        residue = q.numerator*pow(q.denominator, -1, 4) % 4
        rational_returns &= residue != 2
        rational_returns &= guarded(3*q+2, word)[-1] == 3*u+2
        hword = (1,) if residue % 2 else (1, 0)
        rational_returns &= guarded(2*q+1, hword)[-1] == 2*u+1
    result['rational return cycle preserves the actual basin while omitting the bridge'] = (
        rational_returns and Fraction(27, 32)*rational_q[0]+Fraction(9, 32) == rational_q[0])

    completion = rounding = clock_guard = reciprocal_cost = True
    positive_defect_seen = negative_defect_seen = False
    height_reserve_detected = False
    for x0, base in ((1, (1, 0)), (2, (0, 1))):
        rho = Fraction(3**sum(base), 2**len(base))
        for periods in range(1, 17):
            values, bits = literal(x0, len(base)*periods)
            y = Fraction(x0)/rho**periods
            ys = [y]
            zs = [y.numerator//y.denominator]
            defects = []
            for i, bit in enumerate(bits):
                next_y = 3**bit*y/2
                e, next_e = y-values[i], next_y-values[i+1]
                completion &= 2*next_e == 3**bit*e-bit and e >= 0
                completion &= 2*(-values[i+1]) == 3**bit*(-values[i])-bit
                next_z = next_y.numerator//next_y.denominator
                defect = 2*next_z-3**bit*zs[-1]
                rounding &= defect in (-1, 0, 1, 2)
                rounding &= defect == 3**bit*(y-zs[-1])-2*(next_y-next_z)
                rounding &= next_z >= values[i+1] >= 1
                positive_defect_seen |= defect > 0
                negative_defect_seen |= defect < 0
                y = next_y
                ys.append(y)
                zs.append(next_z)
                defects.append(defect)
            completion &= y == x0 and ys[0]-x0 == x0*(rho**(-periods)-1)
            for start in range(len(defects)):
                length = 0
                while start+length < len(defects) and defects[start+length] == 0:
                    length += 1
                    clock_guard &= zs[start] % 2**length == 0 and 2**length <= zs[start]
            cost = sum((Fraction(1, zs[j*len(base)]) for j in range(periods)), Fraction(0))
            geometric = 2*sum((rho**j for j in range(1, periods+1)), Fraction(0))/x0
            reciprocal_cost &= cost <= geometric < 2*rho/(x0*(1-rho))
            height_reserve_detected |= zs[0] > max(values)
    result['periodic completion is zero and finite positive completion pays its initial reserve'] = (
        completion and height_reserve_detected)
    result['rounding keeps signed defects and exact zero-block divisibility'] = (
        rounding and clock_guard and positive_defect_seen and negative_defect_seen)
    result['bounded original cycles permit a uniformly bounded reciprocal companion cost'] = reciprocal_cost
    return result
