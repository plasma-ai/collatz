"""First test of forcing a pair-group absolute-order exchange for odd k."""
from paths import ASSETS, write_result
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations,permutations
from math import lcm
import sys,json,random

sys.path.insert(0,str(Path(__file__).resolve().parent))
from first_tests import JC,need,v2
sys.path.insert(0,str(JC/'util'))
from relocation import rotated_build
from paired import period


def one(H,k,gamma=None,rev=None):
    gamma=gamma or [1]*H+[H+1];n=len(gamma);beta=gamma*k;t=len(beta)
    rev={t-1} if rev is None else rev
    rational,literal=rotated_build(H,beta,rev)
    if period(literal)!=2*t:return None
    f=lcm(*(x.denominator for pair in rational for x in pair))
    need(all((f*x).denominator==1 and int(f*x)%2 and f*x>0 for pair in rational for x in pair),'all ordinary inverse phases')
    B=1 << H;c=B-1
    W=[int(f*(l-B*s)) for l,s in rational]
    S=[f*(l+B*s) for l,s in rational]
    pairs=[]
    for u,v in combinations(range(k),2):
        def w0(i):return W[(i+u*n)%t]
        def w1(i):return W[(i+v*n)%t]
        def prod(i):return (w0(i)-w1(i))*(w0(i)+w1(i))
        differ=[i for i in range(t) if ((i+u*n)%t in rev)!=((i+v*n)%t in rev)]
        need(differ and len(differ)%2==0,'even nonzero pair flag count')
        ex=normal_ex=0;cuts=[]
        for ix,end in enumerate(differ):
            start=(differ[ix-1]+1)%t
            dest=(end+1)%t
            N=(end-start)%t+1
            A=sum(beta[(start+j)%t] for j in range(N))
            nxt=differ[(ix+1)%len(differ)]
            NN=(nxt-end)%t or t
            Anext=sum(beta[(end+1+j)%t] for j in range(NN))
            need(v2(w0(start)-w1(start))==A+1,'pair binary spacing')
            V=F(w0(end)+w1(end),2)
            need(V.denominator==1 and v2(3*int(V)-f*c)==beta[end]+Anext,'pair terminal clock')
            change=prod(start)*prod(dest)<0
            common=any(((start+j+u*n)%t in rev) and ((start+j+v*n)%t in rev) for j in range(N-1))
            ex+=change
            normal_ex+=change and not common
            cuts.append(dict(start=start,end=end,N=N,A=A,Anext=Anext,
                             product_sign=1 if prod(start)>0 else -1,exchange=change,common_reversal=common))
        pairs.append(dict(rows=[u,v],exchanges=ex,normal_exchanges=normal_ex,cuts=cuts))
    return dict(H=H,k=k,gamma=gamma,rev=sorted(rev),f=f,rank=2*t,
                total_pair_exchanges=sum(p['exchanges'] for p in pairs),
                normal_pair_exchanges=sum(p['normal_exchanges'] for p in pairs),pairs=pairs,
                W=W,S=[str(s) for s in S],
                source_pairs=[[str(f*x) for x in pair] for pair in rational])


def main():
    rows=[one(H,k) for H in (2,3,5) for k in (3,5,7)]
    rng=random.Random(20261027)
    tries=0
    while len(rows)<309 and tries<20000:
        tries+=1
        H=rng.choice((2,3,4,6));k=rng.choice((3,5,7))
        gamma=[rng.randrange(1,H+4) for _ in range(rng.randrange(2,7))]
        n=len(gamma)
        if period(gamma)!=n or 2**sum(gamma)<=3**n:continue
        high=[i for i,a in enumerate(gamma*k) if a>H]
        if not high:continue
        rev={i for i in high if rng.randrange(2)}
        if len(rev)%2==0:rev.symmetric_difference_update({high[-1]})
        row=one(H,k,gamma,rev)
        if row is not None:rows.append(row)
    # Cyclic pair-contact designs include common reversals inside every
    # pair's intervals. The fourth column flips all three rows, making
    # total parity odd. Unequal run lengths keep the sum base primitive.
    designed=0
    for H,lengths in ((3,(4,5,5,6)),(5,(7,8,9,10)),(8,(12,13,14,15))):
        for Ns in sorted(set(permutations(lengths))):
            gamma=[];high=[]
            for N in Ns:
                gamma += [1]*(N-1)+[H+1]
                high.append(len(gamma)-1)
            n=len(gamma)
            for flip_all in range(4):
                rev=set()
                jother=0
                for j,col in enumerate(high):
                    omit=None if j==flip_all else jother%3
                    if j!=flip_all:jother+=1
                    rev.update(col+r*n for r in range(3) if r!=omit)
                row=one(H,3,gamma,rev)
                if row is not None:rows.append(row);designed+=1
    failures=[r for r in rows if r['total_pair_exchanges']==0]
    no_normal=[r for r in rows if r['normal_pair_exchanges']==0]
    near_no_normal=[r for r in no_normal if sum(r['gamma'])<2*len(r['gamma'])]
    out=dict(tests=len(rows),designed_common_reversal_sources=designed,no_exchange_sources=len(failures),
             compact=min(failures,key=lambda r:r['f']) if failures else None,
             no_normal_exchange_sources=len(no_normal),
             compact_no_normal=min(no_normal,key=lambda r:r['f']) if no_normal else None,
             near_slope_no_normal=min(near_no_normal,key=lambda r:r['f']) if near_no_normal else None,
             summary=[{a:r[a] for a in ('H','k','f','rank','total_pair_exchanges','normal_pair_exchanges')} for r in rows])
    write_result('odd_pairs.json', out)
    print(json.dumps({k:v for k,v in out.items() if k not in ('compact','compact_no_normal','near_slope_no_normal','summary')},indent=2))
    if failures:
        print(json.dumps({k:v for k,v in out['compact'].items() if k not in ('pairs','source_pairs','W','S')},indent=2))
    if no_normal:
        print(json.dumps({k:v for k,v in out['compact_no_normal'].items() if k not in ('pairs','source_pairs','W','S')},indent=2))
    if near_no_normal:
        print(json.dumps({k:v for k,v in out['near_slope_no_normal'].items() if k not in ('pairs','source_pairs','W','S')},indent=2))

    return out


if __name__=='__main__':main()
