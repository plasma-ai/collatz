"""Replay the retained suffix failure and complete adaptive-cube inputs."""

import json
from pathlib import Path
import adaptive_periods as adaptive
import compressed_patch as cp

ASSETS = Path(__file__).resolve().parent.parent / 'assets'


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def check():
    data = json.loads((ASSETS / 'compressed_patch_initial.json').read_text())
    tops, native = cp.replay(data['A'], data['word'])
    require(tops[-1] == data['b'] and tops[1] == data['first'],
            'same-source suffix counterexample')
    require(native[-1] == 4*data['b'], 'literal native endpoint')
    require(cp.clock(tops[0], 1) == 8 and cp.clock(tops[1], 1) is None,
            'naive depth-one basin loses the first edge')
    require(cp.closed_clock(tops[0], 1) == 8 and cp.closed_clock(tops[1], 1) == 7,
            'suffix closure repairs the same edge')
    cube = json.loads((ASSETS / 'adaptive_adversary.json').read_text())
    require(len(cube['codes']) == 256 and len(cube['uncovered']) == 2,
            'complete eight-phase cube and two omissions')
    for row in cube['codes']:
        word = ''.join('gggh' if token == 'H' else 'ggggh' for token in row['code'])
        tops, native = cp.replay(row['A'], word)
        require(tops[-1] == row['b'] and row['actual_clock'] == len(word),
                'retained cube word is a single integer path')
        require(adaptive.adaptive_clock(row['A']) == row['clock'], 'adaptive basin membership')
    for row in cube['uncovered']:
        require(adaptive.adaptive_clock(row['A']) is None and cp.g(row['A']) == row['first'],
                'retained omitted source and first edge')
        require([list(adaptive.rank(row['A'])), list(adaptive.rank(row['first']))]
                == row['ranks'], 'retained rank values')
        require(adaptive.rank(row['A']) <= adaptive.rank(row['first']),
                'retained first-edge rank failure')


if __name__ == '__main__':
    check()
