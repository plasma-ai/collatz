"""First tests of a repeated-block / small-commutator coverage supplier."""
from fractions import Fraction as F
import json
from tools import Checker

CHECKER=Checker(quiet=True)


def need(value,label):
    if not CHECKER.check(label,bool(value)):
        raise ValueError(label)


def test(gs):
    word=[e for g in gs for e in [1]*(g-1)+[3]]
    K,E=len(word),sum(word)
    D=(1<<E)-3**K
    if D<=0:
        return dict(coasts=gs,positive=False)
    n,c=0,1
    for e in word:
        n,c=3*n+c*(e==3),c*(1<<e)
    v=F(n,D)
    wmin=None
    for g in gs:
        ww=v/(1<<(g-1))
        wmin=ww if wmin is None else min(wmin,ww)
        v=F(3**g,1<<(g+2))*v+F(1,8)
    need(v==F(n,D),'full closing row')
    if len(gs)==43:
        need(wmin>50,'length-147 control has minimum cofactor above fifty')
    high=wmin>=1
    out=dict(coasts=gs,K=K,E=E,high=high,min_cofactor=float(wmin))
    if not high:
        return out
    best=F(0)
    split=None
    factors=0
    repeated_contracting=0
    for rot in range(K):
        ww=word[rot:]+word[:rot]
        pref=[(1,0,1)]
        for e in ww:
            a,b,c=pref[-1]
            pref.append((3*a,3*b+c*(e==3),c*(1<<e)))
        for ell in range(1,K):
            block=ww[-ell:]
            aj,bj,cj=pref[K-ell]
            aa,bb,cc=pref[-1]
            a,c=aa//aj,cc//cj
            need((bb-a*bj)%cj==0,'suffix affine clearing')
            b=(bb-a*bj)//cj
            t=1
            while t*ell<K and ww[K-t*ell:K-(t-1)*ell if t>1 else K]==block:
                A,B,C=pref[K-t*ell]
                L=(c-a)*B+(A-C)*b
                need(L!=0,'primitive word has a nonzero fixed defect')
                z=abs(L)
                z >>= (z & -z).bit_length()-1
                while z%3==0:
                    z//=3
                ratio=F(D,z)
                factors+=1
                if t>1 and a<c:
                    repeated_contracting+=1
                if ratio>best:
                    best,split=ratio,[rot,ell,t]
                t+=1
    out.update(best_ratio=float(best),best_exact=[best.numerator,best.denominator],
               split=split,factors=factors,repeated_contracting=repeated_contracting)
    return out


def main():
    rows=[test([4,4,3,4,2])]
    for aa in [7,11,17]:
        rows.append(test([3+int((aa*i)%43<18) for i in range(43)]))
    mixed=[4,3,3,3,3,3,3,3,3,4,3,4,4,3,4,3,4,4,3,3,3,3,
           4,3,4,3,3,4,4,4,3,3,4,3,3,4,3,4,4,4,4,3,3]
    rows.append(test(mixed))
    for row in rows:
        need(row['positive'] if 'positive' in row else row['high'],
             'retained word is positive and high')
        num,den=row['best_exact']
        need(num>3*den,'each fixed word has a sufficient commutator bound')
    need(rows[0]['best_exact']==[5077565,1867],'small high word exact best bound')
    print(json.dumps(rows,indent=2))
    return CHECKER.finish()


if __name__=='__main__':
    raise SystemExit(main())
