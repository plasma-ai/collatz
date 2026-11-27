"""Source-certified menus and exact full-modulus subset counts."""

from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import prod

from exact import F, H, P, R, U, carry, compositions, expand, native, period, phases, require


@lru_cache(maxsize=None)
def band(lower, upper):
    choices = []
    for q in compositions(16, 10):
        delta = carry(q) - carry(P)
        if lower <= delta <= upper:
            coefficients, power, offset, exponent = [], 1, 0, 0
            for e in q:
                coefficients.append(((H + upper) * power, 5 * upper * power + H * offset, H * 2**exponent))
                offset = 3 * offset + 2**exponent
                power *= 3
                exponent += e
            choices.append((q, delta, coefficients))
    return choices


def setup(source, lower, upper):
    require(0 <= upper < 48144, "positive margin in untouched u packets")
    w = expand(source)
    d, n, g, b, xs = native(w)
    maximum, index, exponent = max(xs), 0, 0
    menus, weights = [], []
    for letter in source:
        packet = P if letter == "P" else U
        if letter == "P":
            menu = [(q, delta) for q, delta, coefficients in band(lower, upper)
                    if all(a * xs[index] + c * b < v * maximum for a, c, v in coefficients)]
            menus.append(menu)
            weights.append(3 ** (len(w) - index - 10) * 2**exponent)
        index += len(packet)
        exponent += sum(packet)
    require(n + 5 * d == H * sum(weights), "full shifted carry identity")
    return w, d, n, g, b, xs, menus, weights


def residue_counts(indices, menus, weights, modulus):
    counts = Counter({0: 1})
    for i in indices:
        updated = Counter()
        for residue, multiplicity in counts.items():
            for _, delta in menus[i]:
                updated[(residue + weights[i] * delta) % modulus] += multiplicity
        counts = updated
    return counts


def menu_checks(records):
    witnesses = 0
    for record in records:
        source, upper = record["source"], record["upper"]
        w, _, n, g, b, xs, menus, weights = setup(source, record["lower"], upper)
        require(g == record["G"] and [len(m) for m in menus] == record["menu_sizes"], "source-conditioned menus regenerated")
        require(all(menus), "each safe menu nonempty")
        if record["exhaustive"]:
            halves, sizes = [[], []], [1, 1]
            for i in sorted(range(len(menus)), key=lambda i: len(menus[i]), reverse=True):
                side = 0 if sizes[0] <= sizes[1] else 1
                halves[side].append(i)
                sizes[side] *= len(menus[i])
            left = residue_counts(halves[0], menus, weights, g)
            right = residue_counts(halves[1], menus, weights, g)
            count = sum(multiplicity * right.get(-residue % g, 0) for residue, multiplicity in left.items())
            require(count == record["admissions"], "complete full-G menu census")
            require(sum(left.values()) * sum(right.values()) == prod(map(len, menus)), "every menu tuple counted")
        else:
            require(record["admissions"] is None, "sampled discovery does not assert exhaustive supply")
        for witness in record["witnesses"]:
            selected = [tuple(map(int, text)) for text in witness["target_packets"]]
            require(len(selected) == len(menus), "one target per original P packet")
            increments = []
            for q, menu in zip(selected, menus):
                delta = carry(q) - carry(P)
                require((q, delta) in menu, "every selected target prefix is source-safe")
                increments.append(delta)
            selected_iter = iter(selected)
            target = sum((next(selected_iter) if letter == "P" else U for letter in source), ())
            require(list(target) == witness["target"], "literal target assembled from selected packets")
            nt = carry(target)
            delta = sum(rho * c for rho, c in zip(weights, increments))
            require(nt - n == delta and delta % g == 0, "full weighted residue including every factor")
            ys = phases(target, b)
            require(max(ys) < max(xs) and str(max(ys)) == witness["target_max"], "complete maximum and seam at original forcing")
            require(str(max(xs)) == witness["source_max"] and F(max(ys), max(xs)) == F(witness["ratio"]), "exact retained menu ratio")
            require(period(target) == witness["target_primitive_period"], "original-count target period")
            witnesses += 1
    require(witnesses == 8, "all retained nonuniform positive witnesses replayed")


def subset_checks(records):
    source = P * 21 + U * 16
    _, n, g, b, xs = native(source)
    require((len(source), sum(source), g) == (242, 384, 59), "specified native242 source")
    weights = [3 ** (242 - 10 - 10 * i) * 2 ** (16 * i) for i in range(21)]
    admitted, lower, higher = [], [], []
    for size in (1, 2, 3):
        for subset in combinations(range(21), size):
            delta = 10368 * sum(weights[i] for i in subset)
            if delta % g:
                continue
            target = sum((R if i in subset else P for i in range(21)), ()) + U * 16
            require(carry(target) - n == delta, "exact subset increment")
            ys = phases(target, b)
            admitted.append(subset)
            (lower if max(ys) < max(xs) else higher).append(subset)
    require(len(admitted) == 23 and all(len(s) == 3 for s in admitted), "23 admitted triples; no smaller admitted support")
    require(lower == [(0, 2, 10), (0, 5, 9)] and (1, 3, 11) in higher, "admission is distinct from complete maximum descent")
    for record in records[:3]:
        w, _, _, g, _, _, _, weights = setup(record["source"], 0, 10368)
        require((len(w), sum(w), g) == (242, 384, 59 * 709561), "same-count multifactor source")
        binary = [[(P, 0), (R, 10368)] for _ in weights]
        left = residue_counts(range(10), binary, weights, g)
        right = residue_counts(range(10, 21), binary, weights, g)
        count = sum(v * right.get(-r % g, 0) for r, v in left.items())
        require(count == 1, "only empty P/R subset is admitted at the entire G")
