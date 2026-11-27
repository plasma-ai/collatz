"""Check retained paths, original clocks and complete strict sublevels."""

import json
from pathlib import Path

from .common import T, order, psi, require, val
from .graph import edges, trace, lower_cut, complete_initial_envelope

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def contour_witnesses():
    rows = json.loads((ASSETS / 'contour_witnesses.json').read_text())
    expected = {(723,False),(32763,False),(2097147,False),
                (723,True),(507,True),(32763,True),(2097147,True)}
    require(len(rows) == len(expected) and
            {(r['n'],r['forward']) for r in rows} == expected, 'exact fixture domain')
    for row in rows:
        root = psi(row['n'])
        require(root == order(row['n']), 'original is canonical')
        current = root
        peak = root[0]
        A = B = 0
        for step in row['route']:
            if row['forward']:
                old,new,a,b,label = step
                old,new = tuple(old),tuple(new)
                require(old == current, 'route continuity')
                if label == 'forward':
                    endpoint = (3**old[1]*old[0]-1)//2
                    require(new == psi(endpoint) and a == val(endpoint+1,3)
                            and b == old[1]+1, 'literal forward graph edge')
                else:
                    require(label == 'inverse' and (new,b) in list(edges(old))
                            and a == new[1]+1, 'literal inverse graph edge')
            else:
                old,new,b = tuple(step['old']),tuple(step['new']),step['port']
                require(old == current and (new,b) in list(edges(old)), 'inverse route edge')
                a = new[1]+1
            A,B = a+max(A-b,0),B+max(b-A,0)
            current = new
            peak = max(peak,new[0])
        require(current < root and peak == row['optimal_peak'], 'paid path and its peak')
        m = 2**current[1]*current[0]-1
        require(m == row['source'] and list(order(m)) == row['source_order'],
                'fixed ordinary source and original price')
        require(A == row['source_steps'] and B == row['attachment'], 'original clocks')
        endpoint,word = trace(m,A)
        require(word == row['word'] and endpoint == row['endpoint'] == trace(row['n'],B)[0],
                'whole literal word and original join')
        if not row['forward']:
            require(B <= root[1], 'inverse-only attachment scope')
        cut = lower_cut(row['n'],row['optimal_peak'],row['forward'])
        require(all(cut[key] == value for key,value in row['strict_cut'].items()),
                'entire strict sublevel closure and counts')
        require(complete_initial_envelope(row['n']) == 6, 'complete initial envelope')


def partial_witnesses():
    rows = json.loads((ASSETS / 'partial_inverse_witnesses.json').read_text())
    require([r['N'] for r in rows] == [3,5,7,11], 'partial-selector input domain')
    for row in rows:
        n,m = row['n'],row['source']
        require(n == 8**row['N']-5 and m > 0 and order(m) < order(n), 'original paid source')
        require(list(order(m)) == row['source_order'], 'source coordinates')
        end,word = trace(m,len(row['word']))
        other,prefix = trace(n,row['attachment'])
        require(word == row['word'] and prefix == row['input_word']
                and end == other == row['endpoint'], 'original literal join')
        for control in row['controls']:
            x,y,q,c = m,n,control['q'],control['c']
            for _ in word:
                x = T(x,q,c)
            for _ in prefix:
                y = T(y,q,c)
            require((x,y) == (control['output'],control['input']), 'native control endpoints')
        require(complete_initial_envelope(n) == 6, 'convergent fixture complete envelope')


def n7_guard():
    word = '111111111011101011111000011101010001110111001000100110100'
    longword = '1111111111001101011111000011101010001110111001000100110100'
    Q,B = 3**33,1168221333423
    require(len(word) == 57 and word.count('1') == 34, 'word length and weight')
    require(4*2**47 < Q and 4*B < Q, 'strict original-price coefficient bounds')
    for s in [0,1,2,3,7,100]:
        n = 2097147+8*Q*s
        W = 53093+2**50*s
        require(2**47*n+B == Q*W and order(n)[1] == 2, 'original full ternary guard')
        for d,w in [(9,word),(10,longword)]:
            m = 2**d*W-1
            require(order(m) == (W,d) and order(m) < order(n), 'original ordinary payment')
            endpoint,actual = trace(m,len(w))
            require(actual == w and endpoint == T(n), 'literal whole guarded word')
    for q,c,expected in [(3,-1,(52,3145720)),(5,1,(281072083,5242868))]:
        x = 27183615
        for _ in word:
            x = T(x,q,c)
        require((x,T(2097147,q,c)) == expected and x != expected[1], 'native join failure')
