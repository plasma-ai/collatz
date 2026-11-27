"""Finite exact checks of the joint predicate and mechanical word bound."""

from functools import lru_cache
from itertools import product

from util.obligations import require


def v2(z):
    return (z & -z).bit_length() - 1


def v3(z):
    result = 0
    while z % 3 == 0:
        z //= 3
        result += 1
    return result


def step(z):
    d = v2(z)
    require(d in (2, 3), 'the anchor belongs to D')
    return (3**d * z + 2**d) // 2 ** (d + 1)


@lru_cache(None)
def future(z):
    if z < 4 or v2(z) not in (2, 3):
        return -1
    elapsed = 0
    for _ in range(10000):
        d = v2(z)
        end = step(z)
        if v2(end) not in (2, 3):
            return elapsed
        elapsed += d + 1
        z = end
    raise ArithmeticError('finite future check exhausted its block limit')


@lru_cache(None)
def predecessors(z):
    return tuple(
        (d, 2**d * ((2 * z - 1) // 3**d))
        for d in (2, 3)
        if (2 * z - 1) % 3**d == 0 and 2**d * ((2 * z - 1) // 3**d) >= 4
    )


@lru_cache(None)
def past(z):
    return max([0] + [d + past(u) for d, u in predecessors(z)])


def greedy_past(z):
    total = 0
    while True:
        exponent = v3(2 * z - 1)
        if exponent < 2:
            return total
        d = min(exponent, 3)
        u = 2**d * ((2 * z - 1) // 3**d)
        if u < 4:
            return total
        require(u < z, 'backward recursion strictly decreases')
        total += d
        z = u


def target(b):
    k = 0
    while 3**k <= 2 ** (b + 1):
        k += 1
    return k


def affine(depths):
    length = odds = deposit = 0
    for d in depths:
        deposit = 3**d * deposit + 2 ** (length + d)
        length += d + 1
        odds += d
    return length, odds, deposit


def least_seed(depths, endpoint=False):
    length, odds, deposit = affine(depths)
    choices = (2, 3) if endpoint else (None,)
    seeds = []
    for d in choices:
        modulus = 2**length if d is None else 2 ** (length + d + 1)
        terminal = 0 if d is None else 2 ** (length + d)
        z = ((terminal - deposit) * pow(3**odds, -1, modulus)) % modulus
        if z < 4:
            z += ((4 - z + modulus - 1) // modulus) * modulus
        seeds.append(z)
    return min(seeds)


def run():
    witnesses = {
        604: (10, 0),
        680: (7, 2),
        1148: (3, 5),
        1292: (0, 7),
        107240: (12, 5),
        1096360: (28, 0),
    }
    for z, expected in witnesses.items():
        require((future(z), past(z)) == expected, 'exact endpoint witness')
    minima = {
        (2,): (4, 60),
        (3,): (8, 40),
        (2, 2): (60, 508),
        (2, 3): (92, 604),
        (3, 2): (40, 680),
        (3, 3): (232, 744),
        (3, 3, 3, 3): (41704, 500456),
    }
    for depths, expected in minima.items():
        require(
            (least_seed(depths), least_seed(depths, True)) == expected,
            'parity cylinder and terminal-D cylinder remain distinct',
        )

    anchors = branches = injective = transitions = 0
    images = {}
    for z in range(4, 1 << 17):
        if v2(z) not in (2, 3):
            continue
        anchors += 1
        ps = predecessors(z)
        require(greedy_past(z) == past(z), 'greedy past equals full recursion')
        require(
            sum(bool(predecessors(u)) for _, u in ps) <= 1,
            'at most one predecessor has positive past',
        )
        if len(ps) == 2:
            pair = dict(ps)
            require(2 * pair[2] == 3 * pair[3], 'two-branch ratio')
            require(
                pair[2] % 3 == 0 and not predecessors(pair[2]),
                'the depth-two branch is terminal',
            )
            branches += 1
        if z % 3:
            end = step(z)
            require(end % 3 == 2, 'every image is two modulo three')
            require(
                end not in images or images[end] == z,
                'forward injectivity away from multiples of three',
            )
            images[end] = z
            injective += 1
        if z < 1 << 16:
            b = z.bit_length() - 1
            for d, u in ps:
                require(future(u) == future(z) + d + 1, 'full future transition')
                require(
                    past(u) - target(u.bit_length() - 1) <= past(z) - target(b) - 1,
                    'strict decrease of past surplus',
                )
                transitions += 1

    mechanical = 0
    for den in range(2, 15):
        for num in range(1, den):
            for rho in range(den):
                depths = [
                    2 + ((i + 1) * num + rho) // den - (i * num + rho) // den
                    for i in range(81)
                ]
                for m in (9, 17, 33, 65, 81):
                    word = depths[:m]
                    k = (m - 1) // 2
                    length, _, _ = affine(word)
                    z = least_seed(word)
                    factors = {tuple(word[i : i + k]) for i in range(k + 2)}
                    require(len(factors) <= k + 1, 'mechanical factor bound')
                    require(
                        (z + 4) * 27 ** (k + 1) > 2 ** (3 * k) * 16 ** (k + 1),
                        'exact collision seed bound',
                    )
                    require(
                        z**40 * 2**160 > 2 ** (11 * length),
                        'uniform mechanical exponent 11/40',
                    )
                    mechanical += 1
    # Include constant slopes and short prefixes omitted by the main grid.
    for d, m in product((2, 3), range(1, 10)):
        word = [d] * m
        length, _, _ = affine(word)
        z = least_seed(word)
        require(z**40 * 2**160 > 2 ** (11 * length), 'endpoint slope and short word')
    require(
        3**15 < 2**24 and 3**40 > 2**63 and 3**60 < 2**100,
        'exact logarithmic comparisons',
    )
    require(16 * 321**2 < 2**24, 'low-entropy raw-contact constant')
    require(
        (anchors, branches, injective, transitions, mechanical)
        == (24576, 910, 16384, 1820, 4550),
        'declared finite domains',
    )
    future.cache_clear()
    past.cache_clear()
    predecessors.cache_clear()
    return {
        'anchors': anchors,
        'mechanical_grid_cases': mechanical,
        'short_constant_cases': 18,
        'predecessor_transitions': transitions,
    }
