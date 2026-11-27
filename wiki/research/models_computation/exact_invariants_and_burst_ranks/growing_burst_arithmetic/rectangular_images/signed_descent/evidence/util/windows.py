"""Finite signed-window, decoder and full-conductor price checks.

All mathematical obligations use integers or fractions and explicit failures.
The finite realizers vary with their words; no infinite orbit is inferred.
"""
import itertools
import json
import math
import random
from fractions import Fraction as F
from functools import reduce
from pathlib import Path

from flint import ctx, fmpz_mat
from .held import BASE

ctx.threads = 1
P, Q, R = 243, 128, 115
LAM, RHO = F(Q, P), F(P, Q)

def need(test, label):
    if not test:
        raise ArithmeticError(label)


def emit(**row):
    print(json.dumps(row), flush=True)


def norm(c):
    return sum(map(abs, c))


def ev(c, x):
    value = 0
    for a in reversed(c):
        value = value * x + a
    return value


def nval(c):
    return int(Q ** (len(c) - 1) * ev(c, RHO))


def win(c, word, k):
    return sum(a * word[i + k] for i, a in enumerate(c))


def classify(c, m):
    value = ev(c, RHO)
    return "zero" if not value else "dominant" if abs(value) > norm(c) * LAM**m else "near"


def kernel(matrix):
    """Saturated kernel via a full unimodular LLL basis and rank check.

    There are exactly nullity zero-image rows. The remaining rows have
    independent images, so every integral kernel element uses zero-image
    rows only. Adaptive penalty is computational, not a theorem input.
    """
    m, J = len(matrix), len(matrix[0])
    rank = fmpz_mat(matrix).rank()
    bits = max(abs(x).bit_length() for rr in matrix for x in rr)
    for extra in (0, 128, 512):
        penalty = 1 << (2 * J + 2 * bits + 40 + extra)
        lattice = [[int(i == j) for j in range(J)] + [penalty * matrix[k][i] for k in range(m)] for i in range(J)]
        red = fmpz_mat(lattice).lll()
        need(abs(int(fmpz_mat([rr[:J] for rr in red.tolist()]).det())) == 1, "unimodular kernel reduction")
        result = [list(map(int, rr[:J])) for rr in red.tolist() if not any(rr[J:])]
        if len(result) == J - rank:
            need(all(not sum(a*b for a,b in zip(c, rr)) for c in result for rr in matrix), "kernel equation")
            return result
    raise ArithmeticError("incomplete integer kernel")


def wk(word, m, J, ys=None):
    matrix = [[word[i+k] for i in range(J)] for k in range(m)]
    if ys is not None:
        matrix.append(ys[:J])
    return kernel(matrix)


def realize(word):
    L, mod = len(word), Q ** len(word)
    offset = sum(e * P**(L-1-i) * Q**i for i, e in enumerate(word))
    r = (-R * offset * pow(P**L, -1, mod)) % mod
    y0 = r + mod * ((106-r) * pow(mod, -1, R) % R)
    need(y0 > 0 and y0 % R == 106, "original coset")
    ys = [y0]
    for e in word:
        need(ys[-1] % Q == -e % Q, "native pair guard")
        ys.append((P * ys[-1] + R*e) // Q)
    return ys


def divide(c):
    """Exact division by Q*z-P, after its rational root has been checked."""
    need(ev(c, RHO) == 0, "nonzero rational remainder")
    d = []
    previous = 0
    for ci in c[:-1]:
        x = Q*previous-ci
        need(x % P == 0, "nonintegral quotient")
        previous = x//P
        d.append(previous)
    need(c[-1] == Q*previous, "leading coefficient")
    need(R*norm(d) <= norm(c), "strong l1 descent bound")
    return d


def decoder(c):
    N = nval(c)
    scaled = [Q**(len(c)-1)*x for x in c]
    scaled[0] -= N
    return N, divide(scaled)


def algebra():
    from .held import actual
    rng = random.Random(829)
    counts = {"A": 0, "B": 0, "C": 0, "D": 0, "G": 0, "rank": 0}
    for sample in range(6):
        word = [rng.randrange(2) for _ in range(56)]
        ys = realize(word)
        original=(36*ys[0]-251)//115
        need(115*original==36*ys[0]-251 and original>0,"calibration original dictionary")
        native,_=actual(original,2*len(word))
        expected=[k for bit in word for k in ((2,3) if bit else (3,2))]
        need(all(pair==(k,1) for pair,k in zip(native,expected)),"literal paired native conductors")
        CL = ys[-1]*LAM**len(word)
        need(ys[0] <= CL < ys[0]+1, "finite real limit interval")
        for m, J in ((2,5), (4,8), (8,14), (12,20), (16,25)):
            bs = wk(word,m,J)
            for c in bs:
                S = sum(x*y for x,y in zip(c,ys))
                need(S % Q**m == 0, "Lemma A")
                counts["A"] += 1
                tail = sum((sum(ci*word[i+k] for i,ci in enumerate(c) if i+k < len(word))*LAM**k for k in range(len(word))), F(0))*F(R,P)
                need(S == CL*ev(c,RHO)-tail, "finite Lemma B")
                need(abs(tail) <= norm(c)*LAM**m, "tail estimate")
                counts["B"] += 1
                if classify(c,m) == "dominant":
                    need(S != 0, "signed nonvanishing")
                    need(Q**m < (ys[0]+1)*abs(ev(c,RHO))+norm(c)*LAM**m, "exact signed source price")
                    counts["C"] += 1
            source_zero = wk(word,m,J,ys)
            for c in source_zero:
                N,d = decoder(c)
                need(all(N*ys[k] == -R*win(d,word,k) for k in range(m+1)), "Lemma G")
                need(norm(c)*LAM**m >= CL*abs(ev(c,RHO)), "near source zero")
                counts["G"] += 1
                if not N:
                    dd = divide(c)
                    need(all(win(dd,word,k)==0 for k in range(m+1)), "conditional exact descent")
                    counts["D"] += 1
            hd = fmpz_mat([[word[i+j] for j in range(m+1)] for i in range(m+1)]).det()
            if hd:
                need(any(sum(x*y for x,y in zip(c,ys)) for c in bs), "Theorem R nonzero image")
                counts["rank"] += 1
    # Two corrections to the unqualified trichotomy/corollary.
    repeat = [-1,1]
    need(classify(repeat,1)=="near", "repeat at m=1")
    d = [Q,P]
    c = [-P*Q,Q*Q-P*P,P*Q]
    word = [1,0,1]
    need(win(c,word,0)==0 and nval(c)==0 and win(d,word,0)==Q, "nonzero vanishing output witness")
    ys = realize(word)
    need(sum(ci*yi for ci,yi in zip(c,ys)) == R*Q, "vanishing output exact value")
    emit(part="algebra", counts=counts, literal_native_bursts=6*112, repeat_m1_value=str(RHO-1), repeat_m1_bound=str(2*LAM),
         vanishing_not_source_zero={"word":word,"c":c,"d":d,"S":R*Q,"y0":ys[0]})


def low_sources(K, depth=24):
    """Exact cylinder enumeration, pruned by the same least positive source."""
    limit = 1 << K
    frontier = [(106,106,())]
    mod, shift = R,R
    counts=[]
    for length in range(depth):
        nxt=[]
        inv=pow(shift,-1,Q)
        for y0,endpoint,word in frontier:
            for e in (0,1):
                lift=((-e-endpoint)*inv)%Q
                source=y0+lift*mod
                if source > limit:
                    continue
                end=(P*(endpoint+lift*shift)+R*e)//Q
                need(end*Q == P*(endpoint+lift*shift)+R*e,"integer cylinder lift")
                nxt.append((source,end,word+(e,)))
        counts.append({"length":length+1,"surviving_cylinders":len(nxt),"least_source":min((s for s,_,_ in nxt),default=None)})
        if not nxt:
            break
        frontier=nxt
        mod*=Q
        shift*=P
    emit(part="low_source_native", K=K, rows=counts,
         last_nonempty=[{"y0":s,"word":list(w)} for s,_,w in frontier][:8])


def rigidity():
    # Literal first test of a finite word-only implication, including its
    # nonvacuity check; long repeated constant blocks are counted separately.
    totals=[]
    witness=None
    for m in (2,3,4):
        J=m+2
        L=m+J-1
        item={"m":m,"J":J,"words":0,"good":0,"nonvacuous_near_only":0,"K40_vacuous_good":0}
        for word in itertools.product((0,1),repeat=L):
            item["words"]+=1
            H=fmpz_mat([[word[i+j] for j in range(m+1)] for i in range(m+1)])
            if not H.det():
                continue
            item["good"]+=1
            bs=wk(word,m,J)
            # All nonzero integer rows have l1 at least one: this certifies
            # there are NO short rows, not just no short LLL-basis rows.
            threshold=F(Q**m,1)/( (2**40+1)*RHO**(J-1)+LAM**m)
            need(threshold < 1,"vacuous finite-height test")
            item["K40_vacuous_good"]+=1
            # A finite first test with an actual prescribed l1 budget 8.
            near=[c for c in bs if norm(c)<=8 and classify(c,m)!="dominant"]
            dom=[c for c in bs if norm(c)<=8 and classify(c,m)=="dominant"]
            if near and not dom:
                item["nonvacuous_near_only"]+=1
            if witness is None:
                ys=realize(word)
                if ys[0] > 2**40:
                    witness={"word":list(word),"m":m,"J":J,"hankel_det":int(H.det()),"least_native_y0":ys[0]}
        totals.append(item)
    emit(part="finite_rigidity", rows=totals, vacuity_counterexample=witness,
         caveat="LLL sample for norm 8; exhaustive vacuity at K=40. No infinite rigidity theorem inferred.")
    for word0 in itertools.product((0,1),repeat=9):
        dets=[int(fmpz_mat([[word0[i+j] for j in range(m+1)] for i in range(m+1)]).det()) for m in (2,3,4)]
        if all(dets):
            word=list(word0)+[0]*6
            ys=realize(word)
            if ys[0]>2**40:
                emit(part="consecutive_vacuous_counterexample",word=word,good_orders=[2,3,4],dets=dets,least_native_y0=str(ys[0]),
                     source_height_K=40,all_J="m+2 through 3m; short threshold is below 1")
                break
    for K in (20,30,40):
        low_sources(K)


def decoders():
    rng=random.Random(9021)
    rows=[]
    for length,m,J in ((28,4,10),(40,8,18),(56,12,26)):
        word=[rng.randrange(2) for _ in range(length)]
        ys=realize(word)
        c1=next(c for c in wk(word,m,J,ys) if nval(c))
        c2=next(c for c in wk(word,m+1,J,ys) if nval(c) and fmpz_mat([c1,c]).rank()==2)
        N1,N2=nval(c1),nval(c2)
        g=math.gcd(N1,N2)
        mixed=[N2//g*a-N1//g*b for a,b in zip(c1,c2)]
        d=divide(mixed)
        need(all(win(d,word,k)==0 for k in range(m+1)),"decoder elimination depth")
        value=sum(di*yi for di,yi in zip(d,ys))
        need(value % Q**(m+1) == 0,"decoder descent precision")
        gain=lambda c,depth: depth*7-math.log2(norm(c))-float(len(c)-1)*math.log2(P/Q)
        rows.append({"m":m,"J":J,"source_bits":ys[0].bit_length(),"input_norm_bits":[norm(c1).bit_length(),norm(c2).bit_length()],
                     "multiplier_bits":[abs(N2//g).bit_length(),abs(N1//g).bit_length()],
                     "output_norm_bits":norm(d).bit_length(),"output_source_zero":value==0,
                     "coarse_gain_inputs":[gain(c1,m),gain(c2,m+1)],"coarse_gain_output":gain(d,m+1)})
    emit(part="decoder_elimination",rows=rows)


def short_chain(r):
    B=3**7*(3**8*699598486275416597+11185*2**53)+8479*2**67
    M=3**54
    v0=((9*(5*2**78+B)-2**83)*pow(2,-85,M))%M
    t0=((9*v0+1)*pow(2,-(3*r+1),9*M))%(9*M)
    t0 += (9*M)*((7-t0)*pow(9*M,-1,8)%8)
    h=r-1
    C=9**h-8**h
    lift=0
    while math.gcd(18*8**h*(t0+lift*8*3**56)-1,C)!=1:
        lift+=1
    t=t0+lift*8*3**56
    v=(2**(3*r+1)*t-1)//9
    need(v%M==v0 and v%2==1 and t%8==7,"full short-chain source guard")
    u=(1+4*v)//9
    need(9*u==1+4*v,"short-chain ternary division")
    z=32*u-5
    n=(2**78*z-B)//3**51
    need(3**51*n==2**78*z-B and n>0 and n%2==1,"complete original")
    x=n
    for _ in range(86):
        x=(3*x+1)//2 if x%2 else x//2
    need(x==9*8**r*t-5,"literal 86-step original clock")
    for j in range(r-1):
        need((x+1)%8==4,"short chain k=2")
        x=(9*x+5)//8
        need(x==9**(j+2)*8**(r-j-1)*t-5,"short chain recurrence")
    return n, {"r":r,"primitive_group":C,"lift":lift,"original_bits":n.bit_length()}


def general_trial(original,n,t,multiplier=3,carry=1):
    from .held import actual
    from .held import setup,v2
    T=n+t+1
    word,vs=actual(original,2*T+1,multiplier,carry)
    a,K,Qs,_,TT=setup(word,multiplier)
    qs=[F(carry*x,multiplier**K[TT]) for x in Qs]
    V=vs[0]
    need(all(V+qs[j] == F(2**a[j]*vs[j],multiplier**K[j]) for j in range(TT+1)),"general full conductor identity")
    f=[V+qs[2*j] for j in range(T+1)]
    u=[f[j+1]-f[j] for j in range(T)]
    lam=F(128,multiplier**5)
    d=[u[j]/lam**j for j in range(T)]
    rows=[]
    for h in range(1,t+1):
        rr=[d[n+h-i] for i in range(n+1)]
        den=math.lcm(*(z.denominator for z in rr))
        ii=[int(den*z) for z in rr]
        g=reduce(math.gcd,ii)
        rows.append([x//g for x in ii])
    bs=kernel(rows)
    out=[]
    for p in bs:
        w=[p[i]*lam**i for i in range(n+1)]
        A=sum(w)
        B=sum(w[i]*qs[2*(T-i)] for i in range(n+1))
        source_value=A*V+B
        early=sum(w[i]*f[n+1-i] for i in range(n+1))
        need(source_value==early,"correct rectangular telescope indices")
        tail=sum(w[i]*(f[T]-f[T-i]) for i in range(n+1))
        need(source_value==f[T]*A-tail,"finite real sign identity")
        exact_bound=sum(abs(w[i])*abs(f[T]-f[T-i]) for i in range(n+1))
        if carry>0:
            crude_bound=sum(map(abs,w))*(f[T]-f[t+1])
            need(abs(tail)<=exact_bound<=crude_bound,"positive finite tails")
            word_dom=abs(A)>crude_bound
            source_dom=V*abs(A)>crude_bound
            need(not source_dom or source_value!=0,"finite signed nonvanishing")
        else:
            word_dom=source_dom=None
        if not (A or B):
            out.append({"zero_polynomial":True,"A_zero":True,"source_zero":True,"word_dominant":False,"source_dominant":False})
            continue
        den=math.lcm(A.denominator,B.denominator)
        ai,bi=int(A*den),int(B*den)
        g=math.gcd(ai,bi)
        ai,bi=ai//g,bi//g
        cert=min(v2(p[i])+7*i+a[2*(T-i)] for i in range(n+1) if p[i])+v2(den)-v2(g)
        val=ai*V+bi
        if val:
            need(v2(val)>=cert,"general native precision")
            need(cert<0 or 2**cert<=(abs(ai)+abs(bi))*V,"general original height")
        oa,ob=ai*(multiplier-2),ai*carry+2**word[0][0]*bi
        eta=math.gcd(oa,ob)
        oa,ob=oa//eta,ob//eta
        ocert=cert+word[0][0]-v2(eta)
        oval=oa*original+ob
        need(oval*eta==2**word[0][0]*val,"whole-original primitive pullback")
        if oval:
            need(v2(oval)>=ocert and (ocert<0 or 2**ocert<=(abs(oa)+abs(ob))*original),"whole-original paid inequality")
        out.append({"zero_polynomial":False,"A_zero":A==0,"source_zero":source_value==0,
                    "word_dominant":word_dom,"source_dominant":source_dom,"gain":cert-math.log2(abs(ai)+abs(bi)),
                    "original_gain":ocert-math.log2(abs(oa)+abs(ob))})
    return {"n":n,"t":t,"source_bits":V.bit_length(),"rows":len(out),
            "classes":{k:sum(bool(row[k]) for row in out) for k in ("zero_polynomial","A_zero","source_zero","word_dominant","source_dominant")},
            "best_word_signed_gain":max((r["gain"] for r in out if r["word_dominant"] and "gain" in r),default=None),
            "best_source_signed_gain":max((r["gain"] for r in out if r["source_dominant"] and "gain" in r),default=None),
            "best_source_signed_original_gain":max((r["original_gain"] for r in out if r["source_dominant"] and "original_gain" in r),default=None),
            "original_price":math.log2(original)}


def general():
    for name,original,q,carry in (("actual27",27,3,1),("mersenne40",17*2**40-1,3,1),
                                   ("minus5",5,3,-1),("minus17",17,3,-1),("five13",13,5,1),("five17",17,5,1)):
        for n in (8,16):
            emit(part="general_finite_sign",kind=name,**general_trial(original,n,n//2,q,carry))
    for r in (4,8):
        original,info=short_chain(r)
        emit(part="general_finite_sign",kind="primitive_short_chain",chain=info,**general_trial(original,24,12))


def fast_eval_binary(coeff,x):
    # One final gcd, avoiding a rational gcd after every Horner step.
    num,den=0,1
    for c in reversed(coeff):
        num=num*x.numerator+c*den*x.denominator
        den*=x.denominator
    return F(num,den)


def defect():
    from .held import v2
    data=json.loads((BASE / "evidence/assets/defect_period.json").read_text())
    t=data["period"]
    block=list(map(int,data["block"]))
    need(t==10007 and block[0]==1,"retained defect fixture")
    T=3*t+1
    fb=fast_eval_binary(block,LAM)
    x=LAM**t
    eps=[block[j%t] for j in range(T+1)]
    eps[3*t]^=1
    E=fb*(1+x+x*x)+eps[3*t]*x**3+eps[3*t+1]*x**3*LAM
    k0=2
    vf=-(F(34,115)+E/27)
    mod=1 << (7*(T+1))
    V=vf.numerator*pow(vf.denominator,-1,mod)%mod
    need(V>0 and V%2==1,"defect positive odd original")
    ks=[k for bit in eps for k in ((2,3) if bit else (3,2))]
    v=V
    for i in range(2*T):
        powered=3**ks[i]*v
        need(v2(powered-1)==1 and v2(powered+1)==1+ks[i+1],"all defect native guards")
        v=(powered+1) >> (1+ks[i+1])
    # The periodic row p=z-z^(t+1) kills all t constraints. Its output
    # equals the same signed row already retained, now by the finite sign test.
    for h in range(1,t+1):
        need(eps[2*t+h-1]==eps[t+h-1],"defect periodic kernel")
    coeff0=F(136,243*2**k0)
    coeff1=F(36,243*2**k0)
    qt=coeff0*(1-x)/(1-LAM)+coeff1*fb
    q2t=qt*(1+x)
    q3t=qt*(1+x+x*x)
    qT=q3t+x**3*(coeff0+coeff1*eps[3*t])
    qt1=qt+x*(coeff0+coeff1*eps[t])
    A=LAM*(1-x)
    B=LAM*q3t-LAM*x*q2t
    need(B==LAM*qt and A>0 and B>0,"defect finite affine row")
    tail_bound=LAM*(1+x)*(qT-qt1)
    need(A>tail_bound,"defect word-only finite dominance")
    den=math.lcm(A.denominator,B.denominator)
    ai,bi=int(A*den),int(B*den)
    content=math.gcd(ai,bi)
    ai,bi=ai//content,bi//content
    cert=7*T-v2(content)
    value=ai*V+bi
    height=abs(ai)+abs(bi)
    need(value>0 and v2(value)>=cert and 2**cert<=height*V,"defect paid original inequality")
    original=2**k0*V-1
    oa,ob=ai,ai+2**k0*bi
    eta=math.gcd(oa,ob)
    oa,ob=oa//eta,ob//eta
    ocert=cert+k0-v2(eta)
    need(2**ocert<=(abs(oa)+abs(ob))*original,"defect whole-original price")
    # Check the scalar dictionary to the already-retained filtered row.
    need(-3105*A==-3105*LAM*(1-x),"slope dictionary")
    need(-3105*B==-918*LAM*(1-x)-115*LAM*fb,"intercept dictionary")
    emit(part="defect_finite_sign",period=t,guarded_bursts=2*T,source_bits=V.bit_length(),
         finite_word_dominant=True,primitive_height_bits=height.bit_length(),cert=cert,
         gain=cert-math.log2(height),source_price=math.log2(V),
         original_gain=ocert-math.log2(abs(oa)+abs(ob)),original_price=math.log2(original),
         same_retained_cheap_row=True)


def paired_handoff():
    # Arithmetic check of the supplied n=27 paired row, not an audit of
    # its same-landing occurrence construction.
    from .held import v2
    n=27
    aa,bb=295245,416993
    need(v2(aa*n+bb)==23,"supplied same-landing row value")
    k=v2(n+1)
    V=(n+1)>>k
    A,B=aa*2**k,bb-aa
    g=math.gcd(A,B)
    a,c=A//g,B//g
    cert=23-v2(g)
    need(a*V+c==(aa*n+bb)//g,"same original conversion")
    need(2**cert<=(abs(a)+abs(c))*V,"same original paired price")
    emit(part="paired_handoff",original=n,V=V,row_in_V=[a,c],cert=cert,
         gain=cert-math.log2(abs(a)+abs(c)),source_price=math.log2(V),
         kernel_membership="not established; rational rank two alone does not pay an integral representation")


def general_descent():
    from .held import actual
    from .held import setup,v2
    for name,original in (("actual27",27),("mersenne40",17*2**40-1)):
        for n,t in ((8,3),(12,5),(16,7)):
            T=n+t+1
            word,vs=actual(original,2*T+1)
            a,K,Qs,_,TT=setup(word)
            qs=[F(x,3**K[TT]) for x in Qs]
            f=[vs[0]+qs[2*j] for j in range(T+1)]
            u=[f[j+1]-f[j] for j in range(T)]
            rational_rows=[[LAM**i*u[n+h-i] for i in range(n+1)] for h in range(1,t+1)]
            rational_rows += [[LAM**i for i in range(n+1)], [LAM**i*qs[2*(T-i)] for i in range(n+1)]]
            matrix=[]
            for rr in rational_rows:
                den=math.lcm(*(x.denominator for x in rr))
                ii=[int(x*den) for x in rr]
                g=reduce(math.gcd,ii)
                matrix.append([x//g for x in ii])
            basis=kernel(matrix)
            gains=[]
            zeros=zero_polys=0
            for p in basis:
                w=[p[n-j]*LAM**(n-j) for j in range(n+1)]
                need(sum(w)==0 and sum(w[j]*f[j+t+1] for j in range(n+1))==0,"exact affine-zero premise")
                d=[]
                partial=0
                for ww in w[:-1]:
                    partial+=ww
                    d.append(-partial)
                need(2*sum(map(abs,d)) <= n*sum(map(abs,w)),"sharp E-1 l1 bound")
                need(all(sum(d[j]*u[j+h] for j in range(n))==0 for h in range(1,t+2)),"general extra constraint after zero output")
                A=sum(d)
                B=sum(d[j]*qs[2*(j+t+2)] for j in range(n))
                if not (A or B):
                    zero_polys+=1
                    continue
                den=math.lcm(A.denominator,B.denominator)
                aa,bb=int(den*A),int(den*B)
                content=math.gcd(aa,bb)
                aa,bb=aa//content,bb//content
                cert=min(v2(x.numerator)-v2(x.denominator)+a[2*(j+t+2)] for j,x in enumerate(d) if x)+v2(den)-v2(content)
                value=aa*vs[0]+bb
                zeros+=value==0
                if value:
                    need(v2(value)>=cert and (cert<0 or 2**cert<=(abs(aa)+abs(bb))*vs[0]),"paid general descent")
                    gains.append(cert-math.log2(abs(aa)+abs(bb)))
                oa,ob=aa,aa+2**word[0][0]*bb
                eta=math.gcd(oa,ob)
                oa,ob=oa//eta,ob//eta
                ocert=cert+word[0][0]-v2(eta)
                oval=oa*original+ob
                need(oval*eta==2**word[0][0]*value,"general descent original pullback")
                if oval:
                    need(ocert<0 or 2**ocert<=(abs(oa)+abs(ob))*original,"general descent original price")
            emit(part="general_exact_descent",kind=name,n=n,t=t,affine_zero_rows=len(basis),
                 after_descent_zero_polynomials=zero_polys,after_descent_source_zero=zeros,
                 nonzero_rows=len(gains),best_nonzero_gain=max(gains,default=None),source_price=math.log2(vs[0]))
