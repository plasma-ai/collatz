"""Finite carry, low-coordinate and first-crossing comparisons."""
from pathlib import Path
import json
import time
import gmpy2
from gmpy2 import mpz, mpq
from util.source import OUT, need, source_seed, stream, exact_records, blocks
from util.windows import windows, residue, native

def lowset(name,w):
    D,n0=source_seed(w);K=len(w);A=sum(w)
    U=mpq(K*(mpz(1)<<A),3*D);t=1
    while (mpz(1)<<t)<=U:t+=1
    th=mpz(1)<<t
    counts=[0]*9
    minima=[]
    for i,n in stream(w,D,n0):
        if len(minima)<2 or n<minima[-1][0]:
            minima.append((n,i)); minima.sort();minima=minima[:2]
        for j in range(9):counts[j]+=n < D*(th>>j)
    # Lambda evaluated accurately; numerical display only.
    ctx=gmpy2.context(precision=192)
    with ctx:
        lam=gmpy2.log(gmpy2.mpfr(mpz(1)<<A)/gmpy2.mpfr(mpz(3)**K))
        xmin=gmpy2.mpfr(minima[0][0])/D
        first=gmpy2.log1p(1/(3*xmin))
        fraction=first/lam
    row=dict(name=name,K=K,t=t,threshold_counts=counts,
        minimum=minima[0][1],second=minima[1][1],
        xmin=float(mpq(minima[0][0],D)),xsecond=float(mpq(minima[1][0],D)),
        single_log_fraction=float(fraction),Lambda=float(lam))
    print(json.dumps(row),flush=True)
    return row


def carry(n,D,N,base=6,depth=30):
    # Multiplication n*D=N, with digits of D and N read from positive integers.
    # For a putative integer n these carries must finish at zero. No assertion
    # that a nonintegral rational source is an integer is made.
    q=0; out=[]; dd=mpz(D);nn=mpz(N)
    for j in range(depth):
        dj=int(dd%base);aj=int(nn%base);dd//=base;nn//=base
        z=n*dj+q-aj
        if z%base:
            return dict(first_bad_digit=j,carry=q,digit_D=dj,digit_N=aj)
        q=z//base;out.append(int(q))
    return dict(first_bad_digit=None,carries=out,final=int(q),tails_equal=bool(n*dd+q==nn))


def carry_tests():
    out=[]
    cases=[('cal122',[1,2,2],3,1),('cal113',[1,1,3],3,1),('terminal',[2],3,1)]
    cases += [(f'native{p}_{c}_{n}',native(n,p,c),p,c) for p,c,n in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17)]]
    for name,w,p,c in cases:
        D,N=source_seed(w,p,c)
        if D<0:D,N=-D,-N
        integral=N%D==0
        nn=int(N//D)
        if nn%2==0:nn-=1
        B=2*p
        ct=carry(nn,D,N,B,60)
        v=0;diff=N-D*nn
        if diff:
            while diff%B==0:diff//=B;v+=1
            need(ct['first_bad_digit']==v,'carry/valuation mismatch')
        else:need(ct['first_bad_digit'] is None,'native carry failure')
        fw,bw=windows(w,0,20,p,c)
        for j in range(1,20):
            # A prefix of exponent >=j supplies the binary part modulo 2^j.
            f=next(f for f,(E,cf) in enumerate(fw) if E+1>=j)
            E,cf=fw[f];H,cb=bw[j]
            rr=residue(E,cf,H,cb,f,j,p) % (mpz(2*p)**j)
            direct=N*gmpy2.invert(D,mpz(2*p)**j)%(mpz(2*p)**j)
            need(rr==direct,'two-sided and base carry disagree')
        row=dict(name=name,base=B,integer=bool(integral),candidate=nn,carry=ct)
        out.append(row);print(json.dumps(row),flush=True)
    (OUT/'carries.json').write_text(json.dumps(out,indent=2))


def first_return_tests():
    # Try the natural integer repair: the first multiplicatively contracting
    # prefix from an odd n>1 must decrease n. Return explicit counterexamples.
    counter=[];max_j=0;notfound=[]
    for n in range(3,200001,2):
        x=n;E=0;p=1;w=[]
        for j in range(1,1001):
            z=3*x+1;e=(z&-z).bit_length()-1;x=z>>e;E+=e;p*=3;w.append(e)
            if (1<<E)>p:
                max_j=max(max_j,j)
                if x>=n and len(counter)<12:
                    D,N=source_seed(w)
                    need((3**j*n+N)==(x<<E),'return identity')
                    counter.append(dict(n=n,end=x,length=j,A=E,word=w,
                        fixed_point=str(mpq(N,D)),fixed_point_minimum=0 in exact_records(w)))
                break
        else:notfound.append(n)
    row=dict(range_max=200000,counterexamples=counter,max_first_return=max_j,
        unresolved_within1000=notfound)
    print(json.dumps(row),flush=True)
    (OUT/'integer_descent.json').write_text(json.dumps(row,indent=2))


def low_family():
    rows=[]
    for r in (5,8,16,32,64,128):
        w=[1,2,2]*(r-1)+[1,2,3]
        D,N=source_seed(w)
        ns=[n for i,n in stream(w,D,N)]
        need(min(ns)>D and max(ns)*5<37*D,'family positive range')
        # Exact closed minimum formula and word-specific threshold.
        rat=mpq(23,5)*(1-mpq(27,32)**r)/(2-mpq(27,32)**r)
        need(rat==mpq(N,D),'family closure formula')
        if r>=8:need(max(ns)<r*D,'all below threshold r')
        rows.append(dict(r=r,K=len(w),A=sum(w),minimum=str(rat),all_below_r=bool(max(ns)<r*D)))
    (OUT/'lowset_family.json').write_text(json.dumps(rows,indent=2))
    print(json.dumps(rows),flush=True)


def controls():
    rows=[]
    for p,c,start in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17),(3,1,1)]:
        for repeat in (1,2,3,5,8,20):
            w=native(start,p,c)*repeat
            D,N=source_seed(w,p,c)
            signed_D=D
            if D<0:D,N=-D,-N
            ns=[n for i,n in stream(w,D,N,p,c)]
            ns+=blocks(w,ns,D,p,c)
            aa=[]
            for n in ns:
                need(n%D==0 and (n//D)%2==1 and n>0,'ordinary native list')
                aa.append(int(n//D))
            ct=carry(start,D,N,6,2*(sum(w)+8))
            need(ct['first_bad_digit'] is None and ct['tails_equal'],'base6 control')
            theta=1<<(max(aa).bit_length()+1)
            entries=0
            for n in ns:
                for E in range(17):
                    for b in range(17):
                        mod=(mpz(1)<<(E+1))*mpz(p)**b
                        if mod<theta:continue
                        r=n*gmpy2.invert(D,mod)%mod
                        need(n==D*r,'native joint zero')
                        entries+=1
            rows.append(dict(p=p,c=c,start=start,repeat=repeat,K=len(w),coordinates=len(ns),
                signed_conductor=str(signed_D),
                eligible=entries,zero_images=entries,strict_images=0,
                base6_first_carries=ct['carries'][:12]))
    (OUT/'controls.json').write_text(json.dumps(rows,indent=2))
    print(json.dumps(dict(complete_control_sources=len(rows),coordinate_instances=sum(r['coordinates'] for r in rows),
                         eligible_zero_images=sum(r['eligible'] for r in rows),strict_images=0)),flush=True)


def shortcut(n,p=3,c=1,limit=2000):
    x=n;power=1;two=1
    for j in range(1,limit+1):
        if x%2:
            x=(p*x+c)//2;power*=p
        else:x//=2
        two*=2
        if power<two:return j,x
    return None,None


def cst_firsttest():
    failures=[];maxj=0
    for n in range(3,200001,2):
        j,x=shortcut(n)
        need(j is not None,'finite first-test horizon exceeded')
        maxj=max(maxj,j)
        if x>=n:failures.append((n,j,x))
    native_rows=[]
    for p,c,n in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17),(3,1,1)]:
        j,x=shortcut(n,p,c)
        native_rows.append(dict(p=p,c=c,n=n,first=j,end=x))
    row=dict(odd_starts=99999,max_start=199999,max_crossing=maxj,failures=failures,native=native_rows)
    (OUT/'first_crossing.json').write_text(json.dumps(row,indent=2))
    print(json.dumps(row),flush=True)
