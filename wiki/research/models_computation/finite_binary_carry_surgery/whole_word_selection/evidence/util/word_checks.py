"""Exact word, divisor and window certificates.

Author evidence; no universal cycle-exclusion claim.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd


def require(condition, detail="exact author check failed"):
    if not condition:
        raise AssertionError(detail)


def affine(w, m=3):
    a, b, q = 1, 0, 1
    for e in w:
        if e == "1":
            a, b = m * a, m * b + q
        q *= 2
    return a, b, q


def cycle(n, s=1, m=3):
    out, seen = [], set()
    x = n
    while x not in seen:
        seen.add(x)
        out.append(x)
        x = x // 2 if x % 2 == 0 else (m * x + s) // 2
        require(len(out) < 100000)
    require(x == n, (n, s, m, "not cyclic"))
    return out


def word(ns):
    return "".join(str(n % 2) for n in ns)


def labels(w, s=1, m=3):
    a, b, q = affine(w, m)
    if q == a:
        return None
    x = F(s * b, q - a)
    start = x
    out = []
    for e in w:
        require(x.denominator % 2 == 1)
        require((x.numerator % 2) == int(e))
        out.append(x)
        x = x / 2 if e == "0" else (m * x + s) / 2
    require(x == start)
    return out


FIXTURES = [(235, 893), (13, 131), (71, 3985), (149, 667), (991, 6481), (2617, 10339)]


def audit():
    # From L328, Lambda > 1/(540*k^14), using ln(2)>2/3.
    # Then D=3^k*(exp(Lambda)-1)>3^k/(540*k^14).
    # The following integer base and monotonicity comparisons prove the tail.
    K0 = 103
    require(2**K0 > 540 * K0**14)
    require(21**14 < 2 * 20**14)
    worst = (F(10**10), None, None)
    for k in range(2, K0):
        a = 3**k
        p = a.bit_length()
        d = 2**p - a
        require(d * 2**k >= a)
        worst = min(worst, (F(d * 2**k, a), p, k))
    print("size finite part k=2..102; exact tail k>=103; minimum ratio", worst)

    x, s, p, k = 893, 235, 5, 3
    q, a = 2**p, 3**k
    d = q - a
    # Complete stopping condition uses D_r>D*(X-s), not N_r monotonicity.
    admissible, candidates = [], []
    r = 1
    while 4**r*q - 3**r*a <= d*(x-s):
        dr = 4**r*q - 3**r*a
        g = gcd(dr, d)
        require(g == gcd(d, 4**r-3**r))
        nr = dr // g
        ok = (x-s) % nr == 0
        if ok:
            admissible.append(r)
        candidates.append((r, dr, g, nr, ok))
        r += 1
    require(candidates == [(1,47,1,47,True),(2,269,1,269,False),(3,1319,1,1319,False)])
    require(r == 4 and 4**r*q - 3**r*a == 6005 > 3290)
    out = labels("1110010", 235)
    require(out == [445,785,1295,2060,1030,515,890])
    print("offset235 complete candidates", candidates, "tail starts", r, "admissible", admissible)
    print("offset235 output", list(map(int, out)))
    require((4**3*q-3**3*a)//gcd(d,4**3*q-3**3*a)==1319)
    require((4**4*q-3**4*a)//gcd(d,4**4*q-3**4*a)==1201)
    print("N_r already decreases on the offset235 fixture: N_3=1319 > N_4=1201")
    # Scaling preserves the parity words only for ODD scaling factors.
    for u in (1,3,5,269,807):
        source = cycle(893*u, 235*u)
        require(source == [v*u for v in [893,1457,2303,3572,1786]])
        require(cycle(445*u, 235*u) == [int(v)*u for v in out])
        require(((658*u) % 269 == 0) == (u % 269 == 0))

    controls = [(3,-1,5,"1",11,4), (3,-1,17,"1",2465,2224),
                (5,1,13,"11000",971,36), (5,1,17,"11000",971,48)]
    for m, off, n, h, wantd, wantn in controls:
        src = cycle(n, off, m)
        w = word(src)
        aa, _, qq = affine(w, m)
        ha, hb, hq = affine(h, m)
        require(F(off*hb, hq-ha) == 1)
        require(abs(hq*qq-ha*aa) == wantd > wantn == abs((qq-aa)*(n-1)))
        for rr in range(1,9):
            vals = labels(w+h*rr, off, m)
            require(vals[0].denominator != 1)
        print("native all-r exclusion", m, off, n, wantd, ">", wantn)
    require(labels("10"*4) == [1,2]*4)
    for w in ("11100", "1100"):
        a,b,q = affine(w)
        d = q-a
        # rational source: integrality condition is D_r | S-D,
        # because Q=D+A and gcd(D_r,3)=1; source not assumed integer.
        require(4*q-3*a > abs(b-d) > 0)
        for rr in range(1,9):
            require(labels(w+"10"*rr)[0].denominator != 1)
        print("rational all-r exclusion", w, "D_1",4*q-3*a,"|S-D|",abs(b-d))

    # A decreasing N_r witness defeats the prior implicit monotonicity.
    for kk in range(1,30):
        for pp in range((3**kk).bit_length(), (3**kk).bit_length()+5):
            dd = 2**pp-3**kk
            prev = None
            for rr in range(1,15):
                dr = 4**rr*2**pp-3**rr*3**kk
                nr = dr//gcd(dd,dr)
                if prev and nr < prev[1]:
                    print("N_r nonmonotone counterexample",(pp,kk,dd),prev,(rr,nr))
                    return
                prev=(rr,nr)


def half_words(length):
    groups = defaultdict(list)
    for bits in product("01", repeat=length):
        w = "".join(bits)
        a,b,q = affine(w)
        groups[w.count("1")].append((b,w))
    return groups


def modular_words(length, ones, residue, modulus, left, right):
    """All fixed-type affine constants equal to residue mod odd modulus.

    Split V=L R.  B_V=3^k_R B_L+2^len(L) B_R, so a residue lookup
    pays the entire modulus.  This is enumeration with a proof of coverage,
    not a probabilistic residue heuristic.
    """
    l = length//2
    inv = pow(2**l, -1, modulus)
    for kl, ls in left.items():
        kr=ones-kl
        if kr not in right:
            continue
        rs=defaultdict(list)
        for b,w in right[kr]:
            rs[b % modulus].append(w)
        mul=3**kr
        for b,w in ls:
            want=((residue-mul*b)*inv) % modulus
            for wr in rs.get(want, []):
                yield w+wr


def rewrite():
    # Minimal window dictated by the common-factor ceiling; enlarge by
    # exactly one only to test whether the threshold itself is explanatory.
    for s, n in FIXTURES:
        src = cycle(n,s)
        p,k=len(src),sum(x%2 for x in src)
        a,b,q=affine(word(src))
        d=q-a
        modulus=d//gcd(d,s)
        h=(max(src)-1).bit_length()-1
        lo=max(1,p-h)
        lengths=sorted(set([lo,min(p,lo+1)]))
        if s==13:
            lengths.append(18)
        for ell in sorted(set(lengths)):
            left,right=half_words(ell//2),half_words(ell-ell//2)
            counts={"candidates":0,"changed":0,"same_cycle":0,"lower":0,"higher":0}
            best=None
            first=None
            for cut in range(p):
                w=word(src[cut:]+src[:cut])
                old=w[:ell]
                _,b0,_=affine(old)
                for v in modular_words(ell,old.count("1"),b0%modulus,modulus,left,right):
                    counts["candidates"]+=1
                    if v==old:
                        continue
                    counts["changed"]+=1
                    outw=v+w[ell:]
                    vals=labels(outw,s)
                    require(all(z.denominator==1 and z>0 for z in vals))
                    mx=max(vals)
                    if set(vals)==set(src):
                        counts["same_cycle"]+=1
                    elif mx<max(src):
                        counts["lower"]+=1
                    else:
                        counts["higher"]+=1
                    cand=(int(mx),cut,w,outw,int(vals[0]))
                    if best is None or cand<best:
                        best=cand
                    if first is None:
                        first=(cut,old,v,int(vals[0]))
            print("rewrite",(s,n),"p,k,H,L,mod",(p,k,h,ell,modulus), counts,"best",best,"first",first,flush=True)


def mechanical(a,b):
    return "".join(str(((j+1)*b)//a-(j*b)//a) for j in range(a))


def upward():
    # Successive lower rational approximants to log_2 3, checked by exact powers.
    types=[(1,1),(3,2),(19,12),(84,53),(1054,665)]
    for s,n in FIXTURES:
        src=cycle(n,s)
        w=word(src)
        a0,b0,q0=affine(w)
        counts={"admitted_types":0,"candidates":0,"integer":0,"new_cycle":0,"min_descent":0}
        best=None
        for a,b in types:
            require(3**b>2**a)
            if 3**b*a0>=2**a*q0:
                continue
            counts["admitted_types"]+=1
            bases=[mechanical(a,b),"0"*(a-b)+"1"*b]
            seen=set()
            for base in bases:
                for j in range(a):
                    u=base[j:]+base[:j]
                    if u in seen:
                        continue
                    seen.add(u)
                    av,bv,qv=affine(w+u)
                    dv=qv-av
                    require(dv>0)
                    counts["candidates"]+=1
                    if s*bv % dv:
                        continue
                    y=s*bv//dv
                    require((y-n)%q0==0)
                    vals=labels(w+u,s)
                    require(vals[0]==y and all(v.denominator==1 and v>0 for v in vals))
                    counts["integer"]+=1
                    if set(vals)!=set(src):
                        counts["new_cycle"]+=1
                    if min(vals)<n:
                        counts["min_descent"]+=1
                        best=(a,b,j,y,int(min(vals)),int(max(vals)))
        print("upward",(s,n),counts,"witness",best,flush=True)


def typechange():
    """Adaptive replacement, retaining the full changed output modulus.

    At a source arc u -> v, length L and kappa odd letters, replace by
    length L+a, kappa+b odd letters.  Exact condition:
      D' | 3^(kappa+b)*u + s*B_V - 2^(L+a)*v.
    We solve for B_V modulo D'/gcd(D',s) with its compatible RHS.
    """
    for s,n in FIXTURES:
        src=cycle(n,s)
        p,k=len(src),sum(x%2 for x in src)
        w0=word(src)
        a0,_,q0=affine(w0)
        h=(max(src)-1).bit_length()-1
        lengths=sorted(set([max(1,p-h),max(1,p-h+1)]))
        increments=[(2,1)]
        if s==13:
            increments.append((8,5))
        for da,db in increments:
            dp=2**da*q0-3**db*a0
            require(dp>0)
            g=gcd(s,dp)
            modulus=dp//g
            inv_s=pow(s//g,-1,modulus)
            for ell in lengths:
                ll=ell+da
                left,right=half_words(ll//2),half_words(ll-ll//2)
                counts={"integer":0,"lower":0,"same_cycle":0,"higher":0,"incompatible":0}
                best=None
                for cut in range(p):
                    w=w0[cut:]+w0[:cut]
                    old=w[:ell]
                    u,v=src[cut],src[(cut+ell)%p]
                    ones=old.count("1")+db
                    rhs=2**ll*v-3**ones*u
                    if rhs % g:
                        counts["incompatible"]+=1
                        continue
                    residue=(rhs//g*inv_s)%modulus
                    for new in modular_words(ll,ones,residue,modulus,left,right):
                        outw=new+w[ell:]
                        vals=labels(outw,s)
                        require(all(z>0 and z.denominator==1 for z in vals))
                        _,bv,_=affine(new)
                        residual=3**ones*u+s*bv-2**ll*v
                        require(residual%dp==0)
                        a_tail,_,q_tail=affine(w[ell:])
                        require(vals[0]==u+a_tail*(residual//dp))
                        require(vals[ll]==v+q_tail*(residual//dp) if ell<p else True)
                        counts["integer"]+=1
                        if set(vals)==set(src):
                            counts["same_cycle"]+=1
                        elif max(vals)<max(src):
                            counts["lower"]+=1
                            cand=(int(max(vals)),cut,w,outw,int(vals[0]),residual//dp)
                            if best is None or cand<best:
                                best=cand
                        else:
                            counts["higher"]+=1
                print("typechange",(s,n),"delta",(da,db),"L,D'",(ell,dp),counts,"best",best,flush=True)


def structural():
    # Exact two-adic first disagreement, including both native maps.
    for m,s in ((3,1),(3,-1),(5,1),(3,13)):
        for n in range(1,80):
            for y in range(1,n):
                delta=n-y
                h=(delta & -delta).bit_length()-1
                a,b=n,y
                for j in range(h):
                    require(a%2==b%2)
                    a=a//2 if a%2==0 else (m*a+s)//2
                    b=b//2 if b%2==0 else (m*b+s)//2
                require(a%2!=b%2)
    print("exact first parity disagreement checked for 4 maps, 1<=y<n<80")

    # Primitive period is necessary in the factor-complexity count.
    w="1010"
    require(len({(w+w)[j:j+1] for j in range(len(w))})==2 < len(w))
    print("displayed-period complexity counterexample w=1010, p=4, X=1, M=2, L=1, RHS=2")

    # Reversal does not preserve the full unit conductor: first complete
    # counterexample through length 14 is printed, with both fixed points.
    found=False
    for p in range(2,15):
        for bits in product("01",repeat=p):
            w="".join(bits)
            a,b,q=affine(w)
            if a>=q or b==0:
                continue
            ar,br,qr=affine(w[::-1])
            d=q-a
            if gcd(d,b)!=gcd(d,br):
                print("reversal conductor counterexample",w,"D",d,"B",b,"Brev",br,
                      "conductors",d//gcd(d,b),d//gcd(d,br))
                found=True
                break
        if found:
            break
    require(found)

    # Naive transpose of the finite binary rows is not a literal cycle.
    src=cycle(131,13)
    cols=[sum(((n>>j)&1)<<i for i,n in enumerate(src)) for j in range(max(src).bit_length())]
    expected=cols[0]//2 if cols[0]%2==0 else (3*cols[0]+13)//2
    require(expected!=cols[1] and max(cols)>max(src))
    print("raw bit transpose", "first columns",cols[:3],"required successor",expected,
          "maximum",max(cols),">",max(src))


def minimum_bound():
    # If all odd inputs are >=2^k, product closure gives
    # Q/A <= (1+1/(3*2^k))^k.  These exact comparisons exclude it.
    for k in range(1,128):
        a=3**k
        q=1<<a.bit_length()
        c=3*(2**k)
        require(q*c**k>a*(c+1)**k, k)
    # Tail: X < k/(3 Lambda) < 180*k^15 < 2^k at k>=128.
    require(2**128>180*128**15)
    require(23**15<2*22**15)
    # X<A/2 follows from the earlier D>=(3/2)^k theorem and
    # k(1+2^k)/3 < 3^k/2; exact base plus ratio induction.
    for k in range(2,128):
        require(2*k*(1+2**k)<3**(k+1))
    print("minimum bound X<2^k: exact finite k=1..127; monotone tail k>=128")
    print("minimum bound 2X<3^k: exact base k=2 and ratio induction; k=1 separately")

    # Retained-run / connector certificate with one nonzero seam quotient.
    s=13
    src=cycle(131,s)
    cut,L=21,14
    w=word(src[cut:]+src[:cut])
    target="11011010"*4
    require(w=="000111100111111011011010")
    require(target.endswith(w[L:]))
    u,v=src[cut],src[(cut+L)%len(src)]
    new=target[:L+8]
    a,b,q=affine(new)
    aa,bb,qq=affine(target)
    dp=qq-aa
    residual=a*u+s*b-q*v
    vals=labels(target,s)
    at,bt,qt=affine(w[L:])
    require((u,v,at,qt)==(1048,1445,729,1024))
    require(residual==-dp==-808182895)
    require(vals[:8]==[319,485,734,367,557,842,421,638])
    require(vals[:8]*4==vals and max(vals)==842<2786)
    require(vals[22]==421==v-qt and vals[0]==319==u-at)
    _,bo,qo=affine(w)
    do=qo-3**15
    require(s*bo==do*u)
    require(s*bb==dp*319)
    print("long-window period-increasing certificate", {"source":w,"output":target,
          "U":w[:L],"V":new,"tail":w[L:],"u":u,"v":v,"B_U_unit":affine(w[:L])[1],
          "B_V_unit":b,"D_source":do,"B_source_unit":bo,"D_output":dp,"B_output_unit":bb,
          "residual":residual,"tail_start_output":421,"cycle":list(map(int,vals[:8])),
          "source_max":max(src),"output_max":int(max(vals))})

    # A height-increasing exact rewrite demonstrates why integrality is not
    # itself the adaptive repair's height proof.
    s=991
    src=cycle(6481,s)
    w=word(src[24:]+src[:24])
    out="000011111011011011011100101111001111010110"
    vals=labels(out,s)
    require(max(vals)==99854>53756==max(src))
    require(all(v.denominator==1 for v in vals))
    print("integer height failure", {"source":w,"output":out,"old_max":max(src),
                                    "new_max":int(max(vals)),"output_start":int(vals[0])})

    # Expansion of the inserted block is not necessary for an upward seam.
    # This is a native nonunit counterexample to that algebraic necessity,
    # not a unit counterexample to the minimum bounds just established.
    s=9545
    src=cycle(36271,s)
    w="11100"
    insert="0001111"
    ia,ib,iq=affine(insert)
    require(ia==81<128==iq)
    vals=labels(w+insert,s)
    require(all(v.denominator==1 for v in vals))
    require(vals[0]==90895>36271==min(src))
    require(min(vals)==10295<36271 and max(vals)==329440>145084==max(src))
    print("contracting upward connector", {"s":s,"source_min":36271,"source_word":w,
          "insert":insert,"slope":"81/128","output_start":90895,"output_min":10295,
          "output_max":329440,"source_max":145084})


def pure_insertion_control():
    # Complete bounded functional graph, not a period or insertion census.
    s,bound=13,2786
    done=set()
    cycles=[]
    for start in range(1,bound):
        x=start
        path=[]
        pos={}
        while 1<=x<bound and x not in done and x not in pos:
            pos[x]=len(path)
            path.append(x)
            x=x//2 if x%2==0 else (3*x+s)//2
        if x in pos:
            c=path[pos[x]:]
            at=c.index(min(c))
            c=c[at:]+c[:at]
            cycles.append(c)
        done.update(path)
    info=sorted((min(c),max(c),len(c),sum(v%2 for v in c)) for c in cycles)
    want=[(1,8,4,1),(13,26,2,1),(211,1688,8,5),(227,1202,8,5),
          (251,1004,8,5),(259,1364,8,5),(283,986,8,5),(287,1148,8,5),
          (319,842,8,5)]
    require(info==want)
    print("complete offset13 cycles below2786",info)
    # q source copies have E=6q.  Only the seven (8,5) cycles have
    # positive E; target repeats then have multiplier 3q, length24q.
    # Pure balanced insertion would have length24q+2R, impossible for R>0.
    require(all(2*k-p<=0 or (p,k)==(8,5) for _,_,p,k in info))
    print("all q>=1,R>0 balanced-pair insertion descents excluded at offset13 by exact types")


def quotient_returns():
    """Target-free first test of one-bit seam quotients.

    Retain h source letters from n, and use y=n+t*2^h with t=+/-1.
    Actual iteration decides a return to y or its failure (escape or another
    repeated state).  Thus this searches every output period for these seeds.
    It never treats entry into another cycle as a return to the seed.
    """
    for s,n in FIXTURES:
        src=cycle(n,s)
        maximum=max(src)
        H=(maximum-1).bit_length()-1
        for h in sorted({min(len(src)-1,H),min(len(src)-1,H-1)}, reverse=True):
            counts={"seeds":0,"escape":0,"transient":0,"nonpositive_excess":0,"heavy":0}
            found={}
            for i,old in enumerate(src):
                for t in (-1,1):
                    y=old+(1<<h)*t
                    if not 1<=y<maximum:
                        continue
                    counts["seeds"]+=1
                    x=y
                    out=[]
                    seen=set()
                    while 1<=x<maximum and x not in seen:
                        seen.add(x)
                        out.append(x)
                        x=x//2 if x%2==0 else (3*x+s)//2
                    if not 1<=x<maximum:
                        counts["escape"]+=1
                    elif x!=y:
                        counts["transient"]+=1
                    else:
                        ee=2*sum(z%2 for z in out)-len(out)
                        if ee<=0:
                            counts["nonpositive_excess"]+=1
                            continue
                        counts["heavy"]+=1
                        require(max(out)<maximum)
                        # Exactly h matching letters, from the odd t.
                        a,b=old,y
                        for j in range(h):
                            require(a%2==b%2)
                            a=a//2 if a%2==0 else (3*a+s)//2
                            b=b//2 if b%2==0 else (3*b+s)//2
                        require(a%2!=b%2)
                        found.setdefault(min(out),(i,old,y,t,len(out),max(out)))
            print("quotient-return",(s,n),"h",h,counts,"cycles",found,flush=True)


def decode_constant(length, ones, value):
    """Invert the exact word numerator using its first odd position.

    Returns (word, failure).  A prescribed constant has at most one word
    with the prescribed length and odd count.  This uses no word census.
    """
    if length<0 or not 0<=ones<=length:
        return None,("invalid type",length,ones,value)
    out=[]
    while ones:
        if value<=0:
            return None,("nonpositive remainder",length,ones,value)
        tau=(value & -value).bit_length()-1
        if tau>length-ones:
            return None,("first odd exceeds remaining length",length,ones,value,tau)
        odd=value>>tau
        leading=3**(ones-1)
        if odd<leading:
            return None,("negative suffix numerator",length,ones,value,tau)
        out.append("0"*tau+"1")
        value=(odd-leading)//2
        length-=tau+1
        ones-=1
    if value!=0:
        return None,("nonzero numerator with no odd letters",length,ones,value)
    return "".join(out)+"0"*length,None


def valuation_selection():
    # Independent forward composition checks the inverse on a small full box.
    count=0
    for length in range(1,11):
        for bits in product("01",repeat=length):
            w="".join(bits)
            _,b,_=affine(w)
            got,fail=decode_constant(length,w.count("1"),b)
            require(got==w and fail is None,(w,got,fail))
            count+=1
    require(count==2046)
    got,fail=decode_constant(3,2,6)
    require(got is None)
    require(6==8*12-9*10 and 5<6<10)
    print("valuation decoder forward box",count,"unit local failure y=10,z=12,L=3,k=2,B=6",fail)
    # From source data alone, choose h and the displayed increment, then
    # exhaust the exact bounded quotient interval.  No target is supplied.
    s,n=13,131
    src=cycle(n,s)
    w0=word(src)
    p,k=len(src),w0.count("1")
    M=max(src)
    for h in (11,10):
        for da,db in ((0,0),(2,1),(8,5)):
            stats={"quotients":0,"nonintegral_constant":0,"decode_failure":0,"decoded":0,
                   "height_failure":0,"lower":0}
            found=[]
            first_failure=None
            L=p-h
            for cut in range(p):
                w=w0[cut:]+w0[:cut]
                tail=w[L:]
                aR,_,qR=affine(tail)
                u,v=src[cut],src[(cut+L)%p]
                ell=L+da
                kk=w[:L].count("1")+db
                lo=max(-((u-1)//aR),-((v-1)//qR))
                hi=min((M-1-u)//aR,(M-1-v)//qR)
                for t in range(lo,hi+1):
                    if t==0:
                        continue
                    stats["quotients"]+=1
                    y,z=u+aR*t,v+qR*t
                    numerator=2**ell*z-3**kk*y
                    if numerator % s:
                        stats["nonintegral_constant"]+=1
                        continue
                    B=numerator//s
                    new,fail=decode_constant(ell,kk,B)
                    if new is None:
                        stats["decode_failure"]+=1
                        if first_failure is None:
                            first_failure=(cut,t,y,z,B,fail)
                        continue
                    stats["decoded"]+=1
                    vals=labels(new+tail,s)
                    require(vals[0]==y and vals[ell]==z)
                    require(all(v.denominator==1 and v>0 for v in vals))
                    if max(vals)>=M:
                        stats["height_failure"]+=1
                        continue
                    require(2*(k+db)-(p+da)>0)
                    stats["lower"]+=1
                    found.append((cut,t,y,z,ell,kk,B,new,int(max(vals))))
            print("valuation selection", "h",h,"increment",(da,db),stats,
                  "found",found,"first_failure",first_failure,flush=True)
