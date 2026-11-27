"""Paid local fixed-point centers and exact finite-horizon repairs.

All equalities, gcds and valuations are checked with integers/Fractions.
Floating logarithms only describe sizes. No asymptotic is inferred from them.
"""
import json
import math
from fractions import Fraction

from checks import require
from chain import lg, out, v2, v3
from fractional_carry import toll
from positive_compression import actual, fixture


def local_centers(name, ds, sts, expected_v2, expected_v3):
    # One extra edge supplies the center at the final examined bank.
    ch = fixture(ds, sts)
    a = [3**D for D in ch["Dl"]]
    b = [1<<K for K in ch["Kl"]]
    c = [ai-bi for ai,bi in zip(a,b)]
    require(all(ci>0 for ci in c), "this center test uses expanding rows")
    qs = [Fraction(A,ci) for A,ci in zip(ch["A"],c)]
    require(all(x>y for x,y in zip(qs,qs[1:])), "positive moving centers decrease")
    for i in range(len(c)-1):
        Delta = qs[i]-qs[i+1]
        require(v2(Delta.numerator)-v2(Delta.denominator)==expected_v2,
                "exact local binary defect valuation")
        require(v3(Delta.numerator)-v3(Delta.denominator)==expected_v3,
                "exact local ternary defect valuation")
    k = ch["k"]-1
    D,K = sum(ch["Dl"][:k]),sum(ch["Kl"][:k])
    E = toll(ch,0,k)
    M,mk = ch["banks"][0],ch["banks"][k]
    w0,wk = c[0]*M+ch["A"][0],c[k]*mk+ch["A"][k]
    H = 3**D*c[k]*ch["A"][0] - c[0]*c[k]*E - (c[0]*ch["A"][k] << K)
    S = 3**D*c[k]*w0
    Z = (c[0]*wk)<<K
    require(S-H==Z and H>0, "centered full-prefix identity with a positive defect")
    rational_defect = Fraction(0)
    for i in range(k):
        tail_D=sum(ch["Dl"][i+1:k])
        prefix_K=sum(ch["Kl"][:i+1])
        rational_defect += 3**tail_D*(1<<prefix_K)*(qs[i]-qs[i+1])
    require(H==c[0]*c[k]*rational_defect, "telescoping retains all center defects")
    require(v2(H)==ch["Kl"][0]+expected_v2, "full defect binary valuation")
    require(v3(H)==expected_v3, "full defect ternary valuation")
    g=math.gcd(S,H)
    gs=out(g)
    content_cap=out(c[0]*w0*math.gcd(c[k],ch["A"][k]))
    require(content_cap%gs==0, "full common outside content is paid by the source and terminal center")
    P,Q=S//g,H//g
    require(math.gcd(P,Q)==1 and P>Q>0, "primitive signed pair is nonzero and nondegenerate")
    up,uq=P//out(P),Q//out(Q)
    residual=v2(Z//g)
    require(residual==K+v2(wk)-v2(g), "the centered sum retains its exact residual clock")
    print(json.dumps(dict(test="local_center", name=name, resets=k,
                         clock=K, residual_clock=residual, source_log=lg(M),
                         smooth_height=lg(max(up,uq)), coefficient_height=lg(max(out(P),out(Q))),
                         defect_log=lg(H), defect_v2=v2(H), defect_v3=v3(H),
                         outside_gcd_log=lg(gs), outside_cap_log=lg(content_cap),
                         terminal_center_gcd_log=lg(math.gcd(c[k],ch["A"][k])))), flush=True)


def qfinite(ch,i,r):
    D=sum(ch["Dl"][i:i+r])
    return Fraction(toll(ch,i,i+r),3**D)


def finite_center_test(name,ds,sts):
    ch=fixture(ds,sts)
    count=0
    for r in range(1,min(5,ch["k"])):
        for i in range(ch["k"]-r):
            q=qfinite(ch,i,r)
            qn=qfinite(ch,i+1,r)
            a,b=3**ch["Dl"][i],1<<ch["Kl"][i]
            z=ch["banks"][i]+q
            zn=ch["banks"][i+1]+qn
            shifted=Fraction(ch["banks"][i+r]<<sum(ch["Kl"][i:i+r]),3**sum(ch["Dl"][i:i+r]))
            require(z==shifted, "finite center is exactly a smooth multiple of a future bank")
            defect=b*qn+ch["A"][i]-a*q
            expected=Fraction(ch["A"][i+r]<<sum(ch["Kl"][i:i+r]),3**sum(ch["Dl"][i+1:i+r+1]))
            require(defect==expected and b*zn==a*z+defect,
                    "finite lookahead shifts the actual toll with every factor retained")
            count+=1
    # A common terminal k instead makes every centered coordinate a smooth
    # multiple of the SAME bank, an exact coherent rank-one relation.
    k=ch["k"]
    for i in range(k):
        q=qfinite(ch,i,k-i)
        K=sum(ch["Kl"][i:k]); D=sum(ch["Dl"][i:k])
        require((ch["banks"][i]+q)*3**D==ch["banks"][k]<<K,
                "shared terminal centers are exactly incident with their moving line")
    print(json.dumps(dict(test="finite_horizon_centers",name=name,cases=count,common_endpoint=k)),flush=True)


def rational_size(x):
    return max(abs(x.numerator),x.denominator)


def zero_defect_test(name,ds,sts):
    ch=fixture(ds,sts)
    M=ch["banks"][0]
    D,K=ch["D"],ch["K"]
    E=toll(ch,0,ch["k"])
    count=0
    smallest=None
    # q_0=-M is retained as the admissible zero, never counted as nonzero.
    centers=[Fraction(0),Fraction(1),Fraction(1,5),Fraction(-M),
             Fraction(E,3**D),Fraction(-M*3**D+1,3**D)]
    for q0 in centers:
        qk=Fraction(3**D*q0-E,1<<K)
        z0=M+q0
        require((ch["banks"][-1]+qk)*(1<<K)==3**D*z0,
                "zero-defect transport is exactly homogeneous")
        if z0==0:
            require(qk==-ch["banks"][-1],"admissible zero remains a zero")
            continue
        H0,Hk=rational_size(q0),rational_size(qk)
        # The uniform multiplicative boundary-height law, including sources
        # that vary from one finite fixture to the next.
        require((M+1)*H0*Hk >= 1<<K,
                "a nonzero homogeneous center pays the entire clock at its boundaries")
        if qk:
            w=v2(z0.numerator)-v2(z0.denominator)
            if K>w:
                require(v2(qk.numerator)-v2(qk.denominator)==w-K,
                        "full dyadic denominator when the source is not a zero")
        slack=lg((M+1)*H0*Hk)-K
        smallest=slack if smallest is None else min(smallest,slack)
        count+=1
    print(json.dumps(dict(test="zero_defect_boundary_cost",name=name,
                         clock=K,nonzero_cases=count,minimum_slack=smallest)),flush=True)


def controls():
    for k in [1,2,3,5,10,100]:
        # The ordinary positive 1-cycle makes the boundary coefficient one
        # sharp, with a nonzero centered source and a positive centered end.
        q0=Fraction(1)
        qk=Fraction(3**k,1<<(2*k-1))-1
        require((1+qk)*(1<<(2*k))==3**k*(1+q0),"sharp homogeneous cyclic control")
        require(2*rational_size(q0)*rational_size(qk)==1<<(2*k),"boundary height law is sharp")
        R=2*((1<<(2*k))-3**k)
        require(v2(R)==1,"cheap nonzero boundaries retain the source valuation")
        require(2*rational_size(Fraction(-1))**2 < 1<<(2*k),
                "the admissible zero cannot be included in the nonzero height law")
    ch=actual(7,1,7)
    M=ch["banks"][0]
    require(M==1,"seed seven keeps its original bank one")
    E=toll(ch,0,ch["k"])
    q0=Fraction(-M)
    qk=Fraction(3**ch["D"]*q0-E,1<<ch["K"])
    require(qk==-ch["banks"][-1],"the seed-seven zero is never rejected as a nonzero form")
    for q,eta,cycle in [(3,1,[1,2]),(3,-1,[5,7,10]),(5,1,[1,3,8,4,2])]:
        x=cycle[0]
        for expected in cycle:
            require(x==expected,"signed cyclic orbit control")
            x=(q*x+eta)//2 if x%2 else x//2
        require(x==cycle[0],"signed cyclic orbit closes")
        y=(q-2)*x+eta
        d=v2(y); m=y>>d; gap=len(cycle)-d
        A=eta*((1<<gap)-1)
        a,b=q**d,1<<(gap+d)
        require(b*m==a*m+A,"full signed reset")
        center=Fraction(A,a-b)
        require(m+center==0,"the local cyclic center is the admissible zero")
        if q==5:
            require(y%3==1,"multiplier-five chart congruence")
    require(3**3<2**5 and not 5**3<2**5,"only the ternary closing coefficient has the required sign")
    print(json.dumps(dict(test="controls",seed7_bank=M,signed_cycles="passed",
                         sharp_boundary_cases=6,defect_valuation_cases=6)),flush=True)


if __name__=="__main__":
    for k in [4,8,16,32]:
        ds=list(range(5,7+k)); sts=[[0]]*(k+1)
        local_centers("regular_deep_ramp",ds,sts,1,0)
        finite_center_test("regular_deep_ramp",ds,sts)
        zero_defect_test("regular_deep_ramp",ds,sts)
        ds=[13+6*i for i in range(k+2)]
        sts=[[0]+[1,1,0]*((d+8)//3) for d in ds[:-1]]
        local_centers("pd_shallow_burst",ds,sts,3,2)
        finite_center_test("pd_shallow_burst",ds,sts)
        zero_defect_test("pd_shallow_burst",ds,sts)
    controls()
