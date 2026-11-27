"""Exact ordinary past images, height classes and finite paired past graphs."""

from collections import deque
from fractions import Fraction
from itertools import product

# B: complete paired block; T: first two; O1/O2: one or two final ones.
TRANSITIONS = {0: {1: 2, 2: 1}, 1: {2: 0}, 2: {1: 3, 2: 1}, 3: {2: 1}}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def previous_mask(mask, exponent):
    return sum(1 << state for state, row in TRANSITIONS.items()
               if exponent in row and mask & (1 << row[exponent]))


def past_words(length):
    """All backward words of this length with a current after-one phase."""
    words = {(): 12}
    for _ in range(length):
        next_words = {}
        for word, mask in words.items():
            for exponent in (1, 2):
                old = previous_mask(mask, exponent)
                if old:
                    next_words[word + (exponent,)] = old
        words = next_words
    return sorted(words)


def paired_by_runs(word):
    """A separate, whole-fragment language predicate."""
    text = ''.join(map(str, word))
    if '111' in text:
        return False
    one_positions = [i for i, letter in enumerate(word) if letter == 1]
    for first, last in zip(one_positions, one_positions[1:]):
        if (last - first - 1) % 2:
            return False
    return True


def grammar_check():
    count = 0
    for length in range(1, 11):
        generated = set(past_words(length))
        for word in product((1, 2), repeat=length):
            expected = word[-1] == 1 and paired_by_runs(word)
            require((word[::-1] in generated) == expected,
                    'backward automaton matches the whole-fragment predicate')
            count += 1
    return count


def rho_mass(word):
    rho, mass = 0, 0
    for exponent in word:
        rho = 3 * rho + (1 << mass)
        mass += exponent
    return rho, mass


def image_residue(backward_word):
    rho, mass = rho_mass(backward_word[::-1])
    modulus = 3 ** len(backward_word)
    return rho * pow(2, -mass, modulus) % modulus


def height_class(left_residue, right_residue, length):
    """The unique s modulo 3**(length-1) with h=1+4*s."""
    modulus = 3 ** length
    target = (right_residue - 1) * pow(2 * left_residue, -1, modulus) % modulus
    require(target % 3 == 1, 'after-one images give the correct unit coset')
    residue, period = 0, 1
    for precision in range(2, length + 1):
        local_modulus = 3 ** precision
        choices = [residue + digit * period for digit in (0, 1, 2)
                   if pow(16, residue + digit * period, local_modulus)
                   == target % local_modulus]
        require(len(choices) == 1, 'unique next ternary height digit')
        residue = choices[0]
        period *= 3
    return residue, period


def inverse_coefficients(left, right):
    u, v, debt, minimum_debt = 0, 1, 0, 0
    for i, (a, b) in enumerate(zip(left, right)):
        u = (1 << a) * u + 3 ** i
        v = (1 << b) * v - 3 ** i
        debt += b - a
        minimum_debt = min(minimum_debt, debt)
    return u, v, debt, minimum_debt


def height_census(depth=14):
    rows, checked = [], 0
    for length in range(1, depth + 1):
        words = past_words(length)
        images = {word: image_residue(word) for word in words}
        classes, witnesses = set(), []
        modulus = 3 ** length
        for left in words:
            for right in words:
                ra, rb = images[left], images[right]
                residue, period = height_class(ra, rb, length)
                u, v, debt, low = inverse_coefficients(left, right)
                height = 1 + 4 * residue
                if height + low < 1:
                    height += ((1 - low - height + 4 * period - 1)
                               // (4 * period)) * (4 * period)
                require((pow(2, height, modulus) * ra + 1 - rb) % modulus == 0,
                        'whole ordinary image congruence')
                require((u * pow(2, height + debt, modulus) + v) % modulus == 0,
                        'separately composed inverse-carry congruence')
                require((pow(2, height + 4 * period, modulus) * ra + 1 - rb)
                        % modulus == 0, 'entire height progression')
                if period > 1:
                    for digit in (1, 2):
                        other = 1 + 4 * ((residue + digit * (period // 3)) % period)
                        require((pow(2, other, modulus) * ra + 1 - rb) % modulus != 0,
                                'other last ternary digits fail admission')
                classes.add((residue, period))
                witnesses.append((height, left, right, residue, period, low))
                checked += 1
        witnesses.sort()
        rows.append({'depth': length, 'words': len(words), 'pairs': len(witnesses),
                     'classes': len(classes), 'minimum_height': witnesses[0][0],
                     'first': witnesses[:5]})
    return {'depth': depth, 'checked_pairs': checked, 'rows': rows}


def inverse_graph(height):
    """Complete positive-debt predecessor graph, or an explicit guard failure."""
    root = (height, 1, 12, 12)
    queue, seen, edges, boundaries = deque([root]), {root}, [], []
    while queue:
        h, carry, p, q = queue.popleft()
        for a in (1, 2):
            pp = previous_mask(p, a)
            if not pp:
                continue
            for b in (1, 2):
                qq = previous_mask(q, b)
                if not qq:
                    continue
                new_h = h - a + b
                if new_h < 0:
                    continue
                numerator = (1 << b) * carry - 1 + (1 << new_h)
                if numerator % 3:
                    continue
                new_carry = numerator // 3
                if new_carry % 2 != int(new_h > 0):
                    continue
                target = (new_h, new_carry, pp, qq)
                edges.append(((h, carry, p, q), target))
                if new_h == 0:
                    boundaries.append(target)
                    continue
                require(new_h <= max(128, height + 64), 'height termination guard not reached')
                require(abs(new_carry).bit_length() <= 2 * height + 512,
                        'carry termination guard not reached')
                if target not in seen:
                    seen.add(target)
                    queue.append(target)
                    require(len(seen) <= 100000, 'state termination guard not reached')
    adjacent = {state: [] for state in seen}
    indegree = {state: 0 for state in seen}
    longest = {root: 0}
    for source, target in edges:
        if target in seen:
            adjacent[source].append(target)
            indegree[target] += 1
    queue = deque(state for state in seen if indegree[state] == 0)
    removed = 0
    while queue:
        source = queue.popleft()
        removed += 1
        for target in adjacent[source]:
            longest[target] = max(longest.get(target, 0), longest.get(source, 0) + 1)
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)
    return {'height': height, 'states': len(seen), 'edges': len(edges),
            'boundaries': boundaries, 'acyclic': removed == len(seen),
            'longest_past': max(longest.values())}


def ordinary_path(value, word):
    values = [value]
    require(value > 0 and value % 2 == 1, 'positive odd input')
    for exponent in word:
        numerator = 3 * value + 1
        actual = (numerator & -numerator).bit_length() - 1
        require(actual == exponent, 'actual prescribed valuation')
        value = numerator // (1 << exponent)
        require(value > 0 and value % 2 == 1, 'positive odd output')
        values.append(value)
    return values


def common_window(n, j):
    divisor = 3 ** (2 * n + 1)
    unit = 2 * 3 ** (2 * n)
    multiplier = 1
    while unit * multiplier - 1 < 4 * j + 1:
        multiplier += 2
    height = unit * multiplier - 1
    modulus = 1 << (4 * j + 1)
    t = -pow(divisor, -1, modulus) % modulus
    x = 2 + divisor * t
    y = (1 << height) * x + 1
    require(height % 4 == 1, 'residual height class')
    require(x % modulus == y % modulus == 1, 'common future cylinder')
    require((x - 2) % divisor == (y - 2) % divisor == 0, 'common past images')
    past, future = (2,) * (2 * n) + (1,), (2,) * (2 * j)
    old_x = 1 + 2 * 4 ** (2 * n) * ((x - 2) // divisor)
    old_y = 1 + 2 * 4 ** (2 * n) * ((y - 2) // divisor)
    require(ordinary_path(old_x, past)[-1] == x, 'first complete literal past')
    require(ordinary_path(old_y, past)[-1] == y, 'second complete literal past')
    xx, yy = ordinary_path(x, future), ordinary_path(y, future)
    carry = 1
    for i, (left, right) in enumerate(zip(xx, yy)):
        require(right == (1 << height) * left + carry, 'same actual future carry')
        if i < len(future):
            numerator = 3 * carry + 1 - (1 << height)
            require(numerator % 4 == 0, 'integer common future carry')
            carry = numerator // 4
    return {'n': n, 'j': j, 'height': height, 'x': x, 'y_bits': y.bit_length(),
            'old_x': old_x, 'old_y_bits': old_y.bit_length(),
            'past': past, 'future': future, 'final_carry_sign': (carry > 0) - (carry < 0)}


def mixed_window(record, future_pairs=2):
    height, left, right, _, period, low = record
    length = len(left)
    divisor = 3 ** length
    modulus = 1 << (4 * future_pairs + 1)
    while height < 4 * future_pairs + 1 or height + low < 1:
        height += 4 * period
    ra, rb = image_residue(left), image_residue(right)
    x = 1 + modulus * ((ra - 1) * pow(modulus, -1, divisor) % divisor)
    x += modulus * divisor
    y = (1 << height) * x + 1
    require((y - rb) % divisor == 0, 'second current image')
    word_a, word_b = left[::-1], right[::-1]
    rho_a, mass_a = rho_mass(word_a)
    rho_b, mass_b = rho_mass(word_b)
    numerator_a = (1 << mass_a) * x - rho_a
    numerator_b = (1 << mass_b) * y - rho_b
    require(numerator_a % divisor == numerator_b % divisor == 0, 'both antecedents integral')
    old_x, old_y = numerator_a // divisor, numerator_b // divisor
    require(ordinary_path(old_x, word_a)[-1] == x, 'first mixed past literal')
    require(ordinary_path(old_y, word_b)[-1] == y, 'second mixed past literal')
    ordinary_path(x, (2,) * (2 * future_pairs))
    ordinary_path(y, (2,) * (2 * future_pairs))
    return {'length': length, 'height': height, 'left_backward': left,
            'right_backward': right, 'future_length': 2 * future_pairs,
            'x': x, 'y_bits': y.bit_length()}


def control_cycles():
    results = []
    for multiplier, forcing, start in ((3, 1, 1), (3, -1, 5), (3, -1, 17),
                                       (5, 1, 13), (5, 1, 17),
                                       (3, 1, -1), (3, 1, -5), (3, 1, -17)):
        value, states, word = start, [], []
        while value not in states:
            states.append(value)
            numerator = multiplier * value + forcing
            require(numerator != 0, 'nonzero control numerator')
            exponent = (abs(numerator) & -abs(numerator)).bit_length() - 1
            require(exponent >= 1, 'odd native control row')
            value = numerator // (1 << exponent)
            word.append(exponent)
            require(len(states) < 100, 'control closure guard')
        require(value == start, 'native control closes at its anchor')
        for x, y, exponent in zip(states, states[1:] + states[:1], word):
            require(multiplier * x + forcing == (1 << exponent) * y, 'actual control row')
        h, carry = 0, states[-1] - states[0]
        next_h = word[0] - word[-1]
        next_carry = Fraction(multiplier * carry + forcing * (1 - (1 << h)),
                              1 << word[-1])
        require(Fraction(states[0]) - Fraction(2) ** next_h * states[1 % len(states)]
                == next_carry, 'control uses its own multiplier and forcing')
        results.append({'multiplier': multiplier, 'forcing': forcing,
                        'states': states, 'word': word})
    return results
