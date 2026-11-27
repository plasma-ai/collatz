"""Exact bounded additive-prime-balance repair of the conductor gap.

Enumerate all indecomposable balanced row multisets of length at most L,
using meet-in-the-middle prime valuations. Completeness is finite in L;
the input graph's all-height completeness remains separately conditional.
"""

from .guards import need
from collections import Counter, defaultdict
from itertools import combinations_with_replacement
from math import gcd
from pathlib import Path
import json
import sys
import time

ROOT = Path(__file__).resolve().parents[1] / 'output'
from .selection import factors


def enumerate_atoms(rows, ps, length):
    vectors = []
    for u, a, v in rows:
        fu, fv = (factors(u), factors(v))
        need(set(fu) | set(fv) <= set(ps), 'exact obligation at source line 24')
        vectors.append(tuple((fv.get(p, 0) - fu.get(p, 0) for p in ps)))
    zero = (0,) * len(ps)
    halves = {0: {zero: [()]}}
    for size in range(1, (length + 1) // 2 + 1):
        buckets = defaultdict(list)
        for indices in combinations_with_replacement(range(len(rows)), size):
            sig = tuple((sum((vectors[i][p] for i in indices)) for p in range(len(ps))))
            buckets[sig].append(indices)
        halves[size] = buckets
    atoms, all_counts = ([], {})
    for size in range(1, length + 1):
        l, r = (size // 2, size - size // 2)
        count = 0
        for sig, lefts in halves[l].items():
            rights = halves[r].get(tuple((-v for v in sig)), ())
            for left in lefts:
                for right in rights:
                    if left and left[-1] > right[0]:
                        continue
                    count += 1
                    ids = left + right
                    cs = Counter(ids)
                    if any(
                        (
                            all((cs[i] >= q for i, q in atom['counts'].items()))
                            for atom in atoms
                        )
                    ):
                        continue
                    need(
                        all(
                            (
                                sum((vectors[i][p] for i in ids)) == 0
                                for p in range(len(ps))
                            )
                        ),
                        'exact obligation at source line 49',
                    )
                    atoms.append(
                        dict(
                            indices=list(ids),
                            counts=dict(cs),
                            exponents=sorted((rows[i][1] for i in ids)),
                        )
                    )
        all_counts[size] = count
    return (atoms, all_counts)


def run(L=9):
    full = json.loads((ROOT / 'complete_graph.json').read_text())
    scan = json.loads((ROOT / 'selection.json').read_text())
    fixtures = [
        ('P7_positive', full['P7'], 3, 1),
        ('M17_negative', full['M17'], 3, -1),
        ('F13_positive', full['F13'], 5, 1),
        ('F17_positive', full['F17'], 5, 1),
        ('M17_support_positive', full['M17'], 3, 1),
        ('R47_support_positive', full['R47_units'], 3, 1),
    ]
    fixtures.append(
        (
            'P143_positive_bounded',
            dict(
                rows={'1': scan['P143']['graph']['rows']},
                support=[2, 3] + scan['P143']['support'],
            ),
            3,
            1,
        )
    )
    out = {}
    for name, data, m, c in fixtures:
        start = time.monotonic()
        rows = [row for row in data['rows'][str(c)] if row[0] != row[2]]
        need(
            all((m * u + c == 2**a * v for u, a, v in rows)),
            'exact obligation at source line 74',
        )
        ps = [p for p in data['support'] if p not in (2, m)]
        atoms, counts = enumerate_atoms(rows, ps, L)
        for atom in atoms:
            left, right = (1, 1)
            for i in atom['indices']:
                left *= rows[i][0]
                right *= rows[i][2]
            need(left == right, 'exact obligation at source line 83')
            atom['product'] = left
            atom['k'] = len(atom['indices'])
            atom['A'] = sum(atom['exponents'])
            need(
                (2 ** atom['A'] - m ** atom['k']) * c > 0,
                'exact obligation at source line 87',
            )
            del atom['counts']
        out[name] = dict(
            m=m,
            c=c,
            support=data['support'],
            rows=rows,
            L=L,
            atoms=atoms,
            balanced_multiset_counts=counts,
            elapsed=time.monotonic() - start,
        )
        print(
            name,
            'rows',
            len(rows),
            'atoms',
            len(atoms),
            'by length',
            dict(Counter((a['k'] for a in atoms))),
            'histograms',
            len(set((tuple(a['exponents']) for a in atoms))),
            'seconds',
            round(out[name]['elapsed'], 3),
            flush=True,
        )
        (ROOT / 'balanced.json').write_text(json.dumps(out, indent=2) + '\n')


if __name__ == '__main__':
    run()
