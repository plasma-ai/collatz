"""Paid integral descent and complete integer-image volume checks."""
import itertools
import json
import math
import random
from fractions import Fraction as F
from functools import reduce
from pathlib import Path

from flint import ctx, fmpq_mat, fmpz_mat
from .windows import kernel, need, norm, ev, realize, short_chain
from .held import actual, setup, source, v2

ctx.threads = 1
ASSETS = Path(__file__).resolve().parents[1] / "assets"

def emit(**record):
    print(json.dumps(record), flush=True)


def logq(x):
    x=F(x)
    return math.log2(x.numerator)-math.log2(x.denominator)


def integral_rows(rows):
    out = []
    for row in rows:
        den = math.lcm(*(z.denominator for z in row))
        vals = [int(den*z) for z in row]
        content = reduce(math.gcd, vals)
        if content:
            out.append([v//content for v in vals])
    return out


def kk(rows, width):
    return kernel(integral_rows(rows)) if any(any(r) for r in rows) else [
        [int(i == j) for j in range(width)] for i in range(width)
    ]


def gramdet(rows):
    if not rows:
        return 1
    return int(fmpz_mat([[sum(x*y for x,y in zip(a,b)) for b in rows] for a in rows]).det())


def multiply(r, P=243, Q=128):
    p = [-Q*x for x in r] + [0]
    for i,x in enumerate(r):
        p[i+1] += P*x
    return p


def divide(p, P=243, Q=128):
    need(ev(p, F(Q,P)) == 0, "integral root premise")
    r = [0]*(len(p)-1)
    previous = 0
    for i in range(len(r)-1,-1,-1):
        value = p[i+1]+Q*previous
        need(value % P == 0, "Gauss integral quotient")
        previous = value//P
        r[i] = previous
    need(multiply(r,P,Q) == p, "polynomial quotient")
    need((P-Q)*norm(r) <= norm(p), "uniform integer-coordinate contraction")
    return r


def native(original, T, multiplier=3, carry=1):
    word,vs = actual(original,2*T+1,multiplier,carry)
    a,K,qs,_,TT = setup(word,multiplier)
    qs = [F(carry*x,multiplier**K[TT]) for x in qs]
    need(all(vs[0]+qs[j] == F(2**a[j]*vs[j],multiplier**K[j]) for j in range(TT+1)),"native all-conductor identity")
    f = [vs[0]+qs[2*j] for j in range(T+1)]
    return {"original":original,"T":T,"word":word,"V":vs[0],"a":a,"K":K,"q":qs,
            "u":[f[j+1]-f[j] for j in range(T)],"multiplier":multiplier,"carry":carry,
            "endpoints":[(2**pair[0]*v-carry)//(multiplier-2) for pair,v in zip(word,vs)]}


def rows(data,n,t,lam,affine=False):
    T = n+t+1
    result = [[lam**i * data["u"][n+h-i] for i in range(n+1)] for h in range(1,t+1)]
    if affine:
        result += [[lam**i for i in range(n+1)],
                   [lam**i * data["q"][2*(T-i)] for i in range(n+1)]]
    return result


def image(data,p,n,t,lam):
    T = n+t+1
    A = sum(p[i]*lam**i for i in range(n+1))
    B = sum(p[i]*lam**i*data["q"][2*(T-i)] for i in range(n+1))
    early = sum(p[i]*lam**i*data["q"][2*(n+1-i)] for i in range(n+1))
    need(early == B, "short early-endpoint denominator identity")
    raw = min(v2(p[i])+v2(lam.numerator)*i+data["a"][2*(T-i)] for i in range(n+1) if p[i])
    result = {"A":A,"B":B,"raw":raw,"norm":norm(p)}
    if not (A or B):
        result["zero"] = True
        return result
    den = math.lcm(A.denominator,B.denominator)
    a,c = int(A*den),int(B*den)
    g = math.gcd(a,c)
    a,c = a//g,c//g
    cert = raw+v2(den)-v2(g)
    value = a*data["V"]+c
    if value:
        need(v2(value) >= cert, "primitive native certificate")
        need(cert < 0 or 2**cert <= (abs(a)+abs(c))*data["V"], "same-source price")
    oa,oc = a*(data["multiplier"]-2),a*data["carry"]+2**data["word"][0][0]*c
    content = math.gcd(oa,oc)
    oa,oc = oa//content,oc//content
    ocert = cert+data["word"][0][0]-v2(content)
    ovalue = oa*data["original"]+oc
    need(ovalue*content == 2**data["word"][0][0]*value,"full original pullback")
    if ovalue:
        need(v2(ovalue) >= ocert and (ocert < 0 or 2**ocert <= (abs(oa)+abs(oc))*data["original"]),"paid original certificate")
    result.update(zero=False,a=a,c=c,cert=cert,source_zero=not value,
                  gain=cert-math.log2(abs(a)+abs(c)),original_gain=ocert-math.log2(abs(oa)+abs(oc)))
    return result


def budget(data,p,n,t,lam):
    power, exponent = 1, 0
    while power < lam.denominator:
        power *= data["multiplier"]
        exponent += 1
    need(power == lam.denominator, "native denominator chart")
    d = max(exponent*i+data["K"][2*(n+1-i)] for i in range(n+1))
    raw = min(v2(p[i])+v2(lam.numerator)*i+data["a"][2*(n+t+1-i)]
              for i in range(n+1) if p[i])
    envelope = 1+abs(data["q"][2*(n+1)])
    return F(2)**raw / (data["multiplier"]**d * envelope * norm(p))


def charge(data,p,n,t,lam):
    return logq(budget(data,p,n,t,lam))


def recode(p,oldlam,newlam):
    coeffs = [F(x)*(oldlam/newlam)**i for i,x in enumerate(p)]
    den = math.lcm(*(x.denominator for x in coeffs))
    out = [int(den*x) for x in coeffs]
    g = reduce(math.gcd,out)
    return [x//g for x in out]


def division():
    for name,original,mult,carry in (("actual27",27,3,1),("mersenne40",17*2**40-1,3,1),
                                     ("short_chain4",short_chain(4)[0],3,1),
                                     ("minus5",5,3,-1),("five13",13,5,1)):
        n,t = 8,3
        data = native(original,n+t+1,mult,carry)
        P,Q = mult**5,128
        lam = F(Q,P)
        zero = kk(rows(data,n,t,lam,True),n+1)
        next_basis = kk(rows(data,n-1,t+1,lam),n)
        divided = [divide(p,P,Q) for p in zero]
        need(fmpz_mat(divided).hnf() == fmpz_mat(next_basis).hnf(), "exact saturated next-kernel lattice")
        costs=[]
        for p,r in zip(zero,divided):
            before=image(data,p,n,t,lam)
            after=image(data,r,n-1,t+1,lam)
            need(before["zero"],"zero affine input")
            need(after["raw"] >= before["raw"]-7,"at most seven raw bits lost")
            charge_before=charge(data,p,n,t,lam)
            charge_after=charge(data,r,n-1,t+1,lam)
            minimum_improvement=math.log2(P*(P-Q))-7
            need(budget(data,r,n-1,t+1,lam) >= budget(data,p,n,t,lam)*F(P*(P-Q),Q), "exact early denominator paid descent")
            if not after["zero"]:
                need(F(2)**after["cert"]/(abs(after["a"])+abs(after["c"])) >= budget(data,r,n-1,t+1,lam), "exact primitive gain bound")
            # The same weighted polynomial is written in two other charts.
            comparisons=[]
            for newlam in (F(1,mult),F(1,mult**2)):
                pc = recode(p,lam,newlam)
                rc = divide(pc,newlam.denominator,newlam.numerator)
                alt = image(data,rc,n-1,t+1,newlam)
                need(alt["zero"] == after["zero"],"chart-independent zero image")
                if not after["zero"]:
                    need(alt["a"]*after["c"] == after["a"]*alt["c"],"same primitive image under chart change")
                    need(alt["cert"] == after["cert"],"chart-independent primitive certificate")
                comparisons.append({"lambda":str(newlam),"initial_norm_bits":norm(pc).bit_length(),
                                    "after_norm_bits":norm(rc).bit_length(),"surrogate_per_division":math.log2(newlam.denominator-newlam.numerator)-v2(newlam.numerator)})
            costs.append({"initial_norm_bits":norm(p).bit_length(),"after_norm_bits":norm(r).bit_length(),
                          "raw_change":after["raw"]-before["raw"],"source_zero":after.get("source_zero"),
                          "primitive_gain":after.get("gain"),"charge_before":charge_before,
                          "charge_after":charge_after,"minimum_charge_improvement":minimum_improvement,
                          "alternative_charts":comparisons})
        emit(part="integral_division",kind=name,n=n,t=t,kernel_rank=len(zero),costs=costs)


def qmat(rows):
    return fmpq_mat([[str(x) for x in row] for row in rows])


def telescope():
    # This checks the complete lattice image, not a pair selected from an LLL
    # basis and not individually primitive rows adjoined at no cost.
    for name,original,mult,carry,T in (("actual27_noncontracting",27,3,1,6),("actual27",27,3,1,12),
                                     ("mersenne40",17*2**40-1,3,1,12),
                                     ("short_chain4",short_chain(4)[0],3,1,12),
                                     ("short_chain8",short_chain(8)[0],3,1,12),
                                     ("minus5",5,3,-1,12),("five13",13,5,1,12)):
        data=native(original,T,mult,carry)
        if name=="actual27_noncontracting":
            need(min(data["endpoints"])>=original,"literal noncontracting original prefix")
        P,Q=mult**5,128
        lam=F(Q,P)
        out=[]
        for t in range(0,T//2):
            n=T-t-1
            bs=kk(rows(data,n,t,lam),n+1)
            nb=kk(rows(data,n-1,t+1,lam),n)
            zeros=[multiply(r,P,Q) for r in nb]
            need(all(not image(data,p,n,t,lam)["A"] and not image(data,p,n,t,lam)["B"] for p in zeros),"exact-sequence forward inclusion")
            if len(bs)-len(nb)!=2:
                out.append({"t":t,"image_rank":len(bs)-len(nb),"full_rank_chain_stops":True})
                break
            # Early representation clears less than the terminal endpoint.
            exponent=max(5*i+data["K"][2*(n+1-i)] for i in range(n+1))
            D=mult**exponent
            Y=[]
            for p in bs:
                row=image(data,p,n,t,lam)
                need((D*row["A"]).denominator==1 and (D*row["B"]).denominator==1,"early common denominator")
                Y.append([int(D*row["A"]),int(D*row["B"])])
            det=reduce(math.gcd,(a*d-b*c for (a,b),(c,d) in itertools.combinations(Y,2)))
            det=abs(det)
            need(det>0,"full image rank")
            beta=min(7*i+data["a"][2*(T-i)] for i in range(n+1))
            need(all((a*data["V"]+b) % (2**beta)==0 for a,b in Y),"uniform whole-lattice divisibility")
            need(det % (2**beta)==0,"native congruence-lattice determinant lower bound")
            G=[[sum(x*y for x,y in zip(a,b)) for b in bs] for a in bs]
            yq=qmat(Y)
            jac2=(yq.transpose()*qmat(G).inv()*yq).det()
            need(F(str(jac2))*gramdet(bs)==det*det*gramdet(zeros),"exact image-volume sequence")
            basevol=F(gramdet(zeros),gramdet(nb))
            lower=(P-Q)**(2*len(nb))
            upper=(P+Q)**(2*len(nb))
            need(lower <= basevol <= upper,"multiplication singular-value bounds")
            if name=="actual27" and basevol < P**(2*len(nb)):
                witness={"original":original,"V":data["V"],"word":data["word"],"T":T,"n":n,"t":t,
                         "next_basis":nb,"ratio_squared":str(basevol/P**(2*len(nb))),
                         "good_final_minor":str(qmat([[data["u"][1+i+j] for j in range(T//2)] for i in range(T//2)]).det())}
                need(witness["good_final_minor"]!="0","good-order native pointwise volume counterexample")
                stored = json.loads((ASSETS / "good_volume.json").read_text())
                need(witness["t"] == stored["t"] and F(witness["ratio_squared"]) == F(stored["ratio_squared"]), "retained good-order counterexample")
            out.append({"t":t,"n":n,"dimension":len(bs),"next_dimension":len(nb),
                        "beta":beta,"denominator_log2":exponent*math.log2(mult),
                        "native_determinant_excess_bits":math.log2(det)-beta,
                        "multiplier_volume_vs_P_bits":logq(basevol)/2-len(nb)*math.log2(P),
                        "projected_jacobian_log2":logq(F(str(jac2)))/2-2*math.log2(D)})
        emit(part="exact_volume_sequence",kind=name,T=T,source_price=math.log2(data["V"]),rows=out)


def amortization():
    P,Q=243,128
    rng=random.Random(26813)
    totals=[]
    witness=None
    for m,count in ((3,128),(4,128),(6,128),(8,64)):
        best=None
        good=0
        for _ in range(count):
            # u_1 through u_(2m-1) are exactly the entries used by the chain.
            word=[rng.randrange(2) for _ in range(2*m)]
            vv=[34+9*x for x in word]
            good_minor=int(fmpz_mat([[vv[1+i+j] for j in range(m)] for i in range(m)]).det())
            if not good_minor:
                continue
            good+=1
            product=F(1)
            row=[]
            for t in range(m-1):
                n=2*m-t-2
                depth=t+1
                bs=kernel([[vv[n+h-i] for i in range(n+1)] for h in range(1,depth+1)])
                need(len(bs)==2*m-2*(t+1),"good-order ladder dimensions")
                ratio=F(gramdet([multiply(r,P,Q) for r in bs]),gramdet(bs)*P**(2*len(bs)))
                product*=ratio
                row.append(logq(ratio)/2)
            bits=logq(product)/2
            if best is None or bits<best:
                best=bits
            if product<1:
                witness={"m":m,"word":word,"good_minor":str(good_minor),"product_ratio_squared":str(product),
                         "log2_product_ratio":bits,"individual_log2_ratios":row}
                break
        totals.append({"m":m,"tested":count,"good":good,"minimum_log2_product":best})
        if witness:
            break
    if witness:
        ys=realize(witness["word"])
        original=(36*ys[0]-251)//115
        data=native(original,len(witness["word"]))
        scale=F(4,243*2**data["word"][0][0])
        need(all(data["u"][j]/F(Q,P)**j == scale*(34+9*bit) for j,bit in enumerate(witness["word"])),"amortization witness native normalized increments")
        witness["native_y0"]=str(ys[0])
        witness["native_original"]=str(original)
        raise ArithmeticError("counterexample in the declared balanced finite domain")
    emit(part="whole_chain_volume",totals=totals,witness=witness)


def multiplicity():
    # A forced root suppresses the source coefficient.  A good final Hankel
    # block ensures some intermediate constant row is nonzero.  We measure
    # its actual paid price; we do not confuse it with sourcewise escape.
    for name,original,mult,carry in (("actual27",27,3,1),("mersenne40",17*2**40-1,3,1),
                                     ("short_chain4",short_chain(4)[0],3,1)):
        m=6
        T=2*m
        data=native(original,T,mult,carry)
        P,Q=mult**5,128
        lam=F(Q,P)
        need(fmpq_mat([[str(data["u"][1+i+j]) for j in range(m)] for i in range(m)]).det()!=0,"good final increment minor")
        result=[]
        for t in (0,2,4):
            M=m-t
            n=2*m-t-1
            monomials=[]
            for i in range(m):
                rr=[int(i==j) for j in range(m)]
                for _ in range(M):
                    rr=multiply(rr,P,Q)
                monomials.append(rr)
            constraints=rows(data,n,t,lam)
            filtered=[[sum(c*p for c,p in zip(row,poly)) for poly in monomials] for row in constraints]
            basis=kk(filtered,m)
            selected=min(basis,key=norm)
            p=[sum(selected[j]*monomials[j][i] for j in range(m)) for i in range(n+1)]
            initial=charge(data,p,n,t,lam)
            chain=[]
            escaped=False
            for j in range(M):
                rr=image(data,p,n-j,t+j,lam)
                need(rr["A"]==0,"prescribed remaining rational root")
                ch=charge(data,p,n-j,t+j,lam)
                chain.append({"j":j,"norm_bits":norm(p).bit_length(),"charge":ch,
                              "zero_affine":rr["zero"],"primitive_gain":rr.get("gain")})
                if not rr["zero"]:
                    need(not rr["source_zero"] and rr["a"]==0 and abs(rr["c"])==1 and rr["cert"]<=0,
                         "constant output is fully paid")
                    escaped=True
                    break
                p=divide(p,P,Q)
            need(escaped,"good minor prevents all-zero forced-root chain")
            result.append({"t":t,"forced_multiplicity":M,"residual_kernel_dimension":len(basis),
                           "initial_charge":initial,"chain":chain})
        emit(part="forced_multiplicity",kind=name,rows=result)


def chain_ratio(vv,P=243,Q=128):
    m=len(vv)//2
    need(len(vv)==2*m,"whole chain length")
    determinant=qmat([[F(vv[1+i+j]) for j in range(m)] for i in range(m)]).det()
    if not determinant:
        return None
    product=F(1)
    pieces=[]
    for t in range(m-1):
        n=2*m-t-2
        bs=kk([[F(vv[n+h-i]) for i in range(n+1)] for h in range(1,t+2)],n+1)
        need(len(bs)==2*m-2*(t+1),"full chain kernel dimensions")
        ratio=F(gramdet([multiply(r,P,Q) for r in bs]),gramdet(bs)*P**(2*len(bs)))
        product*=ratio
        pieces.append(logq(ratio)/2)
    return product,pieces,str(determinant)


def volume_repairs():
    # Positivity alone does not give cumulative volume amortization.
    m,M=8,1000
    L=2*m-1
    vv=[100*m*M**L+sum((-M-r)**j*M**(L-j) for r in range(1,m+1)) for j in range(2*m)]
    need(min(vv)>0,"positive moment witness")
    product,pieces,det=chain_ratio(vv)
    need(product<1,"whole-chain positive-data counterexample")
    witness={"m":m,"M":M,"recipe":"v[j]=100*m*M^(2*m-1)+sum((-M-r)^j*M^(2*m-1-j),r=1..m)",
             "good_minor":det,"ratio_squared":str(product),"bits":logq(product)/2,"pieces":pieces,
             "scope":"positive rational data only; no native-conductor claim"}
    stored = json.loads((ASSETS / "positive_volume.json").read_text())
    need(stored["m"] == m and stored["M"] == M and F(stored["ratio_squared"]) == product and stored["good_minor"] == det, "retained positive-data witness")
    emit(part="positive_volume_counterexample",m=m,bits=witness["bits"],pieces=pieces)
    # First test the actual remaining native premise separately.
    from .held import source
    rng=random.Random(78123)
    good=0
    worst=None
    native_witness=None
    for test in range(80):
        m=6
        word=[(rng.randrange(1,5),rng.randrange(1,4)) for _ in range(4*m+1)]
        V=source(word)
        original=2**word[0][0]*V-1
        data=native(original,2*m)
        need(data["word"][:-1]==word[:-1] and data["word"][-1][0]==word[-1][0],"arbitrary-conductor original replay")
        vals=[data["u"][j]/F(128,243)**j for j in range(2*m)]
        result=chain_ratio(vals)
        if result is None:
            continue
        good+=1
        product,pieces,det=result
        bits=logq(product)/2
        if worst is None or bits<worst:
            worst=bits
        if product<1:
            native_witness={"word":data["word"],"V":str(V),"original":str(original),"m":m,
                            "ratio_squared":str(product),"bits":bits,"pieces":pieces,"good_minor":det}
            raise ArithmeticError("counterexample in the declared native finite domain")
            break
    emit(part="native_volume_repair",tested=test+1,good=good,minimum_log2_product=worst,
         witness=native_witness is not None)


def zero_pairs():
    for name,original,mult,carry in (("actual27",27,3,1),("mersenne40",17*2**40-1,3,1),
                                     ("short_chain4",short_chain(4)[0],3,1),("short_chain8",short_chain(8)[0],3,1),
                                     ("minus5",5,3,-1),("five13",13,5,1)):
        for n,t in ((4,1),(8,3),(12,5)):
            data=native(original,n+t+1,mult,carry)
            if name=="actual27" and n==4:
                need(min(data["endpoints"])>=original,"noncontracting source-zero test prefix")
            P,Q=mult**5,128
            lam=F(Q,P)
            source_row=[lam**i*(data["V"]+data["q"][2*(n+t+1-i)]) for i in range(n+1)]
            bs=kk(rows(data,n,t,lam)+[source_row],n+1)
            values=[int(P**n*ev(p,lam)) for p in bs]
            candidates=[i for i,N in enumerate(values) if N]
            need(candidates,"source-zero image projects to nonzero A")
            pivot=min(candidates,key=lambda j:norm(bs[j]))
            p=bs[pivot]
            Np=values[pivot]
            outputs=[]
            for i,z in enumerate(bs):
                if i==pivot:
                    continue
                q=z if values[i] else [a+b for a,b in zip(z,p)]
                Nq=int(P**n*ev(q,lam))
                need(Nq and sum(x*y for x,y in zip(q,source_row))==0,"source-zero paired input")
                g=math.gcd(Np,Nq)
                ca,cb=Nq//g,-Np//g
                combined=[ca*a+cb*b for a,b in zip(p,q)]
                need(any(combined),"independent cancellation inputs")
                rr=image(data,combined,n,t,lam)
                need(rr["zero"],"full affine cancellation")
                d=divide(combined,P,Q)
                out=image(data,d,n-1,t+1,lam)
                B=max(norm(p),norm(q))
                C=F(abs(ca)*norm(p)+abs(cb)*norm(q),B)
                base_raw=min(image(data,p,n,t,lam)["raw"],image(data,q,n,t,lam)["raw"])
                # Recover the common envelope charge by replacing p's raw
                # precision and norm with the pair's shared lower bounds.
                baseline=charge(data,p,n,t,lam)+base_raw-image(data,p,n,t,lam)["raw"]+math.log2(norm(p))-math.log2(B)
                improvement=math.log2(P*(P-Q))-7-logq(C)
                after=charge(data,d,n-1,t+1,lam)
                base_budget = budget(data,p,n,t,lam)*F(2)**(base_raw-image(data,p,n,t,lam)["raw"])*F(norm(p),B)
                need(budget(data,d,n-1,t+1,lam) >= base_budget*F(P*(P-Q),Q)/C, "exact source-zero cancellation price")
                outputs.append({"multiplier_bits":max(abs(ca).bit_length(),abs(cb).bit_length()),
                                "combination_cost_log2":logq(C),"guaranteed_charge_change":improvement,
                                "baseline_charge":baseline,"output_charge":after,
                                "source_zero":out.get("source_zero"),"zero_affine":out["zero"],
                                "gain":out.get("gain"),"original_gain":out.get("original_gain")})
            emit(part="source_zero_pair_descent",kind=name,n=n,t=t,source_price=math.log2(data["V"]),
                 source_zero_lattice_rank=len(bs),outputs=outputs)
            # Normalize the A multipliers to one using a known affine-zero
            # row.  The cost then resides in that row and its source-zero lift.
            zero_basis=kk(rows(data,n,t,lam,True),n+1)
            rebased=[]
            for z in zero_basis:
                q=[a+b for a,b in zip(p,z)]
                need(int(P**n*ev(q,lam))==Np,"equal-projection rebase")
                B=max(norm(p),norm(q))
                C=F(norm(p)+norm(q),B)
                need(C<=2,"bounded multipliers after rebase")
                d=divide(z,P,Q)
                out=image(data,d,n-1,t+1,lam)
                raw=min(image(data,p,n,t,lam)["raw"],image(data,q,n,t,lam)["raw"])
                base=charge(data,p,n,t,lam)+raw-image(data,p,n,t,lam)["raw"]+math.log2(norm(p))-math.log2(B)
                after=charge(data,d,n-1,t+1,lam)
                improvement=math.log2(P*(P-Q))-7-logq(C)
                base_budget = budget(data,p,n,t,lam)*F(2)**(raw-image(data,p,n,t,lam)["raw"])*F(norm(p),B)
                need(budget(data,d,n-1,t+1,lam) >= base_budget*F(P*(P-Q),Q)/C, "exact rebased pair price")
                rebased.append({"cost_log2":logq(C),"initial_charge":base,"output_charge":after,
                                "source_zero":out.get("source_zero"),"zero_affine":out["zero"],"gain":out.get("gain")})
            emit(part="rebased_source_zero_pairs",kind=name,n=n,t=t,rows=rebased)
