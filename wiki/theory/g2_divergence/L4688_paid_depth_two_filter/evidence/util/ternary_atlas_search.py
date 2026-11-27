"""First mixed-depth atlas test with literal odd-denominator original guards."""
from fractions import Fraction as F
from pathlib import Path
from math import gcd
import json
from carry_checks import ev, require
from sparse_atlas_search import uniform
from excursion_reset import transition

HERE=Path(__file__).resolve().parents[1]/'output'
HERE.mkdir(exist_ok=True)


def valuation(n):
    if not n:
        return 100000
    n=abs(n)
    return (n & -n).bit_length()-1


def close(k,p,delta,q):
    queue=[(delta,q)]
    seen=set()
    rows=[]
    while queue and len(seen)<60:
        delta,q=queue.pop()
        if (delta,q) in seen:
            continue
        if not uniform(k,q):
            return None
        seen.add((delta,q))
        outs=[]
        for d in (0,3,4,5):
            nxt=transition(k,p,delta,q,d)
            if not uniform(k,nxt[1]):
                return None
            outs.append([d,nxt[0],str(nxt[1])])
            queue.append(nxt)
        rows.append([delta,str(q),outs])
    return rows if not queue else None


def main():
    rows=[]
    counts=[]
    for k in (4,7,10):
        for ell in (1,2):
            denom=3**ell
            refs=[F(-u,denom) for u in range(1,301) if u%3 and
                  valuation(denom-u)>=2 and uniform(k,F(-u,denom))]
            tested=0
            found=[]
            for p in range(1,(1 << k)*denom,2):
                if p%3==0:
                    continue
                for q in refs:
                    # Every source uses one fixed congruence of the original.
                    # p(n+5)+2^k*denom*q == 0 mod denom.
                    residue=(-5-(1 << k)*q.numerator*pow(p,-1,denom))%denom
                    require((p*(residue+5)+(1 << k)*q.numerator)%denom==0,'full ternary guard')
                    floor=(1 << 18)-5
                    lift=((residue-floor)*pow(1 << 18,-1,denom))%denom
                    n=floor+(1 << 18)*lift
                    a=F(p,(1 << k)*denom)
                    m=a*(n+5)+q
                    if m.denominator!=1 or m<=0 or m>=n or ev.price(int(m))>=ev.price(n):
                        continue
                    tested+=1
                    answer=close(k,p,-ell,q)
                    if answer is not None:
                        item=dict(k=k,p=p,ell=ell,q=str(q),original_modulus=denom,
                                  original_residue=residue,states=answer)
                        rows.append(item)
                        found.append(item)
            count=dict(k=k,ell=ell,refs=len(refs),tested=tested,found=found)
            counts.append(count)
            print(json.dumps(count),flush=True)
    (HERE/'ternary_atlas_search.json').write_text(json.dumps(dict(counts=counts,rows=rows),indent=2)+'\n')


if __name__=='__main__':
    main()
