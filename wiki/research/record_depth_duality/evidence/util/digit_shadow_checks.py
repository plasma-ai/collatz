"""Exact finite checks for retained digit and shadow interfaces; no asymptotic inference."""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise, product
from math import comb, log2

from .native import require

DIGITS = {
    'U': (8, 9, tuple(range(-2, 3))),
    'V': (
        32,
        27,
        tuple(sorted({4 * a + 3 * b for a in range(-2, 3) for b in range(-2, 3)})),
    ),
}


def native(z: int, letter: str) -> int | None:
    """Apply the unique guarded native return, when it exists."""
    p, q, digits = DIGITS[letter]
    values = [(p * z + c) // q for c in digits if (p * z + c) % q == 0]
    require(len(values) <= 1, 'retained exact check: len(values) <= 1')
    return values[0] if values else None


def inverse(y: int, letter: str) -> int | None:
    """Recover the unique guarded source from a native output."""
    p, q, digits = DIGITS[letter]
    values = [(q * y - c) // p for c in digits if (q * y - c) % p == 0]
    require(len(values) <= 1, 'retained exact check: len(values) <= 1')
    return values[0] if values else None


def step(x: int, a: int = 3, sign: int = 1) -> int:
    """Apply the literal shortcut map with the requested multiplier and sign."""
    return x // 2 if x % 2 == 0 else (a * x + sign) // 2


def run() -> None:
    """Check complete digit graphs and the declared finite orbit controls."""
    out = {}
    normal_cases = 0
    for z in range(-1000, 1001):
        rho = (z + 4) % 9 - 4
        expected = 8 * ((z - rho) // 9) + rho if abs(rho) <= 2 else None
        require(
            native(z, 'U') == expected,
            "retained exact check: native(z, 'U') == expected",
        )
        r = (z + 13) % 27 - 13
        if abs(r) in (3, 9):
            expected = None
        else:
            j = 0 if abs(r) <= 2 else 1 if abs(r) <= 7 else 2
            if r < 0:
                j = -j
            expected = 32 * ((z - r) // 27) + r + j
        require(
            native(z, 'V') == expected,
            "retained exact check: native(z, 'V') == expected",
        )
        for letter in DIGITS:
            y = native(z, letter)
            if y is not None:
                require(
                    inverse(y, letter) == z,
                    'retained exact check: inverse(y, letter) == z',
                )
            x = inverse(z, letter)
            if x is not None:
                require(
                    native(x, letter) == z,
                    'retained exact check: native(x, letter) == z',
                )
        normal_cases += 1
    out['normal_and_inverse_cases'] = normal_cases
    out['inverse_allowed'] = {
        letter: [r for r in range(p) if inverse(r, letter) is not None]
        for letter, (p, _, _) in DIGITS.items()
    }
    phase = Fraction(32, 27)
    driver = ''
    for _ in range(30):
        letter = 'V' if phase < Fraction(9, 8) else 'U'
        driver += letter
        p, q, _ = DIGITS[letter]
        phase *= Fraction(p, q)
        require(
            1 <= phase < Fraction(4, 3),
            'retained exact check: 1 <= phase < Fraction(4, 3)',
        )
    word_rows = []
    for size in range(1, 5):
        factors = sorted({driver[i : i + size] for i in range(len(driver) - size + 1)})
        require(len(factors) == size + 1, 'complete Sturmian factor set at this length')
        for word in factors:
            rows = [(1, 1, 0)]
            for letter in word:
                p, q, digits = DIGITS[letter]
                rows = [
                    (p * P, q * Q, p * C + c * Q) for P, Q, C in rows for c in digits
                ]
            P, Q, _ = rows[0]
            forward, backward = (set(), set())
            for _, _, C in rows:
                r = -C * pow(P, -1, Q) % Q
                y = (P * r + C) // Q
                require(Q * y == P * r + C, 'retained exact check: Q * y == P * r + C')
                forward.add(r)
                backward.add(y % P)
                z = r
                for letter in word:
                    z = native(z, letter)
                    require(z is not None, 'retained exact check: z is not None')
                require(z == y, 'retained exact check: z == y')
                z = y
                for letter in reversed(word):
                    z = inverse(z, letter)
                    require(z is not None, 'retained exact check: z is not None')
                require(z == r, 'retained exact check: z == r')
                require(
                    Q * (y + P) == P * (r + Q) + C,
                    'retained exact check: Q * (y + P) == P * (r + Q) + C',
                )
            require(
                len(forward) == len(backward) == len(rows),
                'retained exact check: len(forward) == len(backward) == len(rows)',
            )
            for core in (0, 1, 2):
                z = core
                for letter in word:
                    z = native(z, letter)
                require(z == core, 'retained exact check: z == core')
            word_rows.append(
                {
                    'word': word,
                    'P': P,
                    'Q': Q,
                    'histories': len(rows),
                    'bidirectional_classes': len(forward),
                }
            )
    out['digit_graphs'] = word_rows
    dv_rows = []
    for a, sign in ((3, 1), (3, -1), (5, 1)):
        for num, den in ((17, 20), (19, 20), (1, 1)):
            for n in range(6, 13):
                count = 0
                threshold_power = n * num - 2 * den
                kmin = next(
                    k
                    for k in range(n + 1)
                    if threshold_power <= 0 or a ** (k * den) >= 2**threshold_power
                )
                for start in range(2**n, 2 ** (n + 1)):
                    x, k, valid = (start, 0, True)
                    target = start**num
                    for _ in range(n):
                        k += x % 2
                        x = step(x, a, sign)
                        if x**den < target if num == den else x**den <= target:
                            valid = False
                            break
                    if valid:
                        require(k >= kmin, 'retained exact check: k >= kmin')
                        count += 1
                bound = sum(comb(n, k) for k in range(kmin, n + 1))
                require(count <= bound, 'retained exact check: count <= bound')
                dv_rows.append(
                    {
                        'map': [a, sign],
                        'theta': [num, den],
                        'n': n,
                        'survivors': count,
                        'tail_bound': bound,
                    }
                )
    out['finite_dv_bands'] = dv_rows
    excursion_cases = 0
    native_rows = []
    for a, sign, start in (
        (3, 1, 27),
        (3, 1, 703),
        (3, 1, 6171),
        (3, -1, 7),
        (3, -1, 25),
        (5, 1, 7),
        (5, 1, 9),
    ):
        values, seen, record_times = ([start], {start}, [0])
        for t in range(1, 401):
            x = step(values[-1], a, sign)
            values.append(x)
            if x > values[record_times[-1]]:
                record_times.append(t)
            if x in seen:
                break
            seen.add(x)
        for i, j in pairwise(record_times):
            m = min(values[i : j + 1])
            p, q = (a * m + 1, 2 * m)
            R, Rnext = (values[i], values[j])
            require(
                2 * Rnext <= a * R + sign,
                'retained exact check: 2 * Rnext <= a * R + sign',
            )
            for t in range(i, j + 1):
                require(
                    values[t] * 2 ** (t - i) >= R,
                    'retained exact check: R <= values[t] * 2 ** (t - i)',
                )
                require(
                    Rnext * q ** (j - t) <= values[t] * p ** (j - t),
                    'retained exact check: Rnext * q ** (j - t) <= values[t] * p ** (j - t)',
                )
                excursion_cases += 1
        native_rows.append(
            {
                'map': [a, sign],
                'start': start,
                'steps': len(values) - 1,
                'records': len(record_times) - 1,
            }
        )
    out['record_excursions'] = native_rows
    out['exact_excursion_positions'] = excursion_cases
    hit_rows = []
    for start in (27, 703, 6171, 63728127, 2**48 - 1):
        xs, seen, x = ([], set(), start)
        for _ in range(5000):
            if x in seen:
                break
            xs.append(x)
            seen.add(x)
            x = step(x)
        for n in range(6, 17):
            targets, bad, terminal = ({}, 0, 0)
            indices = [i for i, x in enumerate(xs) if 2**n <= x < 2 ** (n + 1)]
            for i in indices:
                if i + n >= len(xs):
                    terminal += 1
                    continue
                hits = [j for j in range(1, n + 1) if xs[i + j] ** 20 <= xs[i] ** 19]
                if not hits:
                    bad += 1
                    continue
                target = i + hits[0]
                targets.setdefault(target, []).append(i)
                require(
                    xs[target] ** 20 < 2 ** (19 * (n + 1)),
                    'retained exact check: xs[target] ** 20 < 2 ** (19 * (n + 1))',
                )
            require(
                all(len(fibre) <= n for fibre in targets.values()),
                'retained exact check: all((len(fibre) <= n for fibre in targets.values()))',
            )
            require(
                len({xs[j] for j in targets}) == len(targets),
                'retained exact check: len({xs[j] for j in targets}) == len(targets)',
            )
            require(
                len(indices) <= bad + n * len(targets) + terminal,
                'retained exact check: len(indices) <= bad + n * len(targets) + terminal',
            )
            require(terminal <= n, 'retained exact check: terminal <= n')
            if indices:
                hit_rows.append(
                    {
                        'start': start,
                        'band': n,
                        'visits': len(indices),
                        'bad': bad,
                        'targets': len(targets),
                        'largest_fibre': max(map(len, targets.values()), default=0),
                        'terminal': terminal,
                    }
                )
    out['finite_horizon_hit_fibres'] = hit_rows
    shadow_cases = 0
    for length in range(1, 8):
        for word in product((0, 1), repeat=length):
            odd_count = sum(word)
            if 3**odd_count <= 2**length:
                continue
            C = 0
            for i, bit in enumerate(word):
                C = (3 if bit else 1) * C + bit * 2**i
            epsilon = Fraction(C, 3**odd_count - 2**length)
            initial = epsilon
            for i, bit in enumerate(word):
                run = 0
                while word[(i + run) % length] == 0:
                    run += 1
                require(epsilon >= 2**run, 'retained exact check: epsilon >= 2 ** run')
                if any(v == 0 for v in word):
                    require(
                        epsilon > 2**run, 'retained exact check: epsilon > 2 ** run'
                    )
                epsilon = (3 * epsilon - 1) / 2 if bit else epsilon / 2
            require(epsilon == initial, 'retained exact check: epsilon == initial')
            shadow_cases += 1
    out['periodic_shadow_recursion_cases'] = shadow_cases
    ascent_rows = []
    for h in (4, 8, 16, 32, 64):
        start = 2**h - 1
        values = [3**j * 2 ** (h - j) - 1 for j in range(h + 1)]
        require(
            all(step(x) == y for x, y in pairwise(values)),
            'native all-odd consecutive steps',
        )
        mass = sum((Fraction(1, x) for x in values), Fraction())
        require(
            mass < Fraction(3, start), 'retained exact check: mass < Fraction(3, start)'
        )
        ascent_rows.append(
            {
                'h': h,
                'start': start,
                'end': values[-1],
                'reciprocal_mass_times_start': float(mass * start),
            }
        )
    out['ascent_mass_control'] = ascent_rows
    polygons = []
    for b in (Fraction(1, 2), Fraction(3, 5), Fraction(4, 3)):
        for gamma in (b, b / 2):
            peak_h = Fraction(120)
            peak_t = peak_h / gamma
            trough_t = peak_t + peak_h
            next_cross_t = trough_t + peak_h / b
            lam = peak_h / next_cross_t
            require(
                1 / lam - 1 / gamma == 1 + 1 / b,
                'retained exact check: 1 / lam - 1 / gamma == 1 + 1 / b',
            )
            polygons.append({'b': str(b), 'gamma': str(gamma), 'lambda': str(lam)})
    out['sharp_rate_geometry'] = polygons
    b = log2(3) - 1
    out['plus_three_Finf_rate_ceiling_approx'] = b / (b + 2)
    out['all_checks_passed'] = True
