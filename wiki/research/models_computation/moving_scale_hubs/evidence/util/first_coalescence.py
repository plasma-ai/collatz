"""Exact finite first-coalescence tests, on the retained sources n < 4096.

No larger initial census. Ternary futures complete at actual repetition;
quinary futures retain their full geometric uncertainty after height 2**22.
The owning evidence/main.py runs these checks; no cached result is read.
"""

from __future__ import annotations

from bisect import bisect_left
from collections import Counter, defaultdict
from fractions import Fraction as F

from . import complete_pairs as cp
from .exit_partitions import exits, require

T = F(5, 12)
MU = 1 / T


def encode(x):
    if isinstance(x, F):
        return {'exact': str(x), 'decimal': float(x)}
    raise TypeError(type(x))


def label(records, done, n, B):
    k = bisect_left(records[n], B)
    if k < len(records[n]):
        return records[n][k]
    require(done[n], ('unresolved exit', n, B))
    return 0


def birth(old, new):
    return 2 * old * new + new * new


def run(q, c):
    records, done, cycles, peak = cp.trajectories(q, c)
    top = 2**22 if q == 5 else 1 << peak.bit_length()
    result = dict(
        q=q,
        c=c,
        complete=sum(done.values()),
        unresolved=sum(not x for x in done.values()),
        maximum_seen=peak,
        top=top,
        atoms=[],
        cuts=[],
    )
    for A in [256, 512, 1024, 2048, 4096]:
        ex, atoms, _ = exits(q, c, A)
        for n in range(1, A):
            require(
                ex[n] == label(records, done, n, A),
                'ex[n] == label(records, done, n, A)',
            )
        e = max(atoms, key=lambda f: len(atoms[f]) * min(atoms[f]))
        result['atoms'].append(
            dict(
                A=A,
                exit=e,
                count=len(atoms[e]),
                minimum=min(atoms[e]),
                max_relative=F(len(atoms[e]) * min(atoms[e]), A),
            )
        )
        if A == 4096:
            continue
        E = sum(len(src) ** 2 for src in atoms.values())
        B = 2 * A
        j = 0
        previous = {}
        total_birth = F(0)
        total_gain = F(0)
        total_loss = F(0)
        levels = []
        while top >= B:
            old = Counter()
            new = Counter()
            sources = defaultdict(list)
            for n in range(1, 2 * A):
                f = label(records, done, n, B)
                if f:
                    (old if n < A else new)[f] += 1
                    sources[f].append(n)
            D = sum(birth(old[f], new[f]) for f in sources)
            if j == 0:
                D0 = D
                G = H = 0
            else:
                transported = defaultdict(list)
                H = 0
                for e, (L, N, members) in previous.items():
                    f = label(records, done, members[0], B)
                    require(
                        all(label(records, done, n, B) == f for n in members),
                        'all((label(records, done, n, B) == f for n in members))',
                    )
                    if f:
                        transported[f].append((L, N, e))
                    else:
                        H += birth(L, N)
                G = sum(
                    birth(old[f], new[f])
                    - sum((birth(L, N) for L, N, _ in transported[f]))
                    for f in sources
                )
                require(G >= 0 and H >= 0, 'G >= 0 and H >= 0')
                require(levels[-1]['D'] + G - H == D, "D == levels[-1]['D'] + G - H")
            previous = {f: (old[f], new[f], members) for f, members in sources.items()}
            total_birth += T**j * D
            total_gain += T**j * G
            total_loss += T**j * H
            levels.append(
                dict(
                    B=B,
                    j=j,
                    D=D,
                    G=G,
                    H=H,
                    old=sum(old.values()),
                    new=sum(new.values()),
                )
            )
            require(
                (1 - T) * total_birth
                == D0 + total_gain - total_loss - T ** (j + 1) * D,
                '(1 - T) * total_birth == D0 + total_gain - total_loss - T ** (j + 1) * D',
            )
            j += 1
            B *= 2
        tail = T**j / (1 - T) * birth(sum(old.values()), sum(new.values()))
        if q == 3:
            require(tail == 0, 'tail == 0')
        result['cuts'].append(
            dict(
                A=A,
                E=E,
                D0=D0,
                birth_lo=total_birth,
                birth_hi=total_birth + tail,
                gain=total_gain,
                loss=total_loss,
                gain_minus_loss=total_gain - total_loss,
                credit_required=D0 - (MU - 1) * E,
                drift_lo=(total_birth - MU * E) / A,
                drift_hi=(total_birth + tail - MU * E) / A,
                tail=tail,
                levels=levels,
            )
        )
    return result
