"""First tests of offset-uniform, clock-preserving minimum descent.

Every potential smaller minimum is actually followed until it descends,
returns to its start, or repeats another state. A computational cutoff is
reported as unresolved and prevents certification above that start.
No gcd/primitivity filter is used. Equal clock ratios are compared exactly,
including cycles whose length is a multiple of the source primitive length.
"""

from storage import output_path
import argparse
from fractions import Fraction as Q
from pathlib import Path
import json
import sys
from finite_cover import valuation2


def census(d, bound, steps=10000, ceiling=10**20):
    cycles = []
    unresolved = []
    maxsteps = 0
    for x0 in range(1, bound + 1, 2):
        x = x0
        seen = {x0}
        word = []
        states = []
        for _ in range(steps):
            states.append(x)
            y = 3 * x + d
            e = valuation2(y)
            x = y // 2**e
            word.append(e)
            if x == x0:
                cycles.append(
                    dict(
                        minimum=x0,
                        word=word,
                        states=states,
                        n=len(word),
                        A=sum(word),
                        ratio=str(Q(sum(word), len(word))),
                        normalized=str(Q(x0, d)),
                    )
                )
                break
            if x < x0 or x in seen:
                break
            if x > ceiling:
                unresolved.append(x0)
                break
            seen.add(x)
        else:
            unresolved.append(x0)
        maxsteps = max(maxsteps, len(word))
    minimal = []
    ratios = set()
    for cyc in cycles:
        ratio = cyc['ratio']
        if ratio in ratios:
            continue
        ratios.add(ratio)
        if not unresolved or min(unresolved) > cyc['minimum']:
            minimal.append(cyc)
    return dict(
        offset=d,
        bound=bound,
        cycles=cycles,
        certified_clock_minima=minimal,
        unresolved=unresolved,
        max_steps=maxsteps,
    )


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--offsets', default='5,7,13,17,53')
    p.add_argument('--bound', type=int, default=10000)
    p.add_argument('--output')
    a = p.parse_args()
    rows = []
    for d in map(int, a.offsets.split(',')):
        row = census(d, a.bound)
        rows.append(row)
        print(
            'offset',
            d,
            'cycles',
            len(row['cycles']),
            'unresolved',
            len(row['unresolved']),
            'max_steps',
            row['max_steps'],
            flush=True,
        )
        for c in row['certified_clock_minima']:
            if Q(c['normalized']) > 3:
                print(
                    'clock-minimum',
                    d,
                    c['minimum'],
                    c['ratio'],
                    c['normalized'],
                    c['word'],
                    flush=True,
                )
    if a.output:
        Path(a.output).write_text(json.dumps(rows, indent=2) + '\n')
