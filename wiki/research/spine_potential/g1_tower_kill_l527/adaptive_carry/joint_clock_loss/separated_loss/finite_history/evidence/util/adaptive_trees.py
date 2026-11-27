"""Bounded construction of unrestricted full-history positive packet trees.

All accepted moves compare exact weighted prices. This is NOT a global
minimizer, unless the small all-subset DP separately certifies the same price.
"""
import json
import math
import random
from functools import lru_cache

from paths import ASSETS
from weighted_trees import HERE, actual_row, cheaper, comparison_controls, lg, need, normalized, out


class Trees:
    def __init__(self,xs):
        self.xs,self.g0=normalized(xs)
        self.n=len(self.xs)
        self.moves=0

    @lru_cache(8192)
    def mask(self,t):
        return 1 << t if isinstance(t,int) else self.mask(t[0]) | self.mask(t[1])

    @lru_cache(32768)
    def total_mask(self,m):
        return sum(x for i,x in enumerate(self.xs) if m >> i & 1)

    def total(self,t):
        return self.total_mask(self.mask(t))

    @lru_cache(8192)
    def outside_mask(self,m):
        return out(self.total_mask(m))

    @lru_cache(8192)
    def node(self,a,b):
        g=math.gcd(self.total_mask(a),self.total_mask(b))
        og=out(g)
        return (self.total_mask(a)+self.total_mask(b))//g, \
            (self.outside_mask(a)//og)*(self.outside_mask(b)//og),og

    @lru_cache(8192)
    def cost(self,t):
        if isinstance(t,int):
            return 1,1,1
        a,b=t
        Ha,Va,Ga=self.cost(a)
        Hb,Vb,Gb=self.cost(b)
        H,V,G=self.node(self.mask(a),self.mask(b))
        return Ha*Hb*H,Va*Vb*V,Ga*Gb*G

    def all_rotations(self,t):
        if isinstance(t,int):
            return
        a,b=t
        if not isinstance(a,int):
            c,d=a
            yield (c,(d,b)),self.rotation_ratio(c,d,b)
            yield (d,(c,b)),self.rotation_ratio(d,c,b)
        if not isinstance(b,int):
            c,d=b
            hn,vn,hd,vd=self.rotation_ratio(a,c,d)
            yield ((a,c),d),(hd,vd,hn,vn)
            hn,vn,hd,vd=self.rotation_ratio(a,d,c)
            yield ((a,d),c),(hd,vd,hn,vn)
        for z,r in self.all_rotations(a):
            yield (z,b),r
        for z,r in self.all_rotations(b):
            yield (a,z),r

    def rotation_ratio(self,a,b,c):
        # Exact ratio for ((a,b),c) -> (a,(b,c)); unchanged nodes cancel.
        A,B,C=map(self.total,(a,b,c))
        L,R=A+B,B+C
        g1,g2=math.gcd(A,B),math.gcd(L,C)
        g3,g4=math.gcd(B,C),math.gcd(A,R)
        hn,hd=R*g1*g2,L*g3*g4
        vn,vd=out(R)*out(g1)**2*out(g2)**2,out(L)*out(g3)**2*out(g4)**2
        gh,gv=math.gcd(hn,hd),math.gcd(vn,vd)
        return hn//gh,vn//gv,hd//gh,vd//gv

    def descent(self,t,limit=120):
        steps=0
        while steps < limit:
            best=t
            rb=(1,1,1,1)
            for z,(hn,vn,hd,vd) in self.all_rotations(t):
                if cheaper((hn*rb[2],vn*rb[3]),(hd*rb[0],vd*rb[1])):
                    best,rb=z,(hn,vn,hd,vd)
            if best==t:
                break
            old=self.cost(t)
            new=self.cost(best)
            need(new[0]*rb[2]==old[0]*rb[0] and new[1]*rb[3]==old[1]*rb[1],
                 'exact accepted rotation ratio')
            t=best
            steps+=1
        self.moves+=steps
        return t,steps,steps==limit

    def greedy(self):
        forest=list(range(self.n))
        while len(forest)>1:
            best=None
            for i in range(len(forest)):
                for j in range(i+1,len(forest)):
                    a,b=forest[i],forest[j]
                    H,V,_=self.node(self.mask(a),self.mask(b))
                    if best is None or cheaper((H,V),best[0]):
                        best=((H,V),i,j)
            _,i,j=best
            a,b=forest[i],forest[j]
            forest=[t for k,t in enumerate(forest) if k not in (i,j)]+[(a,b)]
        return forest[0]

    def run(self,seed=3792,restarts=12,known=None):
        rng=random.Random(seed)
        initial=[self.greedy()]
        if known is not None:
            initial.append(known)
        # Prefix, suffix, and random balanced decompositions use the whole row.
        t=0
        for j in range(1,self.n):
            t=(t,j)
        initial.append(t)
        t=self.n-1
        for j in range(self.n-2,-1,-1):
            t=(j,t)
        initial.append(t)
        for _ in range(restarts):
            fs=list(range(self.n))
            rng.shuffle(fs)
            while len(fs)>1:
                fs=[(fs[j],fs[j+1]) if j+1<len(fs) else fs[j]
                    for j in range(0,len(fs),2)]
            initial.append(fs[0])
        best=None
        capped=0
        for t in initial:
            t,steps,cap=self.descent(t)
            capped+=cap
            if best is None or cheaper(self.cost(t)[:2],self.cost(best)[:2]):
                best=t
        H,V,G=self.cost(best)
        X=sum(self.xs)
        L=math.prod(out(x) for x in self.xs)
        need(H*L==X*V*G,'full coherent ledger with all gcds')
        need(self.mask(best)==(1 << self.n)-1,'all original leaves')
        # Disjointness is maintained by every construction and rotation.
        def leaves(t):
            return [t] if isinstance(t,int) else leaves(t[0])+leaves(t[1])
        need(sorted(leaves(best))==list(range(self.n)),'each leaf once')
        N=(X & -X).bit_length()-1
        S,J=lg(H),lg(V)-lg(L)
        return dict(n=self.n,N=N,S=S,J=J,G=lg(G),Phi=N-lg(L),
                    weighted=.01*S+J,weighted_over_N=(.01*S+J)/N,
                    starts=len(initial),accepted_moves=self.moves,capped=capped,
                    tree=best,seed=seed)


def main():
    comparison_controls()
    records=[]
    controls=json.loads((HERE/'weighted_trees.json').read_text())

    def interval_tree(t):
        if all(isinstance(v,int) for v in t):
            need(t[1]==t[0]+1,'one interval leaf')
            return t[0]
        return tuple(interval_tree(v) for v in t)

    for kind in ('regular','burst'):
        full=actual_row(kind,32)
        for k in (8,16,32):
            ch=actual_row(kind,k,full['banks'][0])
            interval=next(v for v in controls if v.get('kind')==kind and v.get('k')==k and v['mode']=='interval')
            r=Trees(ch['terms']).run(known=interval_tree(interval['tree']))
            r.update(kind=kind,k=k)
            if k==8:
                opt=next(v for v in controls if v.get('kind')==kind and v.get('k')==k and v['mode']=='all')
                # Numerical report only; global optimality remains the DP's warrant.
                r['gap_from_exact_DP']=r['weighted']-opt['weighted']
                need(r['gap_from_exact_DP']>=-1e-8,'construction does not beat exact optimum')
            records.append(r)
            (HERE/'adaptive_trees.json').write_text(json.dumps(records,indent=2)+'\n')
            print(json.dumps({a:b for a,b in r.items() if a!='tree'}),flush=True)
    seq=json.loads((ASSETS/'beam_64.json').read_text())['cycle']
    for repeats in (1,2):
        cyc=seq*repeats
        D=sum(e['D'] for e in cyc)
        xs=[3**D]
        N=0
        for e in cyc:
            D-=e['D']
            xs.append((3**D*int(e['C'])) << N)
            N+=e['K']
        interval=next(v for v in controls if v.get('kind')=='beam_cycle' and v.get('repeats')==repeats)
        r=Trees(xs).run(known=interval_tree(interval['tree']))
        r.update(kind='beam_cycle',repeats=repeats)
        records.append(r)
        (HERE/'adaptive_trees.json').write_text(json.dumps(records,indent=2)+'\n')
        print(json.dumps({a:b for a,b in r.items() if a!='tree'}),flush=True)
    (HERE/'adaptive_trees.json').write_text(json.dumps(records,indent=2)+'\n')


if __name__=='__main__':
    main()
