"""Check literal first-crossing growth and the level-five shadow domain."""

from fractions import Fraction as F
import json
from pathlib import Path

from util.support import require

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def valuation(n):
    require(n != 0, 'nonzero valuation input')
    return (abs(n) & -abs(n)).bit_length()-1


def crossing(x, y):
    small, large = sorted((x, y))
    p = 4
    while p*(small-F(1, 6)) < large-F(1, 6):
        if large-F(1, 9) < p*(small-F(1, 9)):
            return True
        p *= 4
    return False


def run():
    row = json.loads((ASSETS/'first_crossing_growth.json').read_text())
    pair = row['source'].copy()
    require(pair == [56734800, 3631027192] and crossing(*pair), 'initial strict crossing')
    for j, es in enumerate(zip(*row['words'])):
        for i, e in enumerate(es):
            n = 6*pair[i]-1
            require(valuation(3*n+1) == e and e % 2 == 1, 'exact allowed integer exponent')
            n = (3*n+1)//2**e
            require((n+1) % 6 == 0, 'shared integer shifted value')
            pair[i] = (n+1)//6
        require(crossing(*pair) == (j+1 == len(row['words'][0])), 'first subsequent strict crossing')
    require(sorted(pair) == row['image'] == [327530861, 5240493774], 'both coordinates grow')
    require(all(x < y for x, y in zip(row['source'], sorted(pair))), 'failure of coordinatewise descent')
    require(F(row['A'])*row['source'][0]+F(row['C']) == min(pair), 'retained affine return')
    survivors = []
    for a in range(7802, 11703):
        A, C = 14*8**5, -14*a-5
        while valuation(3*C+5) < valuation(A):
            e = valuation(3*C+5)
            if e % 3 != 1:
                break
            A, C = 3*A//2**e, (3*C+5)//2**e
        else:
            survivors.append(a)
    retained = json.loads((ASSETS/'pair_level_five_subset.json').read_text())
    excluded = {r['state'][1] for r in retained if r['state'][0] == 5 and r['state'][1] in survivors}
    remaining = sorted(set(survivors)-excluded)
    require(len(survivors) == 51 and len(excluded) == 32 and len(remaining) == 19,
            'level-five shadow and closed-subset coverage')
    require(remaining[0] == 8048, 'least residual level-five offset')
    print('first-crossing growth replayed; 19 residual level-five offsets:', remaining)
