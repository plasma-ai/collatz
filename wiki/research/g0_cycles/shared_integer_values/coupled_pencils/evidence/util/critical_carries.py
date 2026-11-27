"""Construct and test actual carry states in a critical cell.

The marks intentionally plant false roots in the neutral and upper anchors.
The whole p-adic certificate is screened modulo p, without huge resultants.
"""
import json
import subprocess
import sys
import time
import tempfile
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from prime_cycle_screen import alias_anchor, polynomial
from algebra import balanced, prefixes, stabilize


def require(b, message):
    if not b:
        raise ValueError(message)


def evaluate(h, T, x, p):
    v = 0
    for i, a in enumerate(h):
        v = (x*v+a*pow(2,T[i],p)) % p
    return v


def fast_stabilize(h, eps, binary):
    data = str(len(h))+'\n'+' '.join(map(str,eps))+'\n'+' '.join(map(str,h))+'\n'
    start = time.monotonic()
    result = subprocess.run([str(binary)], input=data, text=True,
                            capture_output=True, check=True, timeout=180)
    ans = json.loads(result.stdout)
    state, odometer = ans['h'], ans['u']
    n = len(h)
    require(len(state) == len(odometer) == n, 'complete output')
    require(all(0 <= state[i] < 2**eps[i] for i in range(n)), 'stable output')
    require(all(state[i] == h[i]+3*odometer[i]-(2**eps[i])*odometer[(i+1)%n]
                for i in range(n)), 'exact integral odometer and closing row')
    ans['seconds'] = time.monotonic()-start
    return ans


def planted_marks(k, E, p, roots, seed_positions):
    eps = balanced(k,E)
    T = prefixes(eps)
    base = [evaluate([1]*k,T,x,p) for x in roots]
    states = {(0,)*len(roots): ()}
    for i in seed_positions:
        require(i > 0 and eps[i] == 2, 'stable legal literal mark')
        effect = tuple(pow(2,T[i],p)*pow(x,k-1-i,p)%p for x in roots)
        old = list(states.items())
        for residue, chosen in old:
            nxt = tuple((v+c)%p for v,c in zip(residue,effect))
            states.setdefault(nxt, chosen+(i,))
        for residue, chosen in states.items():
            if all((base[j]+residue[j])%p == 0 for j in range(1,len(roots))) and (
                    base[0]+residue[0])%p:
                return chosen
    raise ValueError('specified mark window did not plant the desired roots')


def inspect(k,E,p,marks,binary):
    eps = balanced(k,E)
    T = prefixes(eps)
    r = [int(i in marks) for i in range(k)]
    word = [eps[i]+r[(i+1)%k]-r[i] for i in range(k)]
    f = [1+v for v in r]
    require(min(word) >= 1 and sum(word) == E and r[0] == 0,
            'full positive literal word and normalized phase zero')
    require(gcd(k,E) == 1, 'coprime cell makes the word primitive')
    require(all(a < 2**e for a,e in zip(f,eps)), 'h0 is the literal stable entry')
    D = 2**E-3**k
    # Every rotated balanced prefix obeys 2^prefix >= 3^j/2. Thus
    # x_i >= K*3^(K-1)/(2D), and y_i=x_i/f_i >= that quantity/2.
    lower_num = k*3**(k-1)
    require(lower_num > 4*1200000*D, 'all literal values exceed finite calibration')
    require(D%p == 0, 'p divides the full cyclic denominator')
    values = [evaluate(f,T,x,p) for x in (3,4,5,6)]
    require(values[0] != 0 and values[1] == values[2] == 0,
            'true root is absent and two false roots are planted')
    A0,Ap = alias_anchor(k,p),alias_anchor(k+1,p)
    H0=polynomial(f,T,p)
    result = dict(K=k,E=E,p=p,marks=list(marks),
                  minimum_lower_floor=lower_num//(4*D),
                  entry_residues_at_3_4_5_6=values,
                  entry_alias_degrees=[A0.gcd(H0).degree(),Ap.gcd(H0).degree()])
    states=[f]
    for j in range(1,3):
        ans=fast_stabilize([2*v for v in states[-1]],eps,binary)
        states.append(ans['h'])
        result[f'carry{j}']=dict(sweeps=ans['sweeps'],seconds=ans['seconds'],
                                 largest_odometer=max(ans['u']))
        print('CARRY', j, json.dumps(result[f'carry{j}']), flush=True)
    polynomials=[polynomial(h,T,p) for h in states]
    result['residues_at_3_4_5_6']=[
        [evaluate(h,T,x,p) for x in (3,4,5,6)] for h in states]
    result['member_alias_degrees']=[
        [A0.gcd(P).degree(),Ap.gcd(P).degree()] for P in polynomials]
    upper=Ap
    neutral=A0
    for P in polynomials:
        upper=upper.gcd(P)
        neutral=neutral.gcd(P)
    result['upper_three_state_alias_degree']=upper.degree()
    result['neutral_three_state_alias_degree']=neutral.degree()
    return result


def replay(binary):
    # First validate the exact compiled legal sweep on the same Python sweep.
    for word in ([3,1,1], [2,3,1,1,1,2,2,1,3,2,1,1,1,2,1,2,1]):
        from algebra import normalize
        _,eps,f=normalize(list(word))
        for _ in range(3):
            actual=fast_stabilize(f,eps,binary)
            h,u=stabilize(f,eps)
            require((h,u)==(actual['h'],actual['u']), 'compiled and exact Python legal sweeps agree')
            f=[2*v for v in h]
    k,E,p=47468,75235,7
    eps=balanced(k,E)
    marks=planted_marks(k,E,p,(3,4,5),[i for i in range(1,200) if eps[i]==2])
    print('PLANTED', marks, flush=True)
    result=inspect(k,E,p,marks,binary)
    require(marks == (1,5,6,11), 'retained compact source')
    require(result['residues_at_3_4_5_6'] == [[4,0,0,3],[1,2,0,4],[2,5,4,6]],
            'actual critical carry residues')
    require(result['member_alias_degrees'] == [[3,1],[0,1],[0,0]],
            'all extension-field alias roots')
    require(result['upper_three_state_alias_degree'] ==
            result['neutral_three_state_alias_degree'] == 0, 'coupled critical alias removal')
    return result


def main():
    output = HERE.parent/'output'
    output.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='critical_carry_', dir=output) as directory:
        binary = Path(directory)/'legal_sweep'
        subprocess.run(['c++', '-O3', '-std=c++17', '-Wall', '-Wextra',
                        str(HERE/'legal_sweep.cpp'), '-o', str(binary)],
                       check=True, timeout=60, capture_output=True, text=True)
        return replay(binary)


if __name__=='__main__':
    print(json.dumps(main(), indent=2))
