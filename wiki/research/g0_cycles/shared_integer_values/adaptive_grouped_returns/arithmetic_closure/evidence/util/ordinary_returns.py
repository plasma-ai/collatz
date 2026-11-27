"""Exact bounded prefix coverage and full-forcing return controls.

The direct composite-CRT traversal proves the eight stated finite minima.
The second traversal intersects every prefix with the incoming-valuation
and minimum inequalities. Neither traversal uses a padding or node cap.
All checks are supplied by the owning main.py's optimization-immune harness.
"""

from math import gcd


MINIMA = (
    (20381, (0,)),
    (654611, (1, 0)),
    (15530909, (0, 0, 0)),
    (81015862685, (0, 2, 0, 2)),
    (5562481682615, (2, 0, 0, 0, 0)),
    (824619846877367, (2, 1, 2, 0, 1, 0)),
    (2606205935809949, (0, 2, 1, 2, 0, 1, 0)),
    (14273775859645982903, (2, 0, 0, 2, 2, 0, 0, 2)),
)


def valuation(n, prime):
    if n == 0:
        raise ValueError('valuation of zero')
    result = 0
    while n % prime == 0:
        n //= prime
        result += 1
    return result


def successor(n, forcing=1):
    padding = valuation(n + forcing, 2) - 1
    if padding < 0:
        return None
    odd = (n + forcing) >> (padding + 1)
    numerator = 3**(padding + 4) * odd + forcing
    if numerator % 256 != 128:
        return None
    return numerator // 128, padding


def literal_prefix(require, initial, pads, forcing=1):
    """Replay both physical sheets, including every intermediate odd value."""
    current = initial
    canonical = [initial]
    for padding in pads:
        next_row = successor(current, forcing)
        require(next_row is not None and next_row[1] == padding,
                'canonical integer prefix has its exact forced padding')
        current = next_row[0]
        require(current > 0 and current % 2 == 1, 'positive odd canonical successor')
        canonical.append(current)
    for sheet in (0, 1):
        physical = initial if sheet == 0 else 2 * initial + forcing
        for index, padding in enumerate(pads):
            block = (3, 1, 2, 1) if (index + sheet) % 2 == 0 else (1, 2, 1, 5)
            for exponent in (1,) * padding + block:
                value = 3 * physical + forcing
                require(value > 0 and value % 2**exponent == 0 and
                        (value >> exponent) % 2 == 1, 'literal physical prefix row')
                physical = value >> exponent
            target = canonical[index + 1]
            if (index + 1 + sheet) % 2:
                target = 2 * target + forcing
            require(physical == target, 'actual two-sheet prefix joins')
    return canonical


def direct_prefix_minima(require):
    """Enumerate all admissible prefixes whose initial integer is <= n_8."""
    bound = MINIMA[-1][0]
    found = {}
    stack = [(1, 0, 0, ())]
    nodes = trials = 0
    while stack:
        power3, total, constant, word = stack.pop()
        nodes += 1
        maximum_final = (power3 * bound + constant) >> total
        maximum_padding = (maximum_final + 1).bit_length() - 2
        for padding in range(maximum_padding + 1):
            trials += 1
            p = 3**(padding + 4)
            new_power = power3 * p
            new_total = total + padding + 8
            new_constant = p * constant + ((p + 2**(padding + 1)) << total)
            modulus = 1 << (new_total + 1)
            residue2 = ((2**new_total - new_constant) *
                        pow(new_power, -1, modulus)) % modulus
            initial = residue2 + modulus * ((50 - residue2) * pow(modulus, -1, 81) % 81)
            if initial > bound:
                continue
            require(initial > 0 and initial % 2 == 1 and initial % 81 == 50,
                    'direct CRT positive starting representative')
            numerator = new_power * initial + new_constant
            require(numerator % modulus == 2**new_total,
                    'direct composite congruence gives an odd integer endpoint')
            new_word = word + (padding,)
            depth = len(new_word)
            if depth not in found or initial < found[depth][0]:
                found[depth] = (initial, new_word)
            if depth < len(MINIMA):
                stack.append((new_power, new_total, new_constant, new_word))
    require(nodes == 70111 and trials == 4622853, 'complete direct-CRT prefix coverage')
    require(tuple(found[d] for d in range(1, 9)) == MINIMA,
            'all eight least ordinary survivor representatives and words')
    for initial, word in MINIMA:
        literal_prefix(require, initial, word)
    require(MINIMA[2][0] < 256**3, 'the proposed 256-power bound is false')
    require(MINIMA[6][0] < 32 * MINIMA[5][0], 'fixed factor 32 growth is false')
    require(all(initial >= 128**depth for depth, (initial, _) in enumerate(MINIMA, 1)),
            '128-power comparison holds only at the eight checked depths')
    print('Eight global finite-depth minima replayed: 70,111 nodes, 4,622,853 extensions.')


def minimum_prefix(require):
    """Finite exhaustive replay with a fixed witness bound and no search caps."""
    bound = 6718442632655
    modulus = 16 * 3**8
    roots = [1103 + 3888 * j for j in range(27) if (128 * (1103 + 3888*j) - 1) % 3**8]
    require(len(roots) == 26, 'all minimum-root residue classes')
    for r in roots:
        require(r % 486 == 131 and (r + 1) % 16 == 0 and
                5 <= valuation(128*r - 1, 3) <= 7, 'incoming and outgoing minimum conditions')
    # cap is a bound on the initial integer, preserving every earlier
    # endpoint >= initial inequality, not a bound on the current endpoint.
    stack = [(r, modulus, r, modulus, (), bound) for r in roots]
    found = None
    nodes = trials = 0
    while stack:
        r, m, b, coefficient, word, cap = stack.pop()
        nodes += 1
        if r > cap:
            continue
        maximum_final = b + coefficient * ((cap - r) // m)
        for padding in range((maximum_final + 1).bit_length() - 1):
            trials += 1
            p = 3**(padding + 4)
            denominator = 2**(padding + 8)
            rhs = 2**(padding + 7) - 2**padding - p * ((b + 1) // 2)
            lhs = p * (coefficient // 2)
            common = gcd(lhs, denominator)
            if rhs % common:
                continue
            parameter_modulus = denominator // common
            parameter = (rhs // common) * pow(lhs // common, -1, parameter_modulus) % parameter_modulus
            rr = r + m * parameter
            if rr > cap:
                continue
            mm = m * parameter_modulus
            numerator = p * (b + coefficient * parameter + 1) + 2**(padding + 1)
            require(numerator % (2 * denominator) == denominator,
                    'minimum-prefix refinement gives an odd endpoint')
            bb = numerator // denominator
            bb_coefficient = coefficient * p // common
            require(bb % 243 == 131, 'incoming congruence preserved')
            if bb < rr:
                require(bb_coefficient < mm, 'positive-intercept prefix cannot recover this inequality')
                continue
            new_cap = cap
            if bb_coefficient < mm:
                new_cap = min(cap, rr + mm * ((bb - rr) // (mm - bb_coefficient)))
            new_word = word + (padding,)
            if len(new_word) == 4:
                candidate = (rr, new_word, bb)
                if found is None or rr < found[0]:
                    found = candidate
            else:
                stack.append((rr, mm, bb, bb_coefficient, new_word, new_cap))
    require(found == (bound, (3, 5, 4, 0), 8736629850311),
            'exact minimum for four returns with all prefix-minimum restrictions')
    values = literal_prefix(require, bound, found[1])
    require(min(values) == bound and valuation(bound + 1, 2) >= 4 and
            5 <= valuation(128*bound - 1, 3) <= 7, 'attained minimum witness is in the stated class')
    print(f'Four-return minimum with incoming and prefix restrictions replayed: {nodes} nodes, {trials} extensions.')


def bounded_forcing_controls(require):
    """All cycles wholly in n <= 10000c, for odd c <= 1000 coprime to 3."""
    total = 0
    primitive_odd = []
    for forcing in range(1, 1001, 2):
        if forcing % 3 == 0:
            continue
        bound = 10000 * forcing
        graph = {}
        for padding in range((bound + forcing).bit_length() - 1):
            p, two = 3**(padding + 4), 2**(padding + 1)
            residue = ((128 - forcing) * pow(p, -1, 256)) % 256
            lower = max(1, (forcing + two) // two)
            upper = (bound + forcing) // two
            first = residue + 256 * max(0, (lower - residue + 255) // 256)
            for odd in range(first, upper + 1, 256):
                initial = two * odd - forcing
                final = (p * odd + forcing) // 128
                require(0 < initial <= bound and initial % 2 == 1 and final % 2 == 1 and
                        (p * odd + forcing) % 128 == 0, 'bounded forcing legal graph vertex')
                graph[initial] = (final, padding)
        total += len(graph)
        done = set()
        for initial in graph:
            if initial in done:
                continue
            current, trail, positions = initial, [], {}
            while current in graph and current not in done and current not in positions:
                positions[current] = len(trail)
                trail.append(current)
                current = graph[current][0]
            if current in positions:
                cycle = trail[positions[current]:]
                if len(cycle) % 2 == 1 and gcd(forcing, *cycle) == 1:
                    primitive_odd.append((forcing, tuple(cycle), tuple(graph[x][1] for x in cycle)))
            done.update(trail)
    require(total == 6497389, 'complete bounded-forcing graph coverage')
    require(primitive_odd == [(175, (83,), (0,)), (269, (247,), (1,)), (295, (737,), (2,))],
            'only three primitive odd-period cycles in the stated bounded graph')
    for forcing, (initial,), (padding,) in primitive_odd:
        values = literal_prefix(require, initial, (padding, padding), forcing)
        require(values == [initial] * 3 and initial < 5 * forcing,
                'changed-forcing cycles survive and are outside the minimum-above-five class')
    print('Bounded forcing graph and its three exact persistent controls replayed.')


def check_ordinary_returns(require):
    direct_prefix_minima(require)
    minimum_prefix(require)
    values = literal_prefix(require, 820124932142543, (3, 3, 3, 3))
    require(values == [820124932142543, 875787708298703, 935228377953743,
                       998703350871503, 1066486439626943], 'strictly increasing ordinary unit prefix')
    require(all(x < y for x, y in zip(values, values[1:])), 'no decrease on the four-return prefix')
    bounded_forcing_controls(require)
