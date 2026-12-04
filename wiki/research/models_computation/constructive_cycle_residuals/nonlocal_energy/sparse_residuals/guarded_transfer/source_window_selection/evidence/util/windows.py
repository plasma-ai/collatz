"""Exact two-sided residue and literal coefficient construction."""
from pathlib import Path
import json
import time
import gmpy2
from gmpy2 import mpz, mpq
from util.source import need, source_seed, stream


def windows(w,i,B,p=3,c=1):
    fwd=[(0,mpz(0))]
    back=[(0,mpz(0))]
    E=H=0; cf=cb=mpz(0); pp=mpz(1)
    for j in range(B):
        cf=p*cf+c*(mpz(1)<<E)
        E+=w[(i+j)%len(w)]
        cb=c*pp+(cb<<w[(i-j-1)%len(w)])
        H+=w[(i-j-1)%len(w)]
        pp*=p
        fwd.append((E,cf)); back.append((H,cb))
    return fwd,back


def residue(E,cf,H,cb,f,b,p=3):
    two=mpz(1)<<(E+1); odd=mpz(p)**b
    rf=((mpz(1)<<E)-cf)*gmpy2.invert(mpz(p)**f,two)%two
    if odd==1: return rf
    rb=cb*gmpy2.invert(mpz(1)<<H,odd)%odd
    return rf+two*((rb-rf)*gmpy2.invert(two,odd)%odd)


def compiler(w,i,f,b,r,p=3,c=1):
    fw,bw=windows(w,i,max(f,b),p,c)
    E,cf=fw[f]; H,cb=bw[b]
    t=mpz(1)<<E; pp=mpz(p)**b; M=t*pp
    a=gmpy2.invert(mpz(p)**(f+b),t) if t>1 else mpz(0)
    if a>t//2: a-=t
    bb=gmpy2.invert(mpz(1)<<(H+E),pp) if pp>1 else mpz(0)
    if bb>pp//2: bb-=pp
    cn=1-a*mpz(p)**(f+b)-(bb<<(H+E))
    dn=-r-a*cf*pp+(bb*cb<<E)
    need(cn%M==dn%M==0,'compiler integer division')
    cc=cn//M; dd=dn//M
    h=w.index(min(w)); unit={h:-c*p,(h+1)%len(w):c*(1<<w[h])}
    # For K=1 the two unit entries coincide.
    if len(w)==1: unit={0:c*((1<<w[0])-p)}
    coeff={}
    def add(j,z): coeff[j]=coeff.get(j,mpz(0))+z
    add((i+f)%len(w),a); add((i-b)%len(w),bb); add(i,cc)
    for j,z in unit.items(): add(j,z*dd)
    coeff={j:z for j,z in coeff.items() if z}
    need(sum(coeff.values())%2==0,'parity')
    mass=sum(map(abs,coeff.values())); height=max(map(abs,coeff.values()),default=0)
    return coeff,M,dict(mass=str(mass),mass_bits=int(mass).bit_length(),height=str(height),
        height_bits=int(height).bit_length(),support=len(coeff),forward=f,backward=b,exponent=E,
        coefficients={str(j):str(z) for j,z in coeff.items()},r=str(r),modulus=str(2*M))


def native(n,p,c):
    start=n; out=[]
    while True:
        z=p*n+c; e=int(gmpy2.bit_scan1(z)); out.append(e); n=z>>e
        if n==start: return out


def analyse(name,w,B=40,p=3,c=1):
    tick=time.monotonic(); K=len(w);A=sum(w)
    D,n0=source_seed(w,p,c)
    if D<0: D,n0=-D,-n0
    bestn=None;i=None
    # Stream no list of large numerators.
    for j,n in stream(w,D,n0,p,c):
        if bestn is None or n<bestn: bestn=n;i=j
    x=mpq(bestn,D)
    record_ok=True
    E=0;pp=mpz(1)
    for j in range(1,K):
        E+=w[(i-j)%K];pp*=p
        if (mpz(1)<<E)<=pp: record_ok=False;break
    if c==1:
        U=mpq(K*(mpz(1)<<A),p*D)
        need(x<U,'upper cap')
    else: U=mpq(1<<(int(bestn//D).bit_length()+1))
    t=0
    while (mpz(1)<<t)<=U: t+=1
    theta=mpz(1)<<t
    fw,bw=windows(w,i,B,p,c)
    L=mpq(0); lower=[]
    for b,(H,cb) in enumerate(bw):
        if b and c==1 and (mpz(1)<<H)>mpz(p)**b:
            L=max(L,mpq(cb,(mpz(1)<<H)-mpz(p)**b))
        need(L<=x,'minimum lower cap')
        lower.append(L)
    cand=[]; eligible=zero=positive=negative=nonfire=0; lowestM=None
    for f,(E,cf) in enumerate(fw):
        for b,(H,cb) in enumerate(bw):
            M=(mpz(1)<<E)*mpz(p)**b
            r=residue(E,cf,H,cb,f,b,p)
            need((bestn-D*r)%(2*M)==0,'actual source residue')
            if 2*M<theta: continue
            eligible+=1
            diff=bestn-D*r
            zero+=diff==0;positive+=diff>0;negative+=diff<0
            # This is an interval exclusion selector, not an assumed defect.
            upper_fire=r>=theta
            lower_fire=r<lower[b]
            if not(upper_fire or lower_fire): nonfire+=1;continue
            co,MM,meta=compiler(w,i,f,b,r,p,c)
            need(MM==M,'modulus mismatch')
            meta['kind']='upper' if upper_fire else 'lower'
            meta['value']=float(mpq(diff,D*M))
            meta['mass_int']=int(meta['mass'])
            cand.append((meta,co))
            if lowestM is None or (M,meta['mass_int'])<(lowestM[0],lowestM[1]['mass_int']):
                lowestM=(M,meta)
    chosen=[]
    if cand:
        for key in (lambda z:(z[0]['forward']+z[0]['backward'],z[0]['mass_int']),lambda z:z[0]['mass_int']):
            meta,co=min(cand,key=key)
            chosen.append((meta,co))
    # Verify literal source identity directly, collecting only chosen support.
    kept=set(j for meta,co in chosen for j in co)
    vals={j:n for j,n in stream(w,D,n0,p,c) if j in kept}
    for meta,co in chosen:
        f=meta['forward'];b=meta['backward'];M=mpz(meta['modulus'])//2;r=mpz(meta['r'])
        literal=sum(z*vals[j] for j,z in co.items())
        need(M*literal==bestn-D*r,'literal compiler identity')
        need(literal!=0 and abs(literal)<2*D,'literal strictness')
    selected=[]
    for meta,co in chosen:
        meta=dict(meta); meta.pop('mass_int',None);selected.append(meta)
    row=dict(name=name,p=p,c=c,K=K,A=A,minimum=i,minimum_floor=str(bestn//D),record=record_ok,
        U=float(U),theta=str(theta),lower=float(lower[-1]),x=float(x),t=t,eligible=eligible,
        zero_fibre=int(zero),positive=int(positive),negative=int(negative),
        no_interval_exclusion=nonfire,selected=selected,
        least_modulus=str(2*lowestM[0]) if lowestM else None,
        seconds=round(time.monotonic()-tick,3))
    print(json.dumps(row),flush=True)
    return row
