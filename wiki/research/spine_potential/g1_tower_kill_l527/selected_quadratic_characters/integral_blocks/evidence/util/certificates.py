"""Replay retained full-cap and prefix-square witnesses without LLL search."""
import json
import math
from fractions import Fraction as Q

from flint import fmpz_mat

from .common import ASSETS, need
from .cap_lifts import cap_basis
from .lattice import Source, I_value, integer_source, wnorm
from .literal_words import literal, realize
from .pd_density import bursts, depth


def check_form(A, caps, src, N, price, value=None):
    need(len(A)==3,'three coefficient arrays')
    for j,p in enumerate(A):
        need(all(type(a) is int for a in p),'integral coefficients')
        need(not any(p[caps[j]+1:]),'complete native or intermediate degree cap')
    need(not any(src.series(A,N)),'all contact coefficients vanish')
    need(wnorm(A)==Q(price),'complete exact weighted price')
    I=I_value(A,src.C,max(caps)+1)
    need(I!=0,'original source value escapes')
    if value is not None:
        need(I==int(value),'original cleared source integer')


def cap_blocks():
    rows=json.loads((ASSETS/'cap_blocks.json').read_text())
    need([(r['C'],r['m'],r['o']) for r in rows]==
         [(231,3,1),(231,3,0)]+[(28,56,o) for o in range(6,-1,-1)],
         'full small and C28 cap-block coverage')
    for row in rows:
        C,m,o=row['C'],row['m'],row['o']
        c,actual_C,_=integer_source(C-1,2*m+5)
        need(actual_C==C,'unchanged positive integer source')
        src=Source(c,C)
        caps=(m-1+o,m-2,m-2-o)
        need(tuple(row['caps'])==caps,'exact cap exchange')
        basis=cap_basis(src,caps,2*m-2)
        need(len(basis)==row['rank'],'entire contact rank')
        if C==28:
            d=max(caps)
            image=fmpz_mat([[sum(x*2**a*3**(d-a) for a,x in enumerate(p)) for p in A] for A in basis])
            need(image.rank()==3,'complete C28 point image has rank three at every cap stage')
            M=sum(Q(x)*Q(2,3)**a for a,x in enumerate(c[:m-1]))
            p0,p1,p2=[sum(Q(x)*Q(2,3)**a for a,x in enumerate(p)) for p in row['witness']]
            t=(p0+M*p1+M*M*p2,-p1-2*M*p2,p2)
            need(not (all(x>=0 for x in t) or all(x<=0 for x in t)), 'retained C28 selected witness and its negative miss the stricter tail cone')
        width=max(caps)+1
        g=math.gcd(*(I_value(A,C,width) for A in basis))
        need(g==int(row['g']),'whole source-image ideal')
        need(Q(row['lower'])==Q(g,3**(width-1)*C*C),'full source-image norm floor')
        check_form(row['witness'],caps,src,2*m-2,row['upper'])
        need(Q(row['upper'])>=Q(row['lower']),'floor and witness price consistent')
    c28=rows[2:]
    need(Q(c28[1]['lower'])/Q(c28[0]['upper'])>Q(4,3),'one unrestricted exchange costs more than four thirds')
    need(Q(c28[-1]['lower'])/Q(c28[0]['upper'])>Q(605916,10000),'six-exchange ratio exceeds stated lower bracket')
    need(Q(c28[-1]['upper'])/Q(c28[0]['lower'])<Q(1257489,10000),'six-exchange ratio below stated upper bracket')
    need(Q(c28[4]['upper'])/Q(c28[3]['lower'])<Q(531,1000),'new direction gives a genuine selected saving')


def prefix_square_paths():
    rows=json.loads((ASSETS/'prefix_square_paths.json').read_text())
    word,starts,_,_=bursts(5)
    ds=depth(word)
    C=realize(word)+1
    c=literal(word)
    actual,actual_C,_=integer_source(C-1,sum(word))
    need(actual_C==C and actual==c[:sum(word)],'one actual complete literal prefix')
    src=Source(c,C)
    need([r['m'] for r in rows]==[5,14,26],'all three affordable-endpoint tests')
    for s,row in zip(starts[:3],rows):
        U=sum(word[:s+ds[s]])
        N=2*(U//2)
        m=N//2+1
        D=sum(bool(v) for v in c[:N])
        M=sum(Q(v)*Q(2,3)**k for k,v in enumerate(c[:m-1]))
        need(int(row['C'])==C and C.bit_length()==295,'same 295-bit finite realizer at every order')
        need((row['pd_start'],row['odd_endpoint'],row['m'],row['D'])==(s,U,m,D),'exact pd-endpoint and deposit conversion')
        need(Q(row['seed_norm'])==(1+M)**2,'full half-prefix-square seed price')
        stages=row['stages']
        need([q['o'] for q in stages]==list(range(m-2,-1,-1)),'every stage of the integral cap path')
        for q in stages:
            need(not q.get('absent',False),'retained finite selected stage exists')
            o=q['o']; caps=(m-1+o,m-2,m-2-o)
            check_form(q['form'],caps,src,N,q['price'],q['I'])
        allowance=(1+M)**2*Q(4,3)**D
        need(Q(row['tested_allowance'])==allowance,'unmodified proposed endpoint allowance')
        need(Q(stages[-1]['price'])<=allowance,'finite whole-block price passes its proposed allowance')


def main():
    cap_blocks()
    prefix_square_paths()
