"""Single-source function zero estimate and a specialization countermodel.

The countermodel is not a Collatz word. It isolates the missing use of the
actual finite-alphabet source identities. It has the same two clearing primes,
quadratic valuation, positive real coefficients and a positive integer source.
"""

from __future__ import annotations

from source_checks import require

from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
import source_auxiliary as sa
from flint import fmpq_poly as Poly

Q=sa.Q


def v2q(x):
    require(x, 'x')
    return sa.sh.csk.v2i(abs(int(x.p)))-sa.sh.csk.v2i(int(x.q))


def actual_source_power_test():
    dmax,kmax=6,16
    cutoff=dmax*kmax
    f=sa.terms(cutoff+1)
    E=0
    valuations=[]
    for n,value in enumerate(f):
        E+=sa.sh.csk.tm(n)
        a=5*n*n+33*n+E
        require(v2q(value) == a, 'v2q(value) == a')
        valuations.append(a)
    require(all((valuations[n + 1] - 2 * valuations[n] + valuations[n - 1] >= 9 for n in range(1, cutoff))), 'all((valuations[n + 1] - 2 * valuations[n] + valuations[n - 1] >= 9 for n in range(1, cutoff)))')
    f[0]=Q(0)
    T=Poly(f)
    powers=[Poly([1])]
    checks=[]
    for degree in range(1,dmax+1):
        powers.append((powers[-1]*T).truncate(cutoff+1))
        for k in range(1,kmax+1):
            actual=v2q(powers[degree][degree*k])
            expected=degree*valuations[k]
            require(actual == expected, 'actual == expected')
            checks.append([degree,k,actual])
    return dict(degrees=[1,dmax],diagonal_indices=[1,kmax],checks=checks)


def specialization_countermodel(count=16):
    # S_0=2^10-1. Choose each positive odd coefficient so that
    # v2(1+S_n)=10(n+1)^2. The coefficients live in an interval of
    # one full congruence modulus, away from zero, for a real curvature guard.
    s=Q(2**10-1)
    terms=[]
    rows=[]
    for n in range(1,count+1):
        exponent=10*n*n
        gap=10*(2*n+1)
        modulus=1<<(gap+1)
        unit=(1+s)/Q(1<<exponent)
        require(v2q(unit) == 0, 'v2q(unit) == 0')
        residue=int(unit.p)*pow(int(unit.q),-1,modulus)%modulus
        c=((1<<gap)-residue)*pow(3,8*n*n,modulus)%modulus
        require(c % 2 == 1, 'c % 2 == 1')
        c+=modulus
        require(modulus < c < 2 * modulus, 'modulus < c < 2 * modulus')
        f=Q(c*(1<<exponent),3**(8*n*n))
        require(f > 0 and v2q(f) == exponent, 'f > 0 and v2q(f) == exponent')
        s+=f
        require(v2q(1 + s) == 10 * (n + 1) ** 2, 'v2q(1 + s) == 10 * (n + 1) ** 2')
        terms.append(f)
        rows.append(dict(n=n,c=str(c),partial_sum=str(s),demand=10*(n+1)**2))
    q=Q(2**10,3**8)
    require(4 * q * q < Q(1, 4), '4 * q * q < Q(1, 4)')
    for n in range(1,count-1):
        require(terms[n - 1] * terms[n + 1] < 4 * q * q * terms[n] ** 2, 'terms[n - 1] * terms[n + 1] < 4 * q * q * terms[n] ** 2')
        require(4 * terms[n - 1] * terms[n + 1] < terms[n] ** 2, '4 * terms[n - 1] * terms[n + 1] < terms[n] ** 2')
    return dict(initial_coefficient=str(2**10-1),source_integer=1,
                two_adic_sum=-1,real_sum='positive and convergent',
                curvature_upper=str(4*q*q),rows=rows,
                limitation='coefficients are recursively chosen, not the Collatz source coefficients')
