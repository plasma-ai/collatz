"""Exact original/local identities, finite envelopes and source-floor witnesses."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm
from common import orbit, pd_flags, steps_to_cycle, best_p, lp, Kc, det


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def vp(a, p):
    a = abs(a)
    need(a != 0, "valuation of zero")
    r = 0
    while a % p == 0:
        r += 1
        a //= p
    return r


def trajectory(z, length, p=3):
    zs = [z]
    ps = [(1, 0)]
    for t in range(length):
        y = zs[-1]
        a, e = ps[-1]
        if y % 2 == 0:
            zs.append(p * y // 2)
            ps.append((p * a, p * e))
        else:
            zs.append((y + 1) // 2)
            ps.append((a, e + 2**t))
        need(ps[-1][0] * z + ps[-1][1] == 2**(t+1) * zs[-1], "literal prefix")
    return zs, ps


def primitive_local(z, zs, ps, t, A, B, p=3):
    need(A and gcd(A, B) == 1 and A*z+B, "primitive nonzero original")
    a, e = ps[t]
    raw = (2**t * A, a * B - A * e)
    g = gcd(*raw)
    expected = 2**min(t+vp(A, 2), vp(A*z+B, 2)) * p**min(vp(A, p), vp(a, p))
    need(g == expected, "complete reanchoring content")
    loc = tuple(x//g for x in raw)
    need(loc[0]*zs[t]+loc[1] == a*(A*z+B)//g, "local evaluation")
    return loc


def local_quality(z, zs, ps, t, al, be, p=3):
    need(al > 0 and gcd(al, be) == 1, "primitive local operator")
    a, e = ps[t]
    y = zs[t]
    s = al*y+be
    if not s:
        return None
    raw = (al*a, al*e+2**t*be)
    g = gcd(*raw)
    w = min(vp(al, 2), t)
    gam = vp(s, p)
    k = vp(a, p)
    need(g == 2**w*p**min(k, gam), "complete pullback content")
    A, B = (x//g for x in raw)
    val = A*z+B
    q = F(2**vp(val, 2), abs(A)+abs(B))
    r = F(2**t, a)
    q2 = r*2**vp(s, 2)*p**min(k, gam)/(al+abs(r*s-al*z))
    need(q == q2, "exact complete local price criterion")
    u = abs(s)//(2**vp(s, 2)*p**gam)
    core = u*p**max(gam-k, 0)
    need(q*core <= max(1, abs(z)), "unchanged-source core bound")
    need(primitive_local(z, zs, ps, t, A, B, p) == (al, be), "two-way normalization")
    return dict(A=A, B=B, Q=q, value=s, core=u, surviving_core=core, local=(al, be), content=g)


def formula_tests():
    count = 0
    ctr = []
    for p, sources in [(3, [2, 4, 28, 61356, -4, -6, -16]), (5, [4, 7, 16, 22, 40])]:
        for z in sources:
            zs, ps = trajectory(z, 25, p)
            for t in range(0, 25, 3):
                for A in range(1, 12):
                    for B in range(-13, 14):
                        if gcd(A, B) != 1 or A*z+B == 0:
                            continue
                        primitive_local(z, zs, ps, t, A, B, p)
                        count += 1
                for al in range(1, 10):
                    for be in range(-10, 11):
                        if gcd(al, be) != 1:
                            continue
                        q = local_quality(z, zs, ps, t, al, be, p)
                        count += q is not None
            ctr.append(dict(p=p, z=z, states=zs[:8]))
    return dict(checks=count, controls=ctr)


def general_odd_target_supply():
    count=0
    zero_rows=0
    ks=set()
    for z in range(2,150):
        zs0,_=trajectory(z,9)
        for T in range(8):
            y=zs0[T]
            if y%2:
                continue
            e=vp(y,2)
            q=y//2**e
            b=3**e
            K=vp(b*q-1,2)
            end=T+e+K
            zs,ps=trajectory(z,end+2)
            a=ps[T][0]
            w=zs[end]
            ks.add(K)
            ss=[0]*(e+K+1)
            if K==1:
                ss[0]=1+b*q
                ss[e+K]=-q
            else:
                ss[0]=1-b*q
                ss[e]=-2*b*q*q
                ss[e+1]=q*(2*b*q-1)
            def output(cs,i):
                return tuple(sum(c*ps[T+j+i][h] for j,c in enumerate(cs)) for h in range(2))
            s0,s1=output(ss,0),output(ss,1)
            need(s0[0]*z+s0[1]==s1[0]*z+s1[1]==0,"two initial zero values")
            need(s1[0]%2==1 and sum(ss)%2==1,"odd source-zero output direction")
            expected=3*a if K==1 else a*(3-4*b*q)
            need(s1==(expected,-z*expected),"explicit source-zero ray")
            zero_rows+=1
            # Reconstruct the held general first-return row with output
            # lambda*(1,2**end-z), keeping its full actual coefficient row.
            rr=[0]*len(ss)
            if K>=2:
                m=b*a
                conductor=4*w-3
                R0=2*w-1-2*m
                d=gcd(conductor,R0)
                ell=conductor//d
                lam=m*ell
                rho=R0//d
                cc=(ell-rho)//2
                for j,val in [(e,2*rho*(2*w-1)+2*cc),
                              (e+1,-rho*(2*w-1)-cc),
                              (e+K-1,-2*rho*(w-1)-2*cc),(e+K,cc)]:
                    rr[j]+=val
            else:
                m=3*a
                C=4*w-3
                lam=m*C//gcd(C,m)
                U=lam//m
                r=-2*lam//C
                s=U+2*3**(e-1)*r
                rr[0]=s*(1+b*q)-b*r
                rr[e]=r
                rr[e+K]=-s*q
            need(output(rr,1)==(lam,lam*(2**end-z)),"held nonzero row")
            need(lam%2 and sum(rr)%2,"held odd scalar and row")
            sigma=lam*abs(expected)
            for nu in [end,end+2,end+8]:
                for p in [-5,-1,1,3,7]:
                    for core in [1,3,5]:
                        if gcd(p,core)!=1:
                            continue
                        kr=-abs(expected)*core*2**(nu-end)
                        ls=lam*(1 if expected>0 else -1)*(p+core*2**(nu-end))
                        cs=[kr*r+ls*s for r,s in zip(rr,ss)]
                        f0,f1=output(cs,0),output(cs,1)
                        need(f0[0]*z+f0[1]==0 and sum(cs)%2,"odd initial root in arbitrary target coset")
                        need(f1==(sigma*p,sigma*(-2**nu*core-z*p)),"arbitrary primitive target")
                        need(gcd(*f1)==sigma and sigma%2,"full odd scalar, no least-scalar claim")
                        need(sigma%gcd(*cs)==0,"row content paid separately")
                        count+=1
    return dict(anchors=zero_rows,targets=count,K_values=sorted(ks))


def early_three_column_supply():
    count=0
    anchors=0
    for z in range(2,150):
        zs0,_=trajectory(z,9)
        for T in range(8):
            y=zs0[T]
            if y%2:
                continue
            e=vp(y,2)
            q=y//2**e
            b=3**e
            h=3**(e-1)
            K=vp(b*q-1,2)
            M=T+e
            U=M+1
            zs,ps=trajectory(z,U+1)
            a=ps[T][0]
            C0=2*b*q-1
            inds=(T+e-1,T+e,T+e+1)
            rr=(3,-1,0)
            if K==1:
                ss=(1+b*q,0,-h*q)
                D=3*a*h
            else:
                ss=(1-b*q,-2*b*q*q*h,q*C0*h)
                D=h*a*(3-4*b*q)
            def out(cs,i):
                return tuple(sum(c*ps[t+i][v] for c,t in zip(cs,inds)) for v in range(2))
            r0,r1=out(rr,0),out(rr,1)
            s0,s1=out(ss,0),out(ss,1)
            need(r0==(0,0) and r1==(2*b*a,2*b*ps[T][1]-2**M),"adjacent E,C circuit")
            need(s0[0]*z+s0[1]==0 and s1==(D,-D*z) and D%2,"early odd zero ray")
            cols=[(2**t*zs[t],ps[t+1][0],2**(t+1)*zs[t+1]) for t in inds]
            need(det(*cols)!=0,"early three-column rank")
            sigma=abs(D)*C0
            for nu in [M,M+1,M+8]:
                for p in [-5,-1,1,3,7]:
                    for core in [1,3,5]:
                        if gcd(p,core)!=1:
                            continue
                        r=-abs(D)*core*2**(nu-M)
                        s=(1 if D>0 else -1)*(C0*p+2*b*a*core*2**(nu-M))
                        cs=tuple(r*x+s*y for x,y in zip(rr,ss))
                        f0,f1=out(cs,0),out(cs,1)
                        need(f0[0]*z+f0[1]==0 and f0[0]%2 and sum(cs)%2,"early odd root")
                        need(f1==(sigma*p,sigma*(-2**nu*core-z*p)),"early arbitrary target")
                        need(gcd(*f1)==sigma and sigma%2,"early complete odd scalar")
                        need(sigma%gcd(*cs)==0 and cs[-1]!=0,"early row content and exact endpoint")
                        count+=1
            anchors+=1
    return dict(anchors=anchors,targets=count,precision_floor="T+e",last_index="T+e+1")


def pair_envelopes(z, zs, ps, T, U):
    """Exact free-output-direction relaxation; no dyadic-content assertion."""
    xs = [2**t*zs[t] for t in range(U+2)]
    best_end = (F(0), None)
    best_col = (F(0), None)
    W = F(ps[T][0]*z+ps[T][1], sum(ps[T]))
    for i, j in combinations(range(T, U+1), 2):
        D = abs(xs[i]*xs[j+1]-xs[j]*xs[i+1])
        ce = F(D, Kc(ps, j)*(xs[i]+xs[j]))
        cc = F(D, Kc(ps, i)*xs[j]+Kc(ps, j)*xs[i])
        need(ce <= cc <= W/2, "half-span cone bound")
        if ce > best_end[0]:
            best_end = (ce, (i, j))
        if cc > best_col[0]:
            best_col = (cc, (i, j))
    return best_end, best_col, W


def selected_geometry():
    out = []
    binary = 695043993217074413482397858526745180
    for z, T, U in [(61356, 0, 26), (837800, 0, 24), (63728128, 12, 32), (binary, 126, 140)]:
        zs, ps = trajectory(z, U+2)
        (free, (i,j)), (free_col, _), W = pair_envelopes(z,zs,ps,T,U)
        xi, xj = 2**i*zs[i], 2**j*zs[j]
        Apair = xj*ps[i+1][0]-xi*ps[j+1][0]
        Vpair = xj*2**(i+1)*zs[i+1]-xi*2**(j+1)*zs[j+1]
        need(Vpair != 0, "nonzero relaxed direction")
        row = dict(z=z,T=T,U=U,free=free,free_column=free_col,W=W,pair=(i,j),attempts=[])
        for N in [max(U+8, 2*z.bit_length()), max(U+8, 2*z.bit_length())+24]:
            center = F(-2**N*Apair, Vpair)
            k = center.numerator//center.denominator
            pp = min((p for p in range(k-3,k+4) if p%2), key=lambda p:abs(p-center))
            score, inds, vals = lp(z,ps,T,U,(0,pp,-2**N),'end')
            den = lcm(*(v.denominator for v in vals))
            cs = [int(v*den) for v in vals]
            raw0 = [sum(c*ps[t][h] for c,t in zip(cs,inds)) for h in range(2)]
            raw1 = [sum(c*ps[t+1][h] for c,t in zip(cs,inds)) for h in range(2)]
            need(raw0[0]*z+raw0[1] == 0, "actual initial root")
            need(raw1 == [den*pp, den*(-2**N-z*pp)], "complete output")
            need(gcd(*raw1) == den, "complete scalar")
            rowg = gcd(*cs)
            actual_end = max(t for t,c in zip(inds,cs) if c)
            cert = F(2**N,score)
            if den%2 == 0:
                # This is an attained unrestricted-content row, not an odd-scalar row.
                need(vp(raw1[0]*z+raw1[1],2)-vp(den,2) == N, "primitive clock")
            need(cert <= free and free <= W/2, "selected direction below exact envelope")
            cT=F(ps[T][1],ps[T][0])
            cU=F(ps[actual_end+1][1],ps[actual_end+1][0])
            colcost=sum(Kc(ps,t)*abs(v) for t,v in zip(inds,vals))
            need(colcost>=abs(pp)*(1+cT),"complete leading cost")
            need(abs(-2**N-z*pp-cT*pp)*(1+cU)<=colcost*(cU-cT),
                 "shrinking source-slope cone")
            row['attempts'].append(dict(N=N,p=pp,certificate=cert,ratio=cert/free,
                scalar=den,odd_scalar=bool(den%2),row_content=rowg,coefficients=cs,
                support=inds,actual_endpoint=actual_end,endpoint_cost=Kc(ps,actual_end),
                primitive_output=(pp,-2**N-z*pp)))
        # The free two-column optimum may occur before the first independent
        # third column.  A tiny nonzero coefficient at a later index still
        # incurs its full endpoint cost.  Pay that cost before selecting p.
        cols=[(2**t*zs[t],ps[t+1][0],2**(t+1)*zs[t+1]) for t in range(T,U+1)]
        first_rank3=min(max(tri)+T for tri in combinations(range(len(cols)),3)
                        if det(*(cols[h] for h in tri)))
        corrected=(F(0),None)
        for endpoint in range(first_rank3,U+1):
            for ii,jj in combinations(range(T,endpoint+1),2):
                xx,yy=2**ii*zs[ii],2**jj*zs[jj]
                DD=abs(xx*2**(jj+1)*zs[jj+1]-yy*2**(ii+1)*zs[ii+1])
                cand=F(DD,(xx+yy)*Kc(ps,endpoint))
                if cand>corrected[0]:
                    corrected=(cand,(ii,jj,endpoint))
        relax,(ii,jj,endpoint)=corrected
        xx,yy=2**ii*zs[ii],2**jj*zs[jj]
        AA=yy*ps[ii+1][0]-xx*ps[jj+1][0]
        VV=yy*2**(ii+1)*zs[ii+1]-xx*2**(jj+1)*zs[jj+1]
        N=8*(z.bit_length()+U)+64
        center=F(-2**N*AA,VV)
        kk=center.numerator//center.denominator
        pp=min((p for p in range(kk-3,kk+4) if p%2),key=lambda p:abs(p-center))
        es,inds,vals=lp(z,ps,T,U,(0,pp,-2**N),'end')
        cc,_,_=lp(z,ps,T,U,(0,pp,-2**N),'col')
        cert=F(2**N,es)
        need(cert<=relax and cert/relax>F(99999999,100000000),"full endpoint repair approaches its exact relaxation")
        den=lcm(*(v.denominator for v in vals))
        cs=[int(den*v) for v in vals]
        f0=[sum(c*ps[t][h] for c,t in zip(cs,inds)) for h in range(2)]
        f1=[sum(c*ps[t+1][h] for c,t in zip(cs,inds)) for h in range(2)]
        need(f0[0]*z+f0[1]==0 and f1==[den*pp,den*(-2**N-z*pp)],"repaired row identity")
        need(gcd(*f1)==den,"repaired complete content")
        loc=primitive_local(z,zs,ps,T,pp,-2**N-z*pp)
        hp=gcd(2**T*pp,ps[T][0]*(-2**N-z*pp)-pp*ps[T][1])
        exact_local=(sum(c*2**T*ps[t+1][0] for c,t in zip(cs,inds))//(den*hp),
                     sum(c*(ps[T][0]*ps[t+1][1]-ps[T][1]*ps[t+1][0])
                         for c,t in zip(cs,inds))//(den*hp))
        need(loc==exact_local,"full coefficient-row to primitive-local translation")
        local_upper=F(sum(abs(c)*max(2**T*ps[t+1][0],
                     abs(ps[T][0]*ps[t+1][1]-ps[T][1]*ps[t+1][0]))
                     for c,t in zip(cs,inds)),den*hp)
        need(max(map(abs,loc))<=local_upper,"translated row price retains both contents")
        row['endpoint_repair']=dict(first_rank3=first_rank3,relaxed=relax,
            pair=(ii,jj),charged_endpoint=endpoint,N=N,p=pp,certificate=cert,
            ratio=cert/relax,scalar=den,odd_scalar=bool(den%2),row_content=gcd(*cs),
            support=inds,coefficients=cs,primitive_output=(pp,-2**N-z*pp),
            primitive_local=loc,local_price=max(map(abs,loc)),local_content=hp,
            translated_row_upper=local_upper)
        out.append(row)
    return out


def best_local_box(z, zs, ps, t, B, epsilon=F(1)):
    good = []
    for al in range(1,B+1):
        for be in range(-B,B+1):
            if gcd(al,be) != 1:
                continue
            y = zs[t]
            s = al*y+be
            if not s:
                continue
            # Fast exact quality, delaying expensive normalizations until eligible.
            a,e = ps[t]
            vtwo = (abs(s)&-abs(s)).bit_length()-1
            three = 1
            sr = abs(s)
            while sr%3 == 0 and three < a:
                sr//=3
                three*=3
            h = abs(al*a)+abs(al*e+2**t*be)
            if 2**(t+vtwo)*three*epsilon.denominator < epsilon.numerator*h:
                continue
            r = local_quality(z,zs,ps,t,al,be)
            need(r['Q'] >= epsilon, "box filter")
            r['price'] = max(al,abs(be))
            good.append(r)
    good.sort(key=lambda r:(r['price'], -r['Q'], r['local']))
    first = good[:1]
    if good:
        second = next((r for r in good[1:] if r['A']*good[0]['B'] != r['B']*good[0]['A']),None)
        if second:
            first.append(second)
    return dict(t=t,y=zs[t],box=B,good_count=len(good),best=first)


def core_and_renewal_tests():
    z = 4194304
    steps = steps_to_cycle(z)
    zs,ps = trajectory(z,steps+1)
    pd = pd_flags(zs)
    out = dict(witnesses=[],scan=[])
    for al, be in [(13,-24),(101,-120)]:
        r = local_quality(z,zs,ps,45,al,be)
        need(r['Q'] > 1, "shifted paired good direction")
        need(r['core'] > 1, "nontrivial residual core omitted by smooth-only test")
        r['shifted_cut'] = zs[45]
        out['witnesses'].append(r)
    cuts = [t for t in range(22,min(80,steps)) if pd[t] and 1<=vp(zs[t],2)<=3]
    for t in cuts:
        out['scan'].append(best_local_box(z,zs,ps,t,160))
    # General H2 interface and the actual binary source, without changing originals.
    panel = []
    binary = 695043993217074413482397858526745180
    for z in [77672,837800,63728128,binary]:
        steps = steps_to_cycle(z)
        zs,ps = trajectory(z,steps+1)
        pd = pd_flags(zs)
        start = 126 if z == binary else max(0,z.bit_length()-2)
        cuts = [t for t in range(start,min(steps-20,start+40)) if pd[t] and 1<=vp(zs[t],2)<=3][:10]
        for t in cuts:
            r=best_local_box(z,zs,ps,t,64)
            r['z']=z
            panel.append(r)
    out['panel']=panel
    return out


def native_embedding_control():
    z=4194304
    zs,ps=trajectory(z,50)
    e=vp(z,2)
    q=z//2**e
    b=3**e
    K=vp(b*q-1,2)
    N=e+K
    need(K>=2,"declared native fixture")
    w=zs[N]
    m=b
    conductor=4*w-3
    R0=2*w-1-2*m
    d0=gcd(conductor,R0)
    ell=conductor//d0
    lam=m*ell
    rho=R0//d0
    cc=(ell-rho)//2
    rr=[0]*(N+1)
    ss=[0]*(N+1)
    for j,val in [(e,2*rho*(2*w-1)+2*cc),(e+1,-rho*(2*w-1)-cc),
                  (N-1,-2*rho*(w-1)-2*cc),(N,cc)]:
        rr[j]+=val
    ss[0]=1-b*q
    ss[e]=-2*b*q*q
    ss[e+1]=q*(2*b*q-1)
    D=3-4*b*q
    sigma=lam*abs(D)
    out=[]
    for al,be in [(1,0),(1,-6)]:
        r=local_quality(z,zs,ps,45,al,be)
        A,B=r['A'],r['B']
        val=A*z+B
        nu=vp(val,2)
        core=val//2**nu
        need(nu>=N and core>0,"later native target clock")
        p=-A
        kr=-abs(D)*core*2**(nu-N)
        ls=lam*(1 if D>0 else -1)*(p+core*2**(nu-N))
        cs=[kr*x+ls*y for x,y in zip(rr,ss)]
        f0=tuple(sum(c*ps[j][h] for j,c in enumerate(cs)) for h in range(2))
        f1=tuple(sum(c*ps[j+1][h] for j,c in enumerate(cs)) for h in range(2))
        need(f0[0]*z+f0[1]==0 and sum(cs)%2,"embedded first root")
        need(f1==(-sigma*A,-sigma*B) and gcd(*f1)==sigma,"embedded full original output")
        rowg=gcd(*cs)
        end=max(j for j,c in enumerate(cs) if c)
        certificate=F(2**nu*sigma,Kc(ps,end)*sum(map(abs,cs)))
        need(certificate<=r['Q']<=z,"paid embedding certificate")
        out.append(dict(original=(A,B),local=(al,be),local_cut=45,local_price=max(al,abs(be)),
                        Q=r['Q'],nu=nu,odd_value_core=core,native_anchor=0,native_return=N,
                        coefficients=cs,complete_scalar=sigma,row_content=rowg,
                        actual_endpoint=end,endpoint_cost=Kc(ps,end),certificate=certificate))
    return out


def tail_tests():
    out=[]
    for K in [3,7,15,31,63]:
        z=2*(2**K+1)//3
        zs,ps=trajectory(z,K+8)
        need(zs[K+1] == 2, "long C block returns to cycle")
        pd=pd_flags(zs)
        need(pd[0] and vp(z,2)==1, "full-pd long tail")
        tail=sum((F(2**s,ps[s][0]) for s in range(K+1) if zs[s]%2),F(0))
        need(tail == F(2*(2**K-1),3), "long initial tail")
        out.append(dict(K=K,z=z,partial_tail=tail,full_pd=True))
    # Two-prefix leading cancellation: valuation is first intervening C clock.
    tests=0
    for z in [28,61356,837800]:
        zs,ps=trajectory(z,45)
        for i,j in combinations(range(1,45),2):
            deposits=[s for s in range(i,j) if zs[s]%2]
            if not deposits:
                continue
            a,e=ps[i]
            b,f=ps[j]
            raw=b*e-a*f
            need(raw<0 and vp(raw,2)==deposits[0], "first-deposit valuation")
            need(raw//abs(raw)==-1, "primitive constant direction")
            tests+=1
    shields=[]
    for K in [3,7,15,31,63]:
        e=2*K
        H=3*e+6
        word='E'*e+'C'*K+'E'+'C'*H
        a,off=1,0
        for t,ch in enumerate(word):
            if ch=='E':
                a,off=3*a,3*off
            else:
                off+=2**t
        L=len(word)
        z=(-off*pow(a,-1,2**L))%(2**L)
        need(z>=2,"positive literal cylinder")
        zs,ps=trajectory(z,L)
        need(''.join('E' if y%2==0 else 'C' for y in zs[:-1])==word,"shield parity word")
        T=e-1
        N=e+K+1
        need(all(y>=z for y in zs[:N+1]),"unchanged source floor throughout tested return")
        need(zs[-1]<3**(e+2),"source-paid terminal tail bound")
        need(5*(e+2)-2*(L-T)<=0,"entire unobserved future pd charge")
        need(all(3*vp(zs[T+j],2)-2*j<=3 for j in range(L-T)),"all observed pd inequalities")
        tail=sum((F(2**(s-T)*ps[T][0],ps[s][0]) for s in range(T,N) if zs[s]%2),F(0))
        need(tail==F(2*(2**K-1),3),"shielded long tail")
        shields.append(dict(K=K,e=e,padding=H,z=z,T=T,first_return=e+K,tested_end=N,
                            horizon=L,terminal=zs[-1],partial_tail=tail,full_pd_depth=1))
    return dict(long_tails=out,shielded_source_floor=shields,leading_cancellation_checks=tests)
