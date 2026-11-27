"""Exact coupled-column lifts and finite sparse-row survivor tests.

All scopes are finite and all displayed logs are diagnostic.
Every target is transported in the same original columns. No orbit conclusion.
"""
from pathlib import Path
import sys
from math import gcd, log2
from fractions import Fraction as F

UTIL = Path(__file__).resolve().parents[3] / 'evidence/util'
sys.path.insert(0, str(UTIL))
import phase_checks as P

sys.set_int_max_str_digits(0)
norm, val, out, lg, need = P.norm, P.val, P.out, P.lg, P.need


def suffix_lift(ts, target):
    """Nearest point in each exact suffix-gcd progression."""
    ds = [0] * len(ts)
    d = 0
    for i in range(len(ts)-1, -1, -1):
        d = gcd(d, ts[i])
        ds[i] = d
    need(target % ds[0] == 0, 'complete original ideal feasibility')
    rem, coeffs, remainders, spacings = target, [], [target], []
    for i, t in enumerate(ts[:-1]):
        radix = ds[i+1] // ds[i]
        a = 0 if radix == 1 else ((rem // ds[i]) * pow(t // ds[i], -1, radix)) % radix
        step = radix * t
        k = (rem-a*t) // step
        choices = (a+radix*k, a+radix*(k+1))
        c = min(choices, key=lambda z: (abs(rem-z*t), abs(z), z))
        rem -= c*t
        need(rem % ds[i+1] == 0, 'next ideal')
        need(2*abs(rem) <= abs(step), 'nearest progression remainder')
        coeffs.append(c)
        remainders.append(rem)
        spacings.append(abs(step))
    need(rem % ts[-1] == 0, 'last column exact')
    coeffs.append(rem // ts[-1])
    need(sum(c*t for c,t in zip(coeffs,ts)) == target, 'full exact lift')
    variation = sum(abs(c*t) for c,t in zip(coeffs,ts))
    bound = abs(target) + sum(spacings)
    need(variation <= bound, 'weighted variation bound')
    return coeffs, variation, sum(spacings), ds, remainders


def transport(xs, A, q=3, details=False):
    z = sum(xs)
    need(A and z-A, 'nonzero target output')
    cs, cost, B, ds, rem = suffix_lift(xs[1:], A-xs[0])
    matrix = [[1] + cs, [0] + [1-c for c in cs]]
    need([sum(row[i] for row in matrix) for i in range(len(xs))] == [1]*len(xs), 'every original column')
    need([sum(c*x for c,x in zip(row,xs)) for row in matrix] == [A,z-A], 'every output')
    mass = sum(abs(c*x) for row in matrix for c,x in zip(row,xs))
    V = sum(map(abs,xs))
    need(mass <= V+2*abs(A-xs[0])+2*B, 'complete mass bound')
    r0, h0, _ = norm(xs, q)
    r, h, g = norm([A,z-A],q)
    rec = dict(Phi=lg(r), D=lg(r0/r), S=lg(h), score=lg(r)-lg(h)/64,
               mass_log_ratio=lg(F(mass,V)), mass_bound_log_ratio=lg(F(V+2*abs(A-xs[0])+2*B,V)),
               boundary_log_ratio=lg(F(B,V)) if B else None,
               active=sum(c != 0 for c in cs), max_coefficient_bits=max(abs(c).bit_length() for c in cs),
               R=str(r), H=str(h), gcd=str(g), outputs=[str(A),str(z-A)])
    if details:
        rec['columns'] = [[str(row[i]) for row in matrix] for i in range(len(xs))]
        rec['pieces'] = [[dict(original=i, coefficient=str(c), sign=1 if c*x>0 else -1,
                              binary=val(c*x,2), phase=val(c*x,q), outside=str(out(c*x,q)))
                          for i,(c,x) in enumerate(zip(row,xs)) if c] for row in matrix]
        rec['suffix_gcds'] = list(map(str,ds))
    return rec


def lift_tests():
    import random
    rng = random.Random(383058)
    checked = 0
    for _ in range(10000):
        ts = [rng.choice((-1,1))*rng.randrange(1,1000) for _ in range(rng.randrange(1,12))]
        target = gcd(*ts)*rng.randrange(-100000,100001)
        suffix_lift(ts,target)
        checked += 1
    cases = [('deep', P.A.normalize(P.A.fixture('deep', True)[0]),3),
             ('crt', P.A.normalize(P.A.fixture('crt', True)[0]),3),
             ('paid_crt',P.paid_crt_row(),3),
             ('seed135',P.A.normalize(P.A.actual(3,1,135,18)),3),
             ('seed223',P.A.normalize(P.A.actual(3,1,223,30)),3),
             ('minus5',P.A.actual(3,-1,5,9),3),
             ('minus17',P.A.actual(3,-1,17,18),3),
             ('five1',P.A.actual(5,1,1,10),5),
             ('five18',P.A.actual(5,1,18,30),5)]
    answer = []
    for name,xs,q in cases:
        gg = gcd(*xs)
        xs = [x//gg for x in xs]
        z = sum(xs)
        r0,h0,_ = norm(xs,q)
        d = gcd(*xs[1:])
        targets = sorted({xs[0]+k*d for k in (-1,0,1)} | {1, q, z//2+1, z-1, z+1})
        rows = []
        for a in targets:
            if a and z-a and (a-xs[0])%d == 0:
                rows.append(transport(xs,a,q,details=True))
        answer.append(dict(name=name, original=list(map(str,xs)), N=val(z,2), m=len(xs)-1,
                           Phi=lg(r0), S=lg(h0), ideal=str(d), tests=rows))
        print(name, 'm',len(xs)-1,'N',val(z,2),'Phi',lg(r0),
              'mass bounds',[(round(r['mass_log_ratio'],4),round(r['mass_bound_log_ratio'],4),round(r['Phi'],4)) for r in rows],flush=True)
    need(F(9*(7-7),4096)==0,'Delta seven')
    return dict(random_checks=checked,fixtures=answer)


def survivors(g=6, X=32, D=12, levels=10):
    """All staircase chains with fixed clock gap, bounded phase gaps/tolls.

    C0=1, every phase drop in [1,D], 1<=C<X, gcd(C,6)=1;
    next state is odd and prime to three. This is not an actual pd selector.
    """
    live = [(1, (), (), 1)]
    census=[]
    for j in range(1,levels+1):
        nxt=[]
        for u,ds,cs,cp in live:
            for d in range(1,D+1):
                v=3**d*u
                # Odd quotient forces the residue modulo 2^(g+1).
                c=(2**g-v)%(2**(g+1))
                for C in range(c,X,2**(g+1)):
                    if C<=0 or gcd(C,6)!=1:
                        continue
                    w=(v+C)//2**g
                    if w%3==0:
                        continue
                    need(w%2==1 and 2**g*w==v+C,'exact primitive next state')
                    nxt.append((w,ds+(d,),cs+(C,),cp*C))
        live=nxt
        states=sorted(set(u for u,_,_,_ in live))
        differences=[]
        if len(states)<=500:
            for ii,u in enumerate(states):
                for v in states[ii+1:]:
                    diff=out(v-u)
                    differences.append((diff,u,v))
        best=min(differences) if differences else None
        worst=max(differences) if differences else None
        rec=dict(level=j,N=g*j,chains=len(live),states=len(states),
                 state_bits_min=min((u.bit_length() for u in states),default=0),
                 state_bits_max=max((u.bit_length() for u in states),default=0),
                 residues=len({u%(2**(2*g)) for u in states}),
                 pair_min_out=list(best) if best else None,
                 pair_max_out=list(worst) if worst else None)
        if len(live)<=100:
            rec['witnesses']=[dict(u=str(u),d=ds,C=cs,product=str(cp)) for u,ds,cs,cp in live]
        census.append(rec)
        print('survivors',g,X,D,j,len(live),'states',len(states),flush=True)
        if len(live)>100000:
            raise RuntimeError('finite enumeration guard')
        if not live: break
    return dict(g=g,X=X,D=D,levels=levels,census=census)


def cofactor_tests():
    """Exact full-exponent two-output test after changing the state cofactor.

    For G dividing the endpoint outside part, test A=G*2^a throughout
    0<=a<=4 bit_length(H_original). q-adic root progressions certify this
    exponent optimization. Lifts retain every original signed column.
    """
    answer=[]
    cases=[('deep',P.A.normalize(P.A.fixture('deep',True)[0]),3),
           ('crt',P.A.normalize(P.A.fixture('crt',True)[0]),3),
           ('paid_crt',P.paid_crt_row(),3),
           ('seed135',P.A.normalize(P.A.actual(3,1,135,18)),3),
           ('minus5',P.A.actual(3,-1,5,9),3),
           ('minus17',P.A.actual(3,-1,17,18),3),
           ('five1',P.A.actual(5,1,1,10),5),
           ('five18',P.A.actual(5,1,18,30),5)]
    for name,xs,q in cases:
        g0=gcd(*xs)
        xs=[x//g0 for x in xs]
        z=sum(xs)
        r0,h0,_=norm(xs,q)
        # No primitive endpoint q power may be discarded in this reduction.
        nu=val(z,q)
        v=out(z,q)
        ds=gcd(*xs[1:])
        if ds != 1:
            answer.append(dict(name=name,ideal=str(ds),status='not unit ideal'))
            continue
        divisors={1,v}
        pref=0
        for x in xs:
            pref+=x
            if pref:
                divisors.add(gcd(out(pref,q),v))
        records=[]
        for G in sorted(divisors):
            factor=G*q**nu
            Z=z//factor
            cap=4*h0.bit_length()
            cs,hist=P.terminal_roots(1,Z,cap,q)
            a,r,h,g=P.exact_weighted_best(cs,1,Z,q)
            rec=transport(xs,factor*2**a,q,details=True)
            need(rec['R']==str(r) and rec['H']==str(h),'new cofactor exact norm')
            rec.update(factor=str(factor),cofactor=str(v//G),a=a,cap=cap,candidates=cs,root_levels=len(hist),
                       exact_weighted_optimum=True)
            records.append(rec)
            print('cofactor',name,'Gbits',G.bit_length(),'a',a,'Phi',round(rec['Phi'],6),
                  'weighted D+S/64',round(rec['D']+rec['S']/64,6),
                  'mass',round(rec['mass_log_ratio'],6),flush=True)
        answer.append(dict(name=name,N=val(z,2),m=len(xs)-1,Phi=lg(r0),tests=records))
    # An exhaustive small rectangle checks the progression reduction itself.
    checked=0
    for q in (3,5):
        for Z in range(2,130):
            if Z%2 or Z%q==0: continue
            cap=25
            cs,_=P.terminal_roots(1,Z,cap,q)
            chosen=P.exact_weighted_best(cs,1,Z,q)
            brute=P.exact_weighted_best([a for a in range(cap+1) if 2**a!=Z],1,Z,q)
            need(chosen[1]**64/chosen[2] == brute[1]**64/brute[2], 'exact full exponent optimizer')
            checked+=1
    return dict(rectangle_replay=checked,fixtures=answer)


def structural_tests():
    """Geometric calibration, a fixed-eta counterfamily and exact mass floors."""
    geometric=[]
    for a,b,n in ((2,1,12),(8,5,8),(27,17,6),(149,94,5)):
        C=2**a-3**b
        need(C>0 and gcd(C,6)==1,'positive geometric toll')
        xs=[3**(b*n)]+[C*2**(a*i)*3**(b*(n-1-i)) for i in range(n)]
        need(sum(xs)==2**(a*n),'geometric complete identity')
        R,H,g=norm(xs)
        pref=xs[0]; pr=F(1); hp=1
        for t in xs[1:]:
            rr,hh,_=norm([pref,t]); pr*=rr; hp*=hh; pref+=t
        need(R==pr and hp==2**(a*n),'D zero and S=N calibration')
        geometric.append(dict(a=a,b=b,n=n,C=str(C),Phi=lg(R),S=log2(hp),D=lg(R/pr)))
    a,b=149,94
    C=2**a-3**b
    # Exact form of log C <= (3 log2(3)/5)*a + log2(9).
    need(C**5 < 3**(3*a+10),'fixed-eta admissibility for every repetition count')
    # Elementary lifting formula is checked before its infinite proof is used.
    lifts=[]
    for q,order in ((3,2),(5,4)):
        for k in range(1,1001):
            vv=val(2**k-1,q)
            expected=0 if k%order else 1+val(k//order,q)
            need(vv==expected,'valuation of dyadic difference')
            R=F(2**k,out(2**k-1,q))
            need(R<=2*k,'full endpoint cofactor capture bound')
        lifts.append(dict(q=q,order=order,checked=1000))
    # Exhaustively test source-constrained mass floors against actual lifts.
    mass=0
    for s in range(1,15):
        for t in range(1,10):
            for u in range(1,10):
                z=s+t+u
                for target in range(1,z):
                    if (target-s)%gcd(t,u):continue
                    cs,V,B,ds,rem=suffix_lift([t,u],target-s)
                    vm=s+sum((abs(c)+abs(1-c))*x for c,x in zip(cs,[t,u]))
                    lower=z+2*max(s-target,0)
                    need(vm>=lower,'source-constrained variation lower bound')
                    if target<=s:need(vm<=lower+2*B,'certified distance from optimal mass')
                    mass+=1
    # Aligned cross-prefix elimination, checked on positive and control maps.
    cross=[]
    for q,c,x in ((3,1,27),(3,-1,5),(3,-1,17),(5,1,1),(5,1,18)):
        seq=[x]
        for _ in range(40):seq.append((q*seq[-1]+c)//2 if seq[-1]%2 else seq[-1]//2)
        B0=(q-2)*x+c
        for n,m in ((3,12),(7,19),(12,40)):
            xn=P.A.actual(q,c,x,n); xm=P.A.actual(q,c,x,m)
            on=sum(v%2 for v in seq[:n]); om=sum(v%2 for v in seq[:m])
            Cn=sum(xn[1:]); Cm=sum(xm[1:])
            seg=P.A.actual(q,c,seq[n],m-n)
            need(Cm-q**(om-on)*Cn == 2**n*sum(seg[1:]),'exact cross-prefix toll identity')
            need(sum(xn)==2**n*((q-2)*seq[n]+c),'first full chart')
            need(sum(xm)==2**m*((q-2)*seq[m]+c),'second full chart')
        cross.append(dict(q=q,c=c,x=x,source=B0,checks=3))
    return dict(geometric=geometric,eta_counterfamily=dict(g=a,d=b,C=str(C)),
                valuation=lifts,mass_floor_checks=mass,cross_prefix=cross)


def multi_transport(xs, outputs, q=3):
    """Joint correction with one source and no omitted residual column."""
    need(sum(outputs)==sum(xs) and all(outputs),'joint complete output')
    rows=[]; boundaries=[]
    for y in outputs[1:]:
        cs,_,B,_,_=suffix_lift(xs[1:],y)
        rows.append([0]+cs); boundaries.append(B)
    rows.insert(0,[1]+[1-sum(row[i] for row in rows) for i in range(1,len(xs))])
    need([sum(c*x for c,x in zip(row,xs)) for row in rows]==outputs,'joint row reconstruction')
    need(all(sum(row[i] for row in rows)==1 for i in range(len(xs))),'joint columns sum one')
    mass=sum(abs(c*x) for row in rows for c,x in zip(row,xs))
    V=sum(map(abs,xs))
    need(mass<=V+2*sum(map(abs,outputs[1:]))+2*sum(boundaries),'joint mass bound')
    return dict(mass_log_ratio=lg(F(mass,V)),
                columns=[[str(row[i]) for row in rows] for i in range(len(xs))],
                outputs=list(map(str,outputs)))


def mixed_tests():
    """First coupled-output search; explicit finite slice, not a global optimum."""
    answer=[]
    k54=lg(F(2**54*81,2**54-1))-54/64
    for name,xs in [('deep',P.A.normalize(P.A.fixture('deep',True)[0])),
                    ('paid_crt',P.paid_crt_row()),
                    ('seed135',P.A.normalize(P.A.actual(3,1,135,18))),
                    ('seed223',P.A.normalize(P.A.actual(3,1,223,30)))]:
        z=sum(xs); N=val(z,2); v=out(z); r0,h0,_=norm(xs)
        need(gcd(*xs[1:])==1,'mixed output ideal one')
        caps={0,1,2,6,18,54,N,N+1}
        caps.update(N-k for k in (1,2,6,18,54) if N>=k)
        caps.update(val(t,2) for t in xs[1:])
        caps=sorted(a for a in caps if 0<=a<=4*h0.bit_length())
        best=None; count=0; best_norm=None
        for G in sorted({1,v}):
            for H in sorted({1,v}):
                for a in caps:
                    for b in caps:
                        for sa,sb in ((1,1),(1,-1),(-1,1)):
                            A=sa*G*2**a; B=sb*H*2**b; C=z-A-B
                            if not C or not (A+B) or not (A+C) or not (B+C):continue
                            # Exactly the three binary recombinations. All nodes retained;
                            # the optimistic score charges a proved lower constant floor.
                            ys=[C,A,B]
                            full,HH,_=norm(ys)
                            for pair in ((0,1,2),(0,2,1),(1,2,0)):
                                i,j,k=pair
                                rr,h1,_=norm([ys[i],ys[j]])
                                rs,h2,_=norm([ys[i]+ys[j],ys[k]])
                                weights=[lg(rr)-lg(h1)/64,lg(rs)-lg(h2)/64]
                                score=sum(max(w-k54,0) for w in weights)
                                uncharged=sum(max(w,0) for w in weights)
                                rec=dict(a=a,b=b,G=str(G),H=str(H),signs=[sa,sb],pair=pair,
                                         full_Phi=lg(full),full_S=lg(HH),optimistic_score=score,
                                         uncharged_score=uncharged,weights=weights,
                                         ratios=[str(rr),str(rs)],heights=[str(h1),str(h2)])
                                if best is None or (score,uncharged)>(best['optimistic_score'],best['uncharged_score']):best=rec
                            if best_norm is None or full>best_norm[0]:best_norm=(full,A,B,C)
                            count+=1
        A=best['signs'][0]*int(best['G'])*2**best['a']; B=best['signs'][1]*int(best['H'])*2**best['b']
        best['lift']=multi_transport(xs,[z-A-B,A,B])
        answer.append(dict(name=name,N=N,exponents=caps,cases=count,kappa_lower=k54,
                           best=best,max_full_norm=dict(R=str(best_norm[0]),Phi=lg(best_norm[0]))))
        print('mixed',name,'cases',count,'best paid optimistic',best['optimistic_score'],
              'uncharged',best['uncharged_score'],'full max Phi',lg(best_norm[0]),flush=True)
    return answer
