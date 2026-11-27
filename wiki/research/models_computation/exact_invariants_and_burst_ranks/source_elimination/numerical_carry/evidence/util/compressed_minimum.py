"""Complete E-budget inverse minimum at 3^N-1, with L5270 pruning.

Actual shifted states are (A*2^N+B)/D. The enormous initial inverse
O run is compressed by the proved finite shadow cutoff, not truncated.
"""
from functools import lru_cache
from math import gcd
from .common import require

H=[None,0,1,1,1,2,2,3,4,5,6,9,9,12,13,13,14]
def need(x,s):
    require(x,s)
def red(a,b,d):
    g=gcd(gcd(abs(a),abs(b)),d)
    return a//g,b//g,d//g
def O(row,j):
    a,b,d=row;return red(a*2**j,b*2**j,d*3**j)
def E(row):
    a,b,d=row;return red(2*a,2*b-d,d)
def valuation(x,p):
    v=0
    while x and x%p==0:v+=1;x//=p
    return v

class Solver:
    def __init__(self,t,cap=250000):
        self.t=t;self.N=527+243*2**3940*t;self.cap=cap
        self.nodes=0
        self.power=lru_cache(None)(self._power)
        self.v3=lru_cache(None)(self._v3)
        self.solve=lru_cache(None)(self._solve)
    def _power(self,k):
        return pow(2,self.N%(2*3**(k-1)),3**k)
    def _v3(self,row):
        a,b,d=row;vd=valuation(d,3)
        k=vd+1
        while (a*self.power(k)+b)%3**k==0:
            k+=1
            need(k<=4096,'valuation request exceeds declared symbolic precision')
        return k-1-vd
    def even(self,row):
        a,b,d=row;vd=valuation(d,2)
        need(self.N>vd,'binary denominator below fixed original exponent')
        need(b%2**vd==0,'affine binary integrality')
        return (b//2**vd)%2==0
    def sign(self,a,b):
        if a==0:return (b>0)-(b<0)
        if a<0:return -self.sign(-a,-b)
        if b>=0:return 1
        cutoff=max(0,(-b).bit_length()-a.bit_length()+2)
        if self.N>=cutoff:return 1
        value=a*2**self.N+b
        return (value>0)-(value<0)
    def cmp(self,x,y):
        a,b,d=x;A,B,D=y
        return self.sign(a*D-A*d,b*D-B*d)
    def _solve(self,row,d):
        self.nodes+=1
        need(self.nodes<=self.cap,'explicit state cap; no completeness assertion on abort')
        v=self.v3(row)
        best=O(row,v) if v or self.even(row) else None
        path=[('O',v)] if best is not None and v else []
        if d==0:return best,path
        for j in range(max(0,v-H[d]),v+1):
            cand,tail=self.solve(E(O(row,j)),d-1)
            if cand is not None and (best is None or self.cmp(cand,best)<0):
                best=cand;path=([('O',j)] if j else [])+[('E',1)]+tail
        return best,path
    def run(self,d):
        need(1<=d<=16,'proved H table scope')
        h=H[d]
        row=(3**h,0,2**h)
        best,path=self.solve(row,d)
        need(best is not None,'initial direct tail supplies odd original')
        # Replay the whole finite tail with exact ternary guards, preserving prefix.
        cur=row;ecount=0;ocount=0
        for letter,k in path:
            if letter=='O':
                need(k<=self.v3(cur),'every inverse O block native')
                cur=O(cur,k);ocount+=k
            else:
                need(k==1,'unit E representation')
                cur=E(cur);ecount+=1
        need(cur==best and ecount<=d and self.even(best),'complete attaining path')
        threshold=(512,-400,729)
        return {'d':d,'H':h,'minimum_shifted_affine':best,
            'paid':self.cmp(best,threshold)<0,'equals_original':self.cmp(best,threshold)==0,
            'inverse_prefix':f'O^(N-{h})','inverse_tail':path,
            'total_E':ecount,'total_O':f'N{ocount-h:+d}',
            'states':self.nodes}
