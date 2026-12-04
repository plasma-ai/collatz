"""First tests for adjacent-gap descent and spatial carry coherence."""

from __future__ import annotations

from itertools import product

from util.native import require


def b(x):
    return (4 * x + 1) // 3


def delta(x):
    return (0, -1, 1)[x % 3]


def gap_step(d, e):
    if e == 'A':
        return set() if d % 3 else {2 * d // 3}
    return {4 * d // 3, (4 * d + 2) // 3}


def run():
    words = 0
    edges = 0
    for n in range(1, 13):
        for word in product('AB', repeat=n):
            if any(word[i : i + 2] == ('A', 'A') for i in range(n - 1)):
                continue
            driver = word + ('B',)
            values = [3 if e == 'A' else 2 for e in driver]
            for i, e in enumerate(word):
                require(
                    values[i + 1] in gap_step(values[i], e),
                    'values[i + 1] in gap_step(values[i], e)',
                )
                edges += 1
            words += 1
    require(b(4) - b(2) == 2, 'b(4) - b(2) == 2')
    pair_cases = 0
    for x in range(1, 101):
        for d in range(1, 51):
            out = b(x + d) - b(x)
            require(out in gap_step(d, 'B'), "out in gap_step(d, 'B')")
            require(
                3 * out - 4 * d == delta(x + d) - delta(x),
                '3 * out - 4 * d == delta(x + d) - delta(x)',
            )
            pair_cases += 1
    block_cases = 0
    for start in range(9):
        ds = [b(start + 2 * (i + 1)) - b(start + 2 * i) for i in range(3)]
        require(sorted(ds) == [2, 3, 3], 'sorted(ds) == [2, 3, 3]')
        require(ds != [3, 3, 3], 'ds != [3, 3, 3]')
        block_cases += 1
    overlap_cases = 0
    for start in range(3):
        for gaps in product((2, 4), repeat=3):
            x = start
            outputs = []
            for d in gaps:
                outputs.append(b(x + d) - b(x))
                x += d
            require(
                not all(d in (3, 6) for d in outputs),
                'not all((d in (3, 6) for d in outputs))',
            )
            overlap_cases += 1
    spatial_cases = 0
    for gaps in product(range(1, 5), repeat=5):
        x = 2
        total = 0
        for d in gaps:
            total += 3 * (b(x + d) - b(x)) - 4 * d
            x += d
        require(
            total == delta(x) - delta(2) and abs(total) <= 2,
            'total == delta(x) - delta(2) and abs(total) <= 2',
        )
        spatial_cases += 1
    report = dict(
        no_AA_words=words,
        relaxed_edges=edges,
        bounded_survivor_values=[2, 3],
        native_pair_cases=pair_cases,
        consecutive_gap2_blocks=block_cases,
        spatial_blocks=spatial_cases,
        three_gap_overlap_cases=overlap_cases,
        native_B_gap2_self_loop=dict(lower=2, upper=4, lower_image=3, upper_image=5),
        scope='the unlabelled adjacent-gap relaxation has bounded infinite critical paths; spatial carry coherence is retained separately',
    )
    return report
