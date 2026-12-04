"""Exact controls, finite exceptions, and a finite-pole repair counterexample."""
from checks import require
from fractions import Fraction
import json
import math
from pathlib import Path

from density import next_density, solve_profile

BASE = Path(__file__).resolve().parents[1] / "output"
BASE.mkdir(exist_ok=True)


def v3(n):
    require(n, 'density_controls.py: n')
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k


def finite_exceptions(H):
    known = {1}
    edges = {}
    max_height = 1
    for start in range(3, H+1, 2):
        path = []
        seen = set()
        n = start
        while n not in known:
            require(n not in seen, 'density_controls.py: n not in seen')
            seen.add(n)
            path.append(n)
            y = 3*n+1
            a = 0
            while y % 2 == 0:
                y //= 2
                a += 1
            edges[n] = [y,a]
            max_height = max(max_height,n,y)
            n = y
        known.update(path)
    return dict(H=H, vertices=len(known), max_ordinary_height=max_height,
                edges={str(n):edges[n] for n in sorted(edges)})


def pole_repair(Q, beta):
    xs = solve_profile(Q)
    x = xs[0]
    poles = (1,5,7,17,25,37,55,41,61,91)  # singularities at their negatives
    J = max(v3(x.numerator+c*x.denominator) for c in poles)+2
    modulus = 3**(len(Q)+J)
    residue = x.numerator*pow(x.denominator,-1,modulus) % modulus
    y = residue if residue%2 else residue+modulus
    while y <= x:
        y += 2*modulus
    R = lambda n: 1+sum(2**v3(n+c) for c in poles)
    path = [y]
    factors = []
    # Backwards around the cyclic phase, starting at coordinate 0.
    for i in [0]+list(range(len(Q)-1,0,-1)):
        q = Q[i]
        n, rem = divmod(q*path[-1]-1,3)
        require(rem==0 and n>0 and n%2, 'density_controls.py: rem==0 and n>0 and n%2')
        a = q.bit_length()-1
        require(2**a==q and 3*n+1==2**a*path[-1], 'density_controls.py: 2**a==q and 3*n+1==2**a*path[-1]')
        factors.append(Fraction(6,3**a))
        path.append(n)
    W = Fraction(1)
    for f in factors:
        W *= f
    require(path[-1]>path[0] and R(path[-1])==R(path[0]), 'density_controls.py: path[-1]>path[0] and R(path[-1])==R(path[0])')
    require(W>beta**len(Q), 'density_controls.py: W>beta**len(Q)')
    bad = [i for i,f in enumerate(factors) if f*R(path[i+1])>beta*R(path[i])]
    require(bad, 'density_controls.py: bad')
    j = bad[0]
    return dict(Q=Q,beta=str(beta), rational_anchor=str(x),
        integer_path=path, pole_values=[R(n) for n in path],
        cycle_weight=str(W), witness_index=j,
        one_edge=dict(target=path[j],predecessor=path[j+1],weight=str(factors[j]),
                      lhs=str(factors[j]*R(path[j+1])),rhs=str(beta*R(path[j]))))


def check_density_formula():
    tests = []
    for m,sgn,depth in ((3,1,3),(3,-1,3),(5,1,2)):
        old,den = [1],1
        for k in range(1,depth+1):
            nums,new_den = next_density(m,sgn,old,den)
            N=len(nums)
            P=(m-1)*len(old)
            for y in range(N):
                if y%m==0:
                    require(nums[y]==0, 'density_controls.py: nums[y]==0')
                    continue
                total=0
                z=y
                for a in range(1,P+1):
                    z=2*z%N
                    if (z-sgn)%m==0:
                        total+=2*3**(P-a)*old[((z-sgn)//m)%len(old)]
                require(nums[y]==total, 'density_controls.py: nums[y]==total')
            # Projective compatibility: the more precise law reduces to the old one.
            for r in range(len(old)):
                require(sum(nums[r+j*len(old)] for j in range(m))*den == old[r]*new_den, 'density_controls.py: sum(nums[r+j*len(old)] for j in range(m))*den == old[r]*new_den')
            tests.append(dict(m=m,sign=sgn,k=k,residues=N))
            old,den=nums,new_den
    return tests


def main():
    # All analytic constant inequalities used below reduce to these integer powers.
    require(2**15849 < 3**10000 and 2**317 > 3**200, 'density_controls.py: 2**15849 < 3**10000 and 2**317 > 3**200')
    require(1001**200*34**317 < 6000**200*11**317, 'density_controls.py: 1001**200*34**317 < 6000**200*11**317')
    require(21**200*3076**317 < 120**200*1025**317, 'density_controls.py: 21**200*3076**317 < 120**200*1025**317')
    # lambda_3 < 20/21, while lambda_5 > 1, with s=log_2 3.
    require(21**200*3**317 < 120**200, 'density_controls.py: 21**200*3**317 < 120**200')
    require(5**15849 > 10**10000, 'density_controls.py: 5**15849 > 10**10000')
    require((2*Fraction(5,7)-1)/3 == Fraction(1,7) and (4*Fraction(1,7)-1)/3 == Fraction(-1,7), "rational inverse branches can leave the positive half-line")
    controls=[]
    for name,Q,m,sign in (
        ('terminal',(4,),3,1),('rational19_5',(8,2,2),3,1),
        ('rational5_7',(8,2),3,1),('plus5_13',(32,2,2),5,1),
        ('plus5_17',(8,2,8),5,1),('minus3_5',(4,2),3,-1),
        ('minus3_17',(16,2,2,2,4,2,2),3,-1),
        ('rational319_13',(4,2,4,2,4),3,1)):
        xs=solve_profile(Q,m,sign)
        require(all(x>0 for x in xs), 'density_controls.py: all(x>0 for x in xs)')
        A=sum(q.bit_length()-1 for q in Q)
        W=Fraction((2*m)**len(Q),3**A)
        controls.append(dict(name=name,Q=Q,values=[str(x) for x in xs],
                             A=A,cycle_density_factor=str(W)))
    # A balanced 306-phase rational control lies wholly above the finite exceptions.
    r,A=306,485
    a=[((j+1)*A)//r-(j*A)//r for j in range(r)]
    Q=tuple(2**j for j in a)
    xs=solve_profile(Q)
    require(all(x>1025 and x.denominator>1 and math.gcd(x.denominator,6)==1 for x in xs), 'density_controls.py: all(x>1025 and x.denominator>1 and math.gcd(x.denominator,6)==1 for x in xs)')
    W=Fraction(6**r,3**A)
    require(W>Fraction(21,20)**r, 'density_controls.py: W>Fraction(21,20)**r')
    large=dict(Q=Q,values=[str(x) for x in xs],min=str(min(xs)),max=str(max(xs)),
               cycle_density_factor=str(W))
    # The artificial threshold-10 return cannot be an allowed dyadic inverse branch.
    require(3*103+1 == 10*31, 'density_controls.py: 3*103+1 == 10*31')
    require(all(2**a != 10 for a in range(1,5)), 'density_controls.py: all(2**a != 10 for a in range(1,5))')
    # With its actual non-dyadic edge restored, the low-height threshold-10
    # control has cycle pressure above beta=1001/1000 as well.
    require((6000**9)**200 > (1001**9)**200 * 20480**317, 'density_controls.py: (6000**9)**200 > (1001**9)**200 * 20480**317')
    result=dict(density_formula=check_density_formula(),controls=controls,
                large_rational=large, finite_exceptions=finite_exceptions(1023),
                finite_pole_counterexamples=[pole_repair((4,2,4,2,4),Fraction(1001,1000)),
                                            pole_repair(Q,Fraction(21,20))],
                threshold10_missing_predecessor=dict(target=31,predecessor=103,required_threshold=10,
                    total_threshold_product=20480,cycle_length=9,
                    cycle_weight='6^9 / 20480^(log_2 3)',exceeds='(1001/1000)^9'))
    (BASE/'density_controls.json').write_text(json.dumps(result,indent=2))
    print('exact constants, probability recurrence, projectivity, and controls passed')
    print('finite exceptions:',{k:v for k,v in result['finite_exceptions'].items() if k!='edges'})
    print('large rational ordinary height:',float(min(xs)),float(max(xs)))
    for t in result['finite_pole_counterexamples']:
        print('finite-pole failure',len(t['Q']),t['one_edge'])


if __name__=='__main__':
    main()
