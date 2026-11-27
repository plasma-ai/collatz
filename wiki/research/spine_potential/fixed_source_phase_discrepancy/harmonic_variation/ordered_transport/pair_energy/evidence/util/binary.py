"""Exact finite checks of the occupation consumer and mandatory binary blocks."""
from .energy import F, check
import json


def affine(word):
    a,b,d=1,0,1
    for bit in word:
        a*=3**int(bit);b=3**int(bit)*b+int(bit)*d;d*=2
    return a,b,d

def main():
    blocks=('1101110','1110110')
    check([affine(w) for w in blocks]==[(243,287,128),(243,251,128)],'block affine maps')
    A=F(243,128)
    print(json.dumps(dict(blocks={w:affine(w) for w in blocks},A=str(A),theta_offsets=['251/115','287/115'])))
    for k in (1,2,3,8,16):
        patterns=[(0,)*k,(1,)*k,tuple(j%2 for j in range(k)),tuple((j.bit_count()%2) for j in range(k))]
        for pattern in dict.fromkeys(patterns):
            word=''.join(blocks[j] for j in pattern)
            a,b,d=affine(word)
            residue=(-b*pow(a,-1,d))%d
            m=next(residue+j*d for j in range(3) if (residue+j*d)%3==2)
            check(0<m<3*d,('canonical source',pattern))
            x=m;seen=[]
            for bit in word:
                check(x%2==int(bit),('actual parity',m,bit,x))
                v=x+1;depth=0
                while v%2==0:depth+=1;v//=2
                check(depth<=3,('bounded odd run depth',m,x,depth))
                seen.append(x)
                x=(3*x+1)//2 if x%2 else x//2
            check(x==F(a*m+b,d),('actual terminal affine map',pattern))
            theta=F(x*d,a)
            lower=m+F(251,115)*(1-A**(-k))
            upper=m+F(287,115)*(1-A**(-k))
            check(lower<=theta<=upper,('block center enclosure',pattern))
            # Square the diagonal energy ratio to eliminate its only square root.
            ratio_squared=A**k*F(m,theta)**4
            check(ratio_squared>=A**k/F(16),('uniform corrected-atom obstruction',pattern))
            print(json.dumps(dict(k=k,pattern=list(pattern),source=m,terminal=x,
                theta=str(theta),energy_ratio_squared=str(ratio_squared))),flush=True)

    # Distinct-prefix elementary theta bound. e < 3 makes the bound rational:
    # theta_n^9 <= 243*m^9*n (81 in the nonmultiple-of-three case).
    starts=(1,2,3,5,7,9,11,17,27,31,41,47,97,703,10087,63728127)
    checked=0
    for m in starts:
        x=m;o=0;seen=set();n=0
        while x not in seen:
            seen.add(x)
            eps=x%2;x=(3*x+1)//2 if eps else x//2;o+=eps;n+=1
            bound=81 if m%3 else 243
            check(x**9*2**(9*n)<=bound*m**9*n*3**(9*o),('occupation theta bound',m,n))
            checked+=1
        print(json.dumps(dict(source=m,distinct_prefix=n,closing_repeat=x)),flush=True)
    # The r-th least positive odd number prime to 3 is <=3r, and >=3r-2.
    for r in range(1,101):
        value=6*((r-1)//2)+(1 if r%2 else 5)
        check(3*r-2<=value<=3*r,('odd order statistic',r))
    # Controls: no claim of a five-map divergent orbit.
    x=5
    for _ in range(3):x=(3*x-1)//2 if x%2 else x//2
    check(x==5 and F(9,8)>1,'minus cycle energy grows')
    check(5>4,'five-map fair factor loses decay')
    print(json.dumps(dict(occupation_prefix_checks=checked,controls='minus cycle and five fair factor',
        supplier_status='OPEN; no infinite word is represented by changing finite sources')))

    check(checked == 1259, "declared distinct-prefix coverage")
