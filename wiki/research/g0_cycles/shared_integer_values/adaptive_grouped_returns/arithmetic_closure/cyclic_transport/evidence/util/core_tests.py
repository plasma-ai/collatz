"""joint run-zero divisibility, valuation audit, and mixing algebra.

Run from the repository root under the memory wrapper. All data read by path;
all results are exact. Finite tests do not assert a uniform source theorem.
"""
from collections import Counter
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import json
import sys

from shared import ROOT, OUT
HERE = Path(__file__).resolve().parent
MATCHED = ROOT / 'wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence'
sys.path.insert(0, str(MATCHED))
from util.sources import physical, Table, domain


def require(value, label):
    if not value:
        raise ArithmeticError(label)


def joint_zeros():
    words = json.loads((MATCHED / 'assets/words.json').read_text())
    other = json.loads((MATCHED.parent.parent/'evidence/assets/fixtures.json').read_text())
    words['square_free_179'] = list(map(int, other['anchor_counterexample']))
    answer = {}
    for name in ('run_zeros_39', 'run_zero_813', 'sparse_certificates_179', 'square_free_179'):
        word = words[name]
        t = Table(physical(word))
        require(domain(t.row), 'source domain')
        per = Counter()
        examples = {}
        lengths = set()
        zero_lengths = set()
        start = 0
        # All eligible subintervals in every padding run, either orientation.
        for a in word:
            for i in range(start, start+a):
                for j in range(i+2, start+a+1):
                    L = j-i
                    lengths.add(L)
                    b, c = 3**L-2**(L+1), 3**L-2**(L-1)
                    u, v = t.content(j, i+t.k), t.content(j+t.k, i)
                    if t.match[i] == (F(1, 2), F(-1, 2)):
                        u, v = v, u
                    else:
                        require(t.match[i] == (F(2), F(1)), 'run matching')
                    zero = (u, v) == (b, c)
                    per[(L, 'zero' if zero else 'nonzero')] += 1
                    if zero:
                        zero_lengths.add(L)
                        require(t.row['d'] % (b*c) == 0, 'zero factor divides full D')
                    elif str(L) not in examples:
                        examples[str(L)] = dict(cuts=[i,j], u=str(u), v=str(v), b=b, c=c)
            start += a+4
        J = lcm(*((3**L-2**(L+1))*(3**L-2**(L-1)) for L in lengths)) if lengths else 1
        J0 = lcm(*((3**L-2**(L+1))*(3**L-2**(L-1)) for L in zero_lengths)) if zero_lengths else 1
        # Check cyclic square-freeness of the supplied rational control.
        doubled = word*2
        square_free = all(doubled[i:i+h] != doubled[i+h:i+2*h]
                          for i in range(len(word)) for h in range(1,len(word)//2+1))
        answer[name] = dict(N=len(word), A=sum(word), k=t.k, e=t.row['e'],
                           D_bits=int(t.row['d']).bit_length(),
                           q_bits=int(t.q).bit_length(),
                           physical_min_floor=int(min(t.ns)//t.q),
                           eligible_lengths=sorted(lengths),
                           zero_lengths=sorted(zero_lengths),
                           counts={f'{L}:{kind}':n for (L,kind),n in sorted(per.items())},
                           eligible_joint=str(J), zero_joint=str(J0),
                           eligible_joint_divides_D=t.row['d']%J==0,
                           zero_joint_divides_D=t.row['d']%J0==0,
                           joint_smaller_D=J<t.row['d'],
                           D_mod_joint=str(t.row['d']%J),
                           nonzero_examples=examples, cyclic_square_free=square_free)
        print(name, json.dumps(answer[name]), flush=True)
    return answer


def compose(f,g,mod):
    return f[0]*g[0]%mod, (f[0]*g[1]+f[1])%mod


def power(f,n,mod):
    z=(1,0)
    while n:
        if n&1:
            z=compose(f,z,mod)
        f=compose(f,f,mod)
        n//=2
    return z


def source_mod(mod,r,s,e):
    def p(a):
        inv=pow(2**(a+8),-1,mod)
        return 3**(a+4)*inv%mod, (3**(a+4)+2**(a+1))*inv%mod
    z=(1,0)
    for a in (3,5,4,0):
        z=compose(p(a),z,mod)
    z=compose(power(p(3),s,mod),z,mod)
    z=compose(power(p(0),r,mod),z,mod)
    return pow(2,e,mod)*(1-z[0])%mod, pow(2,e,mod)*z[1]%mod


def exact_valuation(p,which,r,s,e):
    a=1
    while True:
        value=source_mod(p**a,r,s,e)[which]
        if value:
            result=0
            while value%p==0:
                result+=1
                value//=p
            return result
        a*=2
        require(a<=128, 'valuation precision limit')


def prime_audit():
    from sympy import factorint
    es=[]; opp=[]
    for i,a in enumerate((3,5,4,0)):
        es += [1]*a+([3,1,2,1] if i%2==0 else [1,2,1,5])
        opp += [1]*a+([1,2,1,5] if i%2==0 else [3,1,2,1])
    factors={}
    S=T=0
    for j,(u,v) in enumerate(zip(es,opp),1):
        S+=u; T+=v
        for edge,delta in ((2,2**(S+1)-3**j),(4,2**(T-1)-3**j)):
            for p,a in factorint(abs(delta)).items():
                p=int(p)
                if p not in (2,3):
                    factors.setdefault(p,[]).append((j,edge,int(a)))
    result={}
    for name,r,s in (('first',1093595,19163808),('second',2492178,43672133)):
        e=44+8*r+11*s
        rows=[]
        for p,sites in sorted(factors.items()):
            vd=exact_valuation(p,0,r,s,e)
            vc=exact_valuation(p,1,r,s,e)
            rows.append(dict(p=p,vD=vd,vC=vc,sites=sites))
        result[name]=dict(q_primes=[x for x in rows if x['vD']>x['vC']],
                          beyond_prefix_precision=[x for x in rows if any(min(x['vD'],x['vC'])>=a for j,edge,a in x['sites'])],
                          primes_tested=len(rows),all_rows=rows)
        print('prime audit',name,'q-primes',[(x['p'],x['vD'],x['vC']) for x in result[name]['q_primes']],
              'capped ambiguities',[(x['p'],x['vD'],x['vC']) for x in result[name]['beyond_prefix_precision']],flush=True)
    return result


def mixing_regression():
    arcs=[(F(3,2),F(1,2)),(F(3,4),F(1,4)),(F(3,8),F(1,8))]
    X=[F(23,37),F(53,37),F(49,37)]
    r=[F(1,3)]*3
    z=sum(x*w for x,w in zip(X,r))
    weights=r
    affine=(F(1),F(0))
    wrong=(F(1),F(0))
    steps=[]
    for t in range(3):
        p=1/sum(weights[i]/arcs[(i+t)%3][0] for i in range(3))
        new=[weights[i]*p/arcs[(i+t)%3][0] for i in range(3)]
        h=sum(new[i]*arcs[(i+t)%3][1] for i in range(3))
        bad_h=sum(weights[i]*arcs[(i+t)%3][1] for i in range(3)) if t==2 else h
        affine=(p*affine[0],p*affine[1]+h)
        wrong=(p*wrong[0],p*wrong[1]+bad_h)
        steps.append(dict(p=str(p),h=str(h),old_weight_h=str(bad_h)))
        weights=new
    require(weights==r and affine[0]*z+affine[1]==z, 'correct n-path law')
    require(wrong[0]*z+wrong[1]!=z, 'old final constant fails')
    return dict(word=[1,2,3], source_values=list(map(str,X)),z=str(z),steps=steps,
                correct=list(map(str,affine)),wrong=list(map(str,wrong)),
                incorrect_fixed_point=str(wrong[1]/(1-wrong[0])),
                wrong_residual=str(wrong[0]*z+wrong[1]-z))


if __name__=='__main__':
    result=dict(joint_zeros=joint_zeros(),prime_audit=prime_audit(),mixing_regression=mixing_regression())
    (OUT/'core_tests.json').write_text(json.dumps(result,indent=2,default=str))
    print('mixing regression',json.dumps(result['mixing_regression']),flush=True)
