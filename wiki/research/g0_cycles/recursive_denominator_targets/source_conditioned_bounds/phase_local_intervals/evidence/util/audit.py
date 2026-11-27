"""Direct all-pairs replay and signed controls; author evidence only."""

import itertools
from fractions import Fraction

from phases import phases, require, scan


def strip23(z):
    z = abs(z)
    require(z != 0,"zero difference")
    z >>= (z & -z).bit_length()-1
    while z % 3 == 0:
        z //= 3
    return z


def brute(w, modulus):
    d,ns = phases(w)
    inverse = pow(d,-1,modulus)
    best = None
    for i in range(len(w)):
        for j in range(i+1,len(w)):
            t = strip23(ns[j]-ns[i])
            residue = t*inverse % modulus or modulus
            candidate = Fraction(t,d*residue)
            if best is None or candidate < best[0]:
                best = (candidate,i,j,t,residue)
    return best


def replay(w, modulus):
    optimized = scan(w,modulus)
    d,ns = phases(w)
    i,j,n,b,residue = optimized["residue_witness"]
    exact = Fraction(ns[j]-ns[i],d*(1 << (b+1))*residue)
    independent = brute(w,modulus)
    require(exact==independent[0],("tree/all-pairs mismatch",w,modulus,exact,independent))
    require(optimized["residue_excludes"]==(exact<1),"wrong exact inequality")
    return independent


def orbit(q,c,start):
    values,word = [],[]
    x = start
    while x not in values:
        require(x % 2 == 1,"nonodd control")
        values.append(x)
        z = q*x+c
        require(z != 0,"zero control transition")
        e = (z & -z).bit_length()-1
        word.append(e)
        x = z >> e
    require(x==start,"control did not close to start")
    d,ns = phases(word,q)
    require(all(Fraction(c*n,d)==x for n,x in zip(ns,values)),"control reconstruction")
    for i,j in itertools.combinations(range(len(values)),2):
        t = strip23(values[j]-values[i])
        for modulus in [6,12,18]:
            floor = t % modulus or modulus
            require(t >= floor,"false integer exclusion")
    return {"q":q,"c":c,"start":start,"word":word,"phases":values}


def coupled_quotients(w):
    d,ns=phases(w)
    cuts=[i for i,e in enumerate(w) if e==1]
    runs=[(cuts[(j+1)%len(cuts)]-i-1)%len(w) for j,i in enumerate(cuts)]
    us=[]
    for j,i in enumerate(cuts):
        divisor=2*3**runs[j-1]
        require((ns[i]-d)%divisor==0,"unpaid one-cut quotient")
        us.append((ns[i]-d)//divisor)
    for j,u in enumerate(us):
        require((us[(j+1)%len(us)] << (2*runs[j]+1)) == 3**(runs[j-1]+1)*u+d,"cyclic one-cut row")
    valleys=[]
    for j,i in enumerate(cuts):
        if not runs[j-1]:
            continue
        r=0
        while w[(i+r)%len(w)]==1:
            r+=1
        require((ns[i]+d)%(1 << (r+1))==0,"unpaid H")
        h=(ns[i]+d) >> (r+1)
        valleys.append((i,r,runs[j-1],h,us[j]))
    for j,(i,r,nprev,h,t) in enumerate(valleys):
        nxt=valleys[(j+1)%len(valleys)]
        require((h << r)-3**nprev*t==d,"first valley row")
        require(3**r*h-(nxt[4] << (2*nxt[2]))==d,"second valley row")
    return {"one_cuts":len(cuts),"valleys":len(valleys),
            "minimum_u_over_c":str(Fraction(min(us),d)),
            "minimum_H_over_c":str(Fraction(min(v[3] for v in valleys),d)),
            "T_floor":all(t>=5*d for i,r,n,h,t in valleys),
            "H_floor":all(h>=(5 if r%2 else 1)*d for i,r,n,h,t in valleys)}
