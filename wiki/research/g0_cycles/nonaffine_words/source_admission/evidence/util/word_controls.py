"""Literal forward/inverse checks for the Boolean block transducer controls."""
from fractions import Fraction
from functools import reduce
from math import gcd
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(Path(__file__).resolve().parents[7]/'wiki/research/g0_cycles/nonaffine_words/native_traces/evidence/util'))
from arithmetic import carry, conductor, literal, need
from first_tests import bool_word


def rational_cycle(f, d=1, m=3):
    D = 2**sum(f)-m**len(f)
    x = Fraction(d*carry(f,m),D)
    xs = []
    for e in f:
        need(x.denominator % 2 and x.numerator % 2, 'odd rational phase')
        xs.append(x)
        y = m*x+d
        v = (abs(y.numerator)&-abs(y.numerator)).bit_length()-1
        need(v == e, 'literal rational valuation')
        x = y/2**e
    need(x == xs[0], 'literal rational return')
    return xs


def main():
    controls = [
        ('minus5',3,-1,[1,2]),
        ('minus17',3,-1,[1,1,1,2,1,1,4]),
        ('negative5',3,1,[1,2]),
        ('negative17',3,1,[1,1,1,2,1,1,4]),
        ('five13',5,1,[1,1,5]),
        ('five17',5,1,[1,3,3]),
        ('five_basic',5,1,[1,4]),
    ]
    out = []
    for name,m,d,w in controls:
        xs = literal(w,d,m)
        need(gcd(len(w),sum(w)) == 1, 'no original common block divisor')
        out.append(dict(name=name,m=m,d=d,word=w,phases=xs,domain=False))
    rational = []
    for name,w in [
        ('original',[1]*12+[2,3,7]),
        ('pair_terminal',[1,1,2,1,2,1,3,1,2,1,2,1,1,4,1]),
        ('large_exponent_source',[1,2,1,2,1,2,2,1,1,2,2,2,1,1,3]),
    ]:
        d=2428309
        literal(w,d)
        bits=sum(([1]+[0]*(e-1) for e in w),[])
        R=8
        tapes=[bits[i:i+R] for i in (0,R,2*R)]
        xor=[a^b^c for a,b,c in zip(*tapes)]
        need([a^b^c for a,b,c in zip(xor,tapes[1],tapes[2])] == tapes[0],
             'decorated XOR inverse reconstructs literal source word')
        for op in ('and','xor'):
            output=[reduce(lambda a,b:a&b,bs) for bs in zip(*tapes)] if op=='and' else xor
            f=bool_word(output)
            if f is None:
                rational.append(dict(name=name,op=op,target='zero'))
                continue
            ys=rational_cycle(f,d)
            rational.append(dict(name=name,op=op,word=f,conductor=conductor(f),
                                 target_anchor=str(ys[0]),positive=ys[0]>0,
                                 integer=all(y.denominator==1 for y in ys)))
    # f != (2) is insufficient unless f is required primitive.
    repeat=rational_cycle([2,2])
    need(repeat==[1,1], 'repeated fixed presentation control')
    return dict(ordinary_controls=out,rational_controls=rational,
                repeated_presentation=dict(word=[2,2],phases=list(map(str,repeat))))


if __name__=='__main__':
    out=main()
    (OUT/'word_controls.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
