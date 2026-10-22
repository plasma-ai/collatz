"""Exact coarse-kernel and positive inverse-transfer controls.

The finite entry check exhausts 2..200000 by induction on the start, with
an explicit unsuccessful-run cap. The large wrap is one compressed word,
not a census. Logarithms use a proved rational power-series enclosure.
Inverse-cylinder sums group the infinite geometric exponent law exactly
by its modular period; exponent truncation is used only for separate
path-by-path telescoping checks. No float, random input, source execution,
cached success, or file output. Infinite conclusions use the prose proofs.
"""

from __future__ import annotations

from fractions import Fraction
from functools import cache
from itertools import product
from math import comb


def carry(word: tuple[int, ...]) -> int:
    """Compute the literal carry from its direct finite sum."""
    return sum(2**i * 3**sum(word[i + 1:]) for i, bit in enumerate(word) if bit)


def trajectory(start: int, word: tuple[int, ...]) -> int:
    """Follow the actual parity trajectory and reject a mismatched word."""
    value = start
    for bit in word:
        if value % 2 != bit:
            raise ValueError('A retained word has the wrong actual parity')
        value = (3 * value + 1) // 2 if bit else value // 2
    return value


def log_bounds(z: Fraction, terms: int) -> tuple[Fraction, Fraction]:
    """Enclose log((1+z)/(1-z)) for 0<z<1 by its positive series."""
    if not 0 < z < 1 or terms < 1:
        raise ValueError('Invalid logarithm enclosure input')
    lower = sum((2 * z**(2*j + 1) / (2*j + 1) for j in range(terms)), Fraction())
    tail = 2 * z**(2*terms + 1) / ((2*terms + 1) * (1 - z*z))
    return lower, lower + tail


def finite_entry(row: dict) -> tuple[bool, int, int, int]:
    """Check descent below every start in the finite induction interval."""
    limit, cap = row['limit'], row['step_cap']
    if limit != 200000 or cap < 1:
        return False, 0, 0, 0
    checked = max_steps = max_value = 0
    for start in range(2, limit + 1):
        value, steps = start, 0
        while value >= start:
            if steps >= cap:
                return False, checked, max_steps, max_value
            value = (3 * value + 1) // 2 if value % 2 else value // 2
            steps += 1
            max_value = max(max_value, value)
        if value <= 0:
            return False, checked, max_steps, max_value
        checked += 1
        max_steps = max(max_steps, steps)
    return checked == limit - 1, checked, max_steps, max_value


def positive_wrap(row: dict) -> bool:
    """Check the retained compressed word inside the actual BULK domain."""
    word = tuple(map(int, row['cycle_word']))
    t, ell = row['t'], row['zero_length']
    a, k = len(word) * t + ell, sum(word) * t
    if (row['cycle_start'], word, row['m']) != (-5, (1, 1, 0), 2):
        return False
    if (a, k) != (row['A'], row['K']) or t < 2 or ell < 1:
        return False
    # Actual base orbit and its repeated carry, followed by zeros and one copy.
    if trajectory(-5, word) != -5 or carry(word) != 5:
        return False
    repeated_carry = -5 * (2**(3*(t - 1)) - 3**(2*(t - 1)))
    s = 9 * repeated_carry + 2**(3*(t - 1) + ell) * carry(word)
    d = 2**a - 3**k
    x = 5 * 2**(3*(t - 1)) * (2**ell - 1)
    lo2, hi2 = log_bounds(Fraction(1, 3), row['log_terms'])
    lo3, _ = log_bounds(Fraction(1, 2), row['log_terms'])
    return (lo2 > Fraction(1, 2) and 2**a >= 2 * 3**k
            and a * hi2 < k * lo3 + Fraction(k, row['density_denominator'])
            and row['density_denominator'] == 600000 and row['m']**2 <= k
            and s == 9*x - 5*d and s % d != 0
            and s * pow(9, -1, d) % d == x % d
            and 36 * abs(x - d) < d and 15*d < 4*s < 17*d
            and trajectory(3, word) == 4)


def shadow_controls() -> tuple[bool, int]:
    """Check both signs and reverse each positive suffix as actual integers."""
    ok, count = True, 0
    for x0, v in ((1, (1, 0)), (2, (0, 1)), (-1, (1,)), (-5, (1, 1, 0))):
        ok &= trajectory(x0, v) == x0
        for length in range(1, 6):
            for u in product((0, 1), repeat=length):
                du = 2**length - 3**sum(u)
                for i, j in product((1, 2), repeat=2):
                    w = v*i + u + v*j
                    k = sum(w)
                    delta = 2**len(w) - 3**k
                    d, q = abs(delta), 3**(j*sum(v))
                    s, x = carry(w), 2**(i*len(v)) * (carry(u) - x0*du)
                    ok &= (s * pow(q, -1, d)) % d == x % d
                    if delta > 0:
                        residue = s * pow(d, -1, q) % q
                        real = Fraction(s, d)
                        phase = Fraction(s * pow(q, -1, d) % d, d)
                        ok &= ((real - residue) / q) % 1 == phase
                        integer, exact = residue + q, real
                        initial_error = integer - exact
                        for bit in reversed(v*j):
                            exact = (2*exact - 1) / 3 if bit else 2*exact
                            if bit:
                                if (2*integer - 1) % 3:
                                    return False, count
                                integer = (2*integer - 1) // 3
                            else:
                                integer *= 2
                            ok &= integer > 0 and integer % 2 == bit
                        ok &= integer - exact == Fraction(2**(j*len(v)), q) * initial_error
                    count += 1
    return ok, count


def binomial_controls() -> bool:
    """Check the consumer loss on finite shapes and its exact entropy controls."""
    ok = True
    for a0 in range(2, 9):
        for k0 in range(1, a0):
            for r in range(2, 5):
                repeats = r*r*a0
                a, k = repeats*a0, repeats*k0
                ratio = Fraction(comb(a - r*a0, k - r*k0), comb(a, k))
                density_weight = Fraction(k0, a0)**(r*k0) * Fraction(a0-k0, a0)**(r*(a0-k0))
                loss = Fraction(repeats-r, repeats)**(r*a0)
                ok &= ratio >= loss * density_weight >= density_weight / 4
    return (ok and 3**41 < 2**65 and 3**7 > 2**11
            and Fraction(65, 41) + Fraction(1, 300000) < Fraction(100, 63)
            and 100**100 < 2**96 * 63**63 * 37**37)


def cylinder_controls(row: dict) -> bool:
    """Compare the full geometric exponent sum with forward ternary cylinders."""
    if (row['cylinder_levels'], row['largest_odd_root']) != (4, 31):
        return False
    p = Fraction(*row['p'])
    b = 1 - p

    @cache
    def inverse_mass(m: int, n: int) -> Fraction:
        if m == 0:
            return Fraction(1)
        modulus = 3**m
        period = 2 * 3**(m-1)
        return sum((3*p*b**(a-1) / (1-b**period)
                    * inverse_mass(m-1, ((2**a*n - 1)//3) % (modulus//3))
                    for a in range(1, period+1) if (2**a*n - 1) % 3 == 0), Fraction())

    masses = [Fraction(1)]
    ok = True
    for m in range(1, row['cylinder_levels'] + 1):
        modulus, period = 3**m, 2*3**(m-1)
        new = [Fraction() for _ in range(modulus)]
        for x, mass in enumerate(masses):
            for a in range(1, period+1):
                y = (3*x + 1) * pow(2, -a, modulus) % modulus
                new[y] += mass * p*b**(a-1) / (1-b**period)
        ok &= sum(new) == 1
        for n, mass in enumerate(new):
            ok &= mass * 3**m == inverse_mass(m, n)
            if n < len(masses):
                ok &= sum(new[n::len(masses)]) == masses[n]
        for n in range(1, row['largest_odd_root'] + 1, 2):
            value = inverse_mass(m, n % modulus)
            ok &= value <= Fraction(3*n*n, 2)
        ok &= inverse_mass(m, (-1) % modulus) >= (3*p)**m
        masses = new
    # Repeated trivial positive loop, and the expanding negative fixed loop.
    return (ok and p == Fraction(3, 4) and row['sigma'] == 2 and row['lambda'] == 1
            and 3*p*b == Fraction(9, 16) and 3*p > 1)


def path_controls(row: dict) -> bool:
    """Check the exact weight telescope on bounded actual inverse paths."""
    if (row['path_depth'], row['max_exponent'], row['largest_odd_root']) != (4, 6, 31):
        return False
    p, b = Fraction(*row['p']), 1 - Fraction(*row['p'])
    ok = True
    for n in range(1, row['largest_odd_root'] + 1, 2):
        paths = [(n, Fraction(1), Fraction(1))]
        for _ in range(row['path_depth']):
            next_paths = []
            for value, weight, killed in paths:
                for a in range(1, row['max_exponent'] + 1):
                    if (2**a * value - 1) % 3:
                        continue
                    z = (2**a * value - 1) // 3
                    new_weight = weight * 3*p*b**(a-1)
                    new_killed = killed * Fraction(3*z, 3*z+1)**2
                    ok &= z > 0 and z % 2 == 1 and (3*z+1)//2**a == value
                    ok &= new_weight == Fraction(n*n, z*z) * new_killed
                    next_paths.append((z, new_weight, new_killed))
            ok &= len({z for z, _, _ in next_paths}) == len(next_paths)
            paths = next_paths
    return ok


def potential_families(row: dict) -> bool:
    """Check positive members of the pole and critical-drift witness families."""
    if row['pole_odd_levels'] != list(range(3, 32, 2)):
        return False
    if row['green_levels'] != [1, 2, 3, 4, 8, 16, 32]:
        return False

    def valuation(n: int) -> int:
        if n == 0:
            raise ValueError('Finite valuation control received zero')
        v = 0
        while n % 3 == 0:
            n //= 3
            v += 1
        return v

    ok = True
    for ell in row['pole_odd_levels']:
        n = (3**ell - 1)//2
        z = (4*n - 1)//3
        ok &= ell >= 3 and ell % 2 == 1 and n % 2 == z % 2 == 1
        ok &= z == 2*3**(ell-1)-1 and valuation(n+1) == 0
        ok &= valuation(z+1) == ell-1
    for t in row['green_levels']:
        n = 2*3**t - 1
        for j in range(t):
            z = (2*n - 1)//3
            ok &= (2*n-1) % 3 == 0 and z == 2**(j+2)*3**(t-j-1)-1
            n = z
        ok &= n == 2**(t+1)-1 and Fraction(9, 4)**t > 1
    return ok


def coarse_checks(data: dict) -> dict[str, bool]:
    """Run the retained coarse and inverse controls for the owner entry point."""
    entry, checked, max_steps, max_value = finite_entry(data['finite_entry'])
    shadows, count = shadow_controls()
    inverse = data['inverse_controls']
    return {
        f'fresh finite entry: {checked} starts; max descent {max_steps}; max value {max_value}': entry,
        'actual positive BULK-cell wrap at (1585040,1000048), level two': positive_wrap(data['positive_wrap']),
        f'literal positive and negative shadows, full conductor and integer suffixes: {count} words': shadows and count == 992,
        'coarse consumer binomial loss and exact positive exponent controls': binomial_controls(),
        'complete geometric exponent sums: ternary cylinders and positive growth bound through level four': cylinder_controls(inverse),
        'positive inverse paths: literal parity, uniqueness and exact telescoping weights': path_controls(inverse),
        'finite-pole failure and unbounded critical Green lower-bound families': potential_families(inverse),
    }
