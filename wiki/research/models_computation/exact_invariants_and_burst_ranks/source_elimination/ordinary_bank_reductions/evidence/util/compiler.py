"""Compile all initial bulk cuts and all odd inverse lengths at fixed E budget.

Before crossing the remaining ternary reserve, the shifted state is
2^(N+R-d)*3^d-H, with arbitrary remaining d>=0. It is represented by H,
the consumed O count u, and one inverse word; m=u+d is the original cut.
After crossing, it is (2^(N+a)+B)/3^k. Every branch is exact. A state cap
means only the preceding completed E layers are exhaustive.
"""
import json
from functools import lru_cache
from pathlib import Path
import sys
import time

from .family import need


def v3(x):
    need(x!=0,'nonzero ternary valuation input')
    k=0
    while x%3==0:k+=1;x//=3
    return k


class Compiler:
    def __init__(self,N,target_N=None):
        self.N=N
        self.target_N=N if target_N is None else target_N
        self.shift=N-self.target_N
        need(self.shift>=0,'this compiler uses equal or larger power exits')
        self.P3=[3**k for k in range(513)]
        self.visited=0

    @lru_cache(None)
    def powN(self,k):
        return pow(2,self.N%(2*self.P3[k-1]),self.P3[k])

    def val(self,a,B,start=0):
        for k in range(start,512):
            if ((1<<a)*self.powN(k+1)+B)%self.P3[k+1]:return k
        raise RuntimeError('ternary precision exhausted: no verdict')

    def price(self,a,B,k):
        D=512*self.P3[k]-729*(1<<(a+self.shift))
        F=-400*self.P3[k]-729*B
        if self.target_N<10000:
            return D*(1<<self.target_N)+F>0
        need(self.target_N>abs(F).bit_length()+a+k*2+10,'exact sign and positivity bound')
        return D>0 or D==0 and F>0

    def witness(self,a,B,k,m,w):
        need(0<=m<=self.N,'legal initial bulk extraction')
        need(self.val(a,B)>=k,'entire ternary divisor of shifted donor')
        need(self.price(a,B,k),'strict unchanged original price')
        need(self.N>abs(B).bit_length()+k*2+10,'positive original')
        # Independent whole inverse replay from X_m=3^m*2^(N-m)-1.
        # Shifted numerator begins 3^m*2^N over 2^m, so use common integers.
        A,C,D=3**m,0,1<<m
        for z in w:
            if z=='E':A*=2;C=2*C-D
            else:A*=2;C*=2;D*=3
        need(A*3**k==(1<<a)*D and C*3**k==B*D,'whole symbolic inverse word')
        return {'a':a,'B':str(B),'k':k,'m':m,'inverse_word':w,
                'q_plus_one':'(2^(N+'+str(a)+')'+str(B)+')/3^'+str(k),
                'power_exit_exponent':'N+'+str(self.shift),
                'source_clock_at_S_N':'N+9' if not self.shift else None,
                'donor_clock_at_power_exit':'N'+('+' if self.shift+len(w)-m>=0 else '')+str(self.shift+len(w)-m),
                'early_source_clock':m+9 if m>=1 and not self.shift else None,
                'early_donor_clock':len(w) if m>=1 else None}

    def run(self,budget=30,cap=1000000,stop_on_payer=True,verbose=False):
        # pre: H -> (u, word). The smallest u represents every other copy.
        pre={0:(0,'')};post={};rows=[];hits=[];complete=0;started=time.monotonic()
        for R in range(1,budget+1):
            pp={};qq={};abort=False

            def offer(a,B,k,m,w):
                nonlocal abort
                self.visited+=1
                if self.price(a,B,k):
                    hits.append(self.witness(a,B,k,m,w))
                    if stop_on_payer:return True
                # A multiple of 3 in the unshifted state admits only E
                # descendants. They grow and cannot become a new payer.
                z=(((1<<a)*self.powN(k+1)+B)//self.P3[k])%3
                if z==1:return False
                qq.setdefault((a,B,k),(m,w))
                if len(pp)+len(qq)>cap:abort=True
                return False

            for H,(u,w) in pre.items():
                J=2*H+1;aa=v3(J);CC=J//self.P3[aa]
                # All uncrossed O interruptions, including zero.
                for b in range(aa+1):
                    HH=(J<<b)//self.P3[b]
                    uu=u+b
                    if uu>self.N:continue
                    need(HH<1<<R,'uncrossed carry bound')
                    if HH not in pp or uu<pp[HH][0]:pp[HH]=(uu,w+'E'+'O'*b)
                # A first crossing forces the cut m=u+v3(J).
                m=u+aa
                if m<=self.N:
                    excess=self.val(R,-(1<<aa)*CC)
                    for v in range(1,excess+1):
                        if offer(R+v,-(1<<(aa+v))*CC,v,m,w+'E'+'O'*(aa+v)):
                            return {'status':'payer','complete_E_layers':complete,'at_E':R,'hits':hits,'history':rows,'visited':self.visited}
                if abort:break
            if not abort:
                for (a,B,k),(m,w) in post.items():
                    a+=1;B=2*B-self.P3[k]
                    vv=self.val(a,B,k)-k
                    need(vv>=0,'old denominator remains native')
                    for v in range(vv+1):
                        if offer(a+v,B<<v,k+v,m,w+'E'+'O'*v):
                            return {'status':'payer','complete_E_layers':complete,'at_E':R,'hits':hits,'history':rows,'visited':self.visited}
                    if abort:break
            row={'E':R,'pre':len(pp),'post':len(qq),'visited':self.visited,
                 'complete':not abort,'seconds':round(time.monotonic()-started,3)}
            rows.append(row)
            if verbose:print(json.dumps(row),flush=True)
            if abort:
                return {'status':'state_cap','complete_E_layers':complete,'at_E':R,'cap':cap,'hits':hits,'history':rows,'visited':self.visited}
            complete=R;pre,post=pp,qq
        return {'status':'complete_budget','complete_E_layers':complete,'hits':hits,'history':rows,'visited':self.visited}


def literal(N,budget):
    n=(512*(1<<N)-1129)//729
    need((512*(1<<N)-1129)%729==0,'literal original integral')
    vals={3**m*(1<<(N-m))-1 for m in range(N+1)}
    pay=set()
    for R in range(1,budget+1):
        nxt=set()
        for x in vals:
            z=2*x
            while True:
                if 0<z<n:pay.add(z)
                if z%3:nxt.add(z)
                if z%3!=2:break
                z=(2*z-1)//3
        vals=nxt
    return pay
