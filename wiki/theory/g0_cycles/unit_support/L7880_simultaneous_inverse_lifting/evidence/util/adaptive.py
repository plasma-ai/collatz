"""Any-length true inverse moves in the conditional complete support graphs."""

from .guards import need
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1] / 'output'


def first_entry(es, original):
    entries = {v: [] for v in original}
    for u in es:
        if u in original:
            continue
        x, seen = (u, [])
        while x in es and x not in original and (x not in seen):
            seen.append(x)
            x = es[x][1]
        if x in original:
            entries[x].append(dict(ancestor=u, distance=len(seen), path=seen + [x]))
    return entries


def run():
    data = json.loads((ROOT / 'complete_graph.json').read_text())
    out = {}
    for name, d in data.items():
        f = d['fixture']
        if abs(f['c']) != 1:
            continue
        es = {n: (a, v) for n, a, v in d['rows'][str(f['c'])]}
        need(
            all((f['m'] * n + f['c'] == 2**a * v for n, (a, v) in es.items())),
            'exact obligation at source line 31',
        )
        original = set(f['states'])
        entries = first_entry(es, original)
        out[name] = dict(
            entries=entries, ancestor_count=sum((len(v) for v in entries.values()))
        )
        print(name, out[name])
    es = {n: (a, v) for n, a, v in data['P7']['rows']['1']}
    out['T1_in_P7'] = first_entry(es, {1})
    signed_cycle = [
        (5, -1, 1, 7),
        (7, 1, 1, 11),
        (11, 1, 1, 17),
        (17, 1, 2, 13),
        (13, 1, 3, 5),
    ]
    need(
        all((3 * u + c == 2**a * v for u, c, a, v in signed_cycle)),
        'exact obligation at source line 42',
    )
    need(
        [v for _, _, _, v in signed_cycle]
        == [u for u, _, _, _ in signed_cycle[1:] + signed_cycle[:1]],
        'exact obligation at source line 43',
    )
    out['mixed_sign_cycle_not_ordinary'] = signed_cycle
    (ROOT / 'adaptive.json').write_text(json.dumps(out, indent=2) + '\n')


if __name__ == '__main__':
    run()
