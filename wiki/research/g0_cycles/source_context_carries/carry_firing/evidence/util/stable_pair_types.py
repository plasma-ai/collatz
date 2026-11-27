"""Test unbounded affine one/two-script repairs using power-of-two APs."""
from itertools import combinations
from pathlib import Path
import json

from locations import ASSETS, OUTPUT as HERE
def rank(vectors):
    nonzero = [v for v in vectors if any(v)]
    if not nonzero:
        return 0
    a,b = nonzero[0]
    return 2 if any(a*d != b*c for c,d in nonzero[1:]) else 1


def geometry(types):
    diffs, aps = set(), set()
    for points in types:
        if not points:
            continue
        origin = next(iter(points))
        diffs.update((p[0]-origin[0], p[1]-origin[1]) for p in points)
        for p,q in combinations(points, 2):
            if ((p[0]+q[0])%2 == 0 and (p[1]+q[1])%2 == 0 and
                    ((p[0]+q[0])//2, (p[1]+q[1])//2) in points):
                aps.add((p[0]-q[0], p[1]-q[1]))
    return rank(diffs), rank(aps), sorted(aps)


def main():
    rows = json.loads((HERE/'stable_carries.json').read_text())
    output = []
    for row in rows:
        if row.get('skipped'):
            continue
        word = row['word']
        if len(word)>400:
            continue
        fixed = row['fixed']
        allpairs, excluded, survivors = 0, 0, []
        single_excluded = 0
        cache = {}
        for i, p in enumerate(fixed):
            for j in range(i, len(fixed)):
                q = fixed[j]
                types = tuple(tuple(sorted({(p['charges'][k], q['charges'][k])
                                for k,e in enumerate(word) if e == label}))
                              for label in (1,2))
                if types not in cache:
                    cache[types] = geometry(tuple(set(t) for t in types))
                dim, apdim, _ = cache[types]
                allpairs += 1
                if dim == apdim:
                    excluded += 1
                    if i==j:
                        single_excluded += 1
                else:
                    survivors.append({'starts':[p['start'],q['start']],
                                      'types':types,'variation_rank':dim,
                                      'AP_rank':apdim})
        record = {'name':row['name'],'K':row['K'], 'stable_states':len(fixed),
                  'single_affine_ruled_out': single_excluded,
                  'pairs_with_replacement':allpairs,'AP_ruled_out':excluded,
                  'surviving_pairs':survivors,'distinct_type_clouds':len(cache)}
        output.append(record)
        print(json.dumps({k:v for k,v in record.items() if k!='surviving_pairs'}),flush=True)
    (HERE/'stable_pair_types.json').write_text(json.dumps(output,indent=2)+'\n')


if __name__ == '__main__':
    main()
