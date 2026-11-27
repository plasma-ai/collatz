"""Exact author evidence for L12444.

Run from the repository root:
  uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12444_priced_negative_power_exclusion/evidence/main.py

Completely replays all 106 cheaper canonical heads below 320, the
source 719 and the only three possible rational preludes. Checks retained
literal words and all four complete controls. Runtime below one second.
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



def extract(m):
    n,d=1-3**m,m
    word=''
    while d:
        require(len(word)<2*m*m,'rational prelude bound exhausted')
        if n%2:
            n=(n+3**(d-1))//2;d-=1;word+='O'
        else:n//=2;word+='E'
    return n,word


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    ck=Checker()
    data=json.loads((HERE/'assets/charge_words.json').read_text())
    rows=data['canonical_heads'];expected=[q for q in range(2,320,2) if q%3]
    require([r['Q'] for r in rows]==expected,'complete canonical price domain')
    for row in rows:
        r=literal(row['Q']-1)
        require((r['s'],r['a'],r['word'],r['s']-2*r['a'])==
                (row['s'],row['a'],row['word'],row['d']),'canonical charge witness')
    ck.check('complete_charge_minimum',len(rows)==106 and min(r['d'] for r in rows)==-12 and
             [r['Q'] for r in rows if r['d']==-12]==[28])
    src=literal(719)
    ck.check('source_terminal_charge',(src['s'],src['a'])==(35,16) and
             12-src['s']+2*src['a']==9 and 12-9==3)
    require([r['m'] for r in data['preludes']]==[1,2,3],'all residual exponents')
    for r in data['preludes']:
        p,word=extract(r['m'])
        require(p==r['p'] and len(word)==r['tau'] and word==r['word'],
                'retained rational prelude')
        x=Fraction(1,3**r['m'])-1
        for ch in word:
            require(x.denominator%2 and x.numerator%2==(ch=='O'),'native rational parity')
            x=(3*x+1)/2 if ch=='O' else x/2
        require(x==p,'ordinary entrance')
    ck.check('all_price_compatible_preludes_fail',
             [(r['p'],r['tau']) for r in data['preludes']]==[(0,2),(1,5),(1,5)])
    ck.check('complete_controls',controls()==4)
    return ck.finish()


if __name__=='__main__':raise SystemExit(main())
