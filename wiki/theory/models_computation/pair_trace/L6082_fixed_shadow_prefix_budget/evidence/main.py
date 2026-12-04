"""Verify a symbolic positive-integer counterexample, without expanding its bits.

Command: uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6082_fixed_shadow_prefix_budget/evidence/main.py
Exact integers/Fraction, standard library and tools. Under one second/2 GiB.
Full and quick coincide. Checks complete affine heads and conductors;
the prose proves the arbitrary-length repeated-block identities.
"""
import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path
from tools import Checker, evidence_parser
HERE=Path(__file__).resolve().parent

def info(word):
    carry=odd=0
    for j,bit in enumerate(word):
        if bit=='1': carry=3*carry+2**j; odd+=1
    return len(word),odd,carry

def replay(checker,x,word):
    for bit in word:
        checker.check('literal positive head bit',x>0 and x%2==int(bit))
        x=(3*x+1)//2 if x%2 else x//2
    return x

def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    c=Checker(); a=json.loads((HERE/'assets/counterexample.json').read_text())
    r,N,q,J=(a[k] for k in ('r','N','q','J'))
    den,k,D=(a[k] for k in ('denominator','source_numerator_constant','donor_carry'))
    c.check('complete fixed exponent',r==3282389433377550124038783591 and N==18+3*r and N>=21)
    c.check('source constants',den==3**12 and (k,D,q,J)==(2879413,2712757,110,27))
    c.check('original head',(info(a['U']))==(18,12,1568693))
    c.check('donor head',info(a['V'])==(19,12,D))
    c.check('rational source equation',k==5*2**18+1568693)
    c.check('quarter source equation',4*D==k+15*den)
    c.check('full ternary conductor',(q*pow(2,N,den)-k)%den==0)
    c.check('full binary tail conductor',(q*pow(9,r,8**J)+2)%8**J==0)
    c.check('CRT reconstruction',(a['r3'],a['order3'],a['r2'],a['order2'])==(82437,118098,4717396380086064677479,2**77))
    c.check('both exponent classes',(r-a['r3'])%a['order3']==0 and (r-a['r2'])%a['order2']==0 and gcd(a['order2'],a['order3'])==2)
    c.check('primitive complete forms',gcd(den,k)==gcd(den,D)==1 and q==2*55)
    # Compute the quotient residue using the whole denominator, never by
    # cancelling an unlicensed digit or allocating an N-bit integer.
    mod=den*2**23
    numerator=(q*pow(2,N,mod)-k)%mod
    c.check('quotient residue divisibility',numerator%den==0)
    nres=numerator//den
    c.check('source guard',nres%512==507 and (nres-15)%4==0)
    replay(c,nres+2**23,a['U'])
    replay(c,(nres+2**23-15)//4,a['V'])
    c.check('no prefix clock dip',F(3,4)*F(9,8)**3>1)
    x=q; P=0; first_one=None
    for t in range(82):
        if x==1 and first_one is None: first_one=t
        if t==81: break
        P+=x%2; x=(3*x+1)//2 if x%2 else x//2
    c.check('short terminal orbit',(x,P,first_one)==(a['terminal_endpoint'],a['terminal_odd_count'],72))
    c.check('strict completion failure',a['terminal_time']==81 and F(x*2**81,3**P)>442)
    c.check('covers tested original time',3*J>=81-2)
    c.check('full residual in comparison',7*den-k==840674 and 2**19*2>840674)
    # Rational third-source head is a distinct perturbation, not a failure.
    z=F(-k,den); y=(11*z-57)/16; w=''
    while y.denominator!=1 and len(w)<100:
        b=y.numerator%2;w+=str(b);y=(3*y+1)/2 if b else y/2
    c.check('distinct third-source endpoint',y==1 and w=='1011010110001110000100101')
    for d,sign,start,clock in ((3,-1,5,F(9,8)),(3,-1,17,F(2187,2048)),(5,1,13,F(125,128)),(5,1,17,F(125,128))):
        x=start; ell=odd=0
        while ell==0 or x!=start:
            odd+=x%2; x=(d*x+sign)//2 if x%2 else x//2;ell+=1
            if ell>100: raise RuntimeError('control cycle did not close')
        c.check('signed cycle and exact clock',F(d**odd,2**ell)==clock)
    c.check('five-map shadow guard fails',(5*123+1)//2==308 and 308!=185)
    return c.finish()

if __name__=='__main__':
    raise SystemExit(main())
