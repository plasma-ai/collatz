"""First test of a nonconstant expanding bridge, with a paid pair search.

The middle consists of a fixed binary choice of 110 and 101 blocks, whose
maps are (9x+5)/8 and (9x+7)/8. The final zero tail is handled analytically
in the pair search, rather than by quadratic LCP comparisons.
"""
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
import json
import math
import random
import affine_guard as ag
from closed_bridge import local_parts,bits,bins_interval

from paths import OUTPUT, INPUTS, SOURCE_ASSETS
HERE = OUTPUT


def block_numerator(digits):
    @lru_cache(None)
    def nine(n):
        return 9**n
    def rec(start,stop):
        n=stop-start
        if n<=32:
            S=0
            for j in range(n):
                S=9*S+(digits[start+j]<<(3*j))
            return S
        mid=(start+stop)//2
        return nine(stop-mid)*rec(start,mid)+(rec(mid,stop)<<(3*(mid-start)))
    return rec(0,len(digits))


def paid_pairs(b,skip0,skip1,heights,width=192,scale=1):
    n=len(b); doubled=bytes(b+b)
    leaves=[i for i in range(n) if not skip0<=i<skip1]
    windows=sorted((doubled[i:i+width],i) for i in leaves)
    edges=[]
    for t in range(1,len(windows)):
        u,v=windows[t-1][0],windows[t][0]
        h=next((j for j in range(width) if u[j]!=v[j]),width)
        ag.require(h<width,'finite cap reaches singleton classes')
        edges.append((h,t-1,t))
    parent=list(range(len(leaves)))
    lows=[[(heights[i],i)] for _,i in windows]
    def find(i):
        while parent[i]!=i:
            parent[i]=parent[parent[i]]
            i=parent[i]
        return i
    best=(-float('inf'),None)
    for h,u,v in sorted(edges,reverse=True):
        a,c=find(u),find(v)
        parent[c]=a
        lows[a]=sorted(lows[a]+lows[c])[:2]
        score=h*scale-lows[a][1][0]
        if score>best[0]:
            best=score,{'pair':[i for _,i in lows[a]],'LCP':h}
    # A pair wholly inside the zero tail has LCP equal to the shorter
    # remaining tail, and its larger label is at least 2^LCP*m. A pair
    # crossing out of that tail has LCP <= the longest other zero run.
    # All actual labels exceed 1000 in this test, so neither omitted kind
    # can have LCP > log2(max actual label), hence not > paid height.
    return {'margin_display':best[0]/scale,**best[1],
            'body_rho':max(h for h,_,_ in edges),
            'declared_width':width,'singleton_exhaustion':True}


def main():
    n=1279
    p,s,u,v=local_parts(n)
    a,b=ag.affine(bits(p),sum(p)); c,d=ag.affine(bits(s),sum(s))
    choices=(INPUTS/'mixed_bridge_choices.txt').read_text().strip()
    ag.require(len(choices)==160294 and set(choices)<={'0','1'} and choices[0]=='0',
               'retained literal mixed bridge choices')
    N,E=len(choices),27227
    digits=[5+2*int(x) for x in choices]
    S=block_numerator(digits)
    ag.require(block_numerator(digits[:12])==sum(digits[j]*9**(11-j)*8**j for j in range(12)),
               'geometric numerator recursion')
    bp,bs,kp,ks=sum(p),sum(s),len(p),len(s)
    B,T=int(b*2**bp),int(d*2**bs)
    A,K=bp+bs+3*N+E,kp+ks+2*N
    D=2**A-3**K
    numerator=3**ks*(9**N*B+(S<<bp))+(T<<(bp+3*N+E))
    m=F(numerator,D)
    ag.require(D>0 and abs(m-n)<4 and m.denominator>1,'near ordinary root')
    q=m.denominator
    Q=2**bp*3**ks
    ag.require((m.numerator-n*m.denominator)%Q==0,'same two-sided ordinary class')
    ag.require(u%4==1 and digits[0]==5,'middle 11 disagrees with ordinary image parity')
    pb,sb=bits(p),bits(s)
    middle=[bit for digit in digits for bit in ([1,1,0] if digit==5 else [1,0,1])]
    full=pb+middle+[0]*E+sb
    ag.require(len(full)==A and sum(full)==K,'literal complete word')
    pos=[i for i,bit in enumerate(full) if bit]
    word=[v-u for u,v in zip(pos,pos[1:]+[A])]
    # Short endpoint and minimum verification; middle block endpoints grow
    # by 9/8 and their least intermediate is >=3/4 of the block start.
    x=m
    for bit in pb:
        x=(3*x+1)/2 if bit else x/2
        ag.require(x>m,'prefix minimum')
    ag.require(F(3,4)*x>m,'both middle block minimum rules')
    y=F(9**N*x+S,2**(3*N+E))
    ag.require(c*y+d==m and y>m,'both seams and zero-tail minimum')
    for j,bit in enumerate(sb):
        y=(3*y+1)/2 if bit else y/2
        ag.require(y==m if j==len(sb)-1 else y>m,'suffix minimum')
    ag.require(E>max(p+s)+4,'unique longest zero run; primitive')
    low,high=bins_interval(word,64)
    ag.require(low<m<high and low<n<high,'64-bin source height retains ordinary shadow')
    # Log height H_i = T*(3^ki/2^i)*H, computed from the proven interval.
    lam=A*math.log(2)-K*math.log(3)
    P=0.0; heights=[]
    for bit in full:
        heights.append(math.log2(high)+(lam+P)/math.log(2))
        P+=bit*math.log(3)-math.log(2)
    skip0=len(pb)+len(middle)
    while skip0 and full[skip0-1]==0:
        skip0-=1
    skip1=len(pb)+len(middle)+E
    pair=paid_pairs(full,skip0,skip1,heights)
    i,j=pair['pair']; common=pair['LCP']
    def paid_height(t):
        return F(2**A*3**sum(full[:t]),3**K*2**t)*high
    exact_pair=max(paid_height(i),paid_height(j))<2**common
    pair['exact_winner_strict']=exact_pair
    if not exact_pair:
        scale=10**9
        c_up=1584962501
        ag.require(3**100000 < 2**158497,'coarse logarithm sanity')
        # c_up/scale > log2(3), certified by the atanh checker below.
        from boundary_check import log_piece
        l2,h2=log_piece(F(1,3)); l32,h32=log_piece(F(1,5))
        ag.require((h2+h32)/l2 < F(c_up,scale),'fixed-point log3 upper bound')
        hfloor=high.numerator.bit_length()-high.denominator.bit_length()
        while F(2)**hfloor > high:
            hfloor-=1
        while F(2)**(hfloor+1) <= high:
            hfloor+=1
        k=0; lower_heights=[]
        for t,bit in enumerate(full):
            lower_heights.append((hfloor+A-t)*scale+(k-K)*c_up)
            k+=bit
        lower=paid_pairs(full,skip0,skip1,lower_heights,scale=scale)
        pair['rigorous_margin_upper']=lower['margin_display']
        pair['all_pairs_fail_proved']=lower['margin_display']<0
    # Short shifted window repair on the same source, measured with exact
    # affine endpoint heights. Check first 128 phases, future h<=64.
    repair=None
    aa,bb=F(1),F(0)
    for i in range(min(128,A)):
        H=aa*high+bb
        for h in range(1,65):
            r=ag.residue(full[i:]+full[:i],h)
            if r>H:
                repair={'phase':i,'future_rows':h,'least_lift':r,
                        'upper_height_display':float(H),
                        'constant':2**h-r}
                break
        if repair:
            break
        bit=full[i]
        aa,bb=(3*aa/2,(3*bb+1)/2) if bit else (aa/2,bb/2)
    ag.require(repair is not None,'shifted context first test')
    out={'seed':20261028,'first_digit':5,'N':N,'E':E,'prefix':p,'suffix':s,
         'A':A,'K':K,'minimum_display':float(m),'error_display':float(m-n),
         'conductor_bits':q.bit_length(),'interval64_display':[float(low),float(high)],
         'ordinary_shadow':n,'local_window':[-bs,bp],
         'complete_paid_forward_pair_test':pair,'shifted_repair':repair}
    print(out,flush=True)
    (HERE/'mixed_bridge.json').write_text(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
