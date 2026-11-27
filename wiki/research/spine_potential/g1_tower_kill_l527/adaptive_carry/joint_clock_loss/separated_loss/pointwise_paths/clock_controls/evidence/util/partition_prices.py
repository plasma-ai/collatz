"""Exact paid grouping checks for the fixed-source clock-dispersion attempt."""

from paths import OUT, SLOW_PATH
from checks import require
import json
import math
from fractions import Fraction

from chain import realizer, set_partitions, stretch_map, word_from_blocks


def outside(n):
    n = abs(n)
    require(n, 'partition_prices: n')
    while n % 2 == 0:
        n //= 2
    while n % 3 == 0:
        n //= 3
    return n


def log2(n):
    return math.log2(n)


def replay(source, edges, require_units=True):
    banks = [source]
    clocks = [0]
    ternary = [0]
    tolls = []
    for d, k, c in edges:
        n, rem = divmod(3**d * banks[-1] + c, 1 << k)
        require(rem == 0 and n > 0 and n % 2, 'partition_prices: rem == 0 and n > 0 and n % 2')
        if require_units:
            require(math.gcd(n * banks[-1] * c, 6) == 1, 'partition_prices: math.gcd(n * banks[-1] * c, 6) == 1')
        require(0 < c < 1 << k, 'partition_prices: 0 < c < 1 << k')
        require(c**1000 <= 1 << (951 * k), 'partition_prices: c ** 1000 <= 1 << 951 * k')
        tolls = [t * 3**d for t in tolls] + [(1 << clocks[-1]) * c]
        banks.append(n)
        clocks.append(clocks[-1] + k)
        ternary.append(ternary[-1] + d)
    first = 3**ternary[-1] * source
    total = (1 << clocks[-1]) * banks[-1]
    require(first + sum(tolls) == total, 'partition_prices: first + sum(tolls) == total')
    return dict(source=source, edges=edges, banks=banks, clocks=clocks,
                ternary=ternary, first=first, tolls=tolls, total=total)


def blocks_at_singletons(size, selected):
    groups = []
    start = 0
    for index in sorted(selected):
        if start < index:
            groups.append(list(range(start, index)))
        groups.append([index])
        start = index + 1
    if start < size:
        groups.append(list(range(start, size)))
    return groups


def block_toll(edges):
    clock = toll = 0
    for d, k, c in edges:
        toll = 3**d * toll + (1 << clock) * c
        clock += k
    return toll, clock


def check_selection(row, selected):
    edges = row['edges']
    size = len(edges)
    groups = blocks_at_singletons(size, selected)
    require(len(groups) <= 2 * len(selected) + 1, 'partition_prices: len(groups) <= 2 * len(selected) + 1')
    ys = [row['first']]
    coefficients = []
    upper = Fraction(1)
    merged_count = 0
    for group in groups:
        lo, hi = group[0], group[-1] + 1
        b, ktotal = block_toll(edges[lo:hi])
        y = sum(row['tolls'][t] for t in group)
        factor = (1 << row['clocks'][lo]) * 3**(row['ternary'][-1] - row['ternary'][hi])
        require(y == factor * b, 'partition_prices: y == factor * b')
        require(outside(y) == outside(b), 'partition_prices: outside(y) == outside(b)')
        ys.append(y)
        coefficients.append(outside(b))
        if lo in selected:
            require(len(group) == 1, 'partition_prices: len(group) == 1')
            upper *= edges[lo][2]
        else:
            merged_count += 1
            local_upper = Fraction(len(group) * (1 << ktotal))
            for d, k, _ in edges[lo:hi]:
                local_upper *= max(Fraction(1), Fraction(3**d, 1 << k))
            require(b <= local_upper, 'partition_prices: b <= local_upper')
            upper *= local_upper
    require(merged_count <= len(selected) + 1, 'partition_prices: merged_count <= len(selected) + 1')
    require(sum(ys) == row['total'], "partition_prices: sum(ys) == row['total']")
    require(math.prod(coefficients) <= upper, 'partition_prices: math.prod(coefficients) <= upper')
    content = math.gcd(*ys)
    require(content % 2 and row['source'] % outside(content) == 0, "partition_prices: content % 2 and row['source'] % outside(content) == 0")
    primitive_out = math.prod(outside(y // content) for y in ys)
    require(primitive_out == outside(row['source']) * math.prod(coefficients) // outside(content)**len(ys), "partition_prices: primitive_out == outside(row['source']) * math.prod(coefficients) // outside(content) ** len(ys)")
    primitive_height = log2(max(ys) // content)
    q = sum(k - log2(c) for _, k, c in edges)
    gs = [max(0.0, d * log2(3) - k) for d, k, _ in edges]
    weights = [k - log2(c) + g for (_, k, c), g in zip(edges, gs)]
    residual = sum(w for i, w in enumerate(weights) if i not in selected)
    return dict(edges=size, selected=sorted(selected), groups=len(groups),
                N=row['clocks'][-1], source_bits=row['source'].bit_length(),
                primitive_content_bits=content.bit_length(),
                primitive_out_log=log2(primitive_out), primitive_height=primitive_height,
                primitive_precision=row['clocks'][-1] - log2(primitive_out),
                total_deficit=q, residual_weight=residual,
                skeleton_bound=q - residual - merged_count * log2(max(1, size)) - log2(row['source']))


def check_span(row, groups):
    """Source stays a separate group; toll groups can interleave arbitrarily."""
    require(all(math.gcd(c, 6) == 1 for _, _, c in row['edges']), "partition_prices: all((math.gcd(c, 6) == 1 for _, _, c in row['edges']))")
    tolls = row['tolls']
    s = row['ternary'][-1]
    ps = [s - row['ternary'][i + 1] for i in range(len(tolls))]
    ys = [row['first']]
    spans = 0
    product_out = 1
    for group in groups:
        first, last = min(group), max(group)
        y = sum(tolls[t] for t in group)
        denominator = (1 << row['clocks'][first]) * 3**ps[last]
        b, rem = divmod(y, denominator)
        require(rem == 0 and math.gcd(b, 6) == 1, 'partition_prices: rem == 0 and math.gcd(b, 6) == 1')
        span = ps[first] - ps[last]
        require(b >= 3**span, 'partition_prices: b >= 3 ** span')
        require(outside(y) == b, 'partition_prices: outside(y) == b')
        spans += span
        product_out *= b
        ys.append(y)
    gaps = sorted((e[0] for e in row['edges'][1:]), reverse=True)
    covered = sum(gaps) - sum(gaps[:len(groups) - 1])
    require(spans >= covered, 'partition_prices: spans >= covered')
    content = math.gcd(*ys)
    require(row['source'] % outside(content) == 0, "partition_prices: row['source'] % outside(content) == 0")
    primitive_out = math.prod(outside(y // content) for y in ys)
    require(primitive_out * outside(row['source'])**len(groups) >= 3**covered, "partition_prices: primitive_out * outside(row['source']) ** len(groups) >= 3 ** covered")
    return row['clocks'][-1] - log2(primitive_out)


def actual_control(kind, size):
    depths = list(range(8, 9 + size)) if kind == 'regular' else [10 + 6*i for i in range(size + 1)]
    stretches = [[0]] * size if kind == 'regular' else [
        [0] + [1, 1, 0] * ((depths[i+1]-1)//3) for i in range(size)]
    word = word_from_blocks(depths, stretches + [[0]])
    x = realizer(word)
    source = (x + 1) >> depths[0]
    require((source << depths[0]) == x + 1 and source % 2, 'partition_prices: source << depths[0] == x + 1 and source % 2')
    edges = []
    for i, stretch in enumerate(stretches):
        o, c, g = stretch_map(stretch)
        require(2*g < 3*depths[i+1], 'partition_prices: 2 * g < 3 * depths[i + 1]')
        edges.append((depths[i] + o, g + depths[i+1], c))
    value = x
    for bit in word:
        require(value % 2 == bit, 'partition_prices: value % 2 == bit')
        value = (3*value + 1)//2 if bit else value//2
    row = replay(source, edges, require_units=False)
    for bank, n in zip(row['banks'], row['clocks']):
        require((bank << n) <= source * 3**(n + depths[0]), 'partition_prices: bank << n <= source * 3 ** (n + depths[0])')
    return row


def main():
    saved = json.loads(SLOW_PATH.read_text())
    es = [(e['D'], e['K'], int(e['C'])) for e in saved['sequence']]
    selections = []
    spans = []
    for size in (8, 16, 32, 64, 128, 256):
        row = replay(1, es[:size])
        weights = [k-log2(c)+max(0, d*log2(3)-k) for d,k,c in es[:size]]
        order = sorted(range(size), key=lambda i: weights[i], reverse=True)
        for count in (1, 2, 4):
            selections.append(dict(kind='fixed_source_floor', **check_selection(row, set(order[:count]))))
        if size == 8:
            for count in (1, 2, 3, 4):
                values = [check_span(row, groups) for groups in set_partitions(list(range(size)), count)]
                spans.append(dict(kind='fixed_source_floor', edges=size, groups=count,
                                  partitions=len(values), best_precision=max(values)))
    actual = []
    for kind in ('regular', 'burst'):
        for size in (8, 16, 32, 64):
            row = actual_control(kind, size)
            weights = [k-log2(c)+max(0, d*log2(3)-k) for d,k,c in row['edges']]
            order = sorted(range(size), key=lambda i: weights[i], reverse=True)
            actual.append(dict(kind=kind, **check_selection(row, set(order[:min(4, size)]))))
            if kind == 'regular' and size == 8:
                for count in (1, 2, 3, 4):
                    values = [check_span(row, groups) for groups in set_partitions(list(range(size)), count)]
                    spans.append(dict(kind=kind, edges=size, groups=count,
                                      partitions=len(values), best_precision=max(values)))
    seven = replay(1, [(3, 2, 1), (2, 7, 65)])
    seven_report = check_selection(seven, {0, 1})
    for count in (1, 2):
        for groups in set_partitions([0, 1], count):
            check_span(seven, groups)
    # Check the ordinary signed and multiplier-five cycles directly.
    for q, sign, cycle in ((3, -1, [5, 7, 10]), (5, 1, [1, 3, 8, 4, 2])):
        x = cycle[0]
        for expected in cycle:
            require(x == expected, 'partition_prices: x == expected')
            x = (q*x + sign)//2 if x % 2 else x//2
        require(x == cycle[0], 'partition_prices: x == cycle[0]')
    report = dict(skeleton_checks=selections, actual_word_checks=actual,
                  exhaustive_span_checks=spans, seed_seven=seven_report,
                  signed_and_multiplier_controls='passed')
    (OUT/'partition_results.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2), flush=True)


if __name__ == '__main__':
    main()
