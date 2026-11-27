"""Exact finite checks: optimal finite phase bank and selected cut terms.

All powers, inequalities, probabilities and certificates are rational.
Printed logarithms are diagnostics only. No array grows with 2**H.
"""
from fractions import Fraction as Q
from functools import lru_cache
import json
import math


from .records import need


def step(x, a=3, c=1):
    return (a*x+c)//2 if x % 2 else x//2


def orbit(m, H, a=3, c=1):
    xs, os, alive = [m], [0], [True]
    for u in range(H):
        os.append(os[-1] + xs[-1] % 2)
        xs.append(step(xs[-1], a, c))
        alive.append(alive[-1] and a**os[-1] >= 2**(u+1))
    return xs, os, alive


def paid():
    cases = [(27,22), (27,55), (27,100), (31,22), (31,55), (31,100),
             (63728127,100), (63728127,375), (63728127,800),
             (2**22-1,21), (2**55-1,54)]
    for m, H in cases:
        xs, os, live = orbit(m,H)
        U = [u for u in range(0,H+1,4) if live[u]]
        need(len(set(xs[u] for u in U)) == len(U), (m,H,"states repeat"))
        ratios = {u:Q(3**os[u],2**u*(u+1)) for u in U}
        M = max(ratios.values())
        # G(x_u) = log(g[u]); all g>=1. There is no gamma benefit.
        g = {u:M/ratios[u] for u in U}
        D = 1+(m+1).bit_length()
        for u in U:
            y = xs[u]+1
            oddcore = y // (y & -y)
            need(oddcore.bit_length() <= D*(u+1), (m,H,u,"length"))
            need(g[u] >= 1, (m,H,u,"lower bound"))
            if u:
                v=u-4
                need(Q(3**(os[u]-os[v]),16)*g[u]/g[v] == Q(u+1,v+1),
                     (m,H,u,"block equality"))
        K=1
        while len({xs[u] % 2**K for u in U}) < len(U):
            K+=1
        peak=max(U,key=ratios.__getitem__)
        # Saturated nonnegative indicator bank: nu_y has coefficients
        # 1-y0, y0-y1, ..., y_(n-2)-y_(n-1), y_(n-1).
        ys=[Q((peak//4 >= j+1)) for j in range(len(U)-1)]
        if ys:
            weights=[1-ys[0]]+[ys[j-1]-ys[j] for j in range(1,len(ys))]+[ys[-1]]
        else:
            weights=[Q(1)]
        need(sum(weights)==1 and min(weights)>=0, (m,H,"prefix dual"))
        dual_product=Q(1)
        for j,y in enumerate(ys):
            if y:
                dual_product *= ratios[U[j+1]]/ratios[U[j]]
        need(dual_product == M,(m,H,"strong dual equality"))
        print(json.dumps(dict(test="paid",m=m,H=H,states=len(U),K=K,
                              peak=peak,M=str(M),log_M=math.log(M))))
        if (m,H)==(27,55):
            # Disjoint residue indicators have squared normalized L2 norm
            # sum(log(g[u])**2)/2**K. Inflating K keeps the same source value.
            need(M>1,"positive source payment")
            energy_numerator=sum(math.log(v)**2 for v in g.values())
            print(json.dumps(dict(test="energy",source_value=math.log(M),
                                  conductors=[2**(K+j) for j in [0,4,8]],
                                  normalized_L2_squared=[energy_numerator/2**(K+j)
                                                         for j in [0,4,8]],
                                  exact_ratio_when_doubling_conductor="1/2")))
    # The earlier signed inventory is rejected by one exact phase cell.
    need(4*int(1079 % 16 == 15)-3*int(47 % 16 == 15)==-3,"signed inventory")
    print(json.dumps(dict(test="inventory",modulus=16,residue=15,inventory=-3)))


def fair_counter(H,a=3):
    @lru_cache(None)
    def count(u,o):
        if a**o < 2**u:
            return 0
        if u==H:
            return 1
        return count(u+1,o)+count(u+1,o+1)
    return count


def cuts():
    for H in [22,55,65,100]:
        count=fair_counter(H)
        p=Q(count(0,0),2**H)
        mu=Q(0)
        signed=Q(0)
        full_signed=Q(0)
        C=0
        cutrows=[]
        for m in range(17,33):
            xs,os,live=orbit(m,H)
            tau=next((u for u in range(1,H+1) if xs[u]<m),H+1)
            C+=live[H]
            for j in range(4,H):
                if live[j]:
                    delta=Q(count(j+1,os[j]+1)-count(j+1,os[j]),2**(H-j-1))
                    full_signed += Q(2*(xs[j]%2)-1,2)*delta
            if tau<=6:
                continue
            J=(H-6)//4
            q=6+next((j for j in range(1,J+1) if xs[6+j]<=xs[6]),J)
            if tau<=q:
                continue
            incoming=Q(count(q,os[q]),2**(H-q)) if live[q] else Q(0)
            mu+=incoming
            cutrows.append([m,q,str(incoming)])
            total=Q(0)
            for j in range(q,H):
                if live[j]:
                    delta=Q(count(j+1,os[j]+1)-count(j+1,os[j]),2**(H-j-1))
                    total+=Q(2*(xs[j]%2)-1,2)*delta
            need(total==int(live[H])-incoming,(m,H,"per-source cut"))
            signed+=total
        need(full_signed==C-16*p,(H,"full zero mode"))
        need(signed==C-mu,(H,"selected telescope"))
        need(signed==full_signed+16*p-mu,(H,"missing correction"))
        print(json.dumps(dict(test="cuts",H=H,C=C,Np=str(16*p),mu0=str(mu),
                              full_signed=str(full_signed),selected_signed=str(signed),
                              zero_mode_correction=str(16*p-mu),cuts=cutrows)))


def reflection():
    for m, period, odd_count in [(-5,3,2),(-17,11,7)]:
        xs,os,live=orbit(m,period)
        need(xs[-1]==m and os[-1]==odd_count and all(live),
             (m,"exact negative cycle"))
        need(3**odd_count>2**period,(m,"expanding period"))
    # Reflection is a barrier to phase-uniform norm arguments, not to a
    # right-hand side restricted by an independently proved positive domain.
    stopping={}
    for m in range(5,9):
        live=orbit(m,8)[2]
        stopping[m]=next(u for u in range(1,9) if not live[u])
    need(stopping=={5:2,6:1,7:7,8:1},"positive-domain reflection exception")
    print(json.dumps(dict(test="positive_domain",sigma=stopping,
                          discrepancy_upper_bound_for_H_at_least_7=0)))
    for N in [4,16]:
        for H in [22,55,100,800]:
            pos=[m for m in range(N+1,2*N+1) if orbit(m,H)[2][-1]]
            neg=[m for m in range(-2*N,-N) if orbit(m,H)[2][-1]]
            need(len(neg)>=1,(N,H,"negative cycle control"))
            print(json.dumps(dict(test="reflection",N=N,H=H,positive=pos,negative=neg)))
    # 3x-1 four-block loop: same endpoints, positive excess over its clock.
    xs,os,live=orbit(5,36,3,-1)
    need(xs[24]==xs[36]==5 and all(live),"minus cycle")
    need(Q(9,8)**4 > Q(37,25),"minus-cycle obstruction")
    # Strict 5-map negative quarter-moment bound, by fourth powers.
    need(Q(2,5) < Q(4,5)**4 and Q(2) < Q(6,5)**4,"five-map reference")
    print(json.dumps(dict(test="controls",minus_cycle="9^4*25>8^4*37",
                          five_fair_survival_lower_bound="strictly greater than 1/10")))


def run():
    paid()
    cuts()
    reflection()
