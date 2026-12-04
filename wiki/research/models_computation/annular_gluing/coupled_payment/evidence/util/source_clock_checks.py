"""Exact source-clock failures and the conditional finite-clock consumer."""

from fractions import Fraction as F


def need(value, message):
    if not value:
        raise RuntimeError(message)


def v2(n):
    need(n != 0, "valuation of zero")
    return (n & -n).bit_length() - 1


def burst(n):
    ell = v2(n + 1)
    u = (n + 1) // (1 << ell)
    z = 3**ell * u - 1
    b = 1 + v2(z)
    return ell, b, z // (1 << (b - 1))


def body(n, max_bursts=20000):
    out = []
    for _ in range(max_bursts):
        ell, b, end = burst(n)
        if ell < 2 or 1 << (ell - 1 + b) >= 3**ell:
            return out
        out.append((ell, b, n))
        n = end
    raise RuntimeError("body censor; do not treat as completed")


def compose(word):
    T, A, C = 0, 0, 0
    for ell, b in word:
        C = 3**ell * C + (1 << A) * (3**ell - (1 << ell))
        T += ell
        A += ell - 1 + b
    return T, A, C


def upper_rho(word, final_cycle_start):
    """Eventually periodic negative comparison for the same full word."""
    T0, A0, C0 = compose(word[:final_cycle_start])
    T1, A1, C1 = compose(word[final_cycle_start:])
    return ((1 << A0) * F(-C1, 3**T1 - (1 << A1)) - C0) / 3**T0


def lower_certificates(p):
    bd = body(p)
    word = [(ell, b) for ell, b, _ in bd]
    T, A, _ = compose(word)
    last_bound = F(1)
    prefix_bound = F(1)
    optimized_bound = F(1)
    size_bound = F(1)
    free_t = 0
    rec = []
    for j in range(1, len(word) + 1):
        w = word[:j]
        tj, aj, cj = compose(w)
        modulus = 1 << (aj + 1)
        if aj + 1 <= p.bit_length():
            free_t = tj
        rho = upper_rho(w, j - 1)
        need((p - rho).numerator % modulus == 0, "CCS congruence")
        need(p > rho, "CCS positive separation")
        last_bound = rho + F(modulus, rho.denominator)
        prefix_bound = max(prefix_bound, last_bound)
        for i in range(j):
            r = upper_rho(w, i)
            need((p - r).numerator % modulus == 0, "suffix cycle congruence")
            need(p > r, "suffix cycle separation")
            optimized_bound = max(optimized_bound, r + F(modulus, r.denominator))
        r = F(-((1 << aj) + cj), 3**tj)
        need((p - r).numerator % modulus == 0, "minus-one congruence")
        optimized_bound = max(optimized_bound, r + F(modulus, r.denominator))
        t0, a0, c0 = compose(w[:-1])
        ell, _ = w[-1]
        transported = F((1 << a0) * ((1 << ell) - 1) - c0, 3**t0)
        size_bound = max(size_bound, transported)
        rec.append({"prefix": j, "T": tj, "A": aj, "rho": str(rho),
                    "last_bound": str(last_bound), "size": str(transported)})
    optimized_bound = max(optimized_bound, size_bound)
    need(prefix_bound <= p and optimized_bound <= p, "source lower bound")
    return {"p": p, "word": word, "T": T, "A": A, "free_t": free_t,
            "post_t": T-free_t, "last": str(last_bound), "prefix": str(prefix_bound),
            "optimized": str(optimized_bound),
            "last_pays": 1 << T <= (last_bound + 1)**3,
            "prefix_pays": 1 << T <= (prefix_bound + 1)**3,
            "optimized_pays": 1 << T <= (optimized_bound + 1)**3,
            "GSC3": 1 << T <= (p + 1)**3, "prefixes": rec}


def repeated_body_fall(k):
    modulus = 1 << (6*k + 1)
    p = (-73 * pow(17, -1, modulus)) % modulus
    n, A, C = p, 0, 0
    for t, a in enumerate([1, 1, 2, 2] * k, 1):
        need(v2(3*n+1) == a, "1122 itinerary")
        n = (3*n+1) >> a
        C = 3*C + (1 << A)
        A += a
        need(n > p, "1122 no earlier descent")
        need(3**t*p + C == (1 << A)*n, "1122 carry")
    need((17*p+73) % (2*(64**k)) == 0, "1122 positive dividend")
    return {"k": k, "p": p, "terminal": n, "time": 4*k, "bodies": k}


def quotient_record(p):
    bd = body(p)
    word = [(ell,b) for ell,b,_ in bd]
    if not word:
        return {"p":p,"T":0,"prefixes":[]}
    T,_,_ = compose(word)
    rows=[]
    boundary_exhaustion=None
    step_exhaustion=None
    n=p
    A=C=t=0
    for j,(ell,b) in enumerate(word,1):
        for a in [1]*(ell-1)+[b]:
            need(v2(3*n+1)==a,"native valuation")
            n=(3*n+1)>>a
            C=3*C+(1<<A)
            A+=a
            t+=1
            if step_exhaustion is None and A+1>p.bit_length():
                step_exhaustion={"t":t,"A":A,"n":n,"post":T-t,
                                 "ratio":str(F(3**t,n)),
                                 "reserve_pays":(1<<(T-t))*n**3<=3**(3*t)}
        modulus=1<<(A+1)
        r=upper_rho(word[:j],j-1)
        a,d=r.numerator,r.denominator
        residue=(-a*pow(modulus,-1,d))%d if d>1 else 0
        # Include positivity of the source, not just positivity of N.
        lift=max(0,(-a-modulus*residue)//(modulus*d)+1)
        N0=residue+d*lift
        source=F(a+modulus*N0,d)
        need(source.denominator==1 and 0<source<modulus,"least source from quotient")
        need((p-source)%modulus==0,"same source cylinder")
        # Exact quotient for the actual original; no independent CRT choice.
        N=(d*p-a)//modulus
        need(d*p-a==modulus*N,"dividend quotient")
        need(N>=1,"positive native quotient")
        need((N-N0)%d==0,"odd denominator congruence")
        if modulus>p:
            need(source==p and N==N0,"post-exhaustion fixed original")
        rows.append({"burst":j,"T":t,"A":A,"rho":str(r),"N":N,
                     "least_N":N0,"least_source":int(source),
                     "quotient_pays_clock":(int(source)+1)**3>=1<<t})
        if boundary_exhaustion is None and A+1>p.bit_length():
            boundary_exhaustion={"t":t,"A":A,"n":n,"post":T-t,
                                 "ratio":str(F(3**t,n)),
                                 "reserve_pays":(1<<(T-t))*n**3<=3**(3*t)}
    return {"p":p,"T":T,"prefixes":rows,"boundary_exhaustion":boundary_exhaustion,
            "step_exhaustion":step_exhaustion}


def native_orbit(m,cap=10000):
    rows=[(0,m,0,0)]
    n=m; A=C=0
    for t in range(1,cap+1):
        if n==1:
            return rows
        a=v2(3*n+1)
        n=(3*n+1)>>a
        C=3*C+(1<<A)
        A+=a
        rows.append((t,n,A,C))
    raise RuntimeError("native orbit censor")


def clock_consumer(m):
    rows=native_orbit(m)
    L=rows[-1][0]
    lam=m.bit_length()
    B=6*L+8*lam+1
    # This is a conditional clock-based bank, not an independent formula for L.
    K=B+2*m*(1<<B)
    for t,n,A,C in rows:
        j=n.bit_length()-1
        S=F(3**t*m+C,3**t)
        x=F(1<<A,3**t)
        need(S==x*n,"same-original mass")
        need(S<=m*F(4,3)**t,"mass envelope")
        need(t+8*j<=B,"finite duration consumer")
        H=K-t-8*j
        need(H>=S+x,"terminal center liability")
    # Exact annular charts and maximal climbs on this one finite orbit.
    values=[row[1] for row in rows]
    js=[n.bit_length()-1 for n in values]
    beta=[0]*len(rows)
    exits=[None]*len(rows)
    for i in range(L):
        end=i+1
        while js[end]==js[i]:
            end+=1
        exits[i]=end
    for i in reversed(range(L)):
        end=exits[i]
        beta[i]=(end-i)+beta[end] if js[end]>js[i] else (1<<(js[i]+1))-2
    port=0
    debit=0
    while port<L:
        end=exits[port]
        debit+=end-port+beta[end]-beta[port]
        need(debit==end+beta[end]-beta[0],"signed debit telescope")
        need(debit<=B+(1<<(B//8+1))-2-beta[0],"all-prefix debit envelope")
        port=end
    return {"m":m,"hitting_time":L,"B":B,"bank_bits":K.bit_length(),
            "beta0":beta[0],"total_signed_debit":debit}


def control(mult,sign,p,word):
    n=p; A=C=0
    for t,a in enumerate(word,1):
        need(v2(mult*n+sign)==a,"control native word")
        n=(mult*n+sign)>>a
        C=mult*C+(1<<A)
        A+=a
    need(n==p,"control returns")
    D=(1<<A)-sign*C-mult**len(word)
    need(D==((1<<A)-mult**len(word))*(1-p),"cyclic D formula")
    return {"mult":mult,"sign":sign,"p":p,"word":word,"D":D,
            "lap_time":len(word),"lap_scale":str(F(1<<A,mult**len(word)))}
