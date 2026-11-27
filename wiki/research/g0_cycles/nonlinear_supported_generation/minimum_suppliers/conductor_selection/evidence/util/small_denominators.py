"""Opposite-axis test: native denominators bounded, binary periods unbounded.

Every smaller-state or exponent>=3 exit rules that starting value out as a
binary cycle minimum. Length-cap exits are reported and never discarded.
"""

from storage import output_path
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
import sys
import time
from hard_fibers import minimum_source, targets


def main():
    high = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    height = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    limit = 1000
    begin = time.monotonic()
    candidates = []
    unresolved = []
    tested = 0
    max_length = 0
    for d in range(5, high + 1, 2):
        if d % 3 == 0:
            continue
        for z in range(d + 2, height * d + 1, 2):
            if gcd(z, d) > 1:
                continue
            tested += 1
            y = z
            w = []
            for j in range(1, limit + 1):
                t = 3 * y + d
                a = (t & -t).bit_length() - 1
                if not a >= 1:
                    raise RuntimeError('Failed obligation: a >= 1')
                if a > 2:
                    break
                y = t >> a
                w.append(a)
                if y < z:
                    break
                if y == z:
                    source = minimum_source(tuple(w))
                    if not (source['Y'] == z and source['d'] == d):
                        raise RuntimeError(
                            "Failed obligation: source['Y'] == z and source['d'] == d"
                        )
                    candidates.append(source)
                    break
            else:
                unresolved.append([d, z])
            max_length = max(max_length, j)
        if d % 100 == 1:
            print(
                'progress',
                d,
                'sources',
                len(candidates),
                'seconds',
                round(time.monotonic() - begin, 3),
                flush=True,
            )
    for s in candidates:
        s['targets'] = targets(s['N'], s['A'], s['d'], s['Y'])
        s['BC_counterexample'] = not s['targets']
    result = dict(
        denominator_lower_bound=5,
        denominator_bound=high,
        minimum_height_bound=height,
        step_limit=limit,
        unresolved=unresolved,
        max_length=max_length,
        starts=tested,
        sources=candidates,
        counterexamples=[s for s in candidates if s['BC_counterexample']],
        seconds=time.monotonic() - begin,
    )
    output_path(f'small_denominators_{high}_{height}.json').write_text(
        json.dumps(result, indent=2) + '\n'
    )
    print(
        'TOTAL',
        tested,
        'sources',
        len(candidates),
        'max_N',
        max((s['N'] for s in candidates), default=0),
        'counterexamples',
        len(result['counterexamples']),
        'unresolved',
        len(unresolved),
        'seconds',
        round(result['seconds'], 3),
        flush=True,
    )
    if not not unresolved:
        raise RuntimeError('The declared binary-source search has unresolved starts.')


if __name__ == '__main__':
    main()
