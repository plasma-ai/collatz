"""Source 4: certify non-summable head cost and cancelling curve defect.

Only completed native 3x+1 orbits 4,2,1,2,... and 2,1,2,... occur.
The proof and explicit error budget are in L10301_head_curve_cancellation/_proof.md. No numerical conclusion
about an unbounded orbit is drawn. Single threaded, streamed quadrature.
"""
from fractions import Fraction as Q
import numpy as np


def require(condition, message):
    if not condition:
        raise ValueError(message)


def pi_bound():
    def arctan(q, terms):
        return sum((Q(-1) if k%2 else Q(1))/((2*k+1)*q**(2*k+1))
                   for k in range(terms))
    center=16*arctan(5,36)-4*arctan(239,12)
    error=Q(16,73*5**73)+Q(4,25*239**25)
    require((error<Q(1,10**48)), "exact check at source line 19")
    require((Q(3)<center-error<center+error<Q(22,7)), "exact check at source line 20")
    return float(center)


def roots(M):
    pi=pi_bound()
    j=np.arange(M,dtype=np.float64)+0.5
    quadrant=np.floor(4*j/M+0.5).astype(np.int64)
    t=(2*pi/M)*(j-quadrant*(M//4))
    # Alternating power series on [-pi/4,pi/4], next terms < 1e-36.
    sin=t.copy()
    term=t.copy()
    for k in range(1,17):
        term=term*(-t*t)/((2*k)*(2*k+1))
        sin+=term
    cos=np.ones(M)
    term=np.ones(M)
    for k in range(1,17):
        term=term*(-t*t)/((2*k-1)*(2*k))
        cos+=term
    z=cos+1j*sin
    return z*np.array([1,1j,-1,-1j])[quadrant%4]


def log_series(x):
    # frexp is exact; mantissa in [1,2), atanh argument in [0,1/3).
    m,e=np.frexp(x)
    m=m*2
    e=e-1
    v=(m-1)/(m+1)
    term=v.copy()
    out=term.copy()
    for k in range(1,25):
        term=term*v*v
        out+=term/(2*k+1)
    log2=2*sum(Q(1,(2*k+1)*3**(2*k+1)) for k in range(40))
    return 2*out+e*float(log2)


def norm2(z):
    return z.real*z.real + z.imag*z.imag


def values(s,u,n,residue):
    u2=u*u
    C=u2+s*u
    D=1+s
    A0=1-s*s
    if n==4:
        K=1
        r=(residue-1)%2
        AF=A0*u2*u2+s*C
        BF=s*(C-A0*u2) if r else s*C
    else:
        K=0
        r=residue%2
        AF=C
        BF=C-A0*u2 if r else C
    AD=D
    BD=(1 if K+r==0 else s if K+r==1 else s*s)*D
    d=norm2(A0)
    an=norm2(AF)+norm2(AD)
    bn=norm2(BF)+norm2(BD)
    aa=d+an+bn
    # Stable nonnegative identity for aa^2-4|AF conj(BF)+AD conj(BD)|^2.
    disc=d*d+2*d*(an+bn)+(an-bn)**2+4*norm2(AF*BD-AD*BF)
    return log_series((aa+np.sqrt(disc))/2)


def collect():
    M=4096
    rt=roots(M)
    keep=[j for j in range(M) if 2<=j%(M//2)<M//2-2]
    require((M-len(keep)==8), "exact check at source line 89")
    totals={}
    for n in (4,2):
        for r in (0,1):
            accum=0.
            for j in keep:
                accum+=float(values(rt[j],rt,n,r).mean())
            totals[f'{n}_{r}']=accum/M
    price=(totals['2_0']+totals['2_1']-totals['4_0']-totals['4_1'])/2
    # Universal bounds cover all four limiting logarithmic integrals.
    # Integrated second derivatives outside arcs: C_s<48000, C_u<67100.
    grid_error=Q(5*(48000+67100),M*M)
    # On omitted arcs, d=4 sin^2(theta), and log d <= f <= log 56.
    arc_error=Q(1,512)*(5+16*Q(7,10)+2)
    arithmetic_error=Q(1,10000)
    per_integral_error=grid_error+arc_error+arithmetic_error
    require((per_integral_error<Q(7,100)), "exact check at source line 105")
    require(Q.from_float(price) + 2*per_integral_error < -Q(1,25),
            "mean curve upper enclosure is below -1/25")
    # The mean curve price is therefore below -0.05, hence below -1/25.
    result=dict(grid=M,kept_s_nodes=len(keep),raw_integrals=totals,
                mean_curve_quadrature=price,
                exact_grid_error=str(grid_error),exact_arc_error=str(arc_error),
                arithmetic_error=str(arithmetic_error),
                per_integral_error=str(per_integral_error),
                certified_mean_curve_upper_bound='-1/25',
                certified_mean_head_lower_bound='1/25')
    return result
