"""Replay explicit G3 counterexamples by full-prefix integer arithmetic."""

import json
from pathlib import Path

from cylinder import criterion
from guard import require
from probe import inspect


def validate(fixture):
    m = fixture['m']
    require(isinstance(m, int) and m >= 33 and m % 2 == 1, 'integer start domain')
    word = fixture['valuations']
    ns, A = [m], [0]
    # This replay uses repeated exact division, separately from probe's low-bit
    # valuation and repeated local-window implementation.
    for a in word:
        z, actual = 3 * ns[-1] + 1, 0
        while z % 2 == 0:
            z //= 2
            actual += 1
        require(actual == a, 'retained valuation agrees with the actual integer')
        require(z > 0 and z % 2 == 1, 'next state is positive odd')
        ns.append(z)
        A.append(A[-1] + a)
    w = [19 * i - 10 * v for i, v in enumerate(A)]
    H0, H1 = (ns[0] ** 8).bit_length() - 1, (ns[1] ** 8).bit_length() - 1
    require(word[0] == 1 and A[-1] > 1 + H1, 'prefix covers both initial windows')
    j = max(i for i, v in enumerate(A) if v <= H0)
    T = max(i for i, v in enumerate(A) if v <= 1 + H1)
    Hy = (ns[T] ** 8).bit_length() - 1
    require(A[-1] > A[T] + Hy, 'complete endpoint window and its exit retained')
    V = max(i for i in range(T, len(A)) if A[i] - A[T] <= Hy)
    require(V + 1 == len(word), 'last retained valuation is the endpoint exit')
    M0, M1, MT = max(w[: j + 1]), max(w[1 : T + 1]), max(w[T : V + 1])
    x, gain = max(0, M1 - M0), MT - M0
    require(x > 0 and min(ns[: T + 1]) >= 33, 'both G3 hypotheses hold')
    require(gain > 3 * T, 'literal G3 conclusion fails')
    for n, h in ((m, H0), (ns[1], H1), (ns[T], Hy)):
        require(2**h <= n**8 < 2 ** (h + 1), 'exact integer height horizon')
    local = inspect(m)
    require(local == fixture['expected'], 'fixed witness profile reproduced')
    require(
        (
            local['J'],
            local['T'],
            local['Jy'],
            local['lambda0'],
            local['lambday'],
            local['x'],
            local['gain'],
        )
        == (j, T, V - T, M0, MT - w[T], x, gain),
        'two implementations agree',
    )
    residue = criterion(word, j, T)
    require(
        residue['m'] == m and residue['counterexample'],
        'counterexample passes the complete least-residue criterion',
    )
    endpoint_rank_drop = (ns[T] ** 10 << (MT - w[T])) < (m**10 << M0)
    require(endpoint_rank_drop, 'these G3 witnesses retain a strict endpoint rank drop')
    return dict(
        m=m,
        Sm=ns[1],
        y=ns[T],
        H=H0,
        H1=H1,
        Hy=Hy,
        j=j,
        T=T,
        V=V,
        A_j=A[j],
        A_next=A[j + 1],
        A_T=A[T],
        A_T_next=A[T + 1],
        endpoint_A=A[V] - A[T],
        endpoint_next=A[V + 1] - A[T],
        lambda0=M0,
        lambda1=M1 - w[1],
        lambday=MT - w[T],
        x=x,
        gain=gain,
        three_T=3 * T,
        minimum=min(ns[: T + 1]),
        u=[i - T for i in range(T, V + 1) if w[i] == MT],
        N=len(word),
        E=A[-1],
        endpoint_rank_drop=endpoint_rank_drop,
    )


def run():
    path = Path(__file__).resolve().parents[1] / 'assets' / 'integer_witnesses.json'
    data = json.loads(path.read_text())['witnesses']
    require(
        [x['m'] for x in data] == [16408062403, 10383226991], 'exact witness domain'
    )
    rows = [validate(x) for x in data]
    corrupted = dict(data[0], valuations=list(data[0]['valuations']))
    corrupted['valuations'][0] += 1
    rejected = False
    try:
        validate(corrupted)
    except AssertionError:
        rejected = True
    require(rejected, 'corrupted valuation certificate is rejected')
    return rows
