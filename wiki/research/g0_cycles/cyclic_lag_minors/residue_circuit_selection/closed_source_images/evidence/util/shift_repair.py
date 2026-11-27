"""A broader odd-support repair: jointly strict actual shifts, all costs paid."""

from evidence_support import OUT, ASSETS, require
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import first_tests as ft
import sympy as sp
old=ft.old


def native(n,mu=3):
    n=abs(n)
    if not n:
        return 0
    d=1
    for p in (2,mu):
        while n%p==0:
            n//=p;d*=p
    return d


data=json.loads(old.ASSET.read_text())
words={name:w for name,w,mu,c in data["sources"]}
words.update({"long trial "+str(r["trial"]):r["word"] for r in data["long"]})
results=[]
for rec in json.loads((OUT / "broader.json").read_text()):
    w=words[rec["name"]]
    D,nums=old.source(w)
    cut=min(range(len(w)),key=nums.__getitem__)
    w=w[cut:]+w[:cut]
    D,nums=old.source(w)
    z=F(nums[0],D);q=z.denominator
    bits=old.shortcut(w);n=len(bits)
    cert=rec["pair"]
    coeff={i:c for i,c in cert["support"]}
    require((sum(coeff.values())==0), 'exact obligation at line 40')
    lo,hi=old.mass_bins(w,16)
    L,R=cert["full_window"]
    R+=8
    rows=old.affine_rows(bits,sorted({i+s for i in coeff for s in range(9)}))
    r,Q=old.root_class(bits,L,R)
    shifts=[]
    for s in range(9):
        a=sum(c*rows[i+s][0] for i,c in coeff.items())
        b=sum(c*rows[i+s][1] for i,c in coeff.items())
        image=(a*r+b,a*Q)
        require((all(x.denominator==1 for x in image)), 'exact obligation at line 51')
        divisor=native(math.gcd(*(int(x) for x in image)))
        height=max(abs(a*lo+b),abs(a*hi+b))
        strict=bool(divisor and height<divisor)
        value=a*z+b
        if value:
            cleared=q*value
            require((cleared.denominator==1 and abs(cleared)/native(cleared.numerator)>=1), 'exact obligation at line 58')
        rq=(q*r)%Q
        cleared_image=(a*rq+q*b,a*Q)
        require((all(x.denominator==1 for x in cleared_image)), 'exact obligation at line 61')
        dc=native(math.gcd(*(int(x) for x in cleared_image)))
        if strict:
            require((dc==divisor and q*height>=dc), 'exact obligation at line 64')
        shifts.append({"s":s,"a":str(a),"b":str(b),"divisor":str(divisor),
                       "bound":str(height/divisor) if divisor else None,"strict":strict})
    pairs=[]
    for i in range(9):
        for j in range(i+1,9):
            if shifts[i]["strict"] and shifts[j]["strict"]:
                d=F(shifts[i]["a"])*F(shifts[j]["b"])-F(shifts[j]["a"])*F(shifts[i]["b"])
                if d:
                    pairs.append([i,j,str(d)])
    # Adaptive first loss of affine proportionality; this is selected by
    # the exact rows, not by a larger coefficient census or a fixed radius.
    a0,b0=F(shifts[0]["a"]),F(shifts[0]["b"])
    first_independent=None
    last=max(rows)
    for s in range(1,n+1):
        while last<max(coeff)+s:
            a,b=rows[last]
            parity=bits[last%n]
            mult=3 if parity else 1
            rows[last+1]=(mult*a/2,(mult*b+parity)/2)
            last+=1
        a=sum(c*rows[i+s][0] for i,c in coeff.items())
        b=sum(c*rows[i+s][1] for i,c in coeff.items())
        d=a0*b-a*b0
        if not d:
            continue
        end=cert["full_window"][1]+s
        rr,QQ=old.root_class(bits,L,end)
        bounds=[]
        for aa,bb in ((a0,b0),(a,b)):
            im=(aa*rr+bb,aa*QQ)
            require((all(x.denominator==1 for x in im)), 'exact obligation at line 96')
            g=math.gcd(*(int(x) for x in im));ng=native(g)
            H=max(abs(aa*lo+bb),abs(aa*hi+bb))
            bounds.append({"native":str(H/ng),"full_integer_divisor":str(H/g),
                           "strict_native":H<ng,"strict_full":H<g})
        first_independent={"shift":s,"full_common_window":[L,end],"determinant":str(d),"bounds":bounds}
        break
    X=sp.Symbol("X")
    origin=min(coeff)
    C=sp.Poly.from_dict({(i-origin,):c for i,c in coeff.items()},X,domain=sp.ZZ)
    cyclotomic=[]
    for d in sp.divisors(n):
        if sp.totient(d)<=C.degree() and C.rem(sp.Poly(sp.cyclotomic_poly(d,X),X)).is_zero:
            cyclotomic.append(int(d))
    period=math.lcm(*cyclotomic) if cyclotomic else 1
    require((1 in cyclotomic), 'exact obligation at line 111')
    # A separate finite-field gcd of degree one certifies that the rational
    # cyclic kernel has no factor beyond X-1. Leading coefficients stay units.
    from sympy.polys.galoistools import gf_pow_mod,gf_sub,gf_gcd
    modular_gcd=None
    for prime in (101,103,107,109):
        if int(C.LC())%prime==0:
            continue
        cs=[int(c)%prime for c in C.all_coeffs()]
        rem=gf_sub(gf_pow_mod([1,0],n,cs,prime,sp.ZZ),[1],prime,sp.ZZ)
        gg=gf_gcd(cs,rem,prime,sp.ZZ)
        if len(gg)==2:
            require((gg==[1,prime-1]), 'exact obligation at line 123')
            modular_gcd={"prime":prime,"gcd_coefficients":list(map(int,gg))}
            break
    require((modular_gcd is not None and cyclotomic==[1]), 'exact obligation at line 126')
    result={"name":rec["name"],"support":cert["support"],"l1":sum(map(abs,coeff.values())),
            "source_rotation":cut,"full_common_window":[L,R],"Q_bits":Q.bit_length(),
            "shifts":shifts,"independent_strict_pairs":pairs,
            "first_independent_shift":first_independent,
            "cyclic_polynomial_degree":C.degree(),"period":n,"cyclotomic_common_factors":cyclotomic,
            "zero_measurement_period_bound":period,"all_shift_nonvanishing_by_primitivity":period<n,
            "modular_gcd_certificate":modular_gcd,
            "scope":"nine declared shifts, independently paid divisors; all-shift nonvanishing alone does not imply short-shift strictness"}
    results.append(result)
    print(rec["name"],"strict shifts",[r["s"] for r in shifts if r["strict"]],
          "independent pairs",len(pairs),"first independent",first_independent["shift"] if first_independent else None,
          "strict pair",[r["strict_native"] for r in first_independent["bounds"]] if first_independent else None,
          "cyclic kernel period",period,"of",n,flush=True)

from interval_covers import native_controls
from parity_basis import from_bits
native_rows=[]
for name,bits,mu,c0 in native_controls(data):
    xs,c=from_bits(bits,mu,c0)
    values=[xs[(i+1)%len(xs)]-xs[i] for i in range(len(xs))]
    require((any(values)), 'exact obligation at line 147')
    for v in values:
        if v:
            require((abs(v)/native(v,mu)>=1), 'exact obligation at line 150')
    native_rows.append({"name":name,"mu":mu,"forcing":c,
                        "cyclic_difference_joint_nonvanishing":True,"native_floor":True})
require((len(native_rows)==31), 'exact obligation at line 153')
constant_controls=[]
for mu,c,x in ((3,-1,1),(3,1,-1)):
    require(((mu*x+c)/2==x), 'exact obligation at line 156')
    constant_controls.append({"mu":mu,"forcing":c,"source":x,
                              "all_cyclic_differences_zero":True,
                              "nonconstant_hypothesis_fails":True})
(OUT / "shift_repair.json").write_text(json.dumps({"sources":results,"native_controls":native_rows,
                                               "constant_controls":constant_controls},indent=2)+"\n")
