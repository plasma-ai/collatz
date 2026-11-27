"""Complete rank-bounded one/two-Q-parent tests at compressed hard roots.

Finite arithmetic decision only; no claim of an unbounded-depth cover.
"""
from .common import OUTPUT, record_check

from pathlib import Path
import json
import time

ROOT = OUTPUT
checks=0

def check(ok, why):
    global checks
    checks+=1
    record_check(ok, locals().get('why', locals().get('reason', locals().get('context', 'exact predicate'))))
    if not ok:
        raise AssertionError(why)

def v3(n):
    s=0
    while n%3==0:
        n//=3
        s+=1
    return s,n

def pi(n):
    z=n+1
    i=(z&-z).bit_length()-1
    z>>=i
    s,v=v3(z)
    return i+s,v

def q(x):
    j,v=x
    z=3**j*v-1
    z//=z&-z
    return pi(z)

def rho(x):
    return 2**x[0]*x[1]

def roots(x):
    j,v=x
    z=2*3**(j-1)*v
    for i in range(1,j+1):
        yield i,z-1
        if i<j:
            z=z//3*2

class Parents:
    def __init__(self,R):
        self.R=R
        self.L=(R-1).bit_length()
        self.cap=3**self.L
        self.max_a=(self.cap-2).bit_length()-1
        self.K=1
        while 2*3**(self.K-1)<=self.max_a:
            self.K+=1
        self.mod=3**self.K
        self.logs={}
        p=1
        for a in range(self.max_a+1):
            check(p not in self.logs, 'dyadic powers injective in needed range')
            self.logs[p]=a
            p=2*p%self.mod
        self.low_valuation_fallbacks=0
        self.log_candidates=0
        self.roots_seen=0

    def max_padding(self,r):
        z=(self.cap-2)//r
        return z.bit_length()-1 if z else -1

    def candidate(self,r,a):
        N=(r<<a)+1
        s,v=v3(N)
        if s and (v<<s)<self.R:
            return (s,v),{'root':r,'padding':a,'odds':s}
        return None

    def find(self,x):
        for i,r in roots(x):
            self.roots_seen+=1
            A=self.max_padding(r)
            if A<1 or r%3==0:
                continue
            # If S<K then even the a=1 rank is already >=R.
            if (2*r+1)*2**(self.K-1)>=self.R*3**(self.K-1):
                residue=(-pow(r%self.mod,-1,self.mod))%self.mod
                a=self.logs.get(residue)
                if a is None or not 1<=a<=A:
                    continue
                self.log_candidates+=1
                got=self.candidate(r,a)
                if got:
                    got[1]['fiber_index']=i
                    return got
            else:
                self.low_valuation_fallbacks+=1
                for a in range(1,A+1):
                    got=self.candidate(r,a)
                    if got:
                        got[1]['fiber_index']=i
                        return got
        return None

    def all(self,x):
        # Streaming enumeration; intermediate huge integers never accumulate.
        for i,r in roots(x):
            A=self.max_padding(r)
            N=r+1
            for a in range(1,A+1):
                N=2*N-1
                if N%3:
                    continue
                s,v=v3(N)
                if (v<<s)<self.R:
                    yield (s,v),{'fiber_index':i,'padding':a,'odds':s}

def small_complete_test():
    for R in (16,33,64,129):
        engine=Parents(R)
        possible=[]
        for p in range(1,R-1,2):
            if (p+1)%3:
                possible.append(pi(p))
        targets=set(q(x) for x in possible)
        targets.update((j,v) for j in range(1,4) for v in (1,5,7,11))
        for x in targets:
            expected={p for p in possible if q(p)==x}
            actual={p for p,_ in engine.all(x)}
            check(expected==actual, ('complete direct parent set',R,x))
            found=engine.find(x)
            check(bool(found)==bool(expected),('modular selector existence',R,x))
            if found:
                check(found[0] in expected,'selected actual parent')
        B=engine.cap
        middle=Parents(B)
        for x in targets:
            expected={p for p in possible if q(q(p))==x}
            actual=set()
            for z,_ in middle.all(x):
                actual.update(p for p,_ in engine.all(z))
            check(actual==expected, ('complete two-parent set',R,x))

def hard(l,d):
    started=time.monotonic()
    n=3**d
    M=4**(d+1)+1
    target=pi(M)
    R=n+1
    low=Parents(R)
    one=low.find(target)
    middle=Parents(low.cap)
    count=0
    witnesses=[]
    max_s=0
    for z,leg in middle.all(target):
        count+=1
        max_s=max(max_s,leg['odds'])
        got=low.find(z)
        if got:
            p,first=got
            check(rho(p)<R and q(p)==z and q(z)==target,'two-Q witness')
            # Witness stored by exact reconstructible parameters, not huge decimals.
            del first['root']
            witnesses.append({'first_leg':first,'second_leg':leg,
                              'parent_rank_bits':rho(p).bit_length()})
    one_data=None
    if one:
        p,leg=one
        del leg['root']
        check(rho(p)<R and q(p)==target,'one-Q witness')
        one_data={'leg':leg,'parent_rank_bits':rho(p).bit_length()}
    return {'l':l,'d':d,'u':1,'target':'pi(4^(d+1)+1)',
            'original_rank':'3^d+1','original_rank_bits':R.bit_length(),
            'target_rank_bits':rho(target).bit_length(),
            'one_Q_parent':one_data,'two_Q_parents':witnesses,
            'intermediate_parents_examined':count,'max_intermediate_odd_count':max_s,
            'modular_precision':low.K,'max_padding_bound':low.max_a,
            'intermediate_max_padding_bound':middle.max_a,
            'log_candidates':low.log_candidates,
            'fallbacks':low.low_valuation_fallbacks,
            'fiber_roots_tested':low.roots_seen,
            'elapsed_seconds':round(time.monotonic()-started,3)}

def main():
    small_complete_test()
    out={'scope':'Complete one/two-Q-parent search below original rank at two compressed roots only.',
         'small_case_checks':checks,'hard':[]}
    for l,d in ((3,5643),(4,50443)):
        row=hard(l,d)
        out['hard'].append(row)
        print(json.dumps(row),flush=True)
        (ROOT/'parents.json').write_text(json.dumps(out,indent=2)+'\n')
    out['checks']=checks
    (ROOT/'parents.json').write_text(json.dumps(out,indent=2)+'\n')
    print('checks',checks,flush=True)

if __name__=='__main__':
    main()
