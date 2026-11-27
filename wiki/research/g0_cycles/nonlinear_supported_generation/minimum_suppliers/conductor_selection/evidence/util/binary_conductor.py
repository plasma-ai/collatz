"""First test of the binary-to-nonbinary same-clock carry replacement."""

from storage import output_path
from itertools import combinations
from math import gcd
from fractions import Fraction as F
from pathlib import Path
import json
import sys


def carry(w):
    c = s = 0
    for a in w:
        c = 3 * c + 2**s
        s += a
    return c


def primitive(w):
    n = len(w)
    return not any((n % k == 0 and w == w[:k] * (n // k) for k in range(1, n)))


def source_words(n, A):
    ans = []
    for twos in combinations(range(n), A - n):
        w = tuple((2 if i in twos else 1 for i in range(n)))
        if not primitive(w):
            continue
        cs = [carry(w[i:] + w[:i]) for i in range(n)]
        if cs[0] != min(cs):
            continue
        ans.append((cs[0], w))
    return ans


def main():
    high = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    panels = []
    for n in range(2, high + 1):
        for A in range(n + 1, 2 * n):
            D = 2**A - 3**n
            if D <= 0:
                continue
            sources = source_words(n, A)
            if not sources:
                continue
            Gs = {gcd(c, D) for c, w in sources}
            C0 = 3**n - 2**n
            best = {g: (C0, (1,) * (n - 1) + (A - n + 1,)) for g in Gs if C0 % g == 0}
            remaining = Gs - best.keys()
            bound = max((c for c, w in sources))
            if remaining:
                pow3 = [3**j for j in range(n + 1)]

                def lower(i, c, s):
                    return pow3[n - i] * c + sum(
                        (pow3[n - 1 - j] * 2 ** (s + j - i) for j in range(i, n))
                    )

                def visit(i, c, s, word):
                    if i == n:
                        for g in remaining:
                            if c % g == 0 and (g not in best or c < best[g][0]):
                                best[g] = (c, word)
                        return
                    rem = n - i
                    c2 = 3 * c + 2**s
                    if rem == 1:
                        if c2 <= bound:
                            visit(n, c2, A, word + (A - s,))
                        return
                    for a in range(1, A - s - rem + 2):
                        if lower(i + 1, c2, s + a) > bound:
                            break
                        visit(i + 1, c2, s + a, word + (a,))

                visit(0, 0, 0, ())
            failures = []
            one_run_misses = []
            for c, w in sources:
                g = gcd(c, D)
                if C0 % g:
                    one_run_misses.append(
                        dict(word=w, carry=c, g=g, replacement=best[g][1])
                    )
                if not (g in best and best[g][0] <= c):
                    raise RuntimeError(
                        'Failed obligation: g in best and best[g][0] <= c'
                    )
                if best[g][0] == c:
                    failures.append(dict(word=w, carry=c, d=D // g, g=g))
            panel = dict(
                n=n,
                A=A,
                D=D,
                sources=len(sources),
                cancellation_divisors=sorted(Gs),
                one_run_misses=one_run_misses,
                same_clock_minima=failures,
            )
            panels.append(panel)
            print(
                n,
                A,
                'binary sources',
                len(sources),
                'G',
                sorted(Gs),
                'one-run misses',
                len(one_run_misses),
                'same-clock minima',
                len(failures),
                flush=True,
            )
    result = dict(max_n=high, panels=panels)
    output_path('binary_conductor.json').write_text(json.dumps(result, indent=2) + '\n')
    if high == 16:
        if not len(panels) == 48:
            raise RuntimeError('Failed obligation: len(panels) == 48')
        if not sum((p['sources'] for p in panels)) == 2205:
            raise RuntimeError(
                "Failed obligation: sum((p['sources'] for p in panels)) == 2205"
            )
        if not sum((len(p['one_run_misses']) for p in panels)) == 186:
            raise RuntimeError(
                "Failed obligation: sum((len(p['one_run_misses']) for p in panels)) == 186"
            )
        if not not any((p['same_clock_minima'] for p in panels)):
            raise RuntimeError(
                "Failed obligation: not any((p['same_clock_minima'] for p in panels))"
            )


if __name__ == '__main__':
    main()
