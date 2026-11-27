"""Exact carry, quadratic, and finite generating-function checks."""
from fractions import Fraction as F

from .common import orbit, sigma_only, cut, p0


from .checks import need


def finite_lift(m, H, a=3, c=1):
    xs, os, Bs, _, _ = orbit(m, H, a, c)
    lam = [F(a**os[u], 2**u) for u in range(H+1)]
    carry = [F(Bs[u], a**os[u]) for u in range(H+1)]
    # A minimal real tail, continued by odd branches forever.
    tail_min = F(1, a-2)
    gamma = m + carry[-1] + tail_min/lam[-1]
    psi = [gamma*lam[u]-xs[u] for u in range(H+1)]
    z = [p-tail_min for p in psi]
    for u in range(H):
        bit = xs[u] & 1
        need(psi[u+1] == ((a*psi[u]-1)/2 if bit else psi[u]/2), (m,H,u,'psi'))
        need(z[u+1] == (a*z[u]/2 if bit else (z[u]-tail_min)/2), (m,H,u,'z'))
    for u in range(H+1):
        dual = tail_min*sum((lam[u]/lam[v] for v in range(u,H) if not xs[v]&1), F(0))
        need(z[u] == dual, (m,H,u,'dual'))
    return xs, lam, gamma, psi


def run(quick=False):
    print('EXACT SHIFTED CARRY WITH TERMINAL psi_H=1/(a-2)')
    for m in (27,31,703,10087,63728127):
        s = sigma_only(m,10000)
        H=s-1
        xs, lam, gamma, psi=finite_lift(m,H)
        ladders=[]
        best=None
        for u in range(H,-1,-1):
            if best is None or lam[u]<best:
                ladders.append(u)
                best=lam[u]
        ladders.reverse()
        near=[u for u in range(H+1) if 1<lam[u]<2]
        bad=[u for u in ladders if psi[u]>=2]
        print({'m':m,'H':H,'gamma_minus_m':float(gamma-m),
               'ladder_count':len(ladders),'ladder_psi_ge_2':len(bad),
               'first_bad': None if not bad else (bad[0],xs[bad[0]],str(psi[bad[0]])),
               'absolute_near_unit_times':len(near),
               'ladder_values':[xs[u] for u in ladders[:8]]})
    for a,m,H in ((3,2**20-1,20),(5,7,100)):
        xs,lam,gamma,psi=finite_lift(m,H,a)
        print({'control_a':a,'m':m,'H':H,'gamma_minus_m':str(gamma-m),
               'psi_min':float(min(psi)),'psi_max':float(max(psi))})

    print('ENERGY AND QUADRATIC TELESCOPE, I_16')
    for H in (22,55,58,100):
        C=0; mass=F(0); energy=F(0); correction=F(0)
        for m in range(17,33):
            xs,os,Bs,tau,sig=orbit(m,H)
            tau=tau if tau is not None else H+1
            sig=sig if sig is not None else H+1
            C+=sig>H
            if tau<=6:
                continue
            q=cut(xs,6,H)
            if tau<=q or sig<=q:
                continue
            M=p0(os[q],q,H-q); Mq=M
            mass+=M
            en=F(0); co=F(0)
            for u in range(q,H):
                if sig<=u:
                    break
                D=p0(os[u]+1,u+1,H-u-1)-p0(os[u],u+1,H-u-1)
                d=(F(1,2) if xs[u]&1 else F(-1,2))*D
                en+=d*d
                co+=(1-2*M)*d
                M+=d
            need(M==int(sig>H),(m,H,'terminal'))
            need(en==Mq*(1-Mq)+co,(m,H,'quadratic'))
            energy+=en; correction+=co
        need((correction < 0) if H == 22 else (correction > 0),
             (H, 'quadratic correction sign'))
        expected = {22: F(5199, 8192), 55: F(3035157975289, 2**46),
                    58: F(42181813873511, 2**50),
                    100: F(9782098292993210131552993, 2**91)}
        need(mass == expected[H], (H, 'selected reference mass'))
        need(C == {22: 2, 55: 2, 58: 1, 100: 0}[H], (H, 'survivor count'))
        if H == 55:
            need(correction == F(1672445723270650983672236123,
                                 2475880078570760549798248448),
                 'L7755 exact quadratic counterexample')
        print({'H':H,'C':C,'mu0':str(mass),'energy_over_mu0':float(energy/mass),
               'signed_quadratic_correction':float(correction)})

    print('FINITE TIGHT EXCURSION COMPOSITION: words 1 and 110')
    # Constant residue census, not a claim of independence along actual paths.
    for word in ('1','110','1110','110110','1110110'):
        P=1;B=0;Q=1;pref=[]
        for bit in word:
            if bit=='1': P*=3;B=3*B+Q
            Q*=2;pref.append(F(P,Q))
        residue=(-B*pow(P,-1,Q))%Q
        tight=1<pref[-1]<=F(3,2) and all(v>pref[-1] for v in pref[:-1])
        print({'word':word,'slope':str(pref[-1]),'B':B,'residue':residue,'tight':tight})

    print('SHARP SURVIVAL GENERATING FUNCTION, finite truncations')
    # All starts at q=0 here, independently of the adaptive q(H) cut.
    for m in (27,31):
        s=sigma_only(m,1000)
        xs,os,_,_,_=orbit(m,s)
        for horizon in ((75,) if quick else (75,150,300)):
            # V_T(s) is the finite expected remaining lifetime. Sum over H first.
            lhs=sum((F(int(s>H))-p0(0,0,H) for H in range(horizon+1)),F(0))
            rhs=F(0)
            for u in range(min(s,horizon)):
                D=sum((p0(os[u]+1,u+1,h-u-1)-p0(os[u],u+1,h-u-1)
                       for h in range(u+1,horizon+1)),F(0))
                rhs+=(F(1,2) if xs[u]&1 else F(-1,2))*D
            need(lhs==rhs,(m,horizon,'generating telescope'))
            print({'m':m,'truncation':horizon,'sum_defect':float(lhs),
                   'fair_mean_partial':float(sum((p0(0,0,H) for H in range(horizon+1)),F(0))),
                   'actual_sigma':s})
