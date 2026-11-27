"""Exact retained controls; displayed logarithms are diagnostic only."""

import json
import math
import random
import gmpy2 as gp
from gmpy2 import mpz, mpq
from util.model import IntegerPath, outside, product, log2


def run(checker, here, fixtures):
    ck = checker
    a=math.log2(3)

    def rational_log(q):
        return log2(gp.numer(q))-log2(gp.denom(q))

    def source_for(seq, prime=3):
        N=sum(k for d,k,c in seq); E=sum(d for d,k,c in seq)
        b=e=0; toll=mpz(0)
        for d,k,c in seq:
            e+=d; toll += (mpz(prime)**(E-e)*c)<<b; b+=k
        mod=mpz(1)<<(N+1)
        source=(((mpz(1)<<N)-toll)*gp.invert(mpz(prime)**E,mod))%mod
        if not source: source+=mod
        if source%prime==0: source+=mod
        return source

    def tails(path):
        vals=[mpq(0)]*(path.n+1)
        for i in range(path.n-1,-1,-1):
            d,k,c=path.seq[i]; vals[i]=(c+(mpz(1)<<k)*vals[i+1])/mpz(3)**d
        return vals

    def arithmetic(path, env, floor):
        path.check_envelope(ck, env)
        ck.check('specified floor', not path.floor_failures() if floor else bool(path.floor_failures()))
        r=tails(path); eta=path.M+r[0]
        Q=[]; logs=[]
        for i,(d,k,c) in enumerate(path.seq):
            ck.check('EW exact', mpz(3)**path.E[i] <= (mpz(3)**path.B[i])*(mpz(1)<<env))
            ck.check('finite tail identity', r[i]==eta*mpq(mpz(3)**path.E[i],mpz(1)<<path.B[i])-path.m[i])
            Q.append((c+(mpz(1)<<k)*r[i+1])/c)
            logs.append(1/r[i])
        lhs=mpq(mpz(1)<<path.N,path.M*product(c for _,_,c in path.seq))
        rhs=mpq(eta,path.M*path.m[-1])*product(logs)*product(Q)
        ck.check('TI multiplicative identity', lhs==rhs)
        return dict(name=path.name, edges=path.n, N=path.N, E=path.Etot,
            tails_ge_one=sum(v>=1 for v in r), Q_bits=rational_log(product(Q)),
            tail_bits=rational_log(product(logs)), eta_minus_M_log=rational_log(eta-path.M))

    def packets(path, rng):
        xs=path.leaves(ck); result=[]
        for d in [2,3,4,8]:
            if d>path.n+1: continue
            for trial in range(12):
                order=list(range(path.n)); rng.shuffle(order)
                bins=[[order[l]] for l in range(d-1)]
                for idx in order[d-1:]: bins[rng.randrange(d-1)].append(idx)
                ps=[xs[0]]+[sum(xs[i+1] for i in b) for b in bins]
                g=gp.gcd(*ps); og=outside(g)
                ck.check('source-alone full gcd outside', g==og and path.M%g==0)
                psi=mpq((mpz(1)<<path.N)*g**d, product(outside(p) for p in ps))
                bound=mpq(mpz(1)<<sum(path.seq[max(b)][1] for b in bins),path.M)*g**d
                for b,p in zip(bins,ps[1:]):
                    l,u=min(b),max(b)
                    ck.check('packet terminal exact bound',outside(p)>=(mpz(1)<<(path.B[u]-path.B[l]))*path.seq[u][2])
                ck.check('complete collapsed deficit upper bound',psi<=bound)
                ck.check('complete bound with source',bound <= (mpz(1)<<sum(path.seq[max(b)][1] for b in bins))*path.M**(d-1))
                ck.check('primitive height lower bound',path.X//g >= (mpz(1)<<path.N))
                result.append(dict(d=d,psi=rational_log(psi),epsilon_logH=.01*log2(path.X//g),terminal_clock=sum(path.seq[max(b)][1] for b in bins)))
        return dict(name=path.name, tests=len(result), max_surplus=max(t['psi']-t['epsilon_logH'] for t in result))

    res={'arithmetic':[], 'packets':[]}
    rng=random.Random(8846)
    for p in fixtures.values():
        env=json.loads((here/'assets'/f'{p.name}.json').read_text())['envelope_constant']
        res['arithmetic'].append(arithmetic(p,int(env),True))
        res['packets'].append(packets(p,rng))

    # Equal-clock floor controls with a large amplification term, source specified by CRT.
    res['equal_clock_amplification']=[]
    for k in (30,60,120,240):
        c=(mpz(1)<<((951*k)//1000))-1
        while c%2==0 or c%3==0: c-=1
        seq=[(k,k,mpz(1)),(k,k,c)]
        p=IntegerPath(ck,source_for(seq),seq,f'equal_{k}')
        row=arithmetic(p,1,True); r=tails(p)
        factor=1+(mpz(1)<<k)*r[1]
        ck.check('large Q is positive integer-compatible', factor>1)
        ck.check('q contribution proportional to N', factor**20 > mpz(1)<<(3*p.N))
        row.update(source=str(p.M),toll_1=str(c),Q0_bits=rational_log(factor),ratio=rational_log(factor)/p.N)
        res['equal_clock_amplification'].append(row)

    # Exact small counterexample to the +1 local Q bound under test.
    seq=[(2,2,mpz(1)),(3,3,mpz(7)),(3,3,mpz(7)),(3,3,mpz(7))]
    p=IntegerPath(ck,source_for(seq),seq,'Q_plus_one')
    r=tails(p); factor=1+4*r[1]
    ck.check('advertised +1 bound false',factor>2*mpq(2**(2+3),3**3))
    res['Q_plus_one']=arithmetic(p,1,True)
    res['Q_plus_one'].update(source=str(p.M),banks=[str(x) for x in p.m], factor=str(factor), claimed_upper=str(2*mpq(2**5,3**3)))

    # Sparse endpoint windows do not confine intermediate (3/2)-times.
    p=IntegerPath(ck,5,[(3,3,mpz(1))],'sparse_spread')
    r=tails(p); eta=p.M+r[0]
    y=eta*mpq(3,2); frac=y-gp.floor(y)
    ck.check('actual small endpoint error',r[0]==mpq(1,27))
    ck.check('unconfined intermediate time',frac==mpq(5,9))
    res['sparse_spread']={'M':5,'eta':str(eta),'endpoint_tail':str(r[0]),'intermediate_fraction':str(frac)}

    # Exact primitive normal to consecutive unequal-clock multiplier triples.
    res['lattice']=[]
    for k,l in [(2,3),(30,30),(30,60),(120,120)]:
        v0=(mpz(3)**k,-(mpz(1)<<k),mpz(0));v1=(mpz(0),mpz(3)**l,-(mpz(1)<<l))
        cross=(v0[1]*v1[2],-v0[0]*v1[2],v0[0]*v1[1])
        expected=(mpz(1)<<(k+l),(mpz(3)**k)<<l,mpz(3)**(k+l))
        ck.check('normal includes ternary factor',cross==expected and gp.gcd(*cross)==1)
        # Exact enumeration validates the elementary first-nonzero proof at equal clocks.
        if k==l:
            minimum=min(max(abs(x*v0[j]+y*v1[j]) for j in range(3)) for x in range(-4,5) for y in range(-4,5) if (x,y)!=(0,0))
            ck.check('sample shortest sup norm',minimum==mpz(3)**k)
        res['lattice'].append(dict(K=k,L=l,covolume_log=.5*log2(sum(t*t for t in cross)),last_normal_log=log2(cross[-1])))

    # The five-edge floor cycle and its exact persistent envelope.
    cyc=[(11,10,5),(3,6,1),(8,8,23),(4,12,1),(3,10,25)]
    p=IntegerPath(ck,1,cyc,'floor_cycle')
    ck.check('cycle closes',p.m[-1]==1)
    arithmetic(p,2,True)
    S=sum(1+math.log2(k+1) for _,k,_ in cyc); SD=sum(1+math.log2(d+k) for d,k,_ in cyc)
    loss=.99*p.N-sum(log2(c) for _,_,c in cyc)
    res['cycle']={'banks':[int(m) for m in p.m],'N0':p.N,'loss0':loss,'S0':S,'SD0':SD,'A_T':loss/S,'A_TD':loss/SD}
    # Profile phi(i)=3+floor(log2(i+1)): maximum legal repeat length.
    n=0
    while cyc[n%len(cyc)][1]>=3+(n+1).bit_length()-1: n+=1
    res['cycle']['profile_max_prefix']=n

    # Polynomial countercontrols, including paid entry and return; some fail floors.
    res['polynomial']=[]
    for k in (24,186,348):
        z=mpz(1)<<k; m1=(z-1)//9; m2=(z*z-z-9)//81
        p=IntegerPath(ck,1,[(2,4,16*m2-9),(2,k,1),(2,k,1)],f'inverse_{k}')
        env=p.least_integer_envelope();row=arithmetic(p,env,False)
        row.update(envelope=env,floor_failures=p.floor_failures())
        res['polynomial'].append(row)
    for s in (2,3,4):
        for mult in (1,3):
            d=1+(1<<(2*s-1))*mult; seq=[(d,2,mpz(1))]*s
            p0=IntegerPath(ck,1,seq,f'forward_{s}_{d}')
            K=(9*p0.m[-1]).bit_length()
            p=IntegerPath(ck,1,seq+[(2,K,(mpz(1)<<K)-9*p0.m[-1])],p0.name)
            env=p.least_integer_envelope();floors=not p.floor_failures()
            row=arithmetic(p,env,floors);row.update(envelope=env,floor_failures=p.floor_failures())
            res['polynomial'].append(row)

    # Native-sign and multiplier controls: these are not imported positive-floor proofs.
    ck.check('minus positive-bank cycle',8*5==9*5-5)
    ck.check('minus residual changes sign',mpq(8,9)*5<5)
    ck.check('native five loop',2**5==5**2+7)
    ck.check('five native floor coefficient negative',mpz(5)**60>mpz(1)<<99)
    res['native']={'minus_xi_one_step':str(mpq(40,9)), 'five_loop_xi_one_step':str(mpq(32,25)), 'five_native_margin_negative':True}
    res['finite_prefix_controls'] = []
    retained = json.loads((here/'assets/finite_prefix_controls.json').read_text())
    for row in retained:
        seq = [(x['D'], x['K'], mpz(x['C'])) for x in row['sequence']]
        p = IntegerPath(ck, mpz(row['source']), seq, 'finite_prefix_control')
        p.check_envelope(ck, row['envelope_constant'])
        ck.check('retained finite prefix floors', not p.floor_failures())
        ck.check('retained dyadic search window', all(row['k0'] <= k <= row['k0']+8 for _, k, _ in seq))
        entropy = sum(1+math.log2(d+k) for d, k, _ in seq)
        res['finite_prefix_controls'].append(dict(source=str(p.M), edges=p.n,
            K_min=row['k0'], N=p.N, diagnostic_ratio=(p.Lambda-.01*p.logX)/entropy))
    return res
