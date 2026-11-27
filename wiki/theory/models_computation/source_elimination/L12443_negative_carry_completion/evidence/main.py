"""Exact author evidence for L12443.

Run from the repository root:
  uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12443_negative_carry_completion/evidence/main.py

Checks all edges of the retained 328-state potential/affine-bound
certificate, all ordinary inputs through 242, the complete 719 calibration,
18 Cantor macro words, actual packet exits and reanchoring price, and four
full sign/multiplier controls. Runtime below two seconds.
All arithmetic is integer/rational, with no external inputs. Required assets
are read relative to this file. Every failed obligation exits nonzero under
Python -O. The infinite mathematical statements are proved in _proof.md;
these finite checks confer no independent review tier.
"""

from pathlib import Path
from fractions import Fraction
import json

from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent

def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def literal(x, length=None, m=3, kappa=1):
    initial=x
    s=a=beta=0
    letters=[]
    values=[x]
    while (length is None and x!=1) or (length is not None and s<length):
        bit=x%2
        if bit:
            x=(m*x+kappa)//2
            beta=m*beta+kappa*2**s
            a+=1
        else:
            x//=2
        letters.append('O' if bit else 'E')
        s+=1
        values.append(x)
        require(2**s*x==m**a*initial+beta, 'native affine identity')
        require(s<100000, 'literal replay cap exhausted')
    return dict(s=s,a=a,beta=beta,word=''.join(letters),endpoint=x,values=values)


def controls():
    for m,kappa,seed,L in ((3,-1,5,3),(3,-1,17,11),(5,1,13,7),(5,1,17,7)):
        r=literal(seed,L,m,kappa)
        require(r['endpoint']==seed and 1 not in r['values'], 'complete control cycle')
    return 4


def step(d,c,b):
    if c%2==0:
        dd,cc=d,c//2 if b==0 else (3*c+1-3**d)//2
    elif b==0:
        dd,cc=d+1,(3*c+1)//2
    elif d:
        dd,cc=d-1,(c-3**(d-1))//2
    else:
        dd,cc=1,(1-3*c)//2
    return dd,abs(cc) if dd==0 else cc


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    ck=Checker()
    data=json.loads((HERE/'assets/certificates.json').read_text())
    cert=data['finite_certificate']
    rows=cert['states'];index={(r['d'],r['c']):r for r in rows}
    states={(d,c) for d in range(1,5) for c in range(-82,0)}
    require(len(rows)==328 and set(index)==states,'complete finite-region domain')
    edges=0
    for d,c in states:
        for b in (0,1):
            end=step(d,c,b)
            if end not in states:continue
            u,v=index[d,c],index[end]
            require(5*b-3<=v['P']-u['P'],'integer potential edge')
            require((3 if b else 1)*u['K']+b<=2*v['K'],'affine bound edge')
            edges+=1
    ck.check('finite_certificate',edges==cert['edges'] and
             min(r['P'] for r in rows)==0 and max(r['P'] for r in rows)==16
             and max(r['K'] for r in rows)==71 and
             max(3**r['d']*r['K']+r['c'] for r in rows)==242)
    ck.check('long_clock_contraction',2*27**5<32**5)
    stops=[literal(n)['s'] for n in range(1,243)]
    ck.check('complete_small_ordinary_range',max(stops)==81==cert['maximum_ordinary_stopping_clock'])
    cal=data['calibration'];x,y,d=410,3644,2
    for row in cal['states']:
        c=y-3**d*x
        require(row['X']==x and row['Y']==y and row['d']==d and row['c']==c,
                'calibration values and relation')
        require((d,c) in states and x!=y,'calibration region and unequal values')
        bx,by=x%2,y%2
        x=(3*x+1)//2 if bx else x//2
        y=(3*y+1)//2 if by else y//2
        d+=by-bx
    ck.check('terminal_opposite_phases',cal['states'][-1]['peak_clock']==34 and
             (x,y,d)==(2,1,1) and step(2,-7,1)==(1,-5) and step(1,-5,0)==(2,-7))
    a,b=literal(319),literal(127)
    lead=2**b['s']*3**a['a']*319-2**a['s']*3**b['a']*127
    constant=2**b['s']*a['beta']-2**a['s']*b['beta']
    ck.check('full_original_numeric_merger',(a['s'],b['s'])==(37,31) and
             a['word']==cal['source_word'] and b['word']==cal['donor_word'] and
             lead==int(cal['lead'])!=0 and constant==int(cal['constant']) and lead+constant==0)
    cantor=data['cantor'];cs={tuple(s) for s in cantor['states']}
    require(len(cs)==9 and len(cantor['transitions'])==18,'Cantor graph domain')
    seen=set()
    for r in cantor['transitions']:
        state=tuple(r['start']);start=state;word=r['word']
        for bit in word:
            state=step(*state,int(bit))
            require(state in states,'Cantor macro stays in region')
        require(state==tuple(r['end']) and state in cs and len(word)>=2 and word.count('1')==1,
                'Cantor macro endpoint and contraction')
        seen.add((start,r['choice']))
    ck.check('complete_two_choice_macro_graph',seen=={(s,b) for s in cs for b in (0,1)})
    JS=1459496671757834122103436258709470307111638647474261862182822545006511862668855
    expected=[0,JS,JS+2**256,JS+2**1160]
    for r,j in zip(data['packet']['exits'],expected):
        require(int(r['j'])==j,'fixed ordinary parameter')
        N=181549864782+188286357654*j;A=2*N//3+2
        z=pow(3,A,2**68);x=(9*z-1)//16;state=(2,-46);bits=''
        for t in range(64):
            bit=x%2;bits+=str(bit)
            x=(3*x+1)//2 if bit else x//2
            state=step(*state,bit)
            if state not in states:break
        else:raise RuntimeError('first-exit cap exhausted')
        require((5+t,*state,bits)==(r['peak_clock'],r['d'],r['c'],r['bits']),
                'actual first region exit')
    ck.check('fixed_source_counterexamples',len(data['packet']['exits'])==4)
    A=121033243190;z=pow(3,A,2**68)
    X=(81*z+151)//128;Y=(81*z-745)//128;q=3*X-Y
    Q=2*(q+1)//3
    ck.check('exact_canonical_reanchoring',128*X==81*z+151 and Y==X-7 and
             64*q==81*z+599 and q%2==1 and (q+1)%3==0 and (q+1)%9!=0 and
             32*Q==27*z+221 and Q%2==0 and Q%3!=0 and 3**2>2**3)
    for r in data['controls']:
        m,kappa,seed,L=r['m'],r['kappa'],r['seed'],r['L']
        w=literal(seed,L,m,kappa);xs=w['values'];ys=xs[1:]+[xs[1]];d=2
        for t,row in enumerate(r['states']):
            c=ys[t]-m**d*xs[t]
            require(row==dict(d=d,c=c,X=xs[t],Y=ys[t]) and d>0 and c<0,
                    'complete signed pair control')
            d+=ys[t]%2-xs[t]%2
        require(d==2 and w['endpoint']==seed and 1 not in xs and
                (m**w['a']>2**L)==(kappa==-1),'control sign boundary')
    ck.check('complete_controls',len(data['controls'])==4 and controls()==4)
    return ck.finish()


if __name__=='__main__':raise SystemExit(main())
