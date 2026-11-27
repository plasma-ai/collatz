"""Reconstruct full banks and verify held rational and integer certificates.

Integer minimum claims are checked by asking for a strictly cheaper lift
in every content stratum below the proved dual cutoff. Unknown is failure.
"""
import json
from pathlib import Path
from fractions import Fraction as F
from math import gcd,lcm,ceil,floor,isqrt
import z3
from flint import fmpz_mat
from .checks import require as need
from .words import valuation as v2
from .orbit_phase import history

def kernel(rows):
    mt = fmpz_mat(list(map(list, zip(*rows))))
    h, u = mt.hnf(transform=True)
    need(h == u * mt and abs(int(u.det())) == 1, 'full integer kernel')
    return [[int(u[i, j]) for j in range(mt.nrows())] for i in range(mt.nrows()) if all((h[i, j] == 0 for j in range(mt.ncols())))]
def setup(n, T, S, a=3, b=1):
    xs, cyc = history(n, a, b, 1000)
    if cyc is not None and T + S + 2 >= len(xs):
        xs = xs[:cyc] + xs[cyc:] * 1000
    zs = [(a - 2) * x + b for x in xs]
    A, B = (1, 0)
    prefix = [(A, B)]
    for t, x in enumerate(xs[:T + S + 2]):
        bit = x % 2
        A *= a ** bit
        B = a ** bit * B + b * (1 - bit) * 2 ** t
        prefix.append((A, B))
    rho = [2 ** (S - j) for j in range(S + 1)]
    R = [zs[T:T + S + 1], zs[T + 1:T + S + 2]]
    Phi = [[(a - 2) * rho[j] * prefix[T + 2 + j][0] for j in range(S + 1)], [rho[j] * (b * prefix[T + 2 + j][0] + prefix[T + 2 + j][1]) for j in range(S + 1)]]
    K = kernel(R)
    images = [[sum((q[j] * row[j] for j in range(S + 1))) for row in Phi] for q in K]
    hh = fmpz_mat(images).hnf()
    nonzero = [[int(hh[i, j]) for j in range(2)] for i in range(hh.nrows()) if any((hh[i, j] for j in range(2)))]
    if len(nonzero) != 2:
        return None
    if nonzero[0][0] % 2 == 0:
        return None
    M = v2(nonzero[1][1])
    q = 2 ** M
    aa = max(1, q // n)
    if aa % 2 == 0:
        aa -= 1
    bb = q * ((n * aa + q - 1) // q) - n * aa
    need(aa % 2 and bb >= 0 and (gcd(aa, bb) == 1), 'primitive target')
    need((aa * n + bb) % q == 0, 'original source target congruence')
    residue = -nonzero[0][1] * pow(nonzero[0][0], -1, q) % q
    need(residue == n % q, 'same original source phase, not a generic lattice')
    return dict(n=n, T=T, S=S, a=a, b=b, R=R, Phi=Phi, rho=rho, target=[aa, bb], M=M, hnf=nonzero, K=K)
def affine(matrix, target):
    mt = fmpz_mat(list(map(list, zip(*matrix))))
    h, u = mt.hnf(transform=True)
    need(h == u * mt and abs(int(u.det())) == 1, 'affine HNF exact unimodularity')
    rem = list(map(F, target))
    cs = []
    null = []
    for i in range(h.nrows()):
        row = [int(h[i, j]) for j in range(h.ncols())]
        pivot = next((j for j, x in enumerate(row) if x), None)
        if pivot is None:
            null.append([int(u[i, j]) for j in range(u.ncols())])
            continue
        c = rem[pivot] / row[pivot]
        if c.denominator != 1:
            return None
        cs.append((i, int(c)))
        rem = [x - c * y for x, y in zip(rem, row)]
    if any(rem):
        return None
    p = [sum((c * int(u[i, j]) for i, c in cs)) for j in range(u.ncols())]
    need(all((sum((x * y for x, y in zip(row, p))) == t for row, t in zip(matrix, target))), 'affine particular solution')
    need(all((all((sum((x * y for x, y in zip(row, k))) == 0 for row in matrix)) for k in null)), 'affine homogeneous basis')
    return (p, null)

def content_progression(d, anchor):
    """The exact allowed odd multiples, retaining an optional q0=1."""
    A, B = d['target']
    S = d['S']
    matrix = [r + [0] for r in d['R']] + [d['Phi'][0] + [-2 * A], d['Phi'][1] + [-2 * B]]
    rhs = [0, 0, A, B]
    if anchor:
        matrix.append([1] + [0] * S + [0])
        rhs.append(1)
    ans = affine(matrix, rhs)
    if ans is None:
        return dict(status='infeasible')
    p, K = ans
    modulus = 2 * gcd(*(k[-1] for k in K))
    base = 2 * p[-1] + 1
    return dict(status='affine_progression', residue=base % modulus if modulus else base, modulus=modulus)

def check_witness(d,w):
    q=w['q'];rho=d['rho'];A,B=d['target'];g=w['odd_content']
    need(len(q)==len(rho) and all(type(x) is int for x in q),'literal integer lift domain')
    need(all(sum(x*y for x,y in zip(r,q))==0 for r in d['R']),'literal value constraints')
    raw=[sum(x*y for x,y in zip(r,q)) for r in d['Phi']]
    need(raw==[g*A,g*B] and gcd(*raw)==g and g%2==1,'full original image content')
    need(sum(wt*abs(x) for wt,x in zip(rho,q))==w['price'],'entire original coefficient price')
    need(not w['anchor'] or q[0]==1,'literal first coefficient')
    need(q[-1]%2==1,'genuine odd-leading class')

def price_ball_contains(p, K, rho, price):
    """Exact complete enumeration when weighted l1 is strictly below price.

    The l1 ball is contained in the l2 ball of radius price-1. Rational
    Gram--Schmidt splits its squared norm into perpendicular components.
    At each coordinate, integer square roots give the complete possible
    interval; the leaves are checked in the original l1 norm.
    """
    stars, norms, mus = [], [], []
    for k in K:
        v = [F(w*x) for w,x in zip(rho,k)]
        row = []
        for st,no in zip(stars,norms):
            c = sum(x*y for x,y in zip(v,st))/no
            row.append(c)
            v = [x-c*y for x,y in zip(v,st)]
        stars.append(v)
        norms.append(sum(x*x for x in v))
        mus.append(row)
    need(all(no>0 for no in norms), 'independent enumeration basis')
    pp = [F(w*x) for w,x in zip(rho,p)]
    centers = [sum(x*y for x,y in zip(pp,st))/no for st,no in zip(stars,norms)]
    perp = sum(x*x for x in pp)-sum(c*c*no for c,no in zip(centers,norms))
    need(perp>=0, 'exact perpendicular squared norm')
    coefficients = [0]*len(K)
    visited = 0

    def search(i, remaining):
        nonlocal visited
        visited += 1
        need(visited<=1000000, 'complete price enumeration within declared node limit')
        if remaining<0:
            return False
        if i<0:
            q = [p[j]+sum(coefficients[k]*K[k][j] for k in range(len(K)))
                 for j in range(len(p))]
            return sum(w*abs(x) for w,x in zip(rho,q))<price
        center = centers[i]+sum(coefficients[j]*mus[j][i]
                                for j in range(i+1,len(K)))
        num,den = center.numerator,center.denominator
        bound = isqrt(floor(remaining/norms[i]*den**2))
        lo,hi = ceil(F(-bound-num,den)),floor(F(bound-num,den))
        for c in range(lo,hi+1):
            coefficients[i] = c
            if search(i-1, remaining-norms[i]*(c+center)**2):
                return True
        return False

    return search(len(K)-1, F((price-1)**2)-perp)

def no_cheaper(d,g,anchor,price,enumerate_ball=False):
    matrix=d['R']+d['Phi'];rhs=[0,0,g*d['target'][0],g*d['target'][1]]
    S=d['S'];rho=d['rho']
    if anchor:matrix=matrix+[[1]+[0]*S];rhs=rhs+[1]
    ans=affine(matrix,rhs)
    if ans is None:return
    p,K=ans
    if K:
        mat=fmpz_mat([[rho[j]*q[j] for j in range(S+1)] for q in K])
        red,U=mat.lll(transform=True)
        need(red==U*mat and abs(int(U.det()))==1,'minimum-check complete basis reduction')
        K=[[sum(int(U[i,j])*K[j][k] for j in range(len(K))) for k in range(S+1)] for i in range(len(K))]
        stars=[];norms=[]
        for k in K:
            v=[F(w*x) for w,x in zip(rho,k)]
            for st,no in zip(stars,norms):
                c=sum(x*y for x,y in zip(v,st))/no;v=[x-c*y for x,y in zip(v,st)]
            stars.append(v);norms.append(sum(x*x for x in v))
        for k,st,no in reversed(list(zip(K,stars,norms))):
            t=round(sum(w*x*y for w,x,y in zip(rho,p,st))/no);p=[x-t*y for x,y in zip(p,k)]
    if enumerate_ball:
        need(not price_ball_contains(p,K,rho,price),
             'complete rational price-ball enumeration excludes a cheaper lift')
        return
    variables=[z3.Int('c'+str(i)) for i in range(len(K))]
    Q=[p[j]+sum(variables[i]*K[i][j] for i in range(len(K))) for j in range(S+1)]
    H=z3.Sum([w*z3.If(q>=0,q,-q) for w,q in zip(rho,Q)])
    solver=z3.Solver();solver.set(timeout=20000);solver.add(H<price)
    result=solver.check()
    need(result==z3.unsat,f"no cheaper lift at n={d['n']}, T={d['T']}, S={S}, g={g}, anchor={anchor}: {result}")

def run():
    data=json.loads((Path(__file__).resolve().parents[1]/'assets/paid_support.json').read_text())
    expected={(27,6,s,3,1) for s in (3,4,5,6,7,8,10,12,16)}
    expected.update({(27,20,6,3,1),(1410123943,40,6,3,1),(7,20,6,5,1),(5,0,6,3,-1)})
    need(len(data['banks'])==13 and
         {tuple(r[k] for k in ('n','T','S','a','b')) for r in data['banks']}==expected,
         'complete distinct thirteen-bank domain')
    # Independent direct coefficient boxes for the two enumeration outcomes.
    for price in range(1,18):
        p=[3,-2,1]; K=[[1,2,0],[0,1,1]]; rho=[4,2,1]
        direct=any(sum(w*abs(p[j]+u*K[0][j]+v*K[1][j]) for j,w in enumerate(rho))<price
                   for u in range(-20,21) for v in range(-20,21))
        # Any affordable point has |v+1|<18 and |4(u+3)|<18,
        # so this box is complete for the stated prices.
        need(price_ball_contains(p,K,rho,price)==direct, 'price enumeration against complete direct box')
    summary=[];minimum_checks=0
    for row in data['banks']:
        d=setup(*[row[k] for k in ('n','T','S','a','b')])
        need(d is not None,'retained rank-two bank exists')
        need(all(d[k]==row[k] for k in ('target','M','hnf')),'reconstructed image lattice and exact phase')
        C=d['R']+d['Phi'];target=[0,0]+d['target'];rho=d['rho'];bound=row['bound']
        primal=[F(0)]*len(rho)
        for j,x in zip(bound['basic_columns'],bound['basic_values']):primal[j]=F(x)
        dual=list(map(F,bound['dual']));lam=F(bound['real_norm'])
        need(all(sum(x*y for x,y in zip(r,primal))==t for r,t in zip(C,target)),'rational primal feasibility')
        need(sum(w*abs(x) for w,x in zip(rho,primal))==lam,'primal exact cost')
        need(all(abs(sum(dual[i]*C[i][j] for i in range(4)))<=rho[j] for j in range(len(rho))),
             'rational dual feasibility')
        need(sum(x*y for x,y in zip(dual,target))==lam and lam>0,'matching positive dual objective')
        h=d['hnf'];A,B=d['target'];ca=F(A,h[0][0]);cb=(B-ca*h[0][1])/h[1][1]
        g0=lcm(ca.denominator,cb.denominator)
        need(g0==bound['least_odd_multiple'] and ceil(g0*lam)==bound['integer_price_lower'],
             'least image multiple and dual price lower bound')
        for anchor,key in ((False,'free'),(True,'anchored')):
            need(content_progression(d,anchor)==row[key+'_progression'],'complete anchor content progression')
        for w in row['witnesses']:check_witness(d,w)
        for bound_case in row.get('fixed_bounds',[]):
            no_cheaper(d,bound_case['g'],bound_case['anchor'],bound_case['exclusive_price'],enumerate_ball=True)
        for minimum in row['minima']:
            anchor=minimum['anchor'];price=minimum['price']
            need(any(w['price']==price and (not anchor or w['anchor']) for w in row['witnesses']),
                 'minimum has a held exact witness')
            prog=row['anchored_progression' if anchor else 'free_progression']
            limit=floor(F(price-1,g0)/lam)
            for mult in range(1,limit+1,2):
                g=g0*mult
                if prog['status']=='infeasible':continue
                if prog['modulus'] and (g-prog['residue'])%prog['modulus']:continue
                if not prog['modulus'] and g!=prog['residue']:continue
                no_cheaper(d,g,anchor,price);minimum_checks+=1
        summary.append(dict(n=d['n'],T=d['T'],S=d['S'],minima=row['minima']))
    for w in data['support_witnesses']:
        d=setup(*[w[k] for k in ('n','T','S','a','b')]);q=w['q']
        need(all(sum(x*y for x,y in zip(r,q))==0 for r in d['R']),'support witness roots')
        raw=[sum(x*y for x,y in zip(r,q)) for r in d['Phi']];g=gcd(*raw)
        need(g==w['content'] and [x//g for x in raw]==w['image'],'support primitive original image')
        need(sum(r*abs(x) for r,x in zip(d['rho'],q))==w['price'],'support witness full price')
        need(v2((raw[0]*w['n']+raw[1])//g)==w['precision'],'support exact precision')
    return dict(banks=summary,integer_minimum_strata=minimum_checks,support_witnesses=2)
