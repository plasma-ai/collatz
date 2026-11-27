"""Exact calibration, literal-return and claimed counting-barrier tests."""
import json
import sys
from fractions import Fraction
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHARED = HERE.parents[2]
sys.path.insert(0,str(SHARED / 'balanced_returns/evidence/util'))
from algebra import source,normalize,prefixes


def require(b,s):
    if not b:
        raise ValueError(s)


def main():
    bound=1200000
    max_steps=0
    checked=0
    for n in range(3,bound,2):
        x,steps=n,0
        while x>=n:
            x=x//2 if x%2==0 else (3*x+1)//2
            steps+=1
            require(steps<=10000,'first-descent cap exhausted')
        max_steps=max(max_steps,steps)
        checked+=1
    require(checked==599999,'all specified odd starts')
    base_bound=Fraction(17*2**27,3*(2**27-3**17))
    require(base_bound<150,'exact elementary bound for the entire base lane family')
    long=json.loads((SHARED/'adaptive_arity/evidence/assets/word.json').read_text())
    require(len(long)==15601 and sum(long)==24727,'held long critical source')
    D=2**24727-3**15601
    low=15601*3**15600//D
    require(low>bound,'the long fixture cell is critical by an exact lower bound')
    old=[2,5,1,1,1,1,1,1];new=[2,1,2,1,2,1,2,2]
    w,eps,f=normalize(old);dd,nn,y=source(w);dd2,nn2,z=source(new)
    T=prefixes(eps);S=prefixes(new)
    r=[2+S[i]-T[i] for i in range(8)]
    ff=[2**a for a in r]
    u=[a*b-c*d for a,b,c,d in zip(f,y,ff,z)]
    require(dd==dd2 and w==old and all(v.denominator==1 and v>0 for v in u)
            and max(z)<max(y),'full-support exact descending literal return')
    require(all(ff[i]==f[i]+3*u[i]-2**eps[i]*u[(i+1)%8] for i in range(8)),
            'every returned row and closure')
    require(4*nn2==nn-dd*u[0],'dyadically scaled numerator relation')
    # Test the asserted universal square-root lower bound for the error.
    numerators=[]
    for cuts in combinations(range(1,5),2):
        c=(0,)+cuts+(5,)
        word=[c[i+1]-c[i] for i in range(3)]
        d,n,_=source(word)
        require(d==5,'counting cell denominator')
        numerators.append(n)
    zeros=sum(n%5==0 for n in numerators)
    error=abs(Fraction(zeros)-Fraction(len(numerators),5))
    require(len(numerators)==6 and zeros==0 and error*error<6,
            'square-root error is not a universal lower bound')
    data=dict(first_descent=dict(bound=bound,odd_starts=checked,max_steps=max_steps),
              lane_upper_bound=str(base_bound),long_cell_lower_floor=low,
              literal_return=dict(r=r,u=[int(a) for a in u],maxima=[str(max(y)),str(max(z))]),
              character_count=dict(K=3,E=5,D=5,words=6,zeros=zeros,error=str(error)))
    require(max_steps == 224, 'maximum first-descent length in the specified domain')
    return data


if __name__=='__main__':
    print(json.dumps(main(), indent=2))
