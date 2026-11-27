"""A directed closed-rational bridge shadowing the same finite ordinary data.

The long middle is evaluated geometrically. No enormous label array is built.
The depth mass discards terms beyond depth 80 with an exact outward tail.
"""
from fractions import Fraction as F
from pathlib import Path
import math
import json
import affine_guard as ag
from refined_and_signed import dyadic_power_bracket

from paths import OUTPUT, INPUTS, SOURCE_ASSETS
HERE = OUTPUT


def local_parts(n,rows=16,backward_odds=12):
    u=n; p=[]
    while sum(p)<rows:
        y=3*u+1
        e=ag.valuation(y,2)
        u=y//2**e
        p.append(e)
        ag.require(u>n,'strict ordinary prefix minimum')
    v=n; reversed_s=[]
    for _ in range(backward_odds):
        for e in range(2,20):
            num=2**e*v-1
            if num%3:
                continue
            y=num//3
            if y%2 and y%3 and y>v:
                break
        else:
            raise AssertionError('ordinary predecessor')
        reversed_s.append(e)
        v=y
    return p,reversed_s[::-1],u,v


def bits(w):
    return [b for e in w for b in [1]+[0]*(e-1)]


def bins_interval(word,bins_count,cut=80):
    A,K,B=sum(word),len(word),0
    D=2**A-3**K
    masses=[0]*bins_count
    tails=[0]*bins_count
    mindepth=0
    for t,e in enumerate(word):
        floorpart,r=divmod(A*t,K)
        depth=floorpart-B
        mindepth=min(mindepth,depth)
        ag.require(depth>=0,'ballot depth')
        j=bins_count*r//K
        if depth<=cut:
            masses[j]+=1<<(cut-depth)
        else:
            tails[j]+=1
        B+=e
    lo,hi=F(0),F(0)
    for j,m in enumerate(masses):
        lo+=F(m,1<<cut)*dyadic_power_bracket(j+1,bins_count)[0]
        hi+=F(m+tails[j],1<<cut)*dyadic_power_bracket(j,bins_count)[1]
    return F(3**K,3*D)*lo,F(2**A,3*D)*hi


def main():
    n=1279
    p,s,u,v=local_parts(n)
    a,b=ag.affine(bits(p),sum(p))
    c,d=ag.affine(bits(s),sum(s))
    ag.require(a*n+b==u and c*v+d==n,'literal local endpoints')
    target=F(v,u+1)
    ag.require(0<a*c*target<1,'contracting limiting closed source')
    # Retained exact witness; discovery is not part of verification.
    L,E=136701,79954
    rho=F(3**L,2**(L+E))
    m=(c*rho*(b+1)+d-c*F(1,2**E))/(1-a*c*rho)
    word=p+[1]*(L-1)+[E+1]+s
    A,K=sum(word),len(word)
    ag.require(a*c*rho==F(3**K,2**A),'complete closing multiplier')
    ag.require(0<m and abs(m-n)<F(1,2) and m.denominator>1,'strict nonordinary near hit')
    ag.require(L>ag.valuation(u+1,2),'ordinary n cannot support the middle')
    # Check minimum without constructing the long orbit. The prefix and suffix
    # are short, the all-one middle increases, and the zero tail decreases.
    x=m
    for bit in bits(p):
        x=(3*x+1)/2 if bit else x/2
        ag.require(x>m,'prefix minimum')
    middle_start=x
    middle_end=rho*(x+1)-F(1,2**E)
    ag.require(middle_start>m and middle_end>m,'middle endpoint minima')
    x=middle_end
    sbits=bits(s)
    for j,bit in enumerate(sbits):
        x=(3*x+1)/2 if bit else x/2
        ag.require(x==m if j==len(sbits)-1 else x>m,'suffix and closing minimum')
    ag.require(E>max(p+s),'unique longest zero run proves primitivity')
    # Verify the fixed two-sided local class directly from the same exact m.
    h,z=sum(p),len(s)
    Q=2**h*3**z
    ag.require((m.numerator-n*m.denominator)%Q==0,'both local congruences')
    out={'n':n,'prefix':p,'suffix':s,'prefix_endpoint':u,'suffix_start':v,
         'rho_target':str(target),'L':L,'E':E,'A':A,'K':K,
         'minimum_display':float(m),'error_display':float(m-n),
         'conductor_bits':m.denominator.bit_length(),
         'window':[-sum(s),sum(p)],'fixed_least_lift':n,
         'positive_primitive_minimum_rooted':True,'bins':[]}
    for count in [1,2,4,8,16,32,64]:
        low,high=bins_interval(word,count)
        ag.require(low<m<high and low<n<high,'rigorous mass enclosure and surviving shadow')
        row={'bins':count,'low_display':float(low),'high_display':float(high),
             'ordinary_shadow_survives':low<n<high}
        out['bins'].append(row)
        print(row,flush=True)
    print({k:v for k,v in out.items() if k!='bins'},flush=True)
    (HERE/'closed_bridge.json').write_text(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
