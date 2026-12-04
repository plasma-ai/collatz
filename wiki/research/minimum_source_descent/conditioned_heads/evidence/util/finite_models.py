"""Replay full-state dead words in every declared finite graph."""
import gc
import json
from math import gcd
from pathlib import Path

from .denominator_graph import graph
from .mixed_graph import build, step
from .reservoir import require


def main():
    assets = Path(__file__).resolve().parents[1] / 'assets'
    rows = json.loads((assets/'mixed_dead_words.json').read_text())
    require([r['core'] for r in rows] == [7, 11, 13, 17, 19, 23, 29], 'mixed core domain')
    for row in rows:
        require(row['box'] == dict(A=7, E=3, emin=-3, M=10, L=6), 'mixed box domain')
        states, index, out, initial = build(7, 3, 10, 6, -3, row['core'])
        current = frozenset(out['A'])
        require(bool(row['dead_word']) and set(row['dead_word']) <= set('AB'), 'mixed witness')
        for c in row['dead_word']:
            current = step(out, current, c)
        require(not current, ('mixed full-state dead word', row['core']))
        del states, index, out, initial
        gc.collect()
    for k, smax, expected in ((1, 4, 2336), (2, 3, 1168)):
        rows = json.loads((assets/f'odd_denominator_k{k}.json').read_text())
        witnesses = {(r['q'], r['s'], r['u']): r['dead'] for r in rows}
        require(len(rows) == len(witnesses) == expected, 'odd-denominator witness count')
        checked = set()
        for q in (5, 7, 11, 13, 17, 19, 23, 29, 31):
            for s in range(smax+1):
                d = q*2**s
                for u in range(1, d):
                    if gcd(u, d) != 1:
                        continue
                    live, edges = graph(k, d, u)
                    if not live:
                        continue
                    key = q, s, u
                    require(key in witnesses, ('missing live graph', k, key))
                    word = witnesses[key]
                    require(bool(word) and len(word) % k == 0 and set(word) <= set('AB'),
                            'odd-denominator witness domain')
                    current = frozenset(live)
                    for at in range(0, len(word), k):
                        c = word[at:at+k]
                        current = frozenset(hp for h in current for hp in edges[c].get(h, ())
                                            if hp in live)
                    require(not current, ('odd-denominator full-state dead word', k, key))
                    checked.add(key)
        require(checked == set(witnesses), 'exact live-graph coverage')
    print('Seven mixed boxes and 3504 native-denominator graphs have full-state dead words.')
