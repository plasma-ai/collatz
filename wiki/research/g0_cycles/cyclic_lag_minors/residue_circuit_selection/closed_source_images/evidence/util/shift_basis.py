"""Exact degree-one repair after a first independent shift loses strictness.

Keep the strict F, and solve G=F_shift+k F at complete native divisors.
The determinant with F never changes, so every successful G gives joint
nonvanishing without restricting the odd support to two edges.
"""

from evidence_support import OUT, ASSETS, require
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import exact_flow as ef
old=ef.old
sys.set_int_max_str_digits(0)

def value(v,t):
    return v[0]*(1-t)+v[1]*t

data=json.loads(old.ASSET.read_text())
words={name:w for name,w,mu,c in data["sources"]}
words.update({"long trial "+str(r["trial"]):r["word"] for r in data["long"]})
out=[]
for rec in json.loads((OUT / "shift_repair.json").read_text())["sources"]:
    w=words[rec["name"]];cut=rec["source_rotation"]
    w=w[cut:]+w[:cut];bits=old.shortcut(w)
    lo,hi=old.mass_bins(w,16)
    chosen=rec["first_independent_shift"]
    d=chosen["shift"];L,R=chosen["full_common_window"]
    r,Q=old.root_class(bits,L,R)
    m=r+Q*math.floor((lo-r)/Q)
    tl,th=(lo-m)/Q,(hi-m)/Q
    frow=tuple(F(rec["shifts"][0][key]) for key in ("a","b"))
    grow=tuple(F(rec["shifts"][d][key]) for key in ("a","b"))
    def vec(row):
        vals=[row[0]*x+row[1] for x in (m,m+Q)]
        require((all(x.denominator==1 for x in vals)), 'exact obligation at line 39')
        return tuple(int(x) for x in vals)
    e,b=vec(frow),vec(grow)
    W=b[0]*e[1]-b[1]*e[0]
    require((W), 'exact obligation at line 43')
    native=old.native_part(W)
    v2=(native&-native).bit_length()-1
    v3=0
    while native%3==0:
        native//=3;v3+=1
    fdiv=old.native_part(math.gcd(*e))
    fheight=max(abs(value(e,t)) for t in (tl,th))
    require((fheight<fdiv), 'exact obligation at line 51')
    candidates=set();max_count=0;intervals=0
    for u in range(v2+1):
        for v in range(v3+1):
            divisor=2**u*3**v
            cong=(0,1)
            for bi,ei in zip(b,e):
                c=ef.linear_congruence(ei,-bi,divisor)
                cong=ef.combine_congruence(*cong,*c) if c is not None else None
                if cong is None:
                    break
            if cong is None:
                continue
            low=high=None;possible=True
            for t in (tl,th):
                bt,et=value(b,t),value(e,t)
                if not et:
                    if abs(bt)>=divisor:
                        possible=False;break
                    continue
                a,z=sorted(((-divisor-bt)/et,(divisor-bt)/et))
                low=a if low is None else max(low,a)
                high=z if high is None else min(high,z)
            if not possible or low is None or low>=high:
                continue
            k0,step=cong
            first=math.floor((low-k0)/step)+1
            last=math.ceil((high-k0)/step)-1
            count=max(0,last-first+1)
            max_count=max(max_count,count)
            if count:
                intervals+=1
            for n in range(first,last+1):
                candidates.add(k0+n*step)
    successes=[]
    for k in sorted(candidates,key=lambda k:(abs(k),k)):
        gv=tuple(bi+k*ei for bi,ei in zip(b,e))
        div=old.native_part(math.gcd(*gv))
        height=max(abs(value(gv,t)) for t in (tl,th))
        require((div and height<div), 'exact obligation at line 90')
        require((gv[0]*e[1]-gv[1]*e[0]==W), 'exact obligation at line 91')
        coeff={i+d:c for i,c in rec["support"]}
        for i,c in rec["support"]:
            coeff[i]=coeff.get(i,0)+k*c
        coeff={i:c for i,c in coeff.items() if c}
        require((sum(coeff.values())==0), 'exact obligation at line 96')
        row=tuple(grow[j]+k*frow[j] for j in (0,1))
        successes.append({"k":str(k),"G_coefficients":[[i,str(c)] for i,c in sorted(coeff.items())],
                          "F_native_divisor":str(fdiv),"G_native_divisor":str(div),
                          "F_bound":str(fheight/fdiv),"G_bound":str(height/div),
                          "G_l1":str(sum(map(abs,coeff.values()))),"row":list(map(str,row))})
    result={"name":rec["name"],"shift":d,"full_window":[L,R],"Q_bits":Q.bit_length(),
            "F_coefficients":rec["support"],"F_row":list(map(str,frow)),
            "class":[str(r),str(Q)],"paid_interval":[str(lo),str(hi)],
            "cross":str(W),"cross_native_valuations":[v2,v3],
            "eligible_divisor_count":(v2+1)*(v3+1),"nonempty_intervals":intervals,
            "maximum_progression_count":max_count,"complete_candidate_count":len(candidates),
            "successes":successes,"scope":"all integral k, no cap, for this F and its first independent shift"}
    out.append(result)
    (OUT / "shift_basis.json").write_text(json.dumps(out,indent=2)+"\n")
    print(rec["name"],"native W exponents",v2,v3,"complete candidates",len(candidates),
          "max per progression",max_count,"first k",successes[0]["k"] if successes else None,flush=True)
