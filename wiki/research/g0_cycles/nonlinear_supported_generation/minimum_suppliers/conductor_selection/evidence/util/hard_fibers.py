"""Search large-cancellation binary sources, then certify their whole fibers.

Every target at clock (N,A) with denominator dividing d is a native-d cycle
whose primitive clock repeats to (N,A). Checking all smaller odd minima for
at most N steps is complete and never needs an orbit-convergence assumption.
"""

from storage import output_path
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
import sys
import time


def necklaces(n):
    """Primitive lexicographic binary necklaces, standard prefix recursion."""
    a = [0] * (n + 1)

    def gen(t, p):
        if t > n:
            if p == n:
                yield tuple((x + 1 for x in a[1:]))
            return
        a[t] = a[t - p]
        yield from gen(t + 1, p)
        if a[t - p] == 0:
            a[t] = 1
            yield from gen(t + 1, t)

    yield from gen(1, 1)


def carry(w):
    c = s = 0
    for a in w:
        c = 3 * c + 2**s
        s += a
    return c


def minimum_source(w):
    n, A = (len(w), sum(w))
    D = 2**A - 3**n
    c = carry(w)
    values = []
    for a in w:
        values.append(c)
        if not (3 * c + D) % 2**a == 0:
            raise RuntimeError('Failed obligation: (3 * c + D) % 2 ** a == 0')
        c = (3 * c + D) // 2**a
    if not c == values[0]:
        raise RuntimeError('Failed obligation: c == values[0]')
    j = values.index(min(values))
    w = w[j:] + w[:j]
    C = values[j]
    G = gcd(C, D)
    return dict(N=n, A=A, D=D, C=C, G=G, Y=C // G, d=D // G, word=w)


def targets(n, A, d, ceiling):
    """All native-d primitive cycle minima < ceiling repeating to (n,A)."""
    found = []
    for z in range(1, ceiling, 2):
        y = z
        total = 0
        w = []
        for j in range(1, n + 1):
            t = 3 * y + d
            a = (t & -t).bit_length() - 1
            if not a >= 1:
                raise RuntimeError('Failed obligation: a >= 1')
            y = t >> a
            total += a
            w.append(a)
            if y < z or total > A - (n - j):
                break
            if y == z:
                if n % j == 0 and total * (n // j) == A:
                    found.append(
                        dict(
                            Y=z,
                            primitive_N=j,
                            primitive_A=total,
                            word=w.copy(),
                            repeats=n // j,
                        )
                    )
                break
    return found


def main():
    high = int(sys.argv[1]) if len(sys.argv) > 1 else 24
    ceiling = int(sys.argv[2]) if len(sys.argv) > 2 else 100000
    min_g = int(sys.argv[3]) if len(sys.argv) > 3 else 1000
    begin = time.monotonic()
    candidates = []
    counts = []
    for n in range(2, high + 1):
        positive = 0
        for w in necklaces(n):
            A = sum(w)
            if 2**A <= 3**n:
                continue
            positive += 1
            C = carry(w)
            D = 2**A - 3**n
            G = gcd(C, D)
            if G < min_g:
                continue
            source = minimum_source(w)
            if source['Y'] <= ceiling:
                candidates.append(source)
        counts.append(dict(N=n, positive=positive))
        print(
            'generation',
            n,
            positive,
            'candidates',
            len(candidates),
            'seconds',
            round(time.monotonic() - begin, 3),
            flush=True,
        )
    candidates.sort(key=lambda s: (-s['G'], s['d'], s['Y']))
    for source in candidates:
        source['targets'] = targets(source['N'], source['A'], source['d'], source['Y'])
        source['BC_counterexample'] = not source['targets']
        print(
            'fiber',
            {k: source[k] for k in ('N', 'A', 'G', 'Y', 'd')},
            'targets',
            len(source['targets']),
            flush=True,
        )
    result = dict(
        high=high,
        numerator_ceiling=ceiling,
        min_G=min_g,
        counts=counts,
        candidates=candidates,
        counterexamples=[s for s in candidates if s['BC_counterexample']],
        seconds=time.monotonic() - begin,
    )
    output_path(f'hard_fibers_{high}_{ceiling}_{min_g}.json').write_text(
        json.dumps(result, indent=2) + '\n'
    )
    print(
        'TOTAL',
        len(candidates),
        'counterexamples',
        len(result['counterexamples']),
        'seconds',
        round(result['seconds'], 3),
        flush=True,
    )


if __name__ == '__main__':
    main()
