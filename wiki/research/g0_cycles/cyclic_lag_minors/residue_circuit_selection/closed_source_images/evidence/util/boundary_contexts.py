"""Complete two-block boundary classes and the gap-free partition obstruction."""

from evidence_support import OUT, ASSETS, require
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import palette as pa


def boundary_class(incoming,outgoing):
    up,vp,Sp=incoming
    un,vn,Sn=outgoing
    # Incoming integrality: vp*x == Sp mod up.
    # Outgoing integrality: un*x == -Sn mod vn.
    r2=(-Sn*pow(un,-1,vn))%vn if vn>1 else 0
    rm=(Sp*pow(vp,-1,up))%up if up>1 else 0
    r=(r2+vn*(((rm-r2)*pow(vn,-1,up))%up))%(vn*up) if up>1 else r2
    return r,vn*up


def complete_context_test():
    A,K=485,306
    P=[(A*(i+1))//K-(A*i)//K for i in range(K)]
    h=pow(A,-1,K)
    # Include all three nearby rotations; no single-palette small-gcd
    # hypothesis is needed for the ordered pair context certificate.
    words=[P[(j*h)%K:]+P[:(j*h)%K] for j in range(3)]
    triples=[pa.block(w) for w in words]
    fmax=max(F(S,v-u) for u,v,S in triples)
    N=32
    choices=[i.bit_count()%3 for i in range(N)]
    full=[triples[i] for i in choices]+[(1,2,0)]
    xs=pa.boundaries(full)
    classes={}
    repetitions=[]
    for j in range(1,N):
        key=(choices[j-1],choices[j])
        r,M=boundary_class(full[j-1],full[j])
        x=xs[j]
        require((M>fmax and 0<x<fmax), 'exact obligation at line 43')
        require((math.gcd(x.denominator,M)==1), 'exact obligation at line 44')
        require(((x.numerator-r*x.denominator)%M==0), 'exact obligation at line 45')
        if key in classes:
            i=classes[key]
            require((xs[i]!=x), 'exact obligation at line 48')
            require((abs(xs[i]-x)<M), 'exact obligation at line 49')
            repetitions.append((i,j,key))
        else:
            classes[key]=j
    require((repetitions and N-1>3**2), 'exact obligation at line 53')
    # One extra terminal halving makes exactly one exponent three.
    word=sum((words[i] for i in choices),[])
    word[-1]+=1
    require((word.count(3)==1), 'exact obligation at line 57')
    native=[]
    from interval_covers import native_controls
    from parity_basis import from_bits
    data=json.loads(pa.ft.old.ASSET.read_text())
    for name,bits,mu,c0 in native_controls(data):
        labels,c=from_bits(bits,mu,c0)
        S=0
        for i,bit in enumerate(bits):
            if bit:
                S=mu*S+c*2**i
        B=(mu**sum(bits),2**len(bits),S)
        r,M=boundary_class(B,B)
        require(((int(labels[0])-r)%M==0), 'exact obligation at line 70')
        native.append({"name":name,"mu":mu,"forcing":c,"class_contains_ordinary_root":True})
    return {"A_base":A,"K_base":K,"alphabet_size":3,"good_blocks":N,"defects":1,
            "good_good_boundaries":N-1,"distinct_ordered_pair_types":len(classes),
            "first_repeated_pair":repetitions[0],"spacing_bits":(2**A*3**K).bit_length(),
            "all_31_native_controls":native}


def gap_free(A,K,p,Q):
    glo=F(A)-K*F(p+1,Q);ghi=F(A)-K*F(p,Q)
    require((glo>0), 'exact obligation at line 80')
    smaller=[];ambiguous=[]
    for k in range(1,K):
        bl=k*p//Q+1;bu=k*(p+1)//Q+1
        require((bl==bu), 'exact obligation at line 84')
        # Compare the least positive k-gap with the actual whole gap.
        dlo=F(bl-A)+(K-k)*F(p,Q)
        dhi=F(bl-A)+(K-k)*F(p+1,Q)
        if dhi<0:
            smaller.append([bl,k])
        elif dlo<=0:
            ambiguous.append([bl,k])
    require((not ambiguous), 'exact obligation at line 92')
    return {"A":A,"K":K,"gcd_totals":math.gcd(A,K),
            "gcd_after_one_extra_halving_removed":math.gcd(A-1,K),
            "gap_free":not smaller,"number_smaller_positive_gaps":len(smaller),
            "first_smaller_gap":smaller[0] if smaller else None,
            "gap_lower":str(glo),"gap_upper":str(ghi)}


if __name__=="__main__":
    log=json.loads((OUT / "macro_first_test.json").read_text())
    p=int(log["log2_3_outward_numerator"]);Q=2**log["denominator_power"]
    totals=[gap_free(A,K,p,Q) for A,K in ((485,306),(24727,15601))]
    out={"ordered_boundary_contexts":complete_context_test(),"retained_source_totals":totals}
    (OUT / "boundary_contexts.json").write_text(json.dumps(out,indent=2)+"\n")
    print("PASS complete boundary context repair and all 31 controls")
    print("Gap-free tests:",[(r["A"],r["K"],r["gap_free"]) for r in totals])
