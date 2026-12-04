"""Complete tree prices and prime accounting, with exact geometric controls.
Floating scores choose trees; no optimality claim is made.
"""

import heapq
import json
import random
import gmpy2 as gp
from gmpy2 import mpz, mpq
from .model import (
    IntegerPath,
    log2,
    outside,
    product,
    replay_tree,
    subtotal_node,
    valuation,
    require,
)
from .packets import polynomial_controls
from .place_separation import source_for, near


def unsupported(value, leaf_product):
    """Remove all primes that occur in leaf_product, without factoring."""
    rest = mpz(value)
    while (g := gp.gcd(rest, leaf_product)) != 1:
        rest //= g
    return rest


def complete_account(checker, path, nodes, witness):
    replay_tree(checker, path, nodes)
    leaf_product = path.M * product((c for _, _, c in path.seq))
    proper_product = product((row['outside'] for row in nodes[:-1]))
    gcd_product = product((row['gcd'] for row in nodes))
    imbalance_product = product((row['imbalance'] for row in nodes))
    checker.check(
        'binary prime flow exactly',
        leaf_product * proper_product == gcd_product**2 * imbalance_product,
    )
    fresh_proper = product(
        (unsupported(row['outside'], leaf_product) for row in nodes[:-1])
    )
    fresh_gcds = product((unsupported(row['gcd'], leaf_product) for row in nodes))
    checker.check('unsupported prime flow divisible', fresh_proper % fresh_gcds**2 == 0)
    S, G, L, I = map(
        log2, (proper_product, gcd_product, leaf_product, imbalance_product)
    )
    R = 1.01 * S - 2.01 * G
    checker.check(
        'prime flow log diagnostic',
        abs(R - (0.005 * S - 1.005 * L + 1.005 * I)) < 1e-07,
    )
    selective = sum((max(row['surplus'], 0) for row in nodes))
    fresh_price = 1.01 * log2(fresh_proper) - 2.01 * log2(fresh_gcds)
    checker.check(
        'unsupported primes have nonnegative complete price', fresh_price >= -1e-08
    )
    return dict(
        edges=path.n,
        N=path.N,
        log_source=log2(path.M),
        Lambda=path.Lambda,
        target_margin=path.Lambda - 0.01 * path.logX,
        S=S,
        G=G,
        L=L,
        I=I,
        R=R,
        complete_price_without_constants=0.01 * path.logX + R,
        selective_gain=selective,
        selective_residual=path.Lambda - selective,
        fresh_prime_proper_bits=log2(fresh_proper),
        fresh_prime_gcd_bits=log2(fresh_gcds),
        fresh_prime_price=fresh_price,
        witness=witness,
    )


def join(checker, left, right):
    row = subtotal_node(checker, [left, right])
    row['imbalance'] = outside(left) * outside(right) // row['gcd'] ** 2
    return row


def greedy_tree(checker, path):
    xs = path.leaves(checker)
    values = dict(enumerate(xs))
    outs = {i: outside(x) for i, x in values.items()}
    ternaries = {i: valuation(x, 3) for i, x in values.items()}
    powers3 = {e: mpz(3) ** e for e in set(ternaries.values())}
    active = set(values)
    heap = []
    masks = {i: 1 << i for i in values}
    positions = [0] + path.B[:-1]
    equal = all((d == k for d, k, c in path.seq))

    def offer(i, j):
        total = values[i] + values[j]
        core = (total >> gp.bit_scan1(total)) // powers3[
            min(ternaries[i], ternaries[j])
        ]
        gcd = gp.gcd(outs[i], outs[j])
        score = 1.01 * log2(core) - 2.01 * log2(gcd)
        heapq.heappush(heap, (score, i, j))

    for i in range(len(xs)):
        for j in range(i):
            offer(j, i)
    nodes, witness = ([], [])
    while len(active) > 1:
        while True:
            score, i, j = heapq.heappop(heap)
            if i in active and j in active:
                break
        row = join(checker, values[i], values[j])
        u = len(values)
        mask = masks[i] | masks[j]
        checker.check('greedy children are disjoint', masks[i] & masks[j] == 0)
        if equal:
            pointset = [positions[t] for t in range(len(xs)) if mask >> t & 1]
            span = max(pointset) - min(pointset)
            checker.check(
                'equal-clock geometric subtotal lower bound',
                row['outside'] ** 2 >= mpz(1) << span,
            )
        values[u], outs[u], masks[u] = (row['total'], row['outside'], mask)
        ternaries[u] = min(ternaries[i], ternaries[j])
        active.difference_update((i, j))
        for v in active:
            offer(v, u)
        active.add(u)
        nodes.append(row)
        witness.append([i, j])
    return complete_account(checker, path, nodes, witness)


def source_113_tree(checker, path):
    xs = path.leaves(checker)
    source = xs[0]
    nodes = []
    off = 0
    if path.M == 1:
        for i in (1, 2):
            row = join(checker, source, xs[i])
            nodes.append(row)
            source = row['total']
        off = 2
    packet = join(checker, xs[off + 1], xs[off + 3])
    nodes.append(packet)
    record = join(checker, source, packet['total'])
    nodes.append(record)
    nodes.append(join(checker, record['total'], xs[off + 2]))
    checker.check('113 record', record['gcd'] == 113)
    result = complete_account(
        checker, path, nodes, {'entry_leaves': off, 'packet': [off + 1, off + 3]}
    )
    s = sum((valuation(row['outside'], 113) for row in nodes[:-1]))
    g = sum((valuation(row['gcd'], 113) for row in nodes))
    ell = valuation(path.M * product((c for d, k, c in path.seq)), 113)
    result['prime113'] = dict(
        leaf_valuation=ell,
        proper_valuation=s,
        gcd_valuation=g,
        price_coefficient=(101 * s - 201 * g) / 100,
    )
    return result


def harmonic_bound(r, k, arity):
    ell = r // arity
    return mpq(k, arity - 1) * (
        r * sum((mpq(1, j) for j in range(1, ell + 1)), mpq(0)) - arity * ell
    )


def path_geometry(checker, path):
    """Keep the exact finite defect; do not infer it stays bounded on a path."""
    defect = 0
    for q in range(1, path.n + 1):
        left = path.M**2 * mpz(3) ** (2 * path.E[q])
        right = mpz(1) << 2 * path.B[q] + path.B[q - 1]
        while left << 2 * defect < right:
            defect += 1
    k = max((kk for d, kk, c in path.seq))
    selected = [path.B[0]]
    for point in path.B[1:-1]:
        if point >= selected[-1] + k:
            selected.append(point)
    r = len(selected)
    checker.check('greedy separated clock packing', 2 * r * k > path.N)
    return dict(
        maximum_K=k,
        separated_positions=selected,
        selected_count=r,
        exact_integer_defect=defect,
        proper_span_lower_bound=str(harmonic_bound(r, k, 2)),
        proper_core_log_lower_bound=float(
            harmonic_bound(r, k, 2) / 2 - defect * (path.n - 1)
        ),
    )


def subset_geometry(checker, path):
    """Every subset, with the real source and all holes retained."""
    xs = path.leaves(checker)
    checker.check('subset test size', len(xs) <= 14)
    positions = [0] + path.B[:-1]
    subsets = [mpz(0)] * (1 << len(xs))
    count = 0
    for mask in range(1, len(subsets)):
        bit = mask & -mask
        subsets[mask] = subsets[mask ^ bit] + xs[bit.bit_length() - 1]
        points = [positions[i] for i in range(len(xs)) if mask >> i & 1]
        span = max(points) - min(points)
        checker.check(
            'all-subset equal-clock geometry',
            outside(subsets[mask]) ** 2 >= mpz(1) << span,
        )
        count += 1
    return count


def diameter_dp(points):
    """All binary subset partitions, exact optimum for small instances."""
    n = len(points)
    size = 1 << n
    diam = [0] * size
    best = [0] * size
    for mask in range(1, size):
        ids = [i for i in range(n) if mask >> i & 1]
        diam[mask] = max((points[i] for i in ids)) - min((points[i] for i in ids))
        if mask & mask - 1 == 0:
            continue
        anchor = mask & -mask
        sub = mask - 1 & mask
        values = []
        while sub:
            if sub & anchor:
                values.append(best[sub] + best[mask ^ sub])
            sub = sub - 1 & mask
        best[mask] = diam[mask] + min(values)
    return best[-1] - diam[-1]


def geometric_tests(checker):
    result = []
    rng = random.Random(8854)
    for r in range(2, 11):
        for mode in ('uniform', 'irregular'):
            points = [0]
            for i in range(r - 1):
                points.append(
                    points[-1] + (7 if mode == 'uniform' else rng.randrange(7, 19))
                )
            actual = diameter_dp(points)
            lower = harmonic_bound(r, 7, 2)
            checker.check(
                'all-tree harmonic bound under exhaustive small DP', actual >= lower
            )
            result.append(
                dict(
                    leaves=r,
                    points=points,
                    exact_minimum_proper_span=actual,
                    rational_lower_bound=str(lower),
                )
            )
    for r in (12, 21, 35):
        points = list(range(0, 7 * r, 7))
        for arity in (2, 3, 4):
            for trial in range(30):
                units = [(x, x) for x in points]
                spans = []
                while len(units) > 1:
                    t = rng.randrange(2, min(arity, len(units)) + 1)
                    ids = sorted(rng.sample(range(len(units)), t), reverse=True)
                    children = [units.pop(i) for i in ids]
                    new = (min((a for a, b in children)), max((b for a, b in children)))
                    spans.append(new[1] - new[0])
                    units.append(new)
                checker.check(
                    'arbitrary arity tree harmonic bound',
                    sum(spans[:-1]) >= harmonic_bound(r, 7, arity),
                )
    return result


def replay_saved(checker, here, fixtures):
    """Check retained exact trees independently of either numerical selector."""
    saved = json.loads((here / 'assets' / 'tree_price_witnesses.json').read_text())
    paths = dict(fixtures)
    base = {'slow_256', 'clock_120', 'clock_160', 'source_one', 'source_113'}
    polynomial = {f'inverse_k{k}' for k in (24, 186, 348)}
    polynomial |= {f'forward_s{s}_b{b}' for s in (2, 3, 4) for b in (1, 2)}
    equal = {f'equal_{n}_{mode}' for n in (16, 32, 64) for mode in ('unit', 'ceiling')}
    require(
        checker,
        'retained extra-path coverage',
        set(saved['extra_paths']) == polynomial | equal,
    )
    require(
        checker,
        'retained binary-tree coverage',
        set(saved['binary_merges']) == base | polynomial | equal,
    )
    require(
        checker,
        'retained selective-tree coverage',
        set(saved['source_packets']) == base | polynomial,
    )
    for name, raw in saved['extra_paths'].items():
        sequence = [(r['D'], r['K'], r['C']) for r in raw['sequence']]
        path = IntegerPath(checker, raw['source'], sequence, name)
        require(
            checker,
            'retained path has exactly its stated floor failures',
            path.floor_failures() == raw['floor_failures'],
        )
        path.check_envelope(checker, int(raw['envelope_constant']))
        paths[name] = path
    result = {'binary_merges': {}, 'source_packets': {}}
    for name, merges in saved['binary_merges'].items():
        path = paths[name]
        values = path.leaves(checker)
        active = set(range(len(values)))
        nodes = []
        require(checker, 'retained binary-tree node count', len(merges) == path.n)
        for left, right in merges:
            require(
                checker,
                'retained merge uses distinct current subtotals',
                left != right and left in active and right in active,
            )
            row = join(checker, values[left], values[right])
            active.difference_update((left, right))
            active.add(len(values))
            values.append(row['total'])
            nodes.append(row)
        require(
            checker,
            'retained binary-tree root',
            active == {len(values) - 1} and values[-1] == path.X,
        )
        result['binary_merges'][name] = complete_account(checker, path, nodes, merges)
    for name, packets in saved['source_packets'].items():
        path = paths[name]
        xs = path.leaves(checker)
        remaining = set(range(1, len(xs)))
        source = xs[0]
        nodes = []
        for indices in packets:
            require(
                checker,
                'retained packet uses distinct remaining leaves',
                1 <= len(indices) <= 4
                and len(set(indices)) == len(indices)
                and set(indices) <= remaining
                and indices[0] == min(remaining),
            )
            branch = xs[indices[0]]
            for idx in indices[1:]:
                row = join(checker, branch, xs[idx])
                require(
                    checker,
                    'retained toll-only node nonpositive',
                    row['numerator'] <= row['denominator'],
                )
                nodes.append(row)
                branch = row['total']
            row = join(checker, source, branch)
            nodes.append(row)
            source = row['total']
            remaining.difference_update(indices)
        require(
            checker,
            'retained packet tree covers every leaf',
            not remaining and source == path.X,
        )
        result['source_packets'][name] = complete_account(checker, path, nodes, packets)
    return result


def run(checker, here, fixtures):
    result = {
        'geometric_tests': geometric_tests(checker),
        'greedy': {},
        'prime113': {},
        'polynomial': [],
        'equal_clock_crt': [],
    }
    for name, path in fixtures.items():
        result['greedy'][name] = greedy_tree(checker, path)
        result['greedy'][name]['geometry'] = path_geometry(checker, path)
    for name in ('source_one', 'source_113'):
        result['prime113'][name] = source_113_tree(checker, fixtures[name])
    for path, meta in polynomial_controls(checker):
        row = greedy_tree(checker, path)
        row.update(meta)
        result['polynomial'].append(row)
    for n in (16, 32, 64):
        ks = list(range(100, 100 + n))
        for mode in ('unit', 'ceiling'):
            seq = [(k, k, mpz(1) if mode == 'unit' else near(checker, k)) for k in ks]
            source, _ = source_for(checker, seq)
            path = IntegerPath(checker, source, seq, f'equal_{n}_{mode}')
            checker.check('actual equal-clock floors', not path.floor_failures())
            path.check_envelope(checker, 1)
            row = greedy_tree(checker, path)
            row['geometry'] = path_geometry(checker, path)
            if n == 16:
                short = IntegerPath(checker, source, seq[:12], f'subsets_{mode}')
                row['exhaustive_subset_geometry_count'] = subset_geometry(
                    checker, short
                )
            row.update(
                mode=mode,
                source=str(source),
                sequence=[(d, k, str(c)) for d, k, c in seq],
            )
            result['equal_clock_crt'].append(row)
    return result
