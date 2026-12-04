"""Complete CRT band profiles and literal selected pair/triple controls."""

from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product

from .cylinders import (
    direct_future,
    direct_past,
    future_set,
    past_set,
    require,
    targets,
    valuation,
)


def pair(values):
    return sum(values) ** 2 - sum(x * x for x in values)


def triple(values):
    total = sum(values)
    return (
        total**3
        - 3 * total * sum(x * x for x in values)
        + 2 * sum(x**3 for x in values)
    )


def labels(base, maximum):
    value, out = Fraction(base), []
    while value < maximum + 1:
        out.append(int(value))
        value *= Fraction(3, 2)
    return out


@lru_cache(None)
def edge_count(band, exponent):
    modulus = 16 * 3**exponent
    future = Counter(z % modulus for z in future_set(band)[0])
    past = Counter(z % modulus for z in past_set(band)[0])
    return sum(n * past.get(residue, 0) for residue, n in future.items())


def profiles(maximum):
    summaries = {
        order: dict(
            profiles=0,
            cells=0,
            failures=[0, 0, 0],
            multiple_bad=0,
            surviving_smallest=0,
            positive_owners=0,
        )
        for order in (2, 3)
    }
    for base in (3, 4, 5, 6, 8, 10, 12, 14, 16, 18, 20):
        family = labels(base, maximum)
        for order, moment in ((2, pair), (3, triple)):
            summary = summaries[order]
            for size in range(order, len(family) + 1):
                bands = family[:size]
                summary['profiles'] += 1
                exponent = 0
                while True:
                    values = [edge_count(b, exponent) for b in bands]
                    before = moment(values)
                    if before == 0:
                        break
                    summary['cells'] += 1
                    smallest = next(i for i, n in enumerate(values) if n)
                    bad_counts, owner_signs, survival = [], [], []
                    for h in (1, 2, 3):
                        q = 3**h
                        child = [edge_count(b, exponent + h) for b in bands]
                        scaled = q ** (order - 1) * moment(child) - before
                        summary['failures'][h - 1] += scaled > 0
                        if order == 2:
                            delta = [q * y - x for x, y in zip(values, child)]
                            coefficients = [
                                before,
                                2 * sum(values) * sum(delta)
                                - 2 * sum(x * y for x, y in zip(values, delta)),
                                sum(delta) ** 2 - sum(x * x for x in delta),
                            ]
                            require(
                                sum(coefficients) == q * q * pair(child),
                                'pair phase polynomial',
                            )
                            owners = [
                                2
                                * (
                                    q * child[i] * sum(child[i + 1 :])
                                    - values[i] * sum(values[i + 1 :])
                                )
                                for i in range(size - 1)
                            ]
                        else:
                            # Expand the exact distinct-label polynomial by
                            # multiplying its three affine factors.
                            coefficients = [0] * 4
                            for indices in combinations(range(size), 3):
                                term = [1]
                                for i in indices:
                                    factor = [values[i], q * child[i] - values[i]]
                                    nxt = [0] * (len(term) + 1)
                                    for j, a in enumerate(term):
                                        for k, b in enumerate(factor):
                                            nxt[j + k] += a * b
                                    term = nxt
                                coefficients = [
                                    a + 6 * b for a, b in zip(coefficients, term)
                                ]
                            require(
                                coefficients[0] == before
                                and sum(coefficients) == q**3 * triple(child),
                                'triple phase polynomial',
                            )
                            owners = [
                                6
                                * (
                                    q
                                    * q
                                    * child[i]
                                    * sum(
                                        child[j] * child[k]
                                        for j, k in combinations(range(i + 1, size), 2)
                                    )
                                    - values[i]
                                    * sum(
                                        values[j] * values[k]
                                        for j, k in combinations(range(i + 1, size), 2)
                                    )
                                )
                                for i in range(size)
                            ]
                        require(
                            sum(owners) == scaled, 'smallest-band owner decomposition'
                        )
                        if h > 1:
                            bad_counts.append(
                                sum(q * y > x for x, y in zip(values, child))
                            )
                            owner_signs.append(any(x > 0 for x in owners))
                            survival.append(child[smallest] > 0)
                    summary['multiple_bad'] += all(x > 1 for x in bad_counts)
                    summary['surviving_smallest'] += all(survival)
                    summary['positive_owners'] += any(owner_signs)
                    exponent += 1
    if maximum == 60:
        require(
            summaries[2]
            == dict(
                profiles=48,
                cells=82,
                failures=[8, 0, 0],
                multiple_bad=3,
                surviving_smallest=5,
                positive_owners=0,
            ),
            'complete pair profile coverage',
        )
        require(
            summaries[3]
            == dict(
                profiles=37,
                cells=30,
                failures=[7, 0, 0],
                multiple_bad=1,
                surviving_smallest=0,
                positive_owners=0,
            ),
            'complete triple profile coverage',
        )
        bands = [12, 18, 27, 40, 60]
        require(
            [pair([edge_count(b, e) for b in bands]) for e in range(7)]
            == [56051733994, 6374727992, 735750566, 57924302, 7196968, 718016, 0],
            'canonical pair profile',
        )
        require(
            [triple([edge_count(b, e) for b in bands]) for e in range(6)]
            == [5514887066172, 265822184736, 15265079424, 172494360, 21198024, 0],
            'canonical triple profile',
        )
        require(
            [[edge_count(b, e) for b in (14, 21, 31, 47)] for e in (0, 2, 3)]
            == [[0, 3, 198, 38331], [0, 1, 36, 4965], [0, 0, 10, 1502]],
            'native failure of one-exceptional-band premise',
        )
        require(
            [edge_count(b, 4) for b in (37, 56)] == [12, 22892]
            and [edge_count(b, 5) for b in (37, 56)] == [12, 9007],
            'explicit one-digit pair failure',
        )
        require(
            [edge_count(b, 0) for b in (12, 18, 27, 40)] == [0, 2, 31, 5016]
            and triple([0, 2, 31, 5016]) == 1865952,
            'explicit one-digit triple failure',
        )
    return summaries


def literal_edges(bands, exponent):
    modulus = 16 * 3**exponent
    out = []
    for band in bands:
        by = defaultdict(list)
        for p in past_set(band)[0]:
            by[p % modulus].append(p)
        for a in future_set(band)[0]:
            for p in by.get(a % modulus, []):
                future, past = targets(band)
                require(
                    direct_future(a, future) and direct_past(p, past),
                    'full literal edge guards',
                )
                out.append((band, a, p))
    return out


def literal_controls():
    edges = literal_edges([8, 12, 18, 27], 1)
    require(len(edges) == 14, 'full pair witness edges')
    for h, expected in ((0, 48), (1, 0), (2, 0), (3, 0)):
        kept = [r for r in edges if (r[1] - r[2]) % (16 * 3 ** (1 + h)) == 0]
        count = sum(x[0] != y[0] for x, y in permutations(kept, 2))
        require(count == expected, 'literal distinct-band selected pairs')
    edges = literal_edges([12, 18, 27, 40], 1)
    require(len(edges) == 1718, 'full triple witness edges')
    groups = [[r for r in edges if r[0] == b] for b in (18, 27, 40)]
    count = 0
    for rows in product(*groups):
        require(
            len({r[1] for r in rows}) == len({r[2] for r in rows}) == 3,
            'both coordinate exclusions in literal triples',
        )
        count += 6
    require(count == 245376, 'literal selected triple count')
    for h in (1, 2, 3):
        child = [
            sum((a - p) % (16 * 3 ** (1 + h)) == 0 for _, a, p in group)
            for group in groups
        ]
        require(triple(child) == 0, 'literal triple descendants')
    require(
        1157610476636 in future_set(40)[0] and 1442575119452 in past_set(40)[0],
        'native nonzero translation retained',
    )
    for n in (27, 270, 2700):
        bands = (20, 40, 80)
        edges = [(b, 2**b + 4, 2**b + 4) for b in bands[:2]]
        p = 2**80 + 4
        edges += [(80, p + 16 * k, p) for k in range(1, n + 1)]
        require(
            all(
                2**b <= a < 2 ** (b + 1)
                and 2**b <= p0 < 2 ** (b + 1)
                and valuation(a) == valuation(p0) == 2
                for b, a, p0 in edges
            ),
            'ordinary mixed-zero control intervals and current depths',
        )
        for q in (9, 27):
            child = [
                sum(b == band and (a - p0) % (16 * q) == 0 for b, a, p0 in edges)
                for band in bands
            ]
            require(child == [1, 1, n // q], 'literal residue refinement')
            require(
                pair(child) - Fraction(pair([1, 1, n]), q) == 2 * (1 - Fraction(1, q)),
                'pair cancels the growing mixed-zero charge',
            )
            require(
                triple(child) - Fraction(triple([1, 1, n]), q * q)
                == Fraction(6 * n * (q - 1), q * q),
                'cubic mixed-zero charge remains',
            )
    for size in (5, 10, 100):
        require(pair([1] * size) == size * (size - 1), 'persistent aligned zero pairs')
