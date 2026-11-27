"""Exact author evidence for L12441.

Run from the repository root:
  uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12441_guarded_suffix_packet_payers/evidence/main.py

Checks both retained suffix words at two representatives of each guard,
the full source divisor and prefix, canonical power/nonpower prices, and all
four complete control cycles. Expected runtime below two seconds.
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


N0=181549864782
D=3**23
C0=452462283127
JS=1459496671757834122103436258709470307111638647474261862182822545006511862668855


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    ck=Checker()
    rows=json.loads((HERE/'assets/payer_words.json').read_text())
    expected=[(JS+2**256,1691,1,871,870),(JS+2**1160,1846,51,1017,966)]
    ck.check('exact_input_domain',len(rows)==2 and
             [(int(r['j']),r['i'],r['k'],r['source_odds'],r['donor_odds']) for r in rows]==expected)
    require(len(rows)==2,'two retained witnesses required')
    source_res=(-C0*pow(D,-1,2**40))%(2**40)
    w0=literal(source_res,34)
    ck.check('full_source_prefix',w0['word']=='OOE'*10+'EOOO' and
             w0['a']==23 and w0['beta']==C0-5*2**34 and
             pow(2,N0+36,3*D)==C0%(3*D) and pow(2,2*D,3*D)==1)
    for row,(j0,i,k,a,b) in zip(rows,expected):
        good=True
        for j in (j0,j0+2**(i-4)):
            N=N0+2*D*j;A=2*N//3+2
            z=pow(3,A,2**(i+3))
            x,y=literal(z-10,i),literal(3**k*z-1,i)
            rr=((pow(2,N+36,48*D)-C0)%(48*D))//D+1
            good=good and x['word']==row['source_tail'] and y['word']==row['donor_tail']
            good=good and x['a']==a and y['a']==b and a==b+k
            good=good and x['beta']-10*3**a==y['beta']-3**b==int(row['common_constant'])
            good=good and rr%16==12 and rr%3==1 and A+k<N-1
            good=good and pow(3,4*3**22*2**(i-4),2**i)==1
        ck.check(f'guarded_payer_{i}',good)
    N=N0+2*D*(JS+2**256);A=2*N//3+2;h=A+1
    qmod=((pow(2,h+2,144)-2)%144)//3
    ck.check('actual_nonpower_canonical_price',A%3==2 and h%2==1 and
             qmod%4==2 and qmod%3!=0 and h>3 and A+2<N-1)
    tests=True
    for hh in range(3,60,2):
        if (hh+1)%3==0:continue
        q=(2**(hh+2)-2)//3
        w=literal(q-1,2)
        tests=tests and w['word']=='OE' and w['endpoint']==2**hh-1
        tests=tests and q%3!=0 and q&(q-1)!=0 and q<2**(hh+1)
    ck.check('literal_nonpower_entrance',tests)
    ck.check('nonzero_full_defect_price_bound',N-A+33>=39 and C0<2**39
             and 2**36<D<2**37 and (2**37-D)*2**39>C0-D and N0>40)
    ck.check('complete_controls',controls()==4)
    return ck.finish()


if __name__=='__main__':raise SystemExit(main())
