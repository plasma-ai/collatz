"""Necessary leading-context inequalities for subsequence potentials.

For each rule and fixed context seeds u,v, substitute u^k and v^k.
The leading finite difference is nonnegative if every context is weak.
This is a symbolic polynomial limit, not a floating large-k test.
"""

import argparse
import itertools
import json
import math
import time
from collections import Counter
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack, eye

LETTERS = 'ft012'
RULES = [
    ('A', a, b)
    for a, b in [
        ('f0', '0f'),
        ('f1', '0t'),
        ('f2', '1f'),
        ('t0', '1t'),
        ('t1', '2f'),
        ('t2', '2t'),
    ]
] + [
    ('B', '0', 't'),
    ('B', '1', 'ff'),
    ('B', '2', 'ft'),
    ('D', 'f', ''),
    ('D', 't', '2'),
]
parser = argparse.ArgumentParser()
parser.add_argument('degree', type=int)
parser.add_argument('context', type=int)
parser.add_argument(
    'output',
    nargs='?',
    default=str(Path(__file__).resolve().parent / 'output' / 'proposed_duals.json'),
)
parser.add_argument('--timeout', type=float, default=90)
parser.add_argument('--finite-context', type=int, default=2)
parser.add_argument('--top-only', action='store_true')
parser.add_argument('--target-degree', type=int)
args = parser.parse_args()
patterns = [
    ''.join(p)
    for k in range(1, args.degree + 1)
    for p in itertools.product(LETTERS, repeat=k)
]
index = {p: i for i, p in enumerate(patterns)}


def count(word):
    counts = {'': 1}
    for letter in word:
        for pattern, number in list(counts.items()):
            if len(pattern) < args.degree:
                p = pattern + letter
                counts[p] = counts.get(p, 0) + number
    counts.pop('')
    return counts


def contexts(length):
    return [
        ''.join(p)
        for k in range(length + 1)
        for p in itertools.product(LETTERS, repeat=k)
    ]


started = time.monotonic()
rows, labels, seen = ([], [], set())


def retain(row, label):
    row = {p: x for p, x in row.items() if x}
    if not row:
        return
    gcd = math.gcd(*row.values())
    row = {p: x // gcd for p, x in row.items()}
    key = tuple(sorted(row.items()))
    if key not in seen:
        seen.add(key)
        rows.append(row)
        labels.append(label | {'divisor': gcd})


finite = contexts(args.finite_context)
if not args.top_only:
    for kind, lhs, rhs in RULES:
        for pre in [''] if kind == 'B' else finite:
            for post in [''] if kind == 'D' else finite:
                a, b = (count(pre + lhs + post), count(pre + rhs + post))
                retain(
                    {p: a.get(p, 0) - b.get(p, 0) for p in a.keys() | b.keys()},
                    {
                        'type': 'finite',
                        'kind': kind,
                        'lhs': lhs,
                        'rhs': rhs,
                        'pre': pre,
                        'post': post,
                    },
                )
finite_count = len(rows)
seeds = contexts(args.context)
for kind, lhs, rhs in RULES:
    order = args.degree - (2 if Counter(lhs) == Counter(rhs) else 1)
    if not order >= 0:
        raise ValueError('Exact obligation failed: order >= 0')
    for pre in [''] if kind == 'B' else seeds:
        for post in [''] if kind == 'D' else seeds:
            row = Counter()
            for k in range(order + 1):
                coefficient = (-1) ** (order - k) * math.comb(order, k)
                a, b = (
                    count(pre * k + lhs + post * k),
                    count(pre * k + rhs + post * k),
                )
                for p in a.keys() | b.keys():
                    row[p] += coefficient * (a.get(p, 0) - b.get(p, 0))
            if not all((len(p) == args.degree or not x for p, x in row.items())):
                raise ValueError(
                    'Exact obligation failed: all((len(p) == args.degree or not x for p, x in row.items()))'
                )
            retain(
                row,
                {
                    'type': 'leading',
                    'kind': kind,
                    'lhs': lhs,
                    'rhs': rhs,
                    'pre': pre,
                    'post': post,
                    'order': order,
                },
            )
rr, cc, vv = ([], [], [])
for i, row in enumerate(rows):
    for p, v in row.items():
        rr.append(i)
        cc.append(index[p])
        vv.append(v)
matrix = csr_matrix((vv, (rr, cc)), shape=(len(rows), len(patterns)))
print(
    json.dumps(
        {
            'event': 'generated',
            'finite': finite_count,
            'leading': len(rows) - finite_count,
            'nnz': len(vv),
            'seconds': time.monotonic() - started,
        }
    ),
    flush=True,
)
out = {
    'degree': args.degree,
    'seed_context_bound': args.context,
    'finite_context_bound': args.finite_context,
    'constraints': len(rows),
    'dual_tests': [],
}
destination = Path(args.output)
destination.parent.mkdir(parents=True, exist_ok=True)
targets = (
    [args.target_degree]
    if args.target_degree
    else [args.degree]
    if args.top_only
    else range(args.degree, 0, -1)
)
for k in targets:
    higher = ['t' * j for j in range(k + 1, args.degree + 1)]
    target = np.zeros(len(patterns))
    target[index['t' * k]] = -1
    units = eye(len(patterns), format='csc')[:, [index[p] for p in higher]]
    equations = hstack((matrix.T, units), format='csc')
    result = linprog(
        np.r_[np.ones(len(rows)), np.zeros(len(higher))],
        A_eq=equations,
        b_eq=target,
        bounds=[(0, None)] * len(rows) + [(None, None)] * len(higher),
        method='highs',
        options={'time_limit': args.timeout},
    )
    record = {
        'leading_t_degree': k,
        'lp_status': int(result.status),
        'message': result.message,
    }
    if result.success:
        retained = [
            {
                'context': labels[i],
                'delta': rows[i],
                'weight': str(Fraction(float(result.x[i])).limit_denominator(10**6)),
            }
            for i in np.flatnonzero(result.x[: len(rows)] > 1e-09)
        ]
        record.update(
            exact_verified=False,
            inequalities=retained,
            higher_zero_multipliers={
                h: str(Fraction(float(v)).limit_denominator(10**6))
                for h, v in zip(higher, result.x[len(rows) :])
            },
        )
    out['dual_tests'].append(record)
    destination.write_text(json.dumps(out, indent=2) + '\n')
    print(
        json.dumps(
            {
                'event': 'dual',
                'degree': k,
                'status': int(result.status),
                'support': len(record.get('inequalities', [])),
                'seconds': time.monotonic() - started,
            }
        ),
        flush=True,
    )
