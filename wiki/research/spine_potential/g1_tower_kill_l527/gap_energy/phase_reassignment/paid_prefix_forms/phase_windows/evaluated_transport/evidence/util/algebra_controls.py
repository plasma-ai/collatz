"""Exact scoped tests of the proposed ceilings and entropy repair."""
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys
import importlib.util

HERE = Path(__file__).resolve().parent
from support import OUTPUT, FIXTURES, need
sys.path.insert(0,str(HERE))
import word_forms
import stair_products


def greedy_test(N):
    remaining=(1<<N)-1
    terms=[(1,0,0)]
    while remaining:
        power,b=1,0
        best=(0,0,0)
        while power<=remaining:
            a=(remaining//power).bit_length()-1
            item=(power<<a,a,b)
            if item[0]>best[0]: best=item
            power*=3; b+=1
        terms.append(best); remaining-=best[0]
    need((sum(x[0] for x in terms)==1<<N), 'check: sum((x[0] for x in terms)) == 1 << N')
    # A unit-gap original relation has exactly source and T_0 at valuation 0;
    # all other T_i have strictly increasing valuations. Its native tolls obey
    # (a_(i+1)+b_(i+1))-(a_i+b_i)=1. These are necessary, not sufficient.
    odds=[x for x in terms if x[1]==0]
    source=max(odds,key=lambda x:x[2])
    carries=terms.copy(); carries.remove(source)
    carries.sort(key=lambda x:(x[1],-x[2]))
    duplicate=sum(a[1]==b[1] for a,b in zip(carries,carries[1:]))
    wrong_clock=sum((b[1]+b[2])-(a[1]+a[2])!=1 for a,b in zip(carries,carries[1:]))
    phase_increase=sum(b[2]>=a[2] for a,b in zip(carries,carries[1:]))
    return dict(N=N,terms=len(terms),odd_terms=len(odds),repeated_carry_valuations=duplicate,
                shared_clock_failures=wrong_clock,nondecreasing_ternary_steps=phase_increase,
                source_phase=source[2],max_carry_phase=max(t[2] for t in carries),
                source_covers_phases=all(t[2]<=source[2] for t in carries),
                terms_exact=[list(x) for x in terms] if N==64 else None)


def envelope_test():
    cases=0
    for L in range(1,17):
        for a in (math.ceil(3*L/2),2*L,3*L):
            m=2*a
            E=(m-1)**2//4+3*L*(L+1)//2-L//2
            for p in range(L+1):
                for b in range(L+1):
                    j=p+2*b
                    # The least and greatest exponents of all raw subset monomials
                    # selecting p linear and b even factors, before cancellation.
                    low=a*j+p*(p-1)//2+b*b-j*j//4
                    high=(a+L)*j-p*(p+1)//2-b*b-j*j//4
                    need((0<=low<=high<=E), 'check: 0 <= low <= high <= E')
                    if j<=m-1:
                        need((high+(m-1-j)**2//4<=E), 'check: high + (m - 1 - j) ** 2 // 4 <= E')
                    cases+=1
    return cases


def linear_factor_check():
    # The degree-one exception to multiplicativity is false.
    t=F(2,3)
    tau=lambda A:[x*t**(-(j//2)) for j,x in enumerate(A)]
    L=[F(1),F(-1)]
    need((tau(stair_products.mul(L,L)) != stair_products.mul(L,tau(L))), 'check: tau(stair_products.mul(L, L)) != stair_products.mul(L, tau(L))')
    # Lemma S exactly, including both parities and arbitrary rational coefficients.
    count=0
    for q in (3,5):
        t=F(2,q)
        for degree in range(1,12):
            A=[F((-1)**j*(j*j+2),j+1) for j in range(degree+1)]
            Q=[a*t**(-(j*j//4)) for j,a in enumerate(A)]
            TA=[a*t**(-(j//2)) for j,a in enumerate(A)]
            for s in range(degree,degree+12):
                conv=sum((Q[j]*t**((s-j)**2//4) for j in range(degree+1)),F(0))
                pred=t**(s*s//4)*word_forms.pc.ev(A if s%2==0 else TA,t**(-(s//2)))
                need((conv==pred), 'check: conv == pred')
                count+=1
    return count


def rational_lattice_control(u=7,V=40):
    # Both pairs obey the same fixed positive integer source congruence.
    D=1<<V
    basis=[[1,-u,0,0],[0,0,1,-u],[0,D,0,0],[0,0,0,D]]
    from flint import fmpz_mat
    need((abs(int(fmpz_mat(basis).det()))==D*D), 'check: abs(int(fmpz_mat(basis).det())) == D * D')
    need((all((a*u+b)%D==0 and (c*u+d)%D==0 for a,b,c,d in basis)), 'check: all(((a * u + b) % D == 0 and (c * u + d) % D == 0 for a, b, c, d in basis))')
    # If ||v||_infty < D/(u+1), both divisible forms have absolute value < D,
    # so they are zero. Such vectors lie in a two-dimensional plane.
    return dict(source=u,V=V,basis=basis,covolume=str(D*D),volume_gain=V/2,
                third_minimum_lower_bound=f'2^{V}/({u}+1)',
                third_minimum_gain_upper_bound=math.log2(u+1))


if __name__=='__main__':
    out=dict(envelope_monomials=envelope_test(),lemma_S_cases=linear_factor_check(),
             greedy=[greedy_test(n) for n in (64,128,256,512,1024,2048)],
             rational_lattice_control=rational_lattice_control(),
             Delta_at_7=str(F(9*(7-7),4096)))
    (OUTPUT / 'algebra_controls.json').write_text(json.dumps(out,indent=2)+'\n')
    for row in out['greedy']:
        print(json.dumps({k:v for k,v in row.items() if k!='terms_exact'}),flush=True)
    print('Exact algebra:',out['envelope_monomials'],out['lemma_S_cases'],flush=True)
