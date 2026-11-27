"""Least odd scalars, complete return lattices and exact paid-price repairs."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm
from flint import fmpz_mat

from interfaces import need, vp, trajectory, local_quality, primitive_local
from common import det, Kc, best_p, lp, steps_to_cycle, pd_flags



def inverse_row(z, ps, indices, target):
    columns = [(ps[t][0]*z+ps[t][1], ps[t+1][0],
                ps[t+1][0]*z+ps[t+1][1]) for t in indices]
    aa, bb, cc = columns
    dd = det(aa, bb, cc)
    need(dd != 0, "exact three-column rank")
    xs = (F(det(target, bb, cc), dd), F(det(aa, target, cc), dd),
          F(det(aa, bb, target), dd))
    scalar = lcm(*(x.denominator for x in xs))
    row = tuple(int(scalar*x) for x in xs)
    return scalar, row, xs


def earliest(z, zs, ps, T, nu, p, d=1, native=3):
    e = vp(zs[T], 2)
    need(e > 0 and p % 2 and d > 0 and d % 2 and gcd(p,d) == 1,
         "declared primitive odd target and positive-depth anchor")
    M = T+e
    need(nu >= M, "odd root image precision floor")
    L = M-1
    v = zs[L]//2
    a = ps[L][0]
    m = native*a
    K = vp(native*v-1, 2)
    D0 = native*(native-1)*v-1
    D1 = 2*(native-1)*v-1
    common = gcd(m,p)
    m0, p0 = m//common, p//common
    if K == 1:
        sigma = lcm(m0, abs(D0)//gcd(D0,d))
        u = sigma*p//m
        c1 = sigma*2**(nu-M)*d//D0
        j = -u-(native-1)*c1
    else:
        H = (native-1)*m0*2**(nu-M)*d+D0*p0
        sigma = m0*(abs(D1)//gcd(D1,H))
        u = sigma*p//m
        j = (-sigma*(native-1)*2**(nu-M)*d-D0*u)//D1
        c1 = -(u+((native-1)*v+1)*j)//(native-1)
    row = (-native*c1-(native*v+1)*j, c1, v*j)
    inds = (L,L+1,L+2)
    target = (0,p,-2**nu*d)
    invsigma, invrow, xs = inverse_row(z,ps,inds,target)
    need((sigma,row) == (invsigma,invrow),
         f"least scalar and unique row via exact inverse: {(native,z,T,nu,p,d,sigma,row,invsigma,invrow)}")
    f0 = tuple(sum(c*ps[t][h] for c,t in zip(row,inds)) for h in range(2))
    f1 = tuple(sum(c*ps[t+1][h] for c,t in zip(row,inds)) for h in range(2))
    need(f0[0]*z+f0[1] == 0 and f0[0] % 2, "genuine odd root at the unchanged original")
    need(f1 == (sigma*p,sigma*(-2**nu*d-z*p)), "whole signed original output")
    need(sigma % 2 and gcd(*f1) == sigma, "complete odd output content")
    need(gcd(*row) == 1 and row[-1] != 0, "primitive coefficient row, true last endpoint")
    height = abs(p)+abs(-2**nu*d-z*p)
    qual = F(2**nu,height)
    endcost = abs(ps[M+2][0])+abs(ps[M+2][1])
    cert = F(2**nu*sigma,endcost*sum(map(abs,row)))
    need(cert <= qual <= max(1,abs(z)), "paid and signed integer consumers")
    return dict(z=z,T=T,e=e,K=K,M=M,nu=nu,p=p,d=d,m=m,D0=D0,D1=D1,
                scalar=sigma,support=inds,row=row,row_content=1,
                signed_output=(p,-2**nu*d-z*p),Q=qual,
                endpoint=M+1,endpoint_cost=endcost,certificate=cert,
                signed_cancellation=qual/cert)


def least_scalar_tests():
    count = 0
    low_failures = 0
    cases = []
    for native,sources in [(3,list(range(2,91))+[-4,-6,-16]),
                           (5,[4,7,16,22,40,76,152,61356])]:
        for z in sources:
            zs,ps = trajectory(z,28,native)
            for T in range(7):
                if zs[T] == 0 or zs[T] % 2:
                    continue
                M = T+vp(zs[T],2)
                if M+2 >= len(ps):
                    continue
                for nu in [M,M+1,M+7]:
                    for p in [-9,-5,-1,1,3,7,9]:
                        for d in [1,3,5,7]:
                            if gcd(p,d) != 1:
                                continue
                            r = earliest(z,zs,ps,T,nu,p,d,native)
                            count += 1
                            if len(cases)<12 and r['K']>=2 and r['D1']%3 == 0:
                                cases.append(r)
                if M > 0:
                    # Below the proved floor the unique integral clearing
                    # necessarily has even scalar, excluding an odd root.
                    s,c,x = inverse_row(z,ps,(M-1,M,M+1),(0,1,-2**(M-1)))
                    need(s%2 == 0, "odd-scalar image cannot cross precision floor")
                    low_failures += 1
    return dict(checks=count,below_floor=low_failures,conductor_examples=cases)


def signed_body_tests():
    out = []
    for z,T in [(2,0),(2,20),(2,80),(61356,0),(837800,16),
                (63728128,12),(695043993217074413482397858526745180,126)]:
        zs,ps = trajectory(z,T+80)
        if zs[T]%2:
            T += 1
        need(zs[T]%2 == 0,"positive-depth chosen anchor")
        M = T+vp(zs[T],2)
        rows = []
        for nu in [max(M,2*z.bit_length()+16),max(M+16,3*z.bit_length()+32),
                   max(M+80,4*z.bit_length()+80)]:
            p = best_p(z,nu)
            r = earliest(z,zs,ps,T,nu,p)
            need(abs(-2**nu-z*p)<=z, "nearest odd target has bounded constant coefficient")
            need(r['Q'] <= z and r['Q'] > F(z,2), "high precision signed target near integer ceiling")
            a,E = ps[T]
            J = sum(F(abs(c)*(ps[t+1][0]+ps[t+1][1]),r['scalar'])
                    for c,t in zip(r['row'],r['support']))
            need(J >= abs(p)*(1+F(E,a)), "moving cone paid lower bound")
            r['W'] = F(a*z+E,a+E)
            r['column_paid'] = J
            rows.append(r)
        out.append(dict(z=z,T=T,rows=rows))
    # Exact H2 control: 2 <-> 3, every even clock is full-pd depth one.
    zs,ps = trajectory(2,90)
    need(all(zs[2*j] == 2 for j in range(45)),"whole cycle, hence full pd")
    for j in range(45):
        need(ps[2*j] == (3**j,2*(4**j-3**j)), "full original cycle prefix")
    return out


def embeddings_and_floor():
    z = 4194304
    zs,ps = trajectory(z,55)
    out = []
    for al,be in [(1,0),(1,-6)]:
        r = local_quality(z,zs,ps,45,al,be)
        A,B = r['A'],r['B']
        value = A*z+B
        nu = vp(value,2)
        d = value//2**nu
        feasible = []
        blocked = []
        for T in range(46):
            if zs[T]%2:
                continue
            M = T+vp(zs[T],2)
            if M>nu:
                blocked.append(dict(T=T,M=M))
                continue
            row = earliest(z,zs,ps,T,nu,-A,d)
            loc = primitive_local(z,zs,ps,45,-row['signed_output'][0],
                                  -row['signed_output'][1])
            need(loc == (al,be), "exact local/native comparison after all contents")
            feasible.append(row)
        feasible.sort(key=lambda x:x['certificate'],reverse=True)
        # Optimize the full literal window as a second, stronger repair,
        # with exactly the same original target and no parity surrogate.
        endpoint = max(row['endpoint'] for row in feasible)
        score,support,xs = lp(z,ps,0,endpoint,(0,-A,-value),'end')
        scale = lcm(*(x.denominator for x in xs))
        cs = tuple(int(scale*x) for x in xs)
        f1 = tuple(sum(c*ps[t+1][h] for c,t in zip(cs,support)) for h in range(2))
        need(f1 == (-scale*A,-scale*B) and gcd(*f1) == scale, "full-window exact target")
        need(scale%2 == 1,"this full-window optimum attains odd scalar")
        need(F(2**nu,score) >= feasible[0]['certificate'],"full-window repair improves native bank")
        out.append(dict(local=(al,be),local_cut=45,Q=r['Q'],original=(A,B),
                        precision=nu,core=d,earliest_banks=feasible,
                        floor_blocked=blocked,full_window=dict(end=endpoint,score=score,
                        support=support,scalar=scale,row=cs,row_content=gcd(*cs),
                        certificate=F(2**nu,score))))
    return out


def egcd(a,b):
    oldr,r = a,b
    olds,s = 1,0
    oldt,t = 0,1
    while r:
        q = oldr//r
        oldr,r = r,oldr-q*r
        olds,s = s,olds-q*s
        oldt,t = t,oldt-q*t
    if oldr < 0:
        return -oldr,-olds,-oldt
    return oldr,olds,oldt


def kernel_image(z,ps,start,end):
    values = fmpz_mat([[ps[t][0]*z+ps[t][1]] for t in range(start,end+1)])
    h,u = values.hnf(transform=True)
    need(h == u*values and abs(int(u.det())) == 1,"unimodular full integer root kernel")
    roots = u.tolist()[1:]
    outputs = fmpz_mat([[sum(int(c)*ps[start+i+1][0] for i,c in enumerate(row)),
                       sum(int(c)*(ps[start+i+1][0]*z+ps[start+i+1][1])
                           for i,c in enumerate(row))] for row in roots])
    hh,vv = outputs.hnf(transform=True)
    need(hh == vv*outputs and abs(int(vv.det())) == 1,"unimodular complete output image")
    return fmpz_mat(hh.tolist()[:2])


def full_return_row(z,zs,ps,T,nu,p,d=1,native=3):
    M=T+vp(zs[T],2)
    L=M-1
    v=zs[L]//2
    K=vp(native*v-1,2)
    need(K>=2 and nu>=M and p%2 and d%2 and gcd(p,d)==1,"full-return target scope")
    N=M+K
    m=native*ps[L][0]
    D=2*(native-1)*v-1
    H=(native-2)*(2**K-1)
    g,x,y=egcd(D,H)
    mg=gcd(m,p)
    m0,p0=m//mg,p//mg
    sigma=m0*g//gcd(g,m0*2**(nu-M)*d+(native-2)*v*p0)
    u=sigma*p//m
    R=(native-2)*v*u+sigma*2**(nu-M)*d
    need(R%g==0,"least scalar target congruence")
    S=x*(R//g)
    cR=-y*(R//g)
    W=-v*u-((native-1)*v-1)*S-(2**K-1)*cR
    row=[0]*(N-L+1)
    row[0]=u-S-native*cR
    row[1]=2*S-W
    row[2]=W-S
    row[-1]+=cR
    f0=tuple(sum(c*ps[L+i][h] for i,c in enumerate(row)) for h in range(2))
    f1=tuple(sum(c*ps[L+i+1][h] for i,c in enumerate(row)) for h in range(2))
    need(f0[0]*z+f0[1]==0 and f0[0]%2,"full-return whole odd source root")
    need(f1==(sigma*p,sigma*(-2**nu*d-z*p)) and gcd(*f1)==sigma,"full-return whole output content")
    need(gcd(*row)==1,"full-return least scalar implies primitive coefficient row")
    return dict(z=z,T=T,L=L,M=M,K=K,N=N,m=m,D=D,g=g,nu=nu,p=p,d=d,
                scalar=sigma,support_start=L,row=row,
                endpoint=L+max(i for i,c in enumerate(row) if c))


def full_return_tests():
    anchors=0
    targets=0
    image_checks=0
    examples=[]
    for native,sources in [(3,list(range(2,201))+[-4,-6,-16]),
                           (5,[4,7,16,22,40,76,152,61356])]:
        for z in sources:
            zs,ps=trajectory(z,42,native)
            for T in range(6):
                if zs[T]==0 or zs[T]%2:
                    continue
                M=T+vp(zs[T],2)
                L=M-1
                v=zs[L]//2
                K=vp(native*v-1,2)
                N=M+K
                if K<2 or N+1>=len(ps):
                    continue
                m=native*ps[L][0]
                D=2*(native-1)*v-1
                g=gcd(D,(native-2)*(2**K-1))
                for end,gg in [(M+1,abs(D)),(N-1,abs(D)),(N,g)]:
                    expected=fmpz_mat([[m,2**M*((native-2)*v%gg)],
                                      [0,2**M*gg]]).hnf()
                    need(kernel_image(z,ps,L,end)==expected,"complete pre-return and return image")
                    image_checks+=1
                image=kernel_image(z,ps,L,N).tolist()
                for nu in [M,M+3,M+10]:
                    for p in [-9,-5,-1,1,3,7]:
                        for d in [1,3,5]:
                            if gcd(p,d)!=1:
                                continue
                            rr=full_return_row(z,zs,ps,T,nu,p,d,native)
                            alpha=F(p,int(image[0][0]))
                            beta=(F(-2**nu*d)-alpha*int(image[0][1]))/int(image[1][1])
                            need(rr['scalar']==lcm(alpha.denominator,beta.denominator),
                                 "full-return minimum scalar via independent HNF")
                            targets+=1
                            if native==3 and len(examples)<8 and g>1:
                                examples.append(rr)
                anchors+=1
    return dict(anchors=anchors,image_checks=image_checks,target_checks=targets,
                nontrivial_examples=examples)


def word_parameters(word):
    a,E=1,0
    for t,c in enumerate(word):
        if c=='E':
            a,E=3*a,3*E
        else:
            E+=2**t
    return a,E


def fullpd_maximal_conductor():
    out=[]
    for K in [3,5,7,15,31,63]:
        e=2*K
        H=3*e+2*K+10
        word='E'*e+'C'*K+'E'+'C'*H
        horizon=len(word)
        a,E=word_parameters(word)
        mod=2**horizon
        residue=(-E*pow(a,-1,mod))%mod
        g=2**K-1
        # At T=e-1, v=3^(e-1)*(z/2^e). Enforce 4v=1 mod g.
        q_target=pow(4*3**(e-1),-1,g)
        z_target=(2**e*q_target)%g
        lift=((z_target-residue)*pow(mod,-1,g))%g
        z=residue+mod*lift
        need(0<z<g*mod,"one finite positive original, complete CRT lift")
        zs,ps=trajectory(z,horizon)
        observed=''.join('E' if y%2==0 else 'C' for y in zs[:-1])
        need(observed==word,"whole specified ordinary prefix")
        T=e-1
        N=e+K
        v=zs[T]//2
        D=4*v-1
        need(vp(zs[T],2)==1 and vp(3*v-1,2)==K,"actual depth and first return")
        need(gcd(D,2**K-1)==g,"maximal full-return conductor survives")
        need(min(zs[:N+2])>=z,"unchanged original floor through next E step")
        need(all(3*vp(zs[t],2)-2*(t-T)<=3 for t in range(T,horizon+1)),
             "all specified full-pd future inequalities")
        need(zs[-1]<g*3**(e+1)+2,"whole shifted endpoint bound, CRT factor paid")
        # 3 log2(z_terminal) < 3K + 5(e+2), and future map bound uses 27<32.
        shield=3*K+5*(e+2)-2*(horizon-T)
        need(shield<=0,"infinite unobserved future paid by exact three-map bound")
        # Target p=1,d=1 generally retains all or part of g; the image g,
        # rather than a selected target's coprime factor, is the statement.
        row=full_return_row(z,zs,ps,T,N+8,1)
        need(row['g']==g,"explicit row pays actual complete conductor")
        out.append(dict(K=K,e=e,H=H,z=z,T=T,return_clock=N,tested_floor_end=N+1,
                        horizon=horizon,terminal=zs[-1],D=D,g=g,shield=shield,
                        test_row=row))
    return out


def priced_conductor_transition():
    out=[]
    for fixture in fullpd_maximal_conductor()[:4]:
        z,T,N=fixture['z'],fixture['T'],fixture['return_clock']
        zs,ps=trajectory(z,N+2)
        M=T+1
        nu=2*z.bit_length()+20
        p=best_p(z,nu)
        target=(0,p,-2**nu)
        before=earliest(z,zs,ps,T,nu,p)
        after=full_return_row(z,zs,ps,T,nu,p)
        row=dict(K=fixture['K'],z=z,T=T,N=N,nu=nu,p=p,
                 original=(p,-2**nu-z*p),Q=before['Q'],
                 conductor_before=fixture['D'],conductor_after=fixture['g'],
                 scalar_before=before['scalar'],scalar_after=after['scalar'],prices={})
        for mode in ['end','col']:
            prices=[]
            for U in [M+1,N]:
                score,inds,xs=lp(z,ps,T,U,target,mode)
                scale=lcm(*(x.denominator for x in xs))
                cs=[int(scale*x) for x in xs]
                f0=tuple(sum(c*ps[t][j] for c,t in zip(cs,inds)) for j in range(2))
                f1=tuple(sum(c*ps[t+1][j] for c,t in zip(cs,inds)) for j in range(2))
                need(f0[0]*z+f0[1]==0 and f1==(scale*p,scale*(-2**nu-z*p)),
                     "complete signed target through the price transition")
                prices.append(dict(end=U,score=score,certificate=F(2**nu,score),
                                   support=inds,scalar=scale,odd=bool(scale%2),
                                   row=cs,row_content=gcd(*cs)))
            need(prices[1]['score']<=prices[0]['score'],"enlarged true body has no larger price")
            row['prices'][mode]=dict(before=prices[0],after=prices[1],
                                     gain=prices[0]['score']/prices[1]['score'])
        out.append(row)
    return out


def product_threshold_comparison():
    # Only elementary product values are checked; no external theorem is used.
    out=[]
    scale=10**12
    def rounded_interval(lo,hi):
        return (F((lo*scale).__floor__(),scale),F((hi*scale).__ceil__(),scale))
    for p,q in [(9,8),(243,128),(2187,2048)]:
        r=F(q,p)
        prod=F(1)
        for j in range(10):
            prod*=1-r**(2**j)
        a=r**1024
        tlow=prod*(1-a/(1-a))
        thigh=prod
        Elo=(1-(1-r)*thigh)/(2*r)
        Ehi=(1-(1-r)*tlow)/(2*r)
        Olo=(1-thigh)/r
        Ohi=(1-tlow)/r
        need(0<Elo<=Ehi<1,"elementary product threshold lies below 1/p")
        need(0<Olo<=Ohi<1/(1-r),"odd-label bound fits the unrestricted formal tail range")
        # Actual GE gap digits are differences of binary labels, not all odd.
        labels=[bin(i).count('1')%2 for i in range(33)]
        gaps=[b-a for a,b in zip(labels,labels[1:])]
        need(set(gaps)=={-1,0,1},"aperiodic control prefixes include even zero gap digits")
        out.append(dict(p=p,q=q,E_interval=rounded_interval(Elo,Ehi),
                        odd_tail_interval=rounded_interval(Olo,Ohi),
                        gap_digits=gaps[:16]))
    return out


def conductor_amortization():
    out=[]
    for f in fullpd_maximal_conductor():
        z,T,M,K,N=f['z'],f['T'],f['e'],f['K'],f['return_clock']
        zs,ps=trajectory(z,N+2)
        v=zs[T]//2
        m=ps[M][0]
        rho=F(2**M,m)
        D0,D1=6*v-1,4*v-1
        old_min=earliest(z,zs,ps,T,M,-1,z//2**M)
        new_min=full_return_row(z,zs,ps,T,M,-1,z//2**M)
        need(old_min['scalar']==m*D1 and new_min['scalar']==m*f['g'],
             "signed coordinate ray has exactly the complete conductor scalar drop")
        j=max(1,K//2)
        support=(T,M,M+j)
        row=(D0*(2**j-1),-v*(2**(j+1)-1),v)
        scalar=m*D1*(2**j-1)
        f0=tuple(sum(c*ps[t][h] for c,t in zip(row,support)) for h in range(2))
        f1=tuple(sum(c*ps[t+1][h] for c,t in zip(row,support)) for h in range(2))
        need(f0[0]*z+f0[1]==0 and f1==(scalar,0),"explicit paid signed coordinate ray")
        need(gcd(*row)==gcd(v,2**j-1) and gcd(*f1)==scalar,"both contents in asymptotic repair")
        cost=F(Kc(ps,M+j)*sum(map(abs,row)),scalar)
        formula=(1+rho*(2**(j+1)-1))*F(D0*(2**j-1)+2**(j+1)*v,D1*(2**j-1))
        need(cost==formula,"exact endpoint price before taking a limit")
        need(cost>=2,"source-dependent positive-cone consumer at core z/2^M")
        result=dict(K=K,z=z,T=T,Q=2**M,conductor_drop=F(D1,f['g']),
                    minimum_scalar_before=old_min['scalar'],minimum_scalar_after=new_min['scalar'],
                    minimum_row_before=old_min['row'],minimum_row_after=new_min['row'],
                    j=j,explicit_support=support,explicit_row=row,scalar=scalar,
                    row_content=gcd(*row),explicit_price_over_height=cost,
                    explicit_certificate_over_Q=1/cost)
        if K<=31:
            prices={}
            for mode in ['end','col']:
                early=lp(z,ps,T,M+1,(0,1,z),mode)
                final=lp(z,ps,T,N,(0,1,z),mode)
                need(early[0]>=final[0]>=2,"both complete native prices pay the same original")
                witnesses=[]
                for optimum in [early,final]:
                    score,inds,xs=optimum
                    sigma=lcm(*(x.denominator for x in xs))
                    cs=[int(sigma*x) for x in xs]
                    f0=tuple(sum(c*ps[t][h] for c,t in zip(cs,inds)) for h in range(2))
                    f1=tuple(sum(c*ps[t+1][h] for c,t in zip(cs,inds)) for h in range(2))
                    need(sigma%2 and f0[0]*z+f0[1]==0 and f1==(sigma,0),
                         "paid optimum attained by a complete odd-scalar coordinate row")
                    witnesses.append(dict(scalar=sigma,support=inds,row=cs,row_content=gcd(*cs)))
                prices[mode]=dict(early=early[0],final=final[0],gain=early[0]/final[0],
                                  optimal_support=final[1],certificate_over_Q=1/final[0],
                                  witnesses=witnesses)
            result['optimal_prices']=prices
        out.append(result)
    need(out[0]['optimal_prices']['end']['gain']==1,"exact depth-one endpoint plateau despite conductor collapse")
    return out
