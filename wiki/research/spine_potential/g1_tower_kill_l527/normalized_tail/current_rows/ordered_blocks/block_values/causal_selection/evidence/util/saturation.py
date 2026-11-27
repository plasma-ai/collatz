"""Future-certified primitive saturation and its causal precision delay."""
from fractions import Fraction as F
from math import gcd, lcm, log2
from itertools import combinations
from fraction_optimizer import minimum, triple_coords
from common import check

def replay(k):
    a, b = 3**k, 2**k
    E = max(3*k,k+14)
    M = 2**E
    R, v, O = b, 0, 0
    marks = {}
    letters = []
    for t in range(E):
        if t in (k, k+3, k+6, k+10):
            marks[t] = (R, O, v)
        odd = R % 2 == 0
        letters.append(int(odd))
        if odd:
            R = 3*R//2
            v *= 3
            O += 1
        else:
            R = (R+1)//2
            v += 2**t
    check(2**E*R == 3**O*b+v, 'entire independently certified prefix')
    rho = -v*pow(3**O, -1, M) % M
    check(rho == b % M, 'precision from actual complete prefix')
    check(letters[:k] == [1]*k, 'initial run')
    check(letters[k:k+14] == [0]*3+[1]*2+[0]+[1]*3+[0]+[1]*4,
          'fixed qualifying pattern')
    check(marks[k+3][0] == (a+7)//8, 'first cut')
    check(marks[k+6][0] == (9*a+95)//64, 'second cut')
    witness_depth = (marks[k+10][0] & -marks[k+10][0]).bit_length()-1
    check(witness_depth >= 4 and 3*witness_depth-2 > 9, 'qualifier at k+6')
    h = [F(1), F(8*b,a), F(64*b,9*a)]
    S = [F(0), F(7*b,a), F(95*b,9*a)]
    y = [b+s for s in S]
    Pi = y[2]
    # Exact original-bank root lift on the cuts 0,k+3,k+6.
    den = 4*a-39*b
    zr = [F(-b*(a+39),den),
          F(a*(9*a+95-64*b),8*den),
          F(-a*(9*a+63-72*b),8*den)]
    check(sum(zr) == 1 and sum(zr[i]*S[i] for i in range(3)) == -b,
          'complete root image')
    check(sum(zr[i]*h[i] for i in range(3)) == 0, 'root in mixed family')
    Nroot = sum(map(abs,zr))
    Kpair = (Pi-b*h[2])/(1+h[2])
    value = Pi-b*h[2]
    z = [-M*h[2]/value, F(0), M/value]
    check(sum(map(abs,z)) == M/Kpair, 'positive-value pair optimizer')
    ureal = sum(z)
    # Nearest odd slope: distance at most one, hence full image gcd one.
    half = (ureal-1)/2
    m = (half+F(1,2)).numerator//(half+F(1,2)).denominator
    u = 2*m+1
    vimage = M-b*u
    zz = [z[i]+(u-ureal)*zr[i] for i in range(3)]
    D = sum(map(abs,zz))
    check(abs(u-ureal) <= 1, 'odd rounding bound')
    check(sum(zz) == u and sum(zz[i]*S[i] for i in range(3)) == vimage,
          'exact complete image')
    check(sum(zz[i]*h[i] for i in range(3)) == 0, 'mixed constraint retained')
    check(gcd(u,vimage) == 1 and b*u+vimage == M, 'primitive nonroot value')
    check((rho*u+vimage) % M == 0, 'full-prefix congruence')
    check(D <= M/Kpair+Nroot, 'primitive rounding cost')
    n = k+2
    P = [zz[0]/2**n, zz[1]/(4*a), zz[2]/(9*a)]
    clearing = lcm(*(p.denominator for p in P))
    check(gcd(clearing*u,clearing*vimage) == clearing, 'complete cleared content')
    excess = Pi/Kpair-1+Pi*Nroot/M
    if k >= 8:
        check(Nroot <= 2*a and Pi <= 2*b, 'root and price bound')
        check(excess <= 33*F(3,4)**k, 'all-order primitive gain ceiling')
    # Repair test: constrain precision to the selected anchor's actual depth.
    causal_E=k+9
    slope=[F(-39*b,den),F(95*a,8*den),F(-63*a,8*den)]
    intercept=[(slope[i]-zr[i])/b for i in range(3)]
    def coords(w):
        return [w[0]*slope[i]+w[1]*intercept[i] for i in range(3)]
    wc,Dc=minimum(b,causal_E,coords)
    causal_ratio=F(2**causal_E)/(Pi*Dc)
    gg=gcd(*wc)
    if k >= 8:
        check(wc in ((512,0),(-512,0)), 'causal exact optimum')
        check(causal_ratio == F(1)/(Pi/b*sum(map(abs,slope))),
              'causal optimum has original primitive slope')
    # Future-selected grouping: compare to its finite qualifying witness,
    # with BOTH precisions causal and every intervening cut retained.
    hs=h+[F(1024*b,243*a)]
    ss=S+[F(3077*b,243*a)]
    witness_E=k+10+witness_depth
    chosen=[]
    fresh=[]
    for idx in combinations(range(4),3):
        cc=triple_coords(hs,ss,idx)
        if cc is not None:
            ww,DD=minimum(b,witness_E,cc)
            chosen.append((DD,idx,ww))
            ww,DD=minimum(b,witness_E,cc,exclude=(1,0))
            fresh.append((DD,idx,ww))
    Dpost,idxpost,wpost=min(chosen)
    post_ratio=F(2**witness_E)/((b+ss[-1])*Dpost)
    gain=post_ratio/causal_ratio
    Dfresh,idxfresh,wfresh=min(fresh)
    fresh_ratio=F(2**witness_E)/((b+ss[-1])*Dfresh)
    fresh_bound=F(3077,243)*F(2)**(witness_E-k)/a
    check(fresh_ratio <= fresh_bound, 'cost of a genuinely changed primitive direction')
    post_gcd=gcd(*wpost)
    return dict(k=k, E=E, cuts=[0,k+3,k+6],
                witness=[k+10,witness_depth], image_gcd=1,
                log2_gain_excess=log2(excess.numerator)-log2(excess.denominator),
                log2_envelope=log2(33)+k*log2(F(3,4)),
                effective_precision=E,
                primitive_ratio_lt_one=Pi*D>M,
                causal_E=causal_E, causal_ratio=float(causal_ratio),
                causal_image=list(wc),
                causal_effective=causal_E-((gg&-gg).bit_length()-1),
                witness_E=witness_E, witness_ratio=float(post_ratio),
                causal_group_gain=float(gain), witness_triple=idxpost,
                witness_primitive=[wpost[0]//post_gcd,wpost[1]//post_gcd],
                witness_effective=witness_E-((post_gcd&-post_gcd).bit_length()-1),
                log2_fresh_ratio=log2(fresh_ratio.numerator)-log2(fresh_ratio.denominator),
                log2_fresh_upper=log2(fresh_bound.numerator)-log2(fresh_bound.denominator))
