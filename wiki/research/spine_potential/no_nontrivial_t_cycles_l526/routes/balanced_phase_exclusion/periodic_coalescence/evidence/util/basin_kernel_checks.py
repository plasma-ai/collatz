"""Exact finite witnesses for the basin-kernel proof attempts.

All unbounded conclusions use the written proofs in basin_kernel.md,
L974 and L975. No value of an unknown integer basin is guessed here.
"""


def step(x, offset=1):
    return (3 * x + offset) // 2 if x % 2 else x // 2


def trajectory(x, length, offset=1):
    values, odd_counts = [x], [0]
    for _ in range(length):
        odd_counts.append(odd_counts[-1] + x % 2)
        x = step(x, offset)
        values.append(x)
    return values, odd_counts


def components(modulus, edges):
    parent = list(range(modulus))

    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for left, right in edges:
        parent[root(left % modulus)] = root(right % modulus)
    groups = {}
    for x in range(modulus):
        groups.setdefault(root(x), set()).add(x)
    return {frozenset(group) for group in groups.values()}


def binary_lift(c, depth, residue, extra_periods=0):
    """Produce a positive predecessor of c in the requested binary class."""
    if c <= 0 or c % 3 == 0 or not 0 <= residue < 2**depth:
        raise ValueError('positive unit endpoint and binary class required')
    if residue == 0:
        return 2 ** (depth + extra_periods) * c, depth + extra_periods
    values, counts = trajectory(residue, depth)
    endpoint, k = values[-1], counts[-1]
    if k < 1 or endpoint % 3 == 0:
        raise RuntimeError('binary normalization did not produce a unit')
    modulus, order = 3**k, 2 * 3 ** (k - 1)
    value = c % modulus
    for clock in range(order):
        if value == endpoint % modulus:
            break
        value = 2 * value % modulus
    else:
        raise RuntimeError('unit power-of-two address was not found')
    while 2**clock * c < endpoint:
        clock += order
    clock += extra_periods * order
    n, remainder = divmod(2**clock * c - endpoint, modulus)
    if remainder or n < 0:
        raise RuntimeError('binary lift has no nonnegative integer origin')
    return residue + 2**depth * n, depth + clock


def run(check):
    normalized = {(1, 0)}
    actual_levels = []
    for _ in range(3):
        next_level = set()
        for a, c in normalized:
            for digit in (0, 1):
                d = a * digit + c
                next_level.add((3 * a, (3 * d + 1) // 2) if d % 2 else (a, d // 2))
        normalized = next_level
        actual_levels.append(normalized)
    check.check(
        'first three formal kernel levels retain every offset',
        actual_levels
        == [
            {(1, 0), (3, 2)},
            {(1, 0), (3, 1), (3, 2), (9, 8)},
            {(1, 0), (3, 1), (3, 2), (9, 2), (9, 4), (9, 8), (27, 26)},
        ],
    )

    parity_tails = True
    for left in range(1, 33):
        for right in range(left + 1, 33):
            x, y = 3**left - 1, 3**right - 1
            difference = y - x
            first_difference = (difference & -difference).bit_length() - 1
            xs, _ = trajectory(x, first_difference)
            ys, _ = trajectory(y, first_difference)
            parity_tails &= all(xs[t] % 2 == ys[t] % 2 for t in range(first_difference))
            parity_tails &= xs[-1] % 2 != ys[-1] % 2
    check.check(
        'all-one residual trajectories have distinct literal parity tails', parity_tails
    )

    residue_rigidity = True
    for modulus in range(1, 129):
        edges = [(4 * n, 3 * n) for n in range(modulus)]
        edges += [(4 * n + 2, n) for n in range(modulus)]
        residue_rigidity &= components(modulus, edges) == {frozenset(range(modulus))}
    check.check(
        'return-identity residue graphs are connected for moduli 1 through 128',
        residue_rigidity,
    )
    edges = [(2 * n, n) for n in range(5)]
    edges += [(2 * n + 1, 3 * n + 4) for n in range(5)]
    check.check(
        'offset-five control retains its nonconstant periodic partition',
        components(5, edges) == {frozenset({0}), frozenset({1, 2, 3, 4})},
    )

    identities = True
    for n in range(257):
        identities &= trajectory(12 * n + 2, 2)[0][-1] == 9 * n + 2
        identities &= trajectory(12 * n + 8, 2)[0][-1] == 3 * n + 2
        identities &= step(6 * n + 2) == 3 * n + 1
        identities &= step(6 * n + 4) == 3 * n + 2
        identities &= (step(6 * n + 1), step(6 * n + 2)) == (9 * n + 2, 3 * n + 1)
        identities &= (step(6 * n + 4), step(6 * n + 5)) == (3 * n + 2, 9 * n + 8)
    check.check('literal return and first paired-recursion identities', identities)

    cycles = ((1, 4, 2), (5, 10), (19, 31, 49, 76, 38), (23, 37, 58, 29, 46))
    cycle_sets = [set(cycle) for cycle in cycles]
    valid_cycles = all(
        trajectory(cycle[0], len(cycle), 5)[0] == list(cycle) + [cycle[0]]
        for cycle in cycles
    )
    check.check(
        'four positive rational-lattice cycles are literal and disjoint',
        valid_cycles and sum(map(len, cycle_sets)) == len(set().union(*cycle_sets)),
    )
    lower_classes = (
        {1, 2, 4, 8, 9, 16, 18},
        {5, 10, 15, 20},
        {3, 6, 7, 11, 12, 13, 14, 17, 19, 21, 22},
    )
    lower = set().union(*lower_classes) == set(range(1, 23))
    for target, starts in zip(cycle_sets[:3], lower_classes, strict=True):
        for start in starts:
            x = start
            for _ in range(256):
                if x in target:
                    break
                x = step(x, 5)
            else:
                lower = False
    check.check('all 22 smaller numerator starts miss the 23/5 cycle forever', lower)

    cycle_tubes = True
    for offset, c, period, weight in ((1, 1, 2, 1), (5, 23, 5, 3)):
        for e in (3, 4, 5):
            for n in range(18):
                start = c + 2**period * 3**e * n
                cycle_tubes &= (
                    trajectory(start, period, offset)[0][-1]
                    == c + 3 ** (e + weight) * n
                )
    check.check('cycle phase return keeps its growing multiplier', cycle_tubes)
    check.check(
        'phase-only state identification fails on the exact rational basin',
        3**3 * 17 + 23 == 482
        and 3**6 * 17 + 23 == 12416
        and trajectory(482, 21, 5)[0][-1] == 19
        and trajectory(12416, 10, 5)[0][-1] == 37
        and 19 in cycle_sets[2]
        and 37 in cycle_sets[3]
        and cycle_sets[2].isdisjoint(cycle_sets[3]),
    )

    no_meet = parity_and_values = True
    for horizon in (*range(65), 127, 256):
        n = 2 ** (horizon + 2) - 2
        xs, ac = trajectory(3 * n + 1, horizon)
        ys, bc = trajectory(3 * n + 2, horizon)
        us, auc = trajectory(-5, horizon)
        vs, bvc = trajectory(-4, horizon)
        no_meet &= set(xs).isdisjoint(ys)
        parity_and_values &= ac == auc and bc == bvc and min(xs + ys) > 0
        for t in range(horizon + 1):
            parity_and_values &= xs[t] == us[t] + 3 ** (ac[t] + 1) * 2 ** (
                horizon + 2 - t
            )
            parity_and_values &= ys[t] == vs[t] + 3 ** (bc[t] + 1) * 2 ** (
                horizon + 2 - t
            )
    check.check(
        'positive paired family has no meeting at either bounded clock', no_meet
    )
    check.check(
        'its signed shadow proves exact positive values and both odd counts',
        parity_and_values,
    )

    affine_pair = True
    for a, b in ((1, 1), (3, 1), (2, 7)):
        for n in (1, 2, 11):
            affine_pair &= trajectory(64 * a * n - 5, 6)[0][-1] == 81 * a * n - 5
            affine_pair &= trajectory(64 * b * n - 1, 6)[0][-1] == 729 * b * n - 1
    check.check(
        'exact paired recursion retains a ninefold coefficient ratio change',
        affine_pair,
    )

    current = {1, 2}
    saturation = distinct = True
    for depth in range(11):
        maximum = 2 ** (depth + 1)
        saturation &= max(current) == maximum
        for e in range(depth + 2):
            witness = 2 ** (depth + 1 - e)
            distinct &= 2**e * witness in current
            distinct &= all(
                2**d * witness not in current for d in range(e + 1, depth + 3)
            )
        following = {2 * y for y in current}
        following.update((2 * y - 1) // 3 for y in current if (2 * y - 1) % 3 == 0)
        saturation &= current < following and all(step(x) in current for x in following)
        current = following
    check.check(
        'finite trivial-basin saturation grows at every checked level', saturation
    )
    check.check('each approximant has the stated distinct kernel witnesses', distinct)

    def powers_two(n):
        return int(n > 0 and n & (n - 1) == 0)

    toy = all(
        powers_two(2 * n) == powers_two(n) and powers_two(2 * n + 1) == int(n == 0)
        for n in range(2049)
    )
    check.check(
        'finite-kernel limit control is explicitly not shortcut-invariant',
        toy and powers_two(5) != powers_two(step(5)),
    )

    orders = True
    for k in range(1, 7):
        modulus = 3**k
        residues = {pow(2, j, modulus) for j in range(2 * 3 ** (k - 1))}
        orders &= residues == {r for r in range(modulus) if r % 3}
    check.check(
        'unit orders support the binary-density construction through depth six', orders
    )
    lifts = growing = True
    count = 0
    for c in (1, 5, 7, 11, 23):
        for depth in range(7):
            for residue in range(2**depth):
                first, first_clock = binary_lift(c, depth, residue)
                second, second_clock = binary_lift(c, depth, residue, 1)
                lifts &= first > 0 and first % 2**depth == residue
                lifts &= second > 0 and second % 2**depth == residue
                lifts &= trajectory(first, first_clock)[0][-1] == c
                lifts &= trajectory(second, second_clock)[0][-1] == c
                growing &= second > first
                count += 1
    check.check(
        'all 635 binary classes have two literal positive lifts to their endpoints',
        lifts and count == 635,
    )
    check.check(
        'the second lift is strictly larger without changing its binary class', growing
    )
