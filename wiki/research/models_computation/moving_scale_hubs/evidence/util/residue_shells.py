"""Exact first-exit identities on the fixed sources, exploratory prices."""

from __future__ import annotations

import bisect
import json
from collections import Counter, defaultdict
from pathlib import Path

from util import complete_pairs as cp

OUT = Path(__file__).resolve().parents[1] / 'output' / 'residue'
OUT.mkdir(parents=True, exist_ok=True)
A = 512
P = 5 / 3
T = 10 / 21


def need(value, message):
    if not value:
        raise ValueError(message)


def run(q, c):
    records, done, _, peak = cp.trajectories(q, c)

    def label(n, H):
        if n >= H:
            return n
        pos = bisect.bisect_left(records[n], H)
        if pos < len(records[n]):
            return records[n][pos]
        need(done[n], ('unresolved', q, c, n, H))
        return 0

    result = dict(
        q=q,
        c=c,
        completed=sum(done.values()),
        unresolved=sum(not d for d in done.values()),
        levels=[],
    )
    top = 2**22 if q == 5 else 1 << peak.bit_length()
    for j in range((top // (2 * A)).bit_length()):
        H = 2 ** (j + 1) * A
        labels = [0] + [label(n, H) for n in range(1, 4096)]
        if j < 3:
            for n in range(1, 2 * A):
                x, seen = n, set()
                while x < H and x not in seen:
                    seen.add(x)
                    x = x // 2 if x % 2 == 0 else (q * x + c) // 2
                need(
                    labels[n] == (x if x >= H else 0),
                    ('independent first-exit walk', q, c, H, n),
                )
        atoms = defaultdict(list)
        for n in range(1, 2 * A):
            if labels[n]:
                atoms[labels[n]].append(n)
        rows = []
        for e, members in atoms.items():
            S = set(members)
            N = sum(n >= A for n in members)
            L = len(members) - N
            odd = [n for n in members if n % 2]
            shell = lambda n: -1 if n >= A else 9 - n.bit_length()
            o = Counter(shell(n) for n in odd)
            need(len(odd) == N, ('ray identity', q, c, H, e))
            need(
                sum((k + 1) * v for k, v in o.items() if k >= 0) == L,
                ('lower ray identity', H, e),
            )
            u = 2 * N - L
            need(
                u == 2 * o[-1] + sum((1 - k) * v for k, v in o.items() if k >= 0),
                'shell identity',
            )
            roots = [n for n in odd if (q * n + c) // 2 >= 2 * A]
            interior_images = [
                n
                for n in members
                if (2 * n - c) % q == 0 and 0 < (2 * n - c) // q < 2 * A
            ]
            need(
                len(odd) == len(roots) + len(interior_images),
                ('root correction', q, c, H, e),
            )
            need(
                all(label((q * n + c) // 2, H) == e for n in odd),
                'extended harmonic identity',
            )
            discrepancy = {}
            for M in (3, 9, 27):
                top_members = [n for n in members if A // 2 <= n < 2 * A]
                # Error from uniform residue counts, measured without rounding.
                C = Counter(n % M for n in top_members)
                discrepancy[M] = dict(
                    top=len(top_members),
                    linf_num=max(abs(M * C[r] - len(top_members)) for r in range(M)),
                    l1_num=sum(abs(M * C[r] - len(top_members)) for r in range(M)),
                )
            # The one-generation odd-preimage count at residues mod M requires mod 3M.
            precision = {}
            for M in (9, 27):
                inc = [n for n in members if 2 * A // 3 <= n < 2 * A]
                x_counts = Counter(x % M for x in inc)
                fine_counts = Counter(x % (3 * M) for x in inc)
                actual = Counter(
                    ((2 * x - c) // q) % M for x in inc if (2 * x - c) % q == 0
                )
                if q == 3:
                    predicted3 = {
                        r: x_counts[((3 * r + c) * pow(2, -1, M)) % M] for r in range(M)
                    }
                    exact = {
                        r: fine_counts[((3 * r + c) * pow(2, -1, 3 * M)) % (3 * M)]
                        for r in range(M)
                    }
                    need(
                        all(actual[r] == exact[r] for r in range(M)),
                        ('precision recursion', H, e, M),
                    )
                    precision[M] = dict(
                        l1_error_num=sum(
                            abs(3 * actual[r] - predicted3[r]) for r in range(M)
                        ),
                        mass=len(inc),
                    )
            rows.append(
                dict(
                    exit=e,
                    mass=len(members),
                    L=L,
                    N=N,
                    u=u,
                    roots=roots,
                    R=len(interior_images),
                    shells=[
                        dict(k=k, count=sum(shell(n) == k for n in members), odd=o[k])
                        for k in range(-1, 9)
                    ],
                    residue=discrepancy,
                    precision=precision,
                )
            )
        biggest = max(rows, key=lambda r: r['mass'], default=None)
        Z = sum(abs(r['u']) ** P for r in rows)
        root_price = sum(len(r['roots']) ** P for r in rows)
        # For j>=1, aggregate components by their lower-height parent labels.
        pure_positive = max(
            (r for r in rows if r['u'] == 2 * r['mass']),
            key=lambda r: r['mass'],
            default=None,
        )
        result['levels'].append(
            dict(
                j=j,
                H=H,
                count=len(rows),
                survivors=sum(len(m) for m in atoms.values()),
                Z=Z,
                discounted_Z_over_A=T**j * Z / A,
                root_price=root_price,
                biggest=biggest,
                pure_positive=pure_positive,
                atoms=rows,
            )
        )
    result['Zhat_over_A'] = sum(
        r['discounted_Z_over_A'] for r in result['levels'] if r['j'] < 6
    )
    result['evaluated_Z_over_A'] = sum(
        r['discounted_Z_over_A'] for r in result['levels']
    )
    (OUT / ('residue_shells_%s_%s.json' % (q, c))).write_text(
        json.dumps(result, indent=2) + '\n'
    )
    print(
        'MAP',
        q,
        c,
        'complete',
        result['completed'],
        'unresolved',
        result['unresolved'],
        'Zhat/A',
        result['Zhat_over_A'],
        flush=True,
    )
    for r in result['levels']:
        b = r['biggest']
        print(
            '  j',
            r['j'],
            'H',
            r['H'],
            'atoms',
            r['count'],
            'weighted_Z/A',
            round(r['discounted_Z_over_A'], 6),
            'hub',
            {k: b[k] for k in ('exit', 'mass', 'u', 'R')} if b else None,
            'root_count',
            len(b['roots']) if b else 0,
            'r9',
            b['residue'][9] if b else None,
            flush=True,
        )


if __name__ == '__main__':
    for q, c in ((3, 1), (3, -1), (5, 1)):
        run(q, c)
