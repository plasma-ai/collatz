"""First exact test of the two fixed top fibers, with the full pair price."""
import json
import sys
from math import log2
from flint import fmpz_mat, fmpq, fmpq_poly
from attack_tests import HERE, M, params, pairs, top, tail, norm2, grade, residual, need, minor_gcd, load_basis, content


def dot(u,v):
    return sum(x*y for x,y in zip(u,v))


def babai_prepare(rows):
    G=(fmpz_mat(rows)*fmpz_mat(rows).transpose()).tolist()
    n=len(rows)
    L=[[fmpq(int(i==j)) for j in range(n)] for i in range(n)]
    D=[]
    for i in range(n):
        for j in range(i):
            L[i][j]=(G[i][j]-sum(L[i][z]*L[j][z]*D[z] for z in range(j)))/D[j]
        D.append(fmpq(G[i][i])-sum(L[i][z]**2*D[z] for z in range(i)))
        need(D[-1]>0,"positive Gram pivot")
    return L,D


def babai(rows,L,D,target):
    n=len(rows)
    t=[fmpq(dot(target,v)) for v in rows]
    # <target,b_i^*> from b_i = sum_{j<=i} L_ij b_j^*.
    for i in range(n):
        t[i]-=sum(L[i][j]*t[j] for j in range(i))
    z=[0]*n
    for i in reversed(range(n)):
        a=t[i]/D[i]-sum(z[j]*L[j][i] for j in range(i+1,n))
        z[i]=int((2*a.numerator+a.denominator)//(2*a.denominator))
    output=[int(x-sum(z[i]*rows[i][j] for i in range(n))) for j,x in enumerate(target)]
    y=[t[i]/D[i] for i in range(n)]
    errors=[y[i]-sum(z[j]*L[j][i] for j in range(i,n)) for i in range(n)]
    need(all(abs(e)<=fmpq(1,2) for e in errors),"every exact rounded discrepancy")
    realpart=fmpq(dot(target,target))-sum(y[i]**2*D[i] for i in range(n))
    roundpart=sum(errors[i]**2*D[i] for i in range(n))
    need(realpart>=0 and realpart+roundpart==dot(output,output),"complete orthogonal cost identity")
    def lg(v):
        return .5*(log2(int(v.numerator))-log2(int(v.denominator))) if v else None
    return output,{"real_lift_log_norm":lg(realpart),"rounding_log_norm":lg(roundpart),
                   "real_lift_squared":str(realpart),"rounding_squared":str(roundpart),
                   "largest_rounding_piece_log_norm":lg(max(errors[i]**2*D[i] for i in range(n)))}


def main(k):
    T,r,c,b,h=params(k)
    from flint import fmpz_poly
    G=fmpz_poly(list(M.signs(r)))
    P=load_basis(k)
    C=fmpz_mat([[v[h],v[2*h]] for v in P])
    H,U=C.hnf(transform=True)
    transformed=U*fmpz_mat(P)
    targets=[]; kernel=[]; tops=[]
    for i in range(H.nrows()):
        v=[int(transformed[i,j]) for j in range(transformed.ncols())]
        if any(H[i,j] for j in range(2)):
            targets.append(v)
            tops.append([int(H[i,j]) for j in range(2)])
        else:kernel.append(v)
    need(len(targets)==2 and minor_gcd(tops)==2,"complete top parity lattice")
    kernel=[[int(x) for x in v] for v in fmpz_mat(kernel).lll().tolist()]
    L,D=babai_prepare(kernel)
    priced=[babai(kernel,L,D,v) for v in targets]
    outputs=[v for v,cost in priced]
    PP=[pairs(v,h) for v in outputs]
    for v,t in zip(PP,tops):
        tail(v,G,T,h)
        need(list(top(v))==t,"retained specified top fiber")
        need(content(v)==1,"complete pair content")
    Delta=residual(*PP,T)
    need(abs(int(Delta[Delta.degree()]))==2,"exact leading cross coefficient")
    margins={}
    for a,eta in ((3,1),(3,-1),(5,1),(5,-1)):
        w=fmpq(2**(2*k+25),a**(2*k+18))
        need(Delta(w)!=0,"both prescribed clocks separate")
        forms=[M.stage_form(tuple(fmpq_poly(z) for z in v),k,grade(v),True,a,eta) for v in PP]
        need(forms[0][1][0]*forms[1][1][1]!=forms[1][1][0]*forms[0][1][1],"independent original-bank forms")
        margins[f"{a},{eta}"]=[F[0] for F in forms]
    loggsomax=.5*max(log2(int(x.numerator))-log2(int(x.denominator)) for x in D)
    out={"k":k,"tops":tops,"raw_log_norms":[.5*log2(sum(x*x for x in v)) for v in targets],
         "reduced_log_norms":[.5*log2(norm2(v)) for v in PP],"kernel_gso_maxlog":loggsomax,
         "kernel_gso_cover_log":.5*(log2(int(sum(D).numerator))-log2(int(sum(D).denominator)))-1,
         "margins":margins,"pairs":outputs,"cost_identities":[cost for v,cost in priced]}
    (HERE/f"top_fibers_{k}.json").write_text(json.dumps(out,indent=2)+"\n")
    out.pop("pairs")
    for price in out["cost_identities"]:
        price.pop("real_lift_squared");price.pop("rounding_squared")
    print(json.dumps(out),flush=True)


if __name__=="__main__":
    for k in map(int,sys.argv[1:]):main(k)
