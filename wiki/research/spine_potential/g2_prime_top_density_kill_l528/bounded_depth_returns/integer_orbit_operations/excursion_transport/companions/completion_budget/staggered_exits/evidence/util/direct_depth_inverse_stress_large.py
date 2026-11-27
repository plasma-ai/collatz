"""Stress the local selector using exact high-D inverse excursions."""
from pathlib import Path
import json
from direct_depth_local_test import envelope, one, step, dep, need, cache

HERE = Path(__file__).resolve().parent.parent/"output"


def main():
    roots = []
    for q in json.loads((HERE.parent/"assets/large_parameters.json").read_text()):
        r = 64*q-1
        if envelope(r) == 18 and envelope(step(r)) == 15:
            roots.append(r)
    stack = [(r, 18, 0, r) for r in roots]
    seen = set()
    eligible = []
    failures = []
    maximum = (0, None)
    max_depth = 0
    truncations = 0
    while stack:
        y, D, t, root = stack.pop()
        if y in seen:
            continue
        seen.add(y)
        max_depth = max(max_depth, t)
        if y % 34 == 16:
            x = 32*((y+1)//17)-1
            if envelope(x) == 15:
                row = one(x, y)
                row['inverse_root'] = str(root)
                row['inverse_length'] = t
                if row['first'] is None:
                    failures.append(row)
                    print('FAIL', json.dumps(row), flush=True)
                elif len(eligible) < 12:
                    eligible.append(row)
                if y.bit_length() > maximum[0]:
                    maximum = (y.bit_length(), row)
        if t >= 128:
            truncations += 1
            continue
        for m in ([2*y, (2*y-1)//3] if y % 3 == 2 else [2*y]):
            DD = max(3*dep(m), D-2)
            need(step(m) == y, 'literal inverse')
            if DD > 15:
                need(envelope(m) == DD, 'inverse depth recurrence')
                stack.append((m, DD, t+1, root))
        need(len(seen) < 1000000, 'explicit inverse census cap')
    report = dict(roots=len(roots), visited=len(seen), max_inverse_depth=max_depth,
                  truncated_at_128=truncations, failures=failures,
                  first_samples=eligible, largest=maximum)
    (HERE/'direct_depth_inverse_stress_large.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k: report[k] for k in ('roots','visited','max_inverse_depth',
                                           'truncated_at_128')}, indent=2))
    print('failure_count', len(failures))
    print('largest', json.dumps(maximum))


if __name__ == '__main__':
    main()
