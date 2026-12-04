"""All signed cross-family terms of two complete canonical band partitions.

The C++ generator gives literal edge counts, not sampled word multiplicities.
This checker combines both terminal depths and all current states BEFORE
taking a positive part. It keeps one common q for the whole sum.
"""

from collections import defaultdict
import json

from locations import OUTPUT as HERE


def need(ok, message):
    if not ok:
        raise RuntimeError(message)


def load(b):
    row = json.loads((HERE / f'aggregate_{b}.json').read_text())
    families = defaultdict(lambda: [0] * 4)
    by_state = defaultdict(lambda: [0] * 4)
    for f, p, r, counts in row['cells']:
        ft = row['future_families'][f]['tag']
        pt = row['past_families'][p]['tag']
        key = tuple(ft[:2] + pt)
        for h, c in enumerate(counts):
            families[key][h] += c
            by_state[r][h] += c
    need(
        [sum(v[h] for v in families.values()) for h in range(4)] == row['edges'],
        'all state and history cells sum to the complete count',
    )
    need(
        sum(sum(f['sizes']) for f in row['future_families']) == row['future_size'],
        'future partition cardinality',
    )
    need(
        sum(sum(p['sizes']) for p in row['past_families']) == row['past_size'],
        'past partition cardinality',
    )
    need(
        row['past_raw'] - row['past_terminal_twins'] == row['past_size'],
        'exact terminal twin subtraction',
    )
    return row, dict(families), dict(by_state)


def signed_table(left, right):
    positives = [0] * 3
    negatives = [0] * 3
    positive_cells = [0] * 3
    worst = [None] * 3
    both = []
    incompatible = [None, None]
    for lk, lv in left.items():
        for rk, rv in right.items():
            base = 2 * lv[0] * rv[0]
            ds = [2 * 3**h * lv[h] * rv[h] - base for h in range(1, 4)]
            for h, d in enumerate(ds):
                if d > 0:
                    positives[h] += d
                    positive_cells[h] += 1
                    if worst[h] is None or d > worst[h]['defect']:
                        worst[h] = dict(
                            left=lk, right=rk, left_counts=lv, right_counts=rv, defect=d
                        )
                else:
                    negatives[h] += d
            if ds[1] > 0 and ds[2] > 0:
                both.append((min(ds[1:]), lk, rk, lv, rv, ds))
            if ds[1] > 0 >= ds[2] and incompatible[0] is None:
                incompatible[0] = (lk, rk, lv, rv, ds)
            if ds[2] > 0 >= ds[1] and incompatible[1] is None:
                incompatible[1] = (lk, rk, lv, rv, ds)
    both.sort(reverse=True)
    return dict(
        positive_mass=positives,
        negative_mass=negatives,
        total=[a + b for a, b in zip(positives, negatives)],
        positive_cells=positive_cells,
        worst=worst,
        both_fail_count=len(both),
        both_fail_examples=both[:3],
        incompatible_examples=incompatible,
    )


rows = [load(b) for b in (60, 91)]
left, right = rows[0][0], rows[1][0]
pair = [2 * a * b for a, b in zip(left['edges'], right['edges'])]
expected = [3**h * pair[h] - pair[0] for h in range(1, 4)]
table = signed_table(rows[0][1], rows[1][1])
need(table['total'] == expected, 'every cross-family signed contribution retained')
need(
    expected == [-5809270512954, -8315289991326, -9064349394546], 'complete band defect'
)
need(left['native']['all'] == [16, 16, 16, 6], 'native band 60')
need(right['native']['all'] == [441556, 158773, 38705, 15471], 'native band 91')
native_defects = {}
for mode in (
    'all',
    'fixed_current',
    'terminal_two_all',
    'terminal_two_fixed',
    'canonical_only',
):
    pair0 = [2 * a * b for a, b in zip(left['native'][mode], right['native'][mode])]
    native_defects[mode] = [3**h * pair0[h] - pair0[0] for h in range(1, 4)]
need(native_defects['all'] == [1112416, -2982752, -9117188], 'native restored states')
need(
    native_defects['fixed_current'] == [1360480, 2102560, 293740],
    'frozen current failures',
)
out = dict(
    scope='Complete original bands 60 and 91, parent ell=6; canonical past ownership; no orbit sampling.',
    sizes=[
        {
            k: r[0][k]
            for k in (
                'b',
                'future_size',
                'past_size',
                'past_raw',
                'past_terminal_twins',
            )
        }
        for r in rows
    ],
    family_counts=[len(r[1]) for r in rows],
    edges=[r[0]['edges'] for r in rows],
    pair=pair,
    signed_cross_family=table,
    native_defects=native_defects,
    current_state_counts=[r[2] for r in rows],
    standing='Exact finite evidence only; no uniform block estimate, P5 exclusion, or H2 bridge.',
)
(HERE / 'partition_result.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out, indent=2))
