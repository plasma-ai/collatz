"""Find a positive native joint compensation with both local debts unpaid."""
from itertools import combinations
from math import gcd, lcm
from fractions import Fraction as F
from pathlib import Path
import json
from transports import carry, disc, canon, orbit, need, support

def comps(A,l):
    for cuts in combinations(range(1,A),l-1):
        c=(0,)+cuts+(A,)
        yield tuple(c[i+1]-c[i] for i in range(l))

def search():
    checked=0; passed=0; single_duplicates=0; first=None
    for l,A in ((5,8),(6,10),(8,13),(9,15),(10,16)):
        D=2**A-3**l
        for w in comps(A,l):
            if canon(w)!=w or any(w==w[d:]+w[:d] for d in range(1,l)):
                continue
            base=orbit(w)
            if min(base)<5:
                continue
            cw=carry(w); k=D//gcd(D,cw)
            if k==D:
                continue
            eff=D//gcd(D,k)
            for i,j,h in combinations(range(1,l),3):
                a,b,c,d=w[:i],w[i:j],w[j:h],w[h:]
                target=b+a+d+c
                if canon(target)==canon(w):
                    continue
                dl=3**(len(c)+len(d))*(disc(b)*carry(a)-disc(a)*carry(b))
                dr=2**(sum(a)+sum(b))*(disc(d)*carry(c)-disc(c)*carry(d))
                need(carry(target)-cw==dl+dr,'joint identity')
                checked+=1
                if (dl+dr)%eff or dl%eff==0 or dr%eff==0:
                    continue
                passed+=1
                z=orbit(target)
                if max(z)>=max(base):
                    continue
                xs=[x*k for x in base]; zs=[x*k for x in z]
                need(all(x.denominator==1 for x in xs+zs),'native closed words')
                need(all(x>0 and x.numerator%2 for x in xs+zs),'positive odd states')
                need(all(target!=target[r:]+target[:r] for r in range(1,l)),
                     'primitive target word')
                result=dict(w=w,target=target,blocks=[a,b,c,d],D=D,k=k,eff=eff,
                            deltas=[dl,dr],residues=[dl%eff,dr%eff],
                            source=list(map(str,xs)),target_states=list(map(str,zs)),
                            source_max=str(max(xs)),target_max=str(max(zs)),
                            normalized_min=str(min(base)),
                            new_support=sorted(support(zs)-support(xs)),
                            checks=checked,passed=passed)
                single_targets=set()
                for r in range(l):
                    rw=w[r:]+w[:r]
                    for s in range(1,l-1):
                        for t in range(s+1,l):
                            single_targets.add(canon(rw[:s]+rw[t:]+rw[s:t]))
                result['also_single_swap']=canon(target) in single_targets
                if result['also_single_swap']:
                    single_duplicates+=1
                    if first is None:
                        first=result
                    continue
                result['single_duplicates']=single_duplicates
                result['first_joint_witness']=first
                print(json.dumps(result),flush=True)
                return result
        print('completed clock',l,A,'checks',checked,'passed',passed,flush=True)
    return dict(checks=checked,passed=passed,found=False,
                single_duplicates=single_duplicates,first_joint_witness=first)

if __name__=='__main__':
    res=search()
    (Path(__file__).resolve().parents[1]/'output'/f'{Path(__file__).stem}.json').write_text(json.dumps(res,indent=2)+'\n')
