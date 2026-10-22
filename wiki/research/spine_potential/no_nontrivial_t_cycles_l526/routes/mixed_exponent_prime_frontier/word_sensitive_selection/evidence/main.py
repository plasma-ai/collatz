"""Exact finite evidence for word-sensitive prime-power selection.

Run from the repository root with uv run --no-sync python and this path.
The default full run takes a few seconds and uses standard-library integer
and rational arithmetic. It checks the domains listed in the evidence page,
not the unrestricted structural-extraction gap. No output files are written.
"""

from __future__ import annotations

import json
from collections import Counter
from collections.abc import Iterator, Sequence
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, isqrt, prod
from pathlib import Path
from typing import Any

from util.balanced_blocks import run as run_balanced_block_checks
from util.bounded_digits import run as run_bounded_digit_checks
from util.carry_combinations import run as run_carry_combination_checks
from util.integer_potentials import run as run_integer_potential_checks
from util.integer_returns import run as run_integer_return_checks
from util.order_floor_controls import run as run_order_floor_checks
from util.repeated_factors import run as run_repeated_factor_checks
from util.structural_selectors import run as run_structural_checks

from tools import Checker, evidence_parser

BLOCKS = {
    (0, 0): (1, 2, 2),
    (1, 0): (2, 1, 2),
    (0, 1): (1, 3, 1),
    (1, 1): (2, 2, 1),
}


def require(condition: bool, message: str) -> None:
    """Fail a mathematical obligation even under optimized Python."""
    if not condition:
        raise ValueError(message)


def vp(number: int, prime: int) -> int | float:
    """The valuation of zero is infinity, not a finite upper bound."""
    number = abs(number)
    if number == 0:
        return float('inf')
    result = 0
    while number % prime == 0:
        number //= prime
        result += 1
    return result


def factor(number: int) -> dict[int, int]:
    """Exact trial division, used only for the specified small inputs."""
    require(number > 0, 'factor input must be positive')
    result = {}
    divisor = 2
    while divisor * divisor <= number:
        while number % divisor == 0:
            result[divisor] = result.get(divisor, 0) + 1
            number //= divisor
        divisor += 1 if divisor == 2 else 2
    if number > 1:
        result[number] = result.get(number, 0) + 1
    return result


def order(value: int, prime: int, exponent: int = 1) -> int:
    """Compute and certify a unit order at a known prime power."""
    modulus = prime**exponent
    require(gcd(value, modulus) == 1, 'order of a nonunit')
    result = (prime - 1) * prime ** (exponent - 1)
    for divisor in factor(result):
        while result % divisor == 0 and pow(value, result // divisor, modulus) == 1:
            result //= divisor
    require(pow(value, result, modulus) == 1, 'order does not annihilate')
    require(
        all(pow(value, result // q, modulus) != 1 for q in factor(result)),
        'order is not minimal',
    )
    return result


def rho(word: Sequence[int]) -> int:
    """Evaluate the original numerator directly from its defining sum."""
    value = prefix = 0
    for index, exponent in enumerate(word):
        value += 3 ** (len(word) - 1 - index) * 2**prefix
        prefix += exponent
    return value


def primitive(word: Sequence[int]) -> bool:
    """Test whether a word is a proper concatenation power."""
    return all(
        word != word[:period] * (len(word) // period)
        for period in range(1, len(word))
        if len(word) % period == 0
    )


def words(length: int, total: int) -> Iterator[tuple[int, ...]]:
    """Enumerate every positive composition in one cell."""
    for cuts in combinations(range(1, total), length - 1):
        endpoints = (0, *cuts, total)
        yield tuple(endpoints[i + 1] - endpoints[i] for i in range(length))


def bezout(left: int, right: int) -> tuple[int, int]:
    """Return Bezout coefficients for coprime positive inputs."""
    old_r, r = left, right
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t
    require(old_r == 1, 'Bezout input is not coprime')
    return old_s, old_t


def block_polynomial(word: Sequence[int]) -> tuple[int, int, int, list[Fraction]]:
    """Construct the exact dyadic block polynomial."""
    length, total = len(word), sum(word)
    d = gcd(length, total)
    k, a = length // d, total // d
    prefixes = [0]
    for exponent in word:
        prefixes.append(prefixes[-1] + exponent)
    coefficients = [
        sum(
            (
                3 ** (k - 1 - j) * Fraction(2) ** (prefixes[b * k + j] - b * a)
                for j in range(k)
            ),
            Fraction(0),
        )
        for b in range(d)
    ]
    q = Fraction(2**a, 3**k)
    value = sum(coefficient * q**b for b, coefficient in enumerate(coefficients))
    require(value * 3 ** (length - k) == rho(word), 'exact block identity')
    return d, k, a, coefficients


def evaluate_mod(coefficients: Sequence[Fraction], value: int, modulus: int) -> int:
    """Evaluate rational coefficients whose denominators are units."""
    result = 0
    for coefficient in reversed(coefficients):
        result = (
            result * value
            + coefficient.numerator * pow(coefficient.denominator, -1, modulus)
        ) % modulus
    return result


def lift_root(root: int, h: int, prime: int, precision: int) -> int:
    """Lift the specified simple root of unity digit by digit."""
    modulus = prime
    for _ in range(1, precision):
        enlarged = modulus * prime
        residual = (pow(root, h, enlarged) - 1) % enlarged
        require(residual % modulus == 0, 'invalid root-lift input')
        derivative = h * pow(root, h - 1, prime) % prime
        correction = -(residual // modulus) * pow(derivative, -1, prime) % prime
        root += modulus * correction
        modulus = enlarged
    require(pow(root, h, modulus) == 1, 'invalid lifted root')
    return root


def jet(
    word: Sequence[int], prime: int, exponent: int
) -> tuple[bool, int | float, list[int | float]]:
    """Check actual local data and a possible unique-minimum certificate."""
    d, k, a, coefficients = block_polynomial(word)
    precision = exponent + 1
    modulus = prime**precision
    q = pow(2, a, modulus) * pow(3, -k, modulus) % modulus
    h = order(q % prime, prime)
    c = vp(2 ** (a * h) - 3 ** (k * h), prime)
    require(d % h == 0 and exponent == c + vp(d, prime), 'local LTE data')
    zeta = lift_root(q % prime, h, prime, precision)
    require(vp((q - zeta) % modulus, prime) == c, 'distance from the root')
    weights = []
    for j in range(d):
        derivative = (
            sum(
                comb(b, j)
                * coefficient.numerator
                * pow(coefficient.denominator, -1, modulus)
                * pow(zeta, b - j, modulus)
                for b, coefficient in enumerate(coefficients)
                if b >= j
            )
            % modulus
        )
        lower = precision if derivative == 0 else vp(derivative, prime)
        weights.append(lower + j * c)
    least = min(weights)
    selected = least < exponent and weights.count(least) == 1
    if selected:
        require(vp(rho(word), prime) == least, 'unique-minimum implication')
    require(
        evaluate_mod(coefficients, q, modulus)
        * pow(3, len(word) - k, modulus)
        % modulus
        == rho(word) % modulus,
        'beta evaluation in the actual quotient',
    )
    actual_order = order(q % (prime**exponent), prime, exponent)
    require(actual_order == h * prime ** vp(d, prime), 'prime-power torsion order')
    return selected, least, weights


def homogeneous(coefficients: Sequence[int], x: int, y: int) -> int:
    """Evaluate a homogeneous coefficient list in its original orientation."""
    return sum(
        coefficient * x**b * y ** (len(coefficients) - 1 - b)
        for b, coefficient in enumerate(coefficients)
    )


def periodic_data(
    u: int,
    v: int,
    first: Sequence[int],
    second: Sequence[int],
    flips: Sequence[Sequence[int]] = (),
) -> dict[str, Any]:
    """Build a legal word and verify its exact periodic-residual identities."""
    require(gcd(u, v) == 1 and u >= 2 and v >= 2, 'period hypotheses')
    require(len(first) == u and len(second) == v, 'channel lengths')
    require(set(first) <= {0, 1} and set(second) <= {0, 1}, 'binary channels')
    d = u * v
    bits = [[first[b % u], second[b % v]] for b in range(d)]
    residual = [0] * d
    terms = []
    for position, channel in flips:
        require(0 <= position < d and channel in (0, 1), 'flip domain')
        sign = 1 - 2 * bits[position][channel]
        coefficient = sign * (6 if channel == 0 else 8)
        residual[position] += coefficient
        terms.append((position, channel, sign))
        bits[position][channel] ^= 1
    word = tuple(letter for pair in bits for letter in BLOCKS[tuple(pair)])
    coefficients = [23 + 6 * pair[0] + 8 * pair[1] for pair in bits]
    value = rho(word)
    require(value == homogeneous(coefficients, 32, 27), 'actual block numerators')
    delta = 32**d - 27**d
    du, dv = 32**u - 27**u, 32**v - 27**v
    numerator = delta * 5
    require(numerator % (du * dv) == 0, 'H is an integer')
    divisor = numerator // (du * dv)
    require(delta % divisor == 0 and divisor > 1, 'H divides original conductor')
    residual_value = homogeneous(residual, 32, 27)
    require((value - residual_value) % divisor == 0, 'periodic annihilation')
    common = gcd(delta, value)
    mixed = gcd(divisor, residual_value)
    require(mixed == gcd(divisor, value), 'exact mixed gcd')
    require((delta // divisor * mixed) % common == 0, 'all components retained')
    return {
        'u': u,
        'v': v,
        'd': d,
        'word': word,
        'rho': value,
        'D': delta,
        'H': divisor,
        'T': residual_value,
        'g': common,
        'G': mixed,
        'terms': terms,
    }


def residual_relation(data: dict[str, Any]) -> None:
    """Check the one-term or transverse two-term residual consumer."""
    terms = data['terms']
    if len(terms) == 1:
        require(data['G'] == 1, 'single S-unit residual')
    else:
        require(
            len(terms) == 2 and [term[1] for term in terms] == [0, 1],
            'two different residual channels',
        )
        b, _, sign = terms[0]
        other_b, _, other_sign = terms[1]
        ell = 5 * (b - other_b) - 2
        n = -3 * (b - other_b) + 1
        require(5 * data['d'] * n + 3 * data['d'] * ell == -data['d'], 'determinant')
        if data['G'] > 1:
            residue = pow(2, ell, data['G']) * pow(3, n, data['G']) % data['G']
            require(residue == (-other_sign * sign) % data['G'], 'second relation')
        bound = 6 ** isqrt(2 * data['d'])
        require(data['G'] < bound < data['H'], 'mixed gcd and all-parameter size')
    require(data['g'] < data['D'], 'residual-family nonintegrality')


def local_residual(
    data: dict[str, Any], prime: int
) -> tuple[int | float, int | float, int | float]:
    """Check the exact valuation budget of a named conductor component."""
    e_d, e_h, s = vp(data['D'], prime), vp(data['H'], prime), vp(data['T'], prime)
    h = order(32 * pow(27, -1, prime) % prime, prime)
    c = vp(32**h - 27**h, prime)

    def predicted(n: int) -> int | float:
        """Give the LTE valuation, including absent residue orders."""
        return 0 if n % h else c + vp(n // h, prime)

    require(e_d == predicted(data['d']), 'conductor valuation from order')
    require(
        e_h
        == predicted(data['d'])
        + predicted(1)
        - predicted(data['u'])
        - predicted(data['v']),
        'coalescing H valuation',
    )
    if s < e_h:
        require(vp(data['rho'], prime) == s, 'residual numerator valuation')
        require(
            data['g'] <= data['D'] // prime ** (e_d - s), 'selected whole-gcd bound'
        )
    return e_d, e_h, s


def check_orders(
    prime: int,
    exponent: int,
    s: int,
    r: int,
    q_exponents: tuple[int, int],
    expected: Sequence[int],
) -> int:
    """Verify all specified orders in the actual quotient."""
    modulus = prime**exponent
    t = pow(2, s, modulus) * pow(3, r, modulus) % modulus
    a, k = q_exponents
    q = pow(2, a, modulus) * pow(3, -k, modulus) % modulus
    obtained = [order(value, prime, exponent) for value in (2, 3, t, q)]
    require(obtained == expected, 'exact base and quotient orders')
    return q


def terminal_data(
    u: int, v: int, first: Sequence[int], second: Sequence[int], terminal: Sequence[int]
) -> dict[str, Any]:
    """Build a completed word and check the full integer transfer identity."""
    data = periodic_data(u, v, first, second)
    d = u * v
    du, dv = 32**u - 27**u, 32**v - 27**v
    multiplier = du * dv
    first_sum = homogeneous([23 + 6 * value for value in first], 32, 27)
    second_sum = homogeneous([8 * value for value in second], 32, 27)
    combined = first_sum * dv + second_sum * du
    require(multiplier * data['rho'] == data['D'] * combined, 'bulk compression')
    length, total, carry = len(terminal), sum(terminal), rho(terminal)
    number = carry * multiplier - (2**total - 3**length) * combined
    word = data['word'] + tuple(terminal)
    value = rho(word)
    delta = 2**total * 32**d - 3**length * 27**d
    require(
        2**total * multiplier * value
        == 3**length * 27**d * number
        + delta * (3**length * combined + carry * multiplier),
        'exact terminal identity before reduction',
    )
    common = gcd(abs(delta), value)
    require(number % common == 0, 'original whole gcd divides N')
    return {
        'word': word,
        'rho': value,
        'D': delta,
        'N': number,
        'B': multiplier,
        'g': common,
    }


def local_terminal(data: dict[str, Any], prime: int) -> None:
    """Check a terminal selector without treating its multiplier as a unit."""
    exponent = vp(data['D'], prime)
    s, m = vp(data['N'], prime), vp(data['B'], prime)
    if s < exponent:
        require(s >= m, 'terminal valuation must pay the multiplier')
        require(vp(data['rho'], prime) == s - m, 'terminal exact numerator valuation')
        require(
            data['g'] <= abs(data['D']) // prime ** (exponent - s + m),
            'terminal selected-prime bound',
        )


def complement_data(
    blocks: Sequence[Sequence[int]],
    periods: Sequence[int],
    channels: Sequence[Sequence[int]],
    increments: Sequence[int],
    x: int,
    y: int,
) -> dict[str, Any]:
    """Check the whole complementary selector on an actual block word."""
    d = prod(periods)
    require(len(blocks) == d, 'complement block count')
    require(
        all(gcd(m, n) == 1 for m, n in combinations(periods, 2)),
        'complement periods are pairwise coprime',
    )
    base = rho(blocks[0]) - sum(
        increment * channel[0]
        for increment, channel in zip(increments, channels, strict=True)
    )
    sums = [(x**m - y**m) // (x - y) for m in periods]
    partials = [homogeneous(channel, x, y) for channel in channels]
    full = (x**d - y**d) // (x - y)
    product_sums = prod(sums)
    require(full % product_sums == 0, 'complement H is integral')
    h = full // product_sums
    z = base * product_sums + sum(
        increment * partial * (product_sums // total)
        for increment, partial, total in zip(increments, partials, sums, strict=True)
    )
    for b, block in enumerate(blocks):
        require(
            rho(block)
            == base
            + sum(
                increment * channel[b % m]
                for increment, channel, m in zip(
                    increments, channels, periods, strict=True
                )
            ),
            'literal channel coefficients',
        )
    word = tuple(letter for block in blocks for letter in block)
    value = rho(word)
    delta = abs(x**d - y**d)
    require(value == h * z, 'complement exact numerator factorization')
    whole = gcd(delta, value)
    bound = (
        abs(x - y)
        * h
        * prod(
            gcd(total, partial) for total, partial in zip(sums, partials, strict=True)
        )
    )
    require(bound % whole == 0, 'complement whole-gcd divisibility')
    nonconstant = any(0 < partial < total for partial, total in zip(partials, sums))
    require(not nonconstant or whole <= bound < delta, 'complement strictness')
    return {
        'word': word,
        'D': delta,
        'rho': value,
        'H': h,
        'S': sums,
        'T': partials,
        'g': whole,
        'bound': bound,
    }


def local_complement(
    data: dict[str, Any], index: int, prime: int, x: int, y: int
) -> None:
    """Check a chosen complementary factor against original valuations."""
    e, s = vp(data['S'][index], prime), vp(data['T'][index], prime)
    require(s < e, 'complement selected component has a deficit')
    v_h, v_l = vp(data['H'], prime), vp(x - y, prime)
    require(vp(data['rho'], prime) == v_h + s, 'complement numerator valuation')
    require(vp(data['D'], prime) == v_h + v_l + e, 'complement conductor valuation')
    require(
        data['g'] <= data['D'] // prime ** (v_l + e - s),
        'complement original-gcd deficit',
    )


def terminal_remainder() -> tuple[int, int, int]:
    """Close exactly every small parameter cell using the channel envelope."""
    threshold = 2048
    positive_cells = positive_base_cells = 0
    least_floor_ratio = None
    first_minimum = None
    for k in range(3, (threshold - 2) // 6 + 1):
        max_d = (threshold - 2) // k
        pairs = [
            (u, v)
            for u in range(2, isqrt(max_d) + 1)
            for v in range(u + 1, max_d // u + 1)
            if gcd(u, v) == 1
        ]
        for a in range(k + 2, 2 * k):
            if gcd(k, a) != 1:
                continue
            x, y = 2**a, 3**k
            if x <= y:
                continue
            prefixes = [a * h // k for h in range(k + 1)]
            i = next(h for h in range(1, k) if a * h % k == k - 1)
            j = next(h for h in range(1, k) if a * h % k == k - 2)
            base = 0
            for prefix in prefixes[:-1]:
                base = 3 * base + 2**prefix
            maximum = (
                base
                + 3 ** (k - 1 - i) * 2 ** prefixes[i]
                + 3 ** (k - 1 - j) * 2 ** prefixes[j]
            )
            for u, v in pairs:
                d = u * v
                require(k * d + 1 < threshold, 'finite remainder domain')
                positive_base_cells += 1
                delta = 2 * x**d - 3 * y**d
                if delta <= 0:
                    continue
                multiplier = (x**u - y**u) * (x**v - y**v)
                require(multiplier % (x - y) == 0, 'envelope is an integer')
                envelope = multiplier + maximum * (multiplier // (x - y))
                require(0 < envelope < delta, 'finite all-channel size comparison')
                positive_cells += 1
                ratio = delta // envelope
                if least_floor_ratio is None or ratio < least_floor_ratio:
                    least_floor_ratio = ratio
                    first_minimum = (k, a, u, v)
    require(least_floor_ratio is not None, 'finite domain is nonempty')
    require(first_minimum == (3, 5, 2, 3), 'named envelope minimum')
    return positive_cells, positive_base_cells, least_floor_ratio


def wide_alphabet_control(case: dict[str, Any]) -> None:
    """Check a large literal word through exact periodic sums, without expansion."""
    k, a = case['k'], case['a']
    seams, periods = case['seams'], case['periods']
    x, y = 2**a, 3**k
    prefixes = [a * i // k for i in range(k + 1)]
    base_word = tuple(prefixes[i + 1] - prefixes[i] for i in range(k))
    base = rho(base_word)
    increments = [3 ** (k - 1 - i) * 2 ** prefixes[i] for i in seams]
    alphabet = set()
    for mask in product((0, 1), repeat=len(seams)):
        changed = list(prefixes)
        for index, bit in zip(seams, mask, strict=True):
            changed[index] += bit
        block = tuple(changed[i + 1] - changed[i] for i in range(k))
        require(min(block) > 0 and sum(block) == a, 'wide alphabet is legal')
        require(
            rho(block)
            == base
            + sum(
                increment * bit for increment, bit in zip(increments, mask, strict=True)
            ),
            'wide alphabet has literal S-unit channels',
        )
        alphabet.add(block)
    require(len(alphabet) == 32, 'wide alphabet recovers every channel bit')
    require(sum(increments) > x + y, 'both simple width exclusions fail')
    require(gcd(k, a) == 1, 'word period must align with block boundaries')
    require(
        all(gcd(m, n) == 1 for m, n in combinations(periods, 2)),
        'wide channel periods are coprime',
    )
    d = prod(periods)
    require((k * d, a * d) == (case['K'], case['A']), 'wide word exact cell')
    sums = [(x**m - y**m) // (x - y) for m in periods]
    delta = x**d - y**d
    full = delta // (x - y)
    product_sums = prod(sums)
    require(full % product_sums == 0, 'wide mixed divisor is integral')
    mixed = full // product_sums
    z = base * product_sums + sum(
        increment * y ** (m - 1) * (product_sums // total)
        for increment, m, total in zip(increments, periods, sums, strict=True)
    )
    value = base * full + sum(
        increment * y ** (m - 1) * (full // total)
        for increment, m, total in zip(increments, periods, sums, strict=True)
    )
    require(value == mixed * z, 'wide original numerator by exact periodic sums')
    require(gcd(delta, value) == mixed, 'wide original whole gcd')
    prime = case['p']
    require(
        [vp(number, prime) for number in (delta, mixed, value)]
        == [case['eD'], case['eH'], case['vRho']],
        'wide selected-prime valuations',
    )
    carrier_s, carrier_r = bezout(k, a)
    q = check_orders(prime, 2, carrier_s, carrier_r, (a, k), case['orders_2_3_t_q'])
    require(q == case['q_mod_25'], 'wide quotient residue')
    selected_q = check_orders(
        prime,
        case['vRho'] + 1,
        carrier_s,
        carrier_r,
        (a, k),
        case['selected_orders_2_3_t_q'],
    )
    require(selected_q == case['selected_q'], 'wide selected-power quotient residue')


def main() -> int:
    """Run the complete finite domain and the retained negative controls."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    controls = json.loads(
        (Path(__file__).parent / 'assets' / 'controls.json').read_text()
    )

    counts = {}
    selected_count = 0
    for length, total, expected_count in ((6, 10, 126), (4, 8, 35)):
        factors = factor(abs(2**total - 3**length))
        count = 0
        histogram = Counter()
        for word in words(length, total):
            original_gcd = gcd(2**total - 3**length, rho(word))
            product_gcd = 1
            for prime, exponent in factors.items():
                selected, _, _ = jet(word, prime, exponent)
                selected_count += selected
                product_gcd *= prime ** min(exponent, vp(rho(word), prime))
            require(
                product_gcd == original_gcd, 'all local components equal original gcd'
            )
            histogram[(primitive(word), original_gcd)] += 1
            count += 1
        require(count == expected_count, 'composition coverage')
        counts[(length, total)] = histogram
    checker.check(
        'all 161 specified compositions, with exact local valuations and orders',
        selected_count > 0
        and counts[(6, 10)] == {(True, 1): 84, (True, 5): 36, (False, 59): 6},
    )
    checker.check(
        'the omitted (6,10) torsion component is necessary',
        gcd(295, rho((1, 1, 1, 2, 1, 4))) == 5
        and gcd(295, rho((1, 2, 2, 1, 2, 2))) == 59,
    )
    selected, s, weights = jet((1, 1, 1, 5), 5, 2)
    checker.check(
        'a genuine lift selects 25', selected and s == 1 and weights == [1, 2, 4, 6]
    )
    for word, expected_rho, expected_s in (
        ((2, 2, 1, 1, 2, 2, 1, 2, 2, 1, 2, 2, 1, 2, 2), 95785589, 0),
        ((1, 2, 3, 1, 1, 2, 1, 2, 2, 1, 2, 2, 1, 2, 2), 97793255, 1),
    ):
        selected, s, _ = jet(word, 5, 2)
        require(
            primitive(word) and rho(word) == expected_rho, 'coalescing control word'
        )
        require(selected and s == expected_s, 'coalescing jet selection')
    checker.check('the jet rule includes p dividing d', True)
    twin = (1, 1, 1, 2, 1, 1, 4)
    selected, _, _ = jet(twin, 139, 1)
    checker.check(
        'attained twin: full gcd and no false local selection',
        not selected and 2 ** sum(twin) - 3 ** len(twin) == -139 and rho(twin) == 2363,
    )
    for prime, exponent, s, r, qa, qk, expected in (
        (59, 1, 2, -1, 5, 3, [58, 29, 29, 2]),
        (5, 2, 1, 0, 2, 1, [20, 20, 20, 4]),
    ):
        check_orders(prime, exponent, s, r, (qa, qk), expected)
    checker.check('base orders at the original torsion and lifting controls', True)

    cell = controls['periodic_cell']
    factorization = dict(cell['factorization'])
    require(
        factor(cell['delta']) == factorization,
        'retained complete conductor factorization',
    )
    for prime in factorization:
        require(factor(prime) == {prime: 1}, 'retained conductor factor is prime')
    for variant in cell['variants']:
        data = periodic_data(
            cell['u'],
            cell['v'],
            cell['first_channel'],
            cell['second_channel'],
            variant['flips'],
        )
        require(primitive(data['word']), 'same-cell word is primitive')
        require(
            (data['D'], data['H'], data['rho'], data['g'])
            == (cell['delta'], cell['H'], variant['rho'], variant['g']),
            'same-cell exact values',
        )
        require(
            [vp(data['rho'], p) for p in factorization] == variant['valuations'],
            'same-cell exact numerator valuations',
        )
        for prime in factorization:
            local_residual(data, prime)
        if variant['flips']:
            residual_relation(data)
    for (prime, exponent), expected in zip(
        cell['factorization'], cell['orders_2_3_t_q'], strict=True
    ):
        check_orders(prime, exponent, 2, -1, (5, 3), expected)
    checker.check(
        'three primitive words distinguish the greatest prime in one cell', True
    )
    checker.check(
        'dropping the complementary conductor would lose a factor 5',
        cell['variants'][1]['g'] == 5
        and gcd(cell['H'], cell['variants'][1]['rho']) == 1,
    )

    for case in controls['residual_lifting']:
        data = periodic_data(
            case['u'], case['v'], [0] * case['u'], [0] * case['v'], case['flips']
        )
        require(primitive(data['word']), 'lifting word is primitive')
        e_d, e_h, s = local_residual(data, case['p'])
        require(
            (e_d, e_h, s) == (case['eD'], case['eH'], case['s']), 'lifting valuations'
        )
        require(case['selected'] == case['p'] ** (s + 1), 'selected prime power')
        q = check_orders(case['p'], e_d, 2, -1, (5, 3), case['orders_2_3_t_q'])
        require(q == case['q'], 'actual residue at the original prime power')
        selected_q = check_orders(
            case['p'],
            case['s'] + 1,
            2,
            -1,
            (5, 3),
            case['selected_orders_2_3_t_q'],
        )
        require(selected_q == case['selected_q'], 'residual selected-power residue')
        residual_relation(data)
    checker.check(
        'coalescing component: 7 cubed in D, 7 squared in H, valuation one in rho', True
    )
    checker.check('coalescing lower-order component at 13 is retained', True)

    configurations = 0
    for first in product((0, 1), repeat=2):
        for second in product((0, 1), repeat=3):
            for position, channel in product(range(6), range(2)):
                residual_relation(
                    periodic_data(2, 3, first, second, [(position, channel)])
                )
                configurations += 1
            for left, right in product(range(6), repeat=2):
                residual_relation(
                    periodic_data(2, 3, first, second, [(left, 0), (right, 1)])
                )
                configurations += 1
    checker.check(
        'all 1536 channel-and-residual configurations', configurations == 1536
    )

    bases = variants = completed = 0
    for k in range(3, 13):
        for a in range(k + 2, 2 * k):
            if gcd(k, a) != 1:
                continue
            prefixes = [a * h // k for h in range(k + 1)]
            i = next(h for h in range(1, k) if a * h % k == k - 1)
            j = next(h for h in range(1, k) if a * h % k == k - 2)
            alpha = 3 ** (k - 1 - i) * 2 ** prefixes[i]
            beta = 3 ** (k - 1 - j) * 2 ** prefixes[j]
            base = tuple(prefixes[h + 1] - prefixes[h] for h in range(k))
            require(
                k * (prefixes[i] - prefixes[j]) + a * (j - i) == -1,
                'general determinant',
            )
            general_blocks = {}
            for x, y in product((0, 1), repeat=2):
                changed = list(prefixes)
                changed[i] += x
                changed[j] += y
                word = tuple(changed[h + 1] - changed[h] for h in range(k))
                require(
                    min(word) >= 1 and sum(word) == a, 'legal independent seam changes'
                )
                require(
                    rho(word) == rho(base) + alpha * x + beta * y,
                    'general two-channel identity',
                )
                general_blocks[x, y] = word
                variants += 1
            x_power, y_power = 2**a, 3**k
            require(
                alpha + beta < max(x_power, y_power),
                'coefficient-spread exclusion hypothesis',
            )
            for u, v in ((2, 3), (3, 5)):
                d = u * v
                first, second = [1] + [0] * (u - 1), [1] + [0] * (v - 1)
                bulk = tuple(
                    letter
                    for b in range(d)
                    for letter in general_blocks[first[b % u], second[b % v]]
                )
                du, dv = x_power**u - y_power**u, x_power**v - y_power**v
                multiplier = du * dv
                c = (
                    homogeneous(
                        [rho(base) + alpha * bit for bit in first], x_power, y_power
                    )
                    * dv
                    + homogeneous([beta * bit for bit in second], x_power, y_power) * du
                )
                mismatch = multiplier + c
                delta = 2 * x_power**d - 3 * y_power**d
                full_word = (*bulk, 1)
                require(
                    mismatch % gcd(abs(delta), rho(full_word)) == 0,
                    'general-base terminal whole-gcd transfer',
                )
                if delta > 0:
                    require(
                        0 < mismatch < 2 * len(full_word) * x_power ** (u + v),
                        'general-base terminal size estimate',
                    )
                    completed += 1
            bases += 1
    checker.check(
        'general block construction at all 34 base cells with k from 3 through 12',
        bases == 34 and variants == 136,
    )
    checker.check(
        'general-base terminal transfer and its size bound on every positive sample',
        completed == 35,
    )
    checker.check(
        'the effective terminal comparison is already positive at K=2048',
        Fraction(2048, 6) - 10 - 15 * 11 == Fraction(499, 3)
        and Fraction(1, 6) - Fraction(30, 2048) > 0,
    )
    checker.check(
        'every small terminal cell closes for all channels by its maximum envelope',
        terminal_remainder() == (53671, 53733, 30),
    )

    width_cases = 0
    for choices in product(BLOCKS, repeat=4):
        coefficients = [rho(BLOCKS[choice]) for choice in choices]
        width = max(coefficients) - min(coefficients)
        if width == 0:
            continue
        word = tuple(letter for choice in choices for letter in BLOCKS[choice])
        value, delta = rho(word), 32**4 - 27**4
        geometric = delta // 5
        denominator = geometric // gcd(geometric, value)
        require(denominator * width >= 32, 'coefficient-width denominator bound')
        require(gcd(delta, value) * 32 <= delta * width, 'coefficient-width whole gcd')
        width_cases += 1
    checker.check(
        'every nonconstant four-block sequence of length four passes the width bound',
        width_cases == 252,
    )

    parallel = periodic_data(3, 2, [0, 1, 0], [1, 0], [(0, 0), (3, 0)])
    checker.check(
        'negative control: parallel residuals cannot use the transverse determinant bound',
        primitive(parallel['word'])
        and parallel['G'] == parallel['H'] == 889
        and parallel['G'] >= 6 ** isqrt(2 * parallel['d']),
    )
    for u, v in ((2, 3), (3, 4), (4, 5), (5, 7), (7, 8)):
        data = periodic_data(u, v, [1] + [0] * (u - 1), [1] + [0] * (v - 1))
        require(
            primitive(data['word']) and data['g'] % data['H'] == 0,
            'primitive saturation',
        )
        require(data['H'] > 27 ** ((u - 1) * (v - 1)), 'homogeneous divisor size')
    checker.check(
        'primitive saturation witnesses retain a large original-gcd factor', True
    )

    complement_cases = 0
    for first in product((0, 1), repeat=2):
        for second in product((0, 1), repeat=3):
            blocks = [BLOCKS[first[b % 2], second[b % 3]] for b in range(6)]
            data = complement_data(blocks, [2, 3], [first, second], [6, 8], 32, 27)
            for index in range(2):
                for prime, exponent in factor(data['S'][index]).items():
                    if vp(data['T'][index], prime) < exponent:
                        local_complement(data, index, prime, 32, 27)
            complement_cases += 1
    checker.check(
        'all 32 binary channel choices retain every complementary factor',
        complement_cases == 32,
    )

    case = controls['complement_lifting']
    u, v = case['u'], case['v']
    first, second = case['first_channel'], case['second_channel']
    blocks = [BLOCKS[first[b % u], second[b % v]] for b in range(u * v)]
    data = complement_data(blocks, [u, v], [first, second], [6, 8], 32, 27)
    local_complement(data, 1, case['p'], 32, 27)
    require(primitive(data['word']), 'complement lifting word is primitive')
    require(
        [vp(data[key], case['p']) for key in ('D', 'H', 'rho')]
        == [case['eD'], case['eH'], case['s']],
        'complement lifting original valuations',
    )
    require(
        data['T'][1] == 27**20 * ((32**5 - 27**5) // 5),
        'complement lifting proper channel sum',
    )
    q = 32 * pow(27, -1, 125) % 125
    check_orders(5, 2, 2, -1, (5, 3), [20, 20, 4, 5])
    check_orders(5, 3, 2, -1, (5, 3), [100, 100, 20, 25])
    checker.check(
        'a nonconstant channel selects 25 from the original 125 component',
        order(q, 5, 3) == 25 and data['g'] <= data['D'] // 25,
    )

    periods = [2, 3, 5]
    channels = [[1] + [0] * (m - 1) for m in periods]
    prefixes = [8 * i // 5 for i in range(6)]
    seams = [1, 3, 4]
    increments = [3 ** (4 - i) * 2 ** prefixes[i] for i in seams]
    blocks = []
    for b in range(prod(periods)):
        changed = list(prefixes)
        for i, m, channel in zip(seams, periods, channels, strict=True):
            changed[i] += channel[b % m]
        block = tuple(changed[i + 1] - changed[i] for i in range(5))
        require(min(block) > 0 and sum(block) == 8, 'three-channel block legality')
        blocks.append(block)
    data = complement_data(blocks, periods, channels, increments, 256, 243)
    checker.check(
        'three coprime channels are checked on a legal primitive word',
        primitive(data['word']) and data['g'] < data['D'],
    )

    wide_alphabet_control(controls['wide_alphabet'])
    checker.check(
        'five channels select a prime beyond both simple coefficient-width bounds',
        True,
    )

    terminal_cell = controls['terminal_cell']
    require(
        factor(terminal_cell['delta']) == dict(terminal_cell['factorization']),
        'terminal conductor factorization',
    )
    for case in terminal_cell['variants']:
        data = terminal_data(2, 3, case['first_channel'], case['second_channel'], [1])
        require(
            (data['D'], data['N'], data['rho'], data['g'])
            == (terminal_cell['delta'], case['N'], case['rho'], case['g']),
            'terminal same-cell values',
        )
        for prime, _ in terminal_cell['factorization']:
            local_terminal(data, prime)
    carrier_s, carrier_r = bezout(19, 31)
    for (prime, exponent), expected in zip(
        terminal_cell['factorization'], terminal_cell['orders_2_3_t_q'], strict=True
    ):
        check_orders(prime, exponent, carrier_s, carrier_r, (5, 3), expected)
    checker.check('coprime completed words have different exact prime selections', True)
    checker.check(
        'negative control: old bulk torsion order is not an order in the new conductor',
        pow(32 * pow(27, -1, 19) % 19, 6, 19) != 1,
    )
    histogram = Counter()
    for first in product((0, 1), repeat=2):
        for second in product((0, 1), repeat=3):
            data = terminal_data(2, 3, first, second, [1])
            require(primitive(data['word']), 'coprime completed word is primitive')
            require(
                0 < data['N'] < data['D'] and 5 * data['N'] <= 42 * data['B'],
                'uniform size test',
            )
            histogram[data['g']] += 1
    checker.check(
        'all 32 terminal words and the exact whole-gcd histogram',
        histogram == {1: 28, 19: 2, 23: 2},
    )

    case = controls['terminal_nonunit_multiplier']
    data = terminal_data(
        case['u'], case['v'], [0] * case['u'], [0] * case['v'], case['terminal']
    )
    local_terminal(data, case['p'])
    length, total = len(data['word']), sum(data['word'])
    cell_gcd = gcd(length, total)
    carrier_s, carrier_r = bezout(length // cell_gcd, total // cell_gcd)
    selected_q = check_orders(
        case['p'],
        case['vRho'] + 1,
        carrier_s,
        carrier_r,
        (5, 3),
        case['selected_orders_2_3_t_q'],
    )
    require(selected_q == case['selected_q'], 'terminal selected-power bulk residue')
    checker.check(
        'nonunit multiplier is subtracted from the numerator valuation',
        [vp(data[key], case['p']) for key in ('D', 'B', 'N', 'rho')]
        == [case['eD'], case['vB'], case['vN'], case['vRho']],
    )
    shared_fixed_point = terminal_data(2, 3, [0, 0], [0, 0, 0], BLOCKS[(0, 0)])
    checker.check(
        'negative control: zero mismatch supplies no size bound',
        shared_fixed_point['N'] == 0 and shared_fixed_point['g'] > 0,
    )
    structural_controls = json.loads(
        (Path(__file__).parent / 'assets' / 'structural_controls.json').read_text()
    )
    run_structural_checks(checker, structural_controls)
    repeated_controls = json.loads(
        (Path(__file__).parent / 'assets' / 'repeated_factor_controls.json').read_text()
    )
    run_repeated_factor_checks(checker, repeated_controls)
    balanced_controls = json.loads(
        (Path(__file__).parent / 'assets' / 'balanced_block_controls.json').read_text()
    )
    run_balanced_block_checks(checker, balanced_controls)
    carry_controls = json.loads(
        (
            Path(__file__).parent / 'assets' / 'carry_combination_controls.json'
        ).read_text()
    )
    run_carry_combination_checks(checker, carry_controls)
    run_order_floor_checks(checker, carry_controls)
    bounded_controls = json.loads(
        (Path(__file__).parent / 'assets' / 'bounded_digit_controls.json').read_text()
    )
    run_bounded_digit_checks(checker, bounded_controls, carry_controls)
    potential_controls = json.loads(
        (
            Path(__file__).parent / 'assets' / 'integer_potential_controls.json'
        ).read_text()
    )
    run_integer_potential_checks(checker, potential_controls)
    return_controls = json.loads(
        (Path(__file__).parent / 'assets' / 'integer_return_controls.json').read_text()
    )
    run_integer_return_checks(checker, return_controls, carry_controls)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
