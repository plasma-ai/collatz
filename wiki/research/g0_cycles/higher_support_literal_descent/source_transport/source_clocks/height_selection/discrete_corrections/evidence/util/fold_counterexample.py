"""One primitive class can supply strict same-presented-count descent.

The full (15,24) slice is enumerated afresh. Repeated target words are retained
and counted at their actual primitive periods, as the descent rank requires.
"""

import json

from check_arithmetic import canonical, carry, cycle, need, primitive, words
from lattice_envelope import columns, normalize, primitive_root

from output_paths import OUTPUT_DIR as OUT


def main():
    source = (1, 1, 1, 1, 1, 2, 1, 2, 1, 2, 5, 1, 1, 1, 3)
    xs = cycle(source, 3, 13)
    need(all(x.denominator == 1 for x in xs), 'ordinary offset13 source')
    need(len(set(xs)) == 15 and max(xs) == 1853, 'primitive source rank')
    H = columns(source)
    selected = (0, 5, 10)
    h = normalize(tuple(min(H[j][i] for j in selected) for i in range(15)))
    v = tuple(source[i] + h[(i + 1) % 15] - h[i] for i in range(15))
    need(min(v) > 0 and sum(v) == 24, 'literal positive exponents')
    rootword = primitive_root(v)
    ys = cycle(rootword, 3, 13)
    need(
        len(rootword) == 5 and all(y.denominator == 1 for y in ys), 'integer five fold'
    )
    need((len(rootword), max(ys)) < (len(source), max(xs)), 'original rank')
    all_admitted = 0
    primitive_classes = set()
    primitive_targets = {}
    for w in words(15, 24):
        if carry(w) % 186793:
            continue
        all_admitted += 1
        r = primitive_root(w)
        primitive_targets.setdefault(len(r), set()).add(canonical(r))
        if primitive(w):
            primitive_classes.add(canonical(w))
    need(all_admitted == 50, 'all word count')
    need(primitive_classes == {canonical(source)}, 'one primitive full-length class')
    need(
        {k: len(vs) for k, vs in primitive_targets.items()} == {5: 7, 15: 1},
        'shorter target classes',
    )
    ans = {
        'source_word': source,
        'source_values': list(map(str, xs)),
        'D': 2428309,
        'full_native_modulus': 186793,
        'primitive_full_length_classes': len(primitive_classes),
        'all_admitted_words': all_admitted,
        'target_classes_by_primitive_period': {
            k: len(vs) for k, vs in primitive_targets.items()
        },
        'selected_rotations': selected,
        'height': h,
        'target_word': rootword,
        'presented_word': v,
        'target_values': list(map(str, ys)),
        'source_rank': [15, str(max(xs))],
        'target_rank': [5, str(max(ys))],
    }
    (OUT / 'fold_counterexample.json').write_text(json.dumps(ans, indent=2) + '\n')
    print(json.dumps(ans, indent=2))


if __name__ == '__main__':
    main()
