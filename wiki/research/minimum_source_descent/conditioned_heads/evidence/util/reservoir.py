"""Exact switched-reservoir identity and the raw-mean counterexample."""
import json
from fractions import Fraction as F
from pathlib import Path

from .words import follow, info, source
from .head_replay import verify


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def formal(bits, x, multiplier=3, sign=1):
    for bit in bits:
        x = (multiplier*x+sign)/2 if bit == '1' else x/2
    return x


def main():
    asset = Path(__file__).resolve().parents[1] / 'assets/reservoir_head.json'
    data = json.loads(asset.read_text())
    word, head = data['word'], data['optimized_head']
    bits = ''.join('110' if c == 'A' else '101' for c in word)
    require(len(word) == 24 and word[0] == 'B', 'source word domain')
    require(info(head)[:2] == (71, 46), 'head length and odds')
    require(formal(bits, F(-5)) == formal(head, F(-1)), 'formal reservoir identity')
    require(formal(bits, F(5), sign=-1) == formal(head, F(1), sign=-1),
            'native minus-three identity')
    require(formal(bits, F(-7, 17), multiplier=5) !=
            formal(head, F(-1, 3), multiplier=5), 'five-map nontransport control')
    histories = 0
    for m in (3, 4, 8, 20, 32, 64, 128):
        sw, hw = '110'*m + bits, '1'*(2*m+2) + head
        ns, os, cs = info(sw)
        nh, oh, ch = info(hw)
        p = F(2)**(1-m)
        require(os == oh and ns-nh == m-1, 'full counts')
        require(F(3**os, 2**ns)/F(3**oh, 2**nh) == p, 'original price')
        require((3**oh*(5*p-1)+ch)/2**nh == F(cs, 2**ns), 'affine constant')
        for lift in (0, 1, 4, 19):
            n = source(sw) + lift*2**len(sw)
            b = p*(n+5)-1
            require(b.denominator == 1 and 0 < b < n, 'ordinary donor admission')
            require(follow(n, sw) == follow(int(b), hw), 'complete common future')
            histories += 1
    for t in (27, 32, 48, 64, 100, 200):
        lower = sum((F(2)**(-m-21))*(4**(m-1)-1) for m in range(3, t-23))
        closed = F(2)**(t-46)-F(2)**-20-F(2)**-23+F(2)**(3-t)
        require(lower == closed, 'geometric mean lower bound')
    # Finite geometric identities distinguish mass from the weighted kernel.
    for k in (3, 10, 30):
        total = sum(F(2)**(-m-21) for m in range(k+1, k+31))
        require(total == F(2)**(-k-21)*(1-F(2)**-30), 'clipped event tail')
    cycle_data = json.loads(asset.with_name('cycle_heads.json').read_text())
    require(len(cycle_data['source_blocks']) == 19 and
            cycle_data['source_blocks'].startswith('AAAB'), 'cycle-head source domain')
    require(len(cycle_data['heads']) == 2, 'two cycle-head inputs')
    for hit in cycle_data['heads']:
        head = verify(cycle_data['source_blocks'][3:], hit, hit['core'],
                      hit['native_v3'], reservoir=hit['reservoir'])
        require(head == hit['head'], 'retained complete cycle-reservoir head')
    print(f'Switched identity: {histories} whole ordinary histories; exact mean and event sums.')
