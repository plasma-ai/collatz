"""Exact tests of boundary selection, source reversal, and leading Padé points.

All diagnostic writes go to ignored output.  These are author tests, not a
successive-minima certificate and not a cofinal theorem.
"""
import json
import sys
import importlib.util
from functools import reduce
from math import gcd, log2
from pathlib import Path

from flint import fmpz_mat, fmpz_poly, fmpq_poly, fmpq, nmod_mat

HERE = Path(__file__).resolve().parents[1]/'output'
HERE.mkdir(exist_ok=True)
sys.set_int_max_str_digits(0)
ROOT = next(p for p in HERE.parents if (p/'pyproject.toml').is_file())
sys.path.insert(0,str(ROOT))
SS = ROOT / "wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces"
spec=importlib.util.spec_from_file_location("retained_short_space_evidence",SS/"evidence/main.py")
M=importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)
ASSETS = ROOT / "wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/evidence/assets"


def params(k):
    T=4**k-1; r=2*k; c=(T-1)//2; b=r+21
    return T,r,c,b,c+b


def load_basis(k):
    if k==3:
        return json.loads((ROOT/"wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/assets/basis_3.json").read_text())
    return json.loads((SS/f"full_lattice/evidence/assets/full_basis_{k}.json").read_text())["basis"]


from tools import Checker
C = Checker(quiet=True)

def need(c, message):
    if not C.check(message, bool(c)):
        raise ArithmeticError(message)


def pairs(row, h):
    return fmpz_poly(row[:h+1]), fmpz_poly(row[h+1:])


def row(U, h):
    return [int(U[0][i]) for i in range(h+1)] + [int(U[1][i]) for i in range(h)]


def norm2(U):
    return sum(int(x)**2 for P in U for x in P)


def grade(U):
    return max(U[0].degree(), U[1].degree()+1)


def top(U):
    n = grade(U)
    return int(U[0][n]), int(U[1][n-1])


def content(U):
    return reduce(gcd, (int(x) for P in U for x in P), 0)


def primitive(U):
    g = content(U)
    return tuple(P // g for P in U)


def residual(U, V, T):
    P = U[0]*V[1]-U[1]*V[0]
    need(all(P[i] == 0 for i in range(T)), "full cross contact")
    return fmpz_poly([P[i] for i in range(T, P.degree()+1)])


def tail(U, G, T, h):
    P = U[0]*G-U[1]
    need(grade(U) <= h and all(P[i] == 0 for i in range(T)), "full contact")
    return fmpz_poly([P[i] for i in range(T, P.degree()+1)])


def minor_gcd(points):
    return reduce(gcd, (int(x[0]*y[1]-x[1]*y[0])
                       for i, x in enumerate(points) for y in points[i+1:]), 0)


def val(x, p):
    if not x:
        return None
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def family_report(S, G, T, h, a):
    k = ((T+1).bit_length()-1)//2
    A, B = 2**(2*k+25), a**(2*k+18)
    w = fmpq(A, B)
    need(all(content(U) == 1 for U in S), "complete primitive coefficients")
    tails = [tail(U, G, T, h) for U in S]
    P = [row(U, h) for U in S]
    rank = fmpz_mat(P).rank()
    F = None
    cross_w = []
    for i, U in enumerate(S):
        for V in S[i+1:]:
            D = residual(U, V, T)
            if D:
                F = D if F is None else F.gcd(D)
                cross_w.append(D(w) == 0)
    need(F is not None, "polynomial rank two")
    F = F // reduce(gcd, (int(x) for x in F), 0)
    It = minor_gcd([top(U) for U in S])
    I0 = minor_gcd([(int(U[0][0]), int(E[0])) for U, E in zip(S, tails)])
    allzero = all(U[0](w) == 0 and U[1](w) == 0 for U in S)
    allnonzero = all(U[0](w) != 0 or U[1](w) != 0 for U in S)
    return {
        "rank": rank, "size": len(S), "maxlog": .5*log2(max(norm2(U) for U in S)),
        "F_degree": F.degree(), "F": [str(x) for x in F],
        "all_crosses_vanish": all(cross_w), "all_values_zero": allzero,
        "all_values_nonzero": allnonzero, "I_top": str(It), "I_bottom": str(I0),
        "v_a_top": val(It, a), "v2_bottom": val(I0, 2),
        "rank_mod_a": nmod_mat(P, a).rank(),
        "top_rank_mod_a": nmod_mat([list(top(U)) for U in S], a).rank(),
    }


def lower_basis(P, h):
    C = fmpz_mat([[v[h], v[2*h]] for v in P])
    H, U = C.hnf(transform=True)
    transform = [[int(U[i,j]) for j in range(U.ncols())]
                 for i in range(H.nrows()) if all(H[i,j] == 0 for j in range(2))]
    W = fmpz_mat(transform)*fmpz_mat(P)
    rows = [[int(x) for x in v] for v in W.lll().tolist()]
    need(all(v[h] == v[2*h] == 0 for v in rows), "full grade cut")
    return sorted([pairs(v,h) for v in rows], key=norm2)


def cf(n,d):
    out=[]
    while d:
        q,n,d=n//d,d,n%d
        out.append(q)
    return out


def infinity_test(k, S, P, h, c, T):
    data = json.loads((ASSETS/f"pencil_{k}.json").read_text())
    d = int(data["d"])
    m0,m1,n0,n1=map(int,data["pencil"])
    B0=[(fmpz_poly(U[0]),fmpz_poly(U[1])) for U in data["minimal_pair"]]
    Lin = fmpz_mat([[d,0],[0,d],[m1,n1]]).hnf()
    rows=[[int(x) for x in rr] for rr in Lin.tolist() if any(rr)]
    need(abs(int(fmpz_mat(rows).det())) == d, "complete leading-coordinate lattice")
    red=fmpz_mat(rows).lll()
    Mtop=[top(U) for U in B0]
    delta=int(data["delta"])
    true_top=[]
    for f,j in rows:
        numerator=[2*(f*Mtop[0][i]+j*Mtop[1][i]) for i in range(2)]
        need(all(x % delta == 0 for x in numerator), "paid leading reconstruction")
        true_top.append([x//delta for x in numerator])
    tops=[top(U) for U in S]
    fulltops=[top(pairs(v,h)) for v in P]
    for U in S:
        f=residual(U,B0[1],T)
        j=-residual(U,B0[0],T)
        degree=grade(U)-(c+1)
        ff,jj=int(f[degree]),int(j[degree])
        need(ff%2==0 and jj%2==0, "half-cross leading coordinates")
        ff//=2; jj//=2
        need((ff*n1-jj*m1)%d==0, "own-grade leading point in Lambda_inf")
    if gcd(m1,d)==1:
        r=n1*pow(m1,-1,d)%d
    elif gcd(n1,d)==1:
        r=m1*pow(n1,-1,d)%d
    else:
        r=None
    return {
        "log2_d":log2(d), "leading_lattice_log_norms":[.5*log2(sum(int(x)**2 for x in rr)) for rr in red.tolist()],
        "max_cf":str(max(cf(r,d))) if r is not None else None,
        "full_top_index":minor_gcd(fulltops), "cheap_top_index":minor_gcd(tops),
        "reconstructed_top_basis":true_top,
        "reconstructed_top_index":minor_gcd(true_top),
    }


def reversal_test(S,G,T,h,k):
    Gstar=fmpz_poly([G[T-1-i] for i in range(T)])
    def rev(P,n):return fmpz_poly([P[n-i] for i in range(n+1)])
    reversed_pairs=[]
    ratios=[]
    for U in S:
        E=tail(U,G,T,h)
        V=(rev(U[0],h),rev(E,h-1))
        Ep=tail(V,Gstar,T,h)
        need(Ep==rev(U[1],h-1), "reversal tail")
        need((rev(V[0],h),rev(Ep,h-1))==U, "involution")
        need(norm2(V) <= (h+2)**2*norm2(U), "full pair reversal norm")
        ratios.append(.5*log2(norm2(V)/norm2(U)))
        reversed_pairs.append(V)
    for i in range(min(4,len(S))):
        for j in range(i):
            P=residual(S[i],S[j],T)
            Pstar=residual(reversed_pairs[i],reversed_pairs[j],T)
            need(Pstar == -rev(P,2*h-1-T), "exact cross reversal")
            for a in (3,5):
                w=fmpq(2**(2*k+25),a**(2*k+18))
                need(Pstar(1/w)==-w**(-(2*h-1-T))*P(w), "reciprocal clock identity")
    return {"source_changed":Gstar!=G,"max_log_norm_ratio":max(ratios),"pairs":len(S)}


def main(k):
    T,r,c,b,h=params(k)
    P=load_basis(k)
    P=sorted(P,key=lambda v:sum(x*x for x in v))
    G=fmpz_poly(list(M.signs(r)))
    j=3*k+23
    cheap=[pairs(v,h) for v in P[:j]]
    low=lower_basis(P,h)
    need(len(low)==4*k+40,"full lower kernel rank")
    out={"k":k,"T":T,"low_maxlog":.5*log2(max(norm2(U) for U in low[:j])),
         "infinity":infinity_test(k,cheap,P,h,c,T),
         "reversal":reversal_test(cheap,G,T,h,k),"planted":{}}
    for a in (3,5):
        A,B=2**(2*k+25),a**(2*k+18)
        D=fmpz_poly([-A,B])
        pure=[primitive(tuple(D*p for p in V)) for V in low[:j]]
        U=low[0]
        while all(divmod(p,D)[1]==0 for p in U):
            U=tuple(p//D for p in U)
        mixed=[primitive(U)]+[primitive(tuple(U[t]+D*V[t] for t in range(2))) for V in low[:j-1]]
        pr=family_report(pure,G,T,h,a)
        mr=family_report(mixed,G,T,h,a)
        need(pr["rank"]==j and pr["all_values_zero"], "pure planted family")
        need(mr["rank"]==j and mr["all_values_nonzero"] and mr["all_crosses_vanish"], "mixed planted family")
        need(mr["v_a_top"] is None or mr["v_a_top"]>=2*k+18,"top degeneracy")
        need(mr["v2_bottom"] is None or mr["v2_bottom"]>=2*k+25,"bottom degeneracy")
        # Test polynomial rank after reduction, independently of own-grade tops.
        pr["polynomial_rank_two_mod_a"]=any(
            any(int(x)%a for x in residual(V,W,T))
            for i,V in enumerate(pure) for W in pure[i+1:])
        selected=low[:j-1]
        seed=next(i for i,V in enumerate(selected)
                  if grade(V)==h-1 and any(x%a for x in top(V)))
        seedU=selected[seed]
        need(any(divmod(p,D)[1] for p in seedU),"nonzero seed evaluation")
        X=fmpz_poly([0,1])
        strong=[primitive(seedU),primitive(tuple(X*p for p in seedU))]
        strong += [primitive(tuple(seedU[t]+D*V[t] for t in range(2)))
                   for i,V in enumerate(selected) if i!=seed]
        sr=family_report(strong,G,T,h,a)
        need(sr["rank"]==j and sr["rank_mod_a"]==j and sr["all_values_nonzero"]
             and sr["all_crosses_vanish"],"primitive independent modular root family")
        sr["polynomial_rank_two_mod_a"]=any(
            any(int(x)%a for x in residual(V,W,T))
            for i,V in enumerate(strong) for W in strong[i+1:])
        need(sr["polynomial_rank_two_mod_a"],"polynomial rank two mod a")
        if k==5:
            # Exact comparison with the explicit L11744 upper bound H(k,k+19).
            # A lower bound for H follows by replacing logarithms by their floors.
            rr=4*k+42; C=k+19
            numerator_floor=1+(T-h)*(k-1)+(rr//2)*((1+(h+1)**2).bit_length()-1)+(rr//2)*(rr.bit_length()-1)
            certified_H_floor=numerator_floor//(C+1)
            need(max(norm2(V) for V in strong) <= 2**(2*certified_H_floor),"planted family fits the explicit cheap bound")
            need((j+1)**2*max(norm2(V) for V in strong) <= 2**(2*certified_H_floor),"the saturated-basis price still fits the explicit cheap bound")
            sr["explicit_H_floor"]=certified_H_floor
            # Change only the sign of the constant term of the planted factor:
            # both boundary tests still fail, while the actual clock is not a root.
            E=fmpz_poly([A,B])
            plus=[primitive(seedU),primitive(tuple(X*p for p in seedU))]
            plus += [primitive(tuple(seedU[t]+E*V[t] for t in range(2)))
                     for i,V in enumerate(selected) if i!=seed]
            nr=family_report(plus,G,T,h,a)
            need(not nr["all_crosses_vanish"] and nr["v_a_top"]>=2*k+18
                 and nr["v2_bottom"]>=2*k+25,"boundary failure does not imply an actual clock root")
            sr["opposite_constant_control"]={key:nr[key] for key in
               ("rank","F_degree","F","all_crosses_vanish","v_a_top","v2_bottom")}
        margins={}
        for eta in (1,-1):
            forms=[M.stage_form(tuple(fmpq_poly(z) for z in V),k,grade(V),True,a,eta) for V in mixed[:3]]
            need(all(forms[0][1][0]*f[1][1]==forms[0][1][1]*f[1][0] for f in forms),"original-bank line survives full content")
            margins[str(eta)]=[F[0] for F in forms]
        out["planted"][str(a)]={"pure":pr,"mixed":mr,"strong":sr,"mixed_margins":margins,
                                  "reversal":reversal_test(mixed[:3],G,T,h,k)}
    (HERE/f"attack_tests_{k}.json").write_text(json.dumps(out,indent=2)+"\n")
    # Avoid dumping all residual coefficients into the conversational output.
    for a,v in out["planted"].items():
        for family in ("pure","mixed","strong"):
            v[family].pop("F",None)
    print(json.dumps(out),flush=True)


if __name__=="__main__":
    for k in map(int,sys.argv[1:]):main(k)
