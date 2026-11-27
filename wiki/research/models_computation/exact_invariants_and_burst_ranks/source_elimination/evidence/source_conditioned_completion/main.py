"""Exact supporting evidence for source-conditioned numerical completion.

Run from the repository root:
  uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/source_conditioned_completion/main.py

Checks complete ordinary charge and control domains plus retained literal
mergers, numerical roots and four lifted delay fixtures. Runtime below one
second. All inputs are local integer witnesses, all computations are exact,
and failure raises explicitly under Python -O. No files are written.
These finite interface checks confer no independent verification tier.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
N0 = 181549864782
A0 = 2 * N0 // 3 + 2
G = 4 * 3**22


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def literal(x, length=None, m=3, kappa=1):
    initial = x
    s = a = beta = 0
    letters = []
    values = [x]
    while (length is None and x != 1) or (length is not None and s < length):
        bit = x % 2
        if bit:
            x = (m * x + kappa) // 2
            beta = m * beta + kappa * 2**s
            a += 1
        else:
            x //= 2
        letters.append('O' if bit else 'E')
        s += 1
        values.append(x)
        require(2**s * x == m**a * initial + beta, 'native affine identity')
        require(s < 100000, 'literal replay bound exhausted')
    return dict(s=s, a=a, beta=beta, word=''.join(letters), endpoint=x, values=values)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    ck = Checker()
    data = json.loads((HERE / 'assets/ordinary_interfaces.json').read_text())
    records = {n: literal(n) for n in range(1, 28)}
    charges = {str(n): r['s'] - 2 * r['a'] for n, r in records.items()}
    require(charges == data['charges_to_27'], 'all ordinary charge witnesses')
    ck.check('ordinary_27_charge', charges['27'] == -12 and
             all(charges[str(n)] >= 0 for n in range(1, 27)))

    rows = data['numerical_pairs']
    require([(r['R'], r['Q'], r['s'], r['t']) for r in rows] ==
            [(320, 112, 2, 10), (320, 2, 37, 2), (28, 16, 59, 1)],
            'full numerical fixture domain')
    for row in rows:
        R, Q, s, t = (row[k] for k in ('R', 'Q', 's', 't'))
        x, y = literal(R - 1, s), literal(Q - 1, t)
        require(0 < Q < R and Q % 2 == R % 2 == 0 and Q % 3 and R % 3,
                'original canonical price')
        lead = 2**t * 3**x['a'] * (R - 1) - 2**s * 3**y['a'] * (Q - 1)
        const = 2**t * x['beta'] - 2**s * y['beta']
        require(x['endpoint'] == y['endpoint'] == row['endpoint'] and
                x['word'] == row['source'] and y['word'] == row['donor'],
                'literal merger words')
        require(lead == int(row['lead']) and const == int(row['constant']) and
                lead != 0 and lead + const == 0, 'nonzero full defect cancellation')
    ck.check('three_unequal_clock_mergers', len(rows) == 3)

    roots = data['nonzero_root_absorption']
    require([(r['x'], r['y'], r['clock']) for r in roots] ==
            [(719, 2, 35), (27, 15, 70)], 'numerical root domain')
    for row, initial_d in zip(roots, (5, 0), strict=True):
        x = literal(row['x'], row['clock'])
        y = literal(row['y'], row['clock'])
        d = initial_d + x['a'] - y['a']
        c = x['endpoint'] - 3**d * y['endpoint']
        require(d == row['d'] and c == row['c'] != 0 and
                x['endpoint'] == y['endpoint'] == row['root'] and
                -c == (3**d - 1) * row['root'], 'nonzero affine numerical root')
    ck.check('numerical_roots_need_not_be_affine_absorption', len(roots) == 2)

    delays = data['fixed_k_delays']
    require([r['h'] for r in delays] == [16, 64, 256, 1024], 'delay fixture domain')
    for row in delays:
        h = row['h']
        j = (((6 - A0) // 4) * pow(G // 4, -1, 2**h)) % 2**h
        require(j == int(row['j']) and j >= 0, 'fixed ordinary parameter')
        z = pow(3, A0 + G * j, 2**(h + 4))
        require(z == 729 % 2**(h + 4), 'lifted exponential residue')
        require((z - 9) % 16 == 0 and (z - 9) % 32 != 0 and
                row['initial_run'] == 4, 'exact initial odd run')
        x, y, ax, ay = z - 10, 3 * z - 1, 0, 0
        hits = []
        for t in range(h):
            if x % 2:
                x = (3 * x + 1) // 2
                ax += 1
            else:
                x //= 2
            if y % 2:
                y = (3 * y + 1) // 2
                ay += 1
            else:
                y //= 2
            if x == y and ax == ay + 1:
                hits.append(t + 1)
        require(hits == row['hits'] == [], 'no fixed-k=1 affine merger through h')
    ck.check('four_lifted_fixed_source_delays', len(delays) == 4)

    for m, kappa, seed, length in ((3, -1, 5, 3), (3, -1, 17, 11),
                                  (5, 1, 13, 7), (5, 1, 17, 7)):
        r = literal(seed, length, m, kappa)
        require(r['endpoint'] == seed and 1 not in r['values'] and
                r['beta'] == (2**length - m**r['a']) * seed,
                'complete nonterminating control cycle')
    ck.check('complete_controls', True)
    ck.check('R4_has_no_positive_packet_exit', literal(3)['values'] == [3, 5, 8, 4, 2, 1]
             and 3**3 - 10 > 8)
    return ck.finish()


if __name__ == '__main__':
    raise SystemExit(main())
