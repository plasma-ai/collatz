"""First tests of successive balanced-source-block exchanges.

Intermediate parity diagrams may be rational. Only the final simultaneous
edit must be a literal integer cycle at the unchanged offset and full cap.
The target is supplied in this finite repair test, never inferred to exist.
"""

from __future__ import annotations

from math import gcd

from util.arithmetic import require
from util.global_seams import get_cycle, report
from util.seam_words import cycles, trace
from util.source_blocks import affine, canon, moment, swaps


def neighbors(original, allow_empty=False):
    p = len(original)
    out = {}
    for cut in range(p):
        word = original[cut:] + original[:cut]
        for arcs, edited in swaps(word, allow_empty=allow_empty):
            cw = canon(edited)
            if cw != original and cw not in out:
                out[cw] = {'cut': cut, 'arcs': arcs}
    return out


def execute(word, operation):
    cut = operation['cut']
    z = word[cut:] + word[:cut]
    i, j, u, v = operation['arcs']
    require(
        2 * sum(z[i:j]) == j - i and 2 * sum(z[u:v]) == v - u,
        'each exchanged actual word block is balanced',
    )
    return canon(z[:i] + z[u:v] + z[j:u] + z[i:j] + z[v:])


def check():
    source = get_cycle(131, 13)
    target = get_cycle(211, 13) * 3
    w = canon(tuple(n % 2 for n in source))
    v = canon(tuple(n % 2 for n in target))
    ns, nt = neighbors(w), neighbors(v)
    require(v not in ns, 'complete one-block-exchange exclusion')
    common = set(ns) & set(nt)
    report(
        'layer_frontiers',
        {
            'source_neighbors': len(ns),
            'target_neighbors': len(nt),
            'two_layer_intersections': len(common),
        },
    )
    middle = None
    if common:
        middle = min(common)
        back = neighbors(middle)
        route = [(w, None), (middle, ns[middle]), (v, back[v])]
    else:
        route = None
        scanned = 0
        for z, first in ns.items():
            nz = neighbors(z)
            common = set(nz) & set(nt)
            scanned += 1
            if common:
                middle = min(common)
                back = neighbors(middle)
                route = [(w, None), (z, first), (middle, nz[middle]), (v, back[v])]
                break
        report(
            'three_layer_first_test',
            {'source_neighbors_scanned': scanned, 'found': route is not None},
        )
    if route is None:
        return
    states = []
    previous_max = None
    for j, (word, operation) in enumerate(route):
        if j:
            require(
                execute(route[j - 1][0], operation) == word, 'retained edit certificate'
            )
        rational = trace(word, s=13)
        a, b, q = affine(word)
        conductor = abs(q - a) // gcd(abs(q - a), abs(b))
        if j:
            require(
                previous_max is not None and max(rational) < previous_max,
                'every retained layer lowers full rational height',
            )
        previous_max = max(rational)
        states.append(
            {
                'word': ''.join(map(str, word)),
                'operation': operation,
                'first': str(rational[0]),
                'denominator': rational[0].denominator,
                'maximum': str(max(rational)),
                'unit_conductor': conductor,
            }
        )
    final = trace(route[-1][0], s=13)
    require(
        all(n.denominator == 1 for n in final), 'unchanged offset integer final output'
    )
    require(
        min(final) > 0 and max(final) < max(source), 'every final phase has strict cap'
    )
    require(
        states[0]['unit_conductor'] == states[-1]['unit_conductor'] == 13,
        'final source-to-output integrality transfer holds for every source offset',
    )
    report(
        'source_derived_layers_repair',
        {
            's': 13,
            'source_seed': 131,
            'target_seed': 211,
            'source_max': max(source),
            'output_max': int(max(final)),
            'layers': len(route) - 1,
            'states': states,
        },
    )


def source_only_two_layers():
    source = get_cycle(131, 13)
    w = canon(tuple(n % 2 for n in source))
    ns = neighbors(w)
    seen = set(ns) | {w}
    hits = {}
    for v in ns:
        a, b, q = affine(v)
        if (13 * b) % (q - a) == 0:
            out = trace(v, s=13)
            require(
                not (min(out) > 0 and max(out) < max(source)),
                'every complete first-layer word fails strict integer descent',
            )
    for z, first in ns.items():
        for v, second in neighbors(z).items():
            if v in seen:
                continue
            seen.add(v)
            a, b, q = affine(v)
            if (13 * b) % (q - a):
                continue
            out = trace(v, s=13)
            if min(out) > 0 and max(out) < max(source):
                require(
                    execute(w, first) == z and execute(z, second) == v,
                    'target-free simultaneous edit certificate',
                )
                hits[v] = {
                    'intermediate': ''.join(map(str, z)),
                    'word': ''.join(map(str, v)),
                    'operations': [first, second],
                    'denominator_between': trace(z, s=13)[0].denominator,
                    'output_min': int(min(out)),
                    'output_max': int(max(out)),
                }
    report(
        'source_only_two_layer_census',
        {
            'source': 131,
            'offset': 13,
            'distinct_words_through_two_layers': len(seen),
            'integer_strict_descents': len(hits),
            'examples': sorted(hits.values(), key=lambda h: h['output_max']),
        },
    )
    require(not hits, 'complete two-layer class has no strict integer descent')


def bounded_type_tests():
    for s, seed in ((13, 131), (119, 125)):
        source = get_cycle(seed, s)
        p, k = len(source), sum(x % 2 for x in source)
        lower = cycles(max(source) - 1, s=s)
        records = [
            {'min': min(c), 'max': max(c), 'p': len(c), 'k': sum(x % 2 for x in c)}
            for c in lower
        ]
        same = [c for c in lower if p * sum(x % 2 for x in c) == k * len(c)]
        if s == 13:
            require(
                sorted(min(c) for c in same) == [211, 227, 251, 259, 283, 287, 319],
                'complete bounded same-type positive-excess cycle list',
            )
            w = tuple(x % 2 for x in source)
            require(moment(w) % 3 == 1, 'source moment is nonzero')
            for c in same:
                v = tuple(x % 2 for x in c) * 3
                require(
                    (len(v), sum(v), moment(v) % 3) == (24, 15, 0),
                    'every smaller same-type cycle misses source moment fiber',
                )
        else:
            require(not same, 'no bounded integer cycle at source odd density')
            require(
                [min(c) for c in lower if 2 * sum(x % 2 for x in c) > len(c)] == [161],
                'sole bounded positive-excess cycle has different type',
            )
        report(
            'complete_bounded_cycle_type_test',
            {
                's': s,
                'seed': seed,
                'source_type': [p, k],
                'cap': max(source),
                'cycles': records,
            },
        )


def relocation_repair():
    source = get_cycle(131, 13)
    w = canon(tuple(n % 2 for n in source))
    ns = neighbors(w, allow_empty=True)

    def strict(v):
        a, b, q = affine(v)
        if (13 * b) % (q - a):
            return None
        out = trace(v, s=13)
        return out if min(out) > 0 and max(out) < max(source) else None

    first_hits = []
    for v, op in ns.items():
        out = strict(v)
        if out:
            require(execute(w, op) == v, 'one generalized exchange certificate')
            first_hits.append(
                {
                    'word': ''.join(map(str, v)),
                    'operation': op,
                    'output_min': int(min(out)),
                    'output_max': int(max(out)),
                }
            )
    report(
        'empty_block_one_layer_test',
        {
            'neighbors': len(ns),
            'descents': len(first_hits),
            'examples': sorted(first_hits, key=lambda h: h['output_max']),
        },
    )
    if first_hits:
        return
    seen = set(ns) | {w}
    scanned = 0
    for z, first in ns.items():
        scanned += 1
        for v, second in neighbors(z, allow_empty=True).items():
            if v in seen:
                continue
            seen.add(v)
            out = strict(v)
            if out:
                require(
                    execute(w, first) == z and execute(z, second) == v,
                    'two generalized exchange certificate',
                )
                middle = trace(z, s=13)
                aa, bb, qq = affine(v)
                require(
                    (qq - aa) // gcd(qq - aa, bb) == 13,
                    'relocation restores original conductor',
                )
                report(
                    'empty_block_two_layer_repair',
                    {
                        'scanned': scanned,
                        'distinct_words_seen': len(seen),
                        'intermediate': ''.join(map(str, z)),
                        'word': ''.join(map(str, v)),
                        'operations': [first, second],
                        'intermediate_denominator': middle[0].denominator,
                        'intermediate_first': str(middle[0]),
                        'intermediate_max': str(max(middle)),
                        'output_first': int(out[0]),
                        'output_min': int(min(out)),
                        'output_max': int(max(out)),
                        'output_unit_conductor': 13,
                    },
                )
                return
    report(
        'empty_block_complete_two_layer_failure',
        {'scanned': scanned, 'distinct_words_seen': len(seen)},
    )


def run_checks():
    check()
    source_only_two_layers()
    bounded_type_tests()
    relocation_repair()
