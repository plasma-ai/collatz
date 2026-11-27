"""All-odd-scalar primitive prices on the complete long-C canonical kernel.

Exact author checks. The finite sources are controls, never claimed divergent.
The ellipse bound covers every canonical lift, not a scalar search cutoff.
"""
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve()
while not (ROOT / 'pyproject.toml').is_file():
    ROOT = ROOT.parent
UTIL = ROOT / 'wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/evidence/util'
sys.path.insert(0, str(UTIL))
from paid_lifts import long_lift, xgcd, combine
from span_controls import need, history, v2, quality


def add(u, v, k=1):
    return tuple(x + k*y for x, y in zip(u, v))


def dot(u, v):
    return sum(x*y for x, y in zip(u, v))


def nearest(x):
    return (2*x.numerator+x.denominator)//(2*x.denominator)


def data(H, T):
    y, a, _ = H[T]
    need(y % 2 == 0, 'scalar_prices: invariant at source line 35')
    e = v2(y)
    q, h = y//2**e, 3**(e-1)
    k = v2(H[T+e][0]-1)
    need(k >= 2, 'scalar_prices: invariant at source line 39')
    b, S = 2**k, e+k
    w = H[T+S][0]
    c = gcd(4*h*q-1, b-1)
    theta = q*pow(2*b, -1, c) % c if c > 1 else 0
    ue = [0]*e
    if e == 1:
        ue[0] = 1
    else:
        gg, aa, bb = xgcd(2**(e-1), 3**(e-1))
        need(gg == 1, 'scalar_prices: invariant at source line 49')
        ue[0], ue[-1] = aa, bb
    lam = sum(2**(e-t)*abs(ue[t]) for t in range(e))
    return dict(y=y, a=a, e=e, q=q, h=h, k=k, b=b, S=S, w=w,
                c=c, theta=theta, ue=ue, lam=lam, L=T+S+1, m=3*a)


def scalar(d, p, n):
    aa = gcd(d['m'], p)
    mm, pp = d['m']//aa, p//aa
    return mm*d['c']//gcd(d['c'], mm*n-d['theta']*pp)


def kernel_basis(a, b, c):
    if a == b == 0:
        need(c == 0, 'No odd final coefficient in this plane')
        raise AssertionError('Rank zero plane is impossible for nonzero direction')
    gg, uu, vv = xgcd(a, b)
    if gg < 0:
        gg, uu, vv = -gg, -uu, -vv
    g0 = gcd(gg, c)
    u = (b//gg, -a//gg, 0)
    v = (-c//g0*uu, -c//g0*vv, gg//g0)
    need(dot((a,b,c),u) == dot((a,b,c),v) == 0, 'scalar_prices: invariant at source line 72')
    need(v[2] % 2 == 1, 'scalar_prices: invariant at source line 73')
    return u,v


def minimum(H, T, p, n):
    """Primitive f=(p,2^L*n-z*p), p odd, gcd(p,n)=1, n!=0."""
    need(p % 2 and n and gcd(p, n) == 1, 'scalar_prices: invariant at source line 79')
    d = data(H,T)
    q,h,b,w,m = (d[k] for k in ('q','h','b','w','m'))
    row = (p*q-2*b*m*n, p*(1-w)-2*h*m*n, p*(w//2)-3*h*m*n)
    u,v = kernel_basis(*row)

    def costcoords(xvd):
        x,vv,dd = xvd
        hh = 2*q*x+2*(w-1)*vv+w*dd
        return (d['lam']*b*x, 4*(vv+hh), 2*(vv+2*hh), dd)

    def norm(xvd):
        return sum(abs(x) for x in costcoords(xvd))

    # Exact two-dimensional Gauss reduction in the paid Euclidean embedding.
    while True:
        cu,cv = costcoords(u),costcoords(v)
        if dot(cu,cu) > dot(cv,cv):
            u,v = v,u
            continue
        kk = nearest(F(dot(cu,cv),dot(cu,cu)))
        if kk == 0:
            break
        v = add(v,u,-kk)
    seeds = [u,v,add(u,v),add(u,v,-1)]
    best = min((x for x in seeds if x[2]%2), key=norm)
    bound = norm(best)
    cu,cv = costcoords(u),costcoords(v)
    g11,g12,g22 = dot(cu,cu),dot(cu,cv),dot(cv,cv)
    det = g11*g22-g12*g12
    jmax = isqrt(bound*bound*g11//det)
    need(jmax <= 2, 'Four-coordinate l1 cost and Gauss bound')
    for j in range(-jmax,jmax+1):
        if u[2]%2:
            residue,step = (1-v[2]*j)%2,2
        elif v[2]*j%2:
            residue,step = 0,1
        else:
            continue
        candidates={residue}
        for aa,bb in zip(cu,cv):
            if aa:
                root=(F(-bb*j,aa)-residue)/step
                kk=root.numerator//root.denominator
                candidates.update((residue+step*kk,residue+step*(kk+1)))
        for kk in candidates:
            xx=tuple(kk*uu+j*vv for uu,vv in zip(u,v))
            need(xx[2]%2, 'scalar_prices: invariant at source line 126')
            if norm(xx)<norm(best):
                best=xx
    x,vv,dd=best
    K=2*b*x+2*h*vv+3*h*dd
    E=q*x+(1-w)*vv+(w//2)*dd
    need(m*K%p == 0, 'scalar_prices: invariant at source line 132')
    s=m*K//p
    if s<0:
        best=tuple(-xx for xx in best)
        x,vv,dd=best
        K,E,s=-K,-E,-s
    need(E==s*n and s%2 and K%2 and E!=0, 'scalar_prices: invariant at source line 138')
    hh=2*q*x+2*(w-1)*vv+w*dd
    coeff=[0]*(d['S']+1)
    for i,ui in enumerate(d['ue']):
        coeff[i]=x*ui
    coeff[-3:]=[vv+hh,-vv-2*hh,dd]
    need(sum(coeff[i]*H[T+i][0] for i in range(len(coeff)))==0, 'scalar_prices: invariant at source line 144')
    need(sum(coeff[i]*H[T+i+1][0] for i in range(len(coeff)))==E, 'scalar_prices: invariant at source line 145')
    output=combine(H,T,d['S'],coeff,1)
    primitive=(p,2**d['L']*n-H[0][0]*p)
    need(output==tuple(s*f for f in primitive), 'scalar_prices: invariant at source line 148')
    need(gcd(*output)==s, 'scalar_prices: invariant at source line 149')
    need(sum(abs(vv)*2**(d['S']-i) for i,vv in enumerate(coeff))==norm(best), 'scalar_prices: invariant at source line 150')
    need(3**(d['e']+1)*norm(best)>=2*d['w'], 'All-preimage exit-height floor')
    s0=scalar(d,p,n)
    need(s%s0==0 and (s//s0)%2, 'scalar_prices: invariant at source line 153')
    aL,bL=H[d['L']][1:]
    CL=F(bL,aL)
    deposit_span=max(abs(H[t][1]*CL-H[t][2]) for t in range(T+1,d['L']+1))
    dual_lower=max(F(s*abs(p),aL),F(s*abs(CL*p-primitive[1]),deposit_span))
    need(norm(best)>=dual_lower, 'Paid dual-tail lower bound')
    one=long_lift(H,T,s0*p//m,s0*n)
    # Separate affine-line routine must agree at the selected scalar.
    chosen=long_lift(H,T,s*p//m,s*n)
    need(chosen['price']==norm(best)<=one['price'], 'scalar_prices: invariant at source line 162')
    for j in range(1,16,2):
        check=long_lift(H,T,s0*j*p//m,s0*j*n)
        need(norm(best)<=check['price'], 'scalar_prices: invariant at source line 165')
    return dict(z=H[0][0],T=T,y=d['y'],e=d['e'],k=d['k'],L=d['L'],
                p=p,n=n,primitive=primitive,s0=s0,scalar=s,scalar_multiple=s//s0,
                price=norm(best),least_scalar_price=one['price'],
                original_coefficients=coeff,j_bound=jmax,
                quality=quality(H[0][0],output),c=d['c'],theta=d['theta'],m=m,
                paid_dual_lower=dual_lower)


def main():
    cases=[]
    near=[]
    for z in (6,14,28,46,62,94,704,4092):
        H=history(z,160)
        anchors=[]
        for T in range(32):
            y=H[T][0]
            if y%2==0 and v2(H[T+v2(y)][0]-1)>=2:
                anchors.append(T)
        for T in anchors[:4]:
            for p in (1,3,5,9,11,17,27,43,65,101):
                for n in (1,2,4,8,16):
                    cases.append(minimum(H,T,p,n))
            D=data(H,T)
            for extra in range(13):
                N=D['L']+extra
                pp=(2**N//z)|1
                for p in (pp-2,pp,pp+2):
                    if p>0:
                        rr=minimum(H,T,p,2**extra)
                        if rr['quality']['Q']>=F(9*z,10):
                            near.append(rr)
    improvements=[r for r in cases if r['price']<r['least_scalar_price']]
    out=dict(count=len(cases),improvements=len(improvements),
             max_scalar_multiple=max(r['scalar_multiple'] for r in cases),
             max_j_bound=max(r['j_bound'] for r in cases),
             best_improvements=sorted(improvements,key=lambda r:F(r['least_scalar_price'],r['price']),reverse=True)[:12],
             near_ceiling_count=len(near),
             near_ceiling_improvements=sum(r['price']<r['least_scalar_price'] for r in near),
             near_ceiling_best=sorted(near,key=lambda r:F(r['least_scalar_price'],r['price']),reverse=True)[:8],
             near_ceiling_exact_ecce_best=sorted((r for r in near if r['e']==1 and r['k']==2),key=lambda r:F(r['least_scalar_price'],r['price']),reverse=True)[:4],
             near_cases=near,
             cases=cases)
    Path(sys.argv[1]).write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ('cases','near_cases')},indent=2,default=str))


if __name__=='__main__':
    main()
