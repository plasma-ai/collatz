"""Search all smaller native starts, counting unresolved trajectories explicitly."""

from storage import output_path
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import sys
import time


def step(y, d):
    t = 3 * y + d
    e = (t & -t).bit_length() - 1
    if not e >= 1:
        raise RuntimeError('Failed obligation: e >= 1')
    return (t >> e, e)


def main():
    d = int(sys.argv[1])
    bound = int(sys.argv[2]) if len(sys.argv) > 2 else 187 * d // 5
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 200000
    classified = {}
    cycles = {}
    unresolved = []
    max_length = 0
    begin = time.monotonic()
    for y0 in range(1, bound + 1, 2):
        if y0 in classified:
            continue
        path, positions, exponents = ([], {}, [])
        y = y0
        while y not in classified and y not in positions and (len(path) < limit):
            positions[y] = len(path)
            path.append(y)
            y, e = step(y, d)
            exponents.append(e)
        max_length = max(max_length, len(path))
        if y in classified:
            label = classified[y]
        elif y in positions:
            start = positions[y]
            cs, ws = (path[start:], exponents[start:])
            ix = min(range(len(cs)), key=lambda i: cs[i])
            cs, ws = (cs[ix:] + cs[:ix], ws[ix:] + ws[:ix])
            label = cs[0]
            cycles[label] = dict(
                minimum=label,
                denominator=F(label, d).denominator,
                N=len(ws),
                A=sum(ws),
                word=ws,
                maximum=max(cs),
            )
        else:
            unresolved.append(y0)
            continue
        for z in path:
            classified[z] = label
        if y0 % 10001 == 0:
            print(
                'progress',
                d,
                y0,
                'states',
                len(classified),
                'seconds',
                round(time.monotonic() - begin, 2),
                flush=True,
            )
    hit = [
        c
        for c in cycles.values()
        if c['minimum'] <= bound and 17 * c['A'] == 27 * c['N']
    ]
    report = dict(
        d=d,
        bound=bound,
        all_starts_resolved=not unresolved,
        unresolved=unresolved,
        cycles=len(cycles),
        classified_states=len(classified),
        max_new_path=max_length,
        seconds=time.monotonic() - begin,
        same_ratio=sorted(hit, key=lambda c: c['minimum']),
        all_cycles=sorted(cycles.values(), key=lambda c: c['minimum']),
    )
    out = output_path(f'power_{d}.json')
    out.write_text(json.dumps(report, indent=2) + '\n')
    if not not unresolved:
        raise RuntimeError((d, 'unresolved starts', unresolved))
    if d in (3125, 15625) and bound == 187 * d // 5:
        if not (len(hit) == 1 and F(hit[0]['minimum'], d) == F(187, 5)):
            raise RuntimeError(
                "Failed obligation: len(hit) == 1 and F(hit[0]['minimum'], d) == F(187, 5)"
            )
    if d == 125 and bound == 47:
        h = [
            c
            for c in cycles.values()
            if c['minimum'] <= 47 and 19 * c['A'] == 33 * c['N']
        ]
        if not (len(h) == 1 and h[0]['minimum'] == 47):
            raise RuntimeError(
                "Failed obligation: len(h) == 1 and h[0]['minimum'] == 47"
            )
    if d in (78125, 390625) and bound == 899 * d // 125:
        h = [
            c
            for c in cycles.values()
            if c['minimum'] <= bound and 37 * c['A'] == 59 * c['N']
        ]
        if not (len(h) == 1 and F(h[0]['minimum'], d) == F(899, 125)):
            raise RuntimeError(
                "Failed obligation: len(h) == 1 and F(h[0]['minimum'], d) == F(899, 125)"
            )
    print(
        json.dumps({k: v for k, v in report.items() if k != 'all_cycles'}, indent=2),
        flush=True,
    )


if __name__ == '__main__':
    main()
