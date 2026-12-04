"""Regression witnesses and cross-checks for exact inverse exclusion."""

import random
import json
from pathlib import Path

from .blocks import block, require
from .exact_inverse import H, query
from .native_selection import WORDS, inverse_below, replay, walk


def checks():
    for x in (1000000001, (1 << 60)+1, (1 << 100)+1):
        p = x-2
        y = (3*p+1)//2
        require(replay(p, (1,)) == y, 'native strict-improvement witness')
        ans = query(y, 1, x)
        require(ans[0] == 'hit' and ans[1] == p and ans[2] == 1,
                'integer comparison retains arbitrarily close improvement')
    require(H[2][5] == 5 and replay(17, (2,3)) == 5,
            'exact-depth table is not truncated by a prefix minimum')
    x, p = 29206175, 19470783
    w = block(x)
    word = (1,1,1,1,1,2,1,1,2,1,2,1,1,3,1,1,4,1)
    require((w.end, w.t) == (112405133, 17), 'actual-boundary counterexample')
    require(p < x and replay(p, word) == w.end and len(word) <= w.t+4,
            'strict native payment at the actual boundary')
    ans = query(w.end, w.t+4, x)
    require(ans[0] == 'hit' and walk(ans[1], ans[2])[0] == w.end,
            'corrected oracle retains actual-boundary payment')
    require(query(5, 4, 3, cap=0)[0] == 'undecided', 'cap is never exclusion')
    rng = random.Random(9769)
    for _ in range(500):
        x = 2*rng.randrange(1, 150)+1
        y = 2*rng.randrange(1, 500)+1
        depth = rng.randrange(12)
        ans = query(y, depth, x)
        p, _, _ = inverse_below(y, depth, x)
        require(ans[0] != 'undecided', 'comparison exhausted its declared budget')
        require((ans[0] == 'hit') == (p is not None), 'independent all-one query agrees')
        if ans[0] == 'hit':
            require(0 < ans[1] < x and walk(ans[1], ans[2])[0] == y,
                    'positive odd hit replays at its stated depth')
    path = Path(__file__).resolve().parent.parent/'assets'/'adaptive_continuation_witnesses.json'
    rows = json.loads(path.read_text())
    require(len(rows) == 42, 'retained source/word continuation panel')
    for row in rows:
        x, n, r = row['x'], row['x'], 0
        while n % 3 == 0:
            r += 1
            n //= 3
        require(r == row['r'] and row['q'] == 2*r+4, 'fixed original reserve')
        replay(x, sum((WORDS[b] for b in row['bits']), ()))
        require(1 <= row['j'] <= 3, 'stated finite boundary horizon')
        n, T, A = x, 0, 0
        for _ in range(row['j']):
            w = block(n)
            n, T, A = w.end, T+w.t, A+w.A
        require((n, T, A) == (row['y'], row['T'], row['A']), 'actual original boundaries')
        require(0 < row['p'] < x and row['depth'] <= T+row['q'], 'unchanged original price')
        require(walk(row['p'], row['depth'])[0] == n, 'continuation witness replay')
