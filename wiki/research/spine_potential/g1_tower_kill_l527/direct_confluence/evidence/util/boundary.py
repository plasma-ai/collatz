"""Exact checks of retained complete-source boundary constructions.

These checks verify witnesses and finite polynomial certificates, never an
infinite H1 supplier. Discovery reductions are not replayed or treated as
optimal. All required inputs are in the owning evidence/assets directory.
"""
from itertools import product
from math import gcd, lcm
from pathlib import Path
import json
import random

from flint import fmpq_mat
from common import (require, v2, source, contacts, contact, image, price, pair,
                    rows, same_lattice, combine, kernel, fmpz_mat, fmpq_poly, fmpq)

ASSETS = Path(__file__).resolve().parent.parent / 'assets'
Z = fmpq_poly([0, 1])
W = fmpq(2, 3)


def data(name):
    return json.loads((ASSETS / name).read_text())


def hnf(rows_):
    H = fmpz_mat(rows_).hnf()
    return [[int(H[i,j]) for j in range(H.ncols())]
            for i in range(H.nrows()) if any(H[i,j] for j in range(H.ncols()))]


def orbit(start, count):
    x, even = start, 0
    c, u, es, odd = [], [], [], []
    for _ in range(count + 1):
        u.append(2**even * (x + 1))
        es.append(even)
        r = 0
        while x % 2 == 0:
            r += 1
            x //= 2
        c.append(2**even * (2**r - 1))
        even += r
        odd.append(x)
        x = (3*x + 1)//2
    require(all(2*u[j+1] == 3*(u[j]+c[j]) for j in range(count)),
            'complete integer orbit recurrence')
    return c, u, es, odd


def orbit_floor(U, start, n, N, orbit_data=None):
    c, u, es, _ = orbit_data or orbit(start, N)
    psi = [sum(int(U[0][i])*u[m-i] for i in range(n+1))
           for m in range(n, N+1)]
    require(image(U,n)[0]*(start+1)+image(U,n)[1] == 2**n*psi[0],
            'complete orbit-value identity')
    require(all(2*psi[j+1] == 3*psi[j] for j in range(N-n)),
            'all contact moments form the exact geometric window')
    if psi[0]:
        require(v2(psi[0]) >= N-n+es[N-n], 'integral contact valuation floor')
        require(sum(abs(int(U[0][i]))*u[n-i] for i in range(n+1))
                >= abs(psi[0]) >= 2**v2(psi[0]), 'weighted integer consumer')


def zero_windows():
    count = 0
    for start in (2,26,62,702,4094,65534,63728126,2**40-2,3**40-1):
        c,u,es,odd = orbit(start,300)
        seen = set()
        cut = 0
        for x in odd:
            if x in seen:
                break
            seen.add(x)
            cut += 1
        for a in range(cut):
            ell = 0
            while a+ell < cut and c[a+ell] == 0:
                ell += 1
            if ell:
                require((odd[a]+1) % 2**ell == 0, 'literal zero-window depth')
                require(2**(6*(ell+es[a]+a))*3**6 <=
                        3**(6*a)*(8*start)**6*(a+1), 'exact sixth-power zero-window bound')
                count += 1
    require(count == 303, 'complete distinct-state zero-window test domain')


def image_counterexample():
    rec = data('contact_image_counterexample.json')
    require((rec['start'],rec['n'],rec['N']) == (62,8,15), 'literal image witness domain')
    F,info = source(62,15)
    require(F == fmpq_poly(rec['source']), 'complete witness source')
    basis = [pair(row,8) for row in rec['basis']]
    for U in basis:
        contact(U,F,8,15)
        orbit_floor(U,62,8,15)
    same_lattice(basis,contacts(F,8,15),8)
    ims = [image(U,8) for U in basis]
    require([list(x) for x in ims] == rec['image'] == [[2,-126],[-47917,-126957]],
            'exact full original image basis')
    determinant = abs(ims[0][0]*ims[1][1]-ims[0][1]*ims[1][0])
    require(determinant == 3*2**21 and gcd(*(63*a+b for a,b in ims)) == 3*2**20,
            'strict image index and maximal common precision')
    require(all((b+63*a-2**20*a) % 2**21 == 0 for a,b in ims),
            'image lies in the stated binary-index lattice')
    require((63-63) % 2**20 == 0 and (63-63-2**20) % 2**21 != 0,
            'root direction belongs to the residue lattice but not the odd saturation')


def two_pulses():
    records = data('two_pulse_witnesses.json')
    require([(r['d'],r['g'],r['N']) for r in records] ==
            [(d,g,N) for d,g in ((10,1),(10,3),(12,1),(12,4),(16,2),(20,1))
             for N in (2*d,2*d+1,2*d+2)], 'complete two-pulse domain')
    for rec in records:
        d,n,N,start = (rec[k] for k in ('d','n','N','start'))
        c,u,es,odd = orbit(start,N)
        F = fmpq_poly(c[:N])
        A,B = c[d],c[2*d]
        require(n == d+1 and A == rec['A'] and B == rec['B'], 'two complete source pulses')
        require(v2(odd[0]+1) == v2(odd[d]+1) == d, 'two exact run depths')
        U0,Ud,V = (fmpq_poly([1]),1+A*Z**d),(Z**d,Z**d),(Z-A*Z**(d+1),Z)
        h = gcd(A,B)
        T = tuple((A//h)*U0[j]-(B//h)*Ud[j] for j in range(2))
        bs = [U0,Ud,V] if N == 2*d else [T,V]
        if N == 2*d+2:
            bs = [combine(t,bs) for t in kernel([[c[2*d+1]*(A//h),B-A*A]],2)]
        same_lattice(bs,contacts(F,n,N),n)
        if N == 2*d+1:
            x,y = [image(U,n) for U in bs]
            require(x[0]*y[1]-x[1]*y[0] == 6*A*(A*A-B)*2**(2*d)//h,
                    'two-pulse complete image determinant')
        support = set()
        costs = []
        for U in bs:
            orbit_floor(U,start,n,N,(c,u,es,odd))
            supp = {i for i in range(n+1) if U[0][i]}
            require(not support & supp, 'disjoint supports certify the weighted minimum')
            support |= supp
            if image(U,n)[0]*(start+1)+image(U,n)[1]:
                costs.append(sum(abs(int(U[0][i]))*u[n-i] for i in supp))
        require(costs and min(costs) == int(rec['weighted_min']), 'global integral nonroot weighted minimum')
        U = fmpq_poly(rec['Q']),fmpq_poly(rec['R'])
        contact(U,F,n,N)
        measured = price(U,n,start+1)
        require(measured['margin'] == rec['margin'] and
                measured['primitive_image'] == rec['primitive'] and
                measured['image_content'] == int(rec['image_content']), 'retained minimum exact original price')


def prefix(start, localstart, a, E, n, N, basis):
    F,_ = source(localstart,N)
    Fall,_ = source(start,a+N)
    P,head = source(start,a)
    require(head['endpoint'] == localstart and head['E'] == E, 'same integer complete prefix endpoint')
    require(Fall == P+2**E*Z**a*F, 'entire source transported through prefix')
    HH = int(3**a*P(W))
    require(3**a*(start+1)+HH == 2**(a+E)*(localstart+1), 'exact original bank identity')
    originals = [(Q,Q*P+2**E*Z**a*R) for Q,R in basis]
    for U,O in zip(basis,originals):
        contact(U,F,n,N)
        contact(O,Fall,a+n,a+N)
        A,B = image(U,n)
        require(image(O,a+n) == (3**a*A,HH*A+2**(a+E)*B), 'full prefix image matrix')
        orbit_floor(U,localstart,n,N)
    return HH, originals


def selected_boundaries():
    cases = data('selected_boundaries.json')
    expected = {'multi':[(10,0),(10,20),(10,40),(16,20),(24,20)],
                'border':[(16,20),(24,20),(32,20)], 'wide':[(10,20),(16,20),(24,20)]}
    for kind,recs in cases.items():
        require([(r['depths'][0],len(r['head'])) for r in recs] == expected[kind],
                'complete selected boundary domain')
        for rec in recs:
            start,localstart = int(rec['start']),int(rec['localstart'])
            a,E,n,N = (rec[k] for k in ('a','E','n','N'))
            x = start
            for bit in rec['head']+rec['localword']:
                require(x % 2 == bit, 'retained original parity word')
                x = (3*x+1)//2 if bit else x//2
            F = fmpq_poly(rec['source_coefficients'])
            if kind == 'wide':
                require(all(sum(bool(F[m-i]) for i in range(n+1)) not in (1,2)
                            for m in range(n,N)), 'no initial one- or two-entry pivots in growing boundaries')
            require(source(localstart,N)[0] == F and
                    source(start,a+N)[0] == fmpq_poly(rec['complete_original_source']),
                    'retained sources regenerated from the original integer')
            bs = [(fmpq_poly(q),fmpq_poly((fmpq_poly(q)*F).coeffs()[:n])) for q in rec['basis_Q']]
            same_lattice(bs,contacts(F,n,N),n)
            HH,originals = prefix(start,localstart,a,E,n,N,bs)
            ims = [image(U,n) for U in bs]
            g0 = gcd(*(x for im in ims for x in im))
            normims = [(A//g0,B//g0) for A,B in ims]
            ih = hnf(normims)
            selection = rec['selection']
            require(g0 == int(selection['common_local_image_content']) and
                    len(ih) == selection['image_rank'], 'normalized complete image')
            delta = gcd(*(A*(localstart+1)+B for A,B in normims))
            nu = [(A*(localstart+1)+B)//delta for A,B in normims]
            _,_,es,_ = orbit(localstart,N)
            floor = a+E+N+es[N-n]
            require(floor == rec['guaranteed_v2'], 'common orbit floor retains full head')
            for item in selection.get('selected',[]):
                ts = item['coefficients']
                r,j,s = (item[k] for k in ('r','j','s'))
                AA = sum(t*im[0] for t,im in zip(ts,normims))
                FF = sum(t*(HH*A+2**(a+E)*B) for t,(A,B) in zip(ts,normims))
                require(FF % 3**(s+r) == 0 and AA % 3**(s+1) == 3**s and
                        sum(t*v for t,v in zip(ts,nu)) % 2**(j+1) == 2**j,
                        'all joint ternary-stratum and binary-value conditions')
                O = combine(ts,originals)
                contact(O,source(start,a+N)[0],a+n,a+N)
                measured = price(O,a+n,start+1)
                require(measured['margin'] == item['margin'] and
                        measured['primitive_image'] == item['primitive_image'] and
                        measured['image_content'] == int(item['image_content']) and
                        measured['pair_content'] == int(item['formal_content']),
                        'selected formal content, complete image content and actual price')
                norm = sum(abs(int(c)) for P in O for c in P)
                height = sum(abs(c) for c in measured['primitive_image']).bit_length()
                require(norm.bit_length() == item['full_pair_norm_bits'] and
                        floor-v2(measured['image_content'])-height == item['guaranteed_margin'],
                        'complete selected norm and guaranteed price kept separate')
                local = combine(ts,bs)
                localg = gcd(*image(local,n))
                extra = measured['image_content']//localg
                require(measured['image_content'] % localg == 0 and
                        localg == int(item['local_image_content']) and
                        extra == int(item['prefix_extra_content']), 'local and added image contents')
                odd = extra//2**v2(extra)
                v3 = 0
                while odd % 3 == 0:
                    odd //= 3
                    v3 += 1
                require(odd == 1 and v3 == item['prefix_ternary'] <= a,
                        'added content has only binary and bounded ternary factors')


def fixed_formula(d):
    a = 1+6*Z
    B = 1+2*Z**2+12*Z**3
    b = 8*Z**3*B
    q,r = a-b*Z**d,a+(2*a*a-b)*Z**d
    F = 1+2*a*Z**d+2*b*Z**(2*d)+768*Z**(3*d+10)
    K = divmod(32*Z**13,B)[0]+fmpq(1,72)
    h0 = -4*Z**2+18*Z**4
    h = h0+Z**(d-6)*K
    P = (1-16*Z**(d+5))**2
    Q,R = P+q*h,P+2*Z**d*q+32*Z**(2*d+3)+r*h
    pieces = [1+a*h0, a*K-Z**6*b*h0-32*Z**11, 256*Z**16-b*K,
              1+a*h0, a*K+Z**6*((2*a*a-b)*h0-32*Z**5+2*a),
              (2*a*a-b)*K+256*Z**16-2*b*Z**6+32*Z**9]
    return F,(q,r),(Q,R),K,pieces


def fixed_boundary():
    rec = data('constant_boundary.json')
    H = 2**7*3**11
    _,_,_,K,pieces = fixed_formula(17)
    require(rec['H'] == H == lcm(*(int(c.denominator) for P in pieces for c in P)),
            'entire constant boundary denominator')
    require([int(H*c) for c in K] == rec['HK'] and
            [[str(c) for c in P] for P in pieces] == rec['pieces'], 'fixed polynomial certificates')
    norms = [int(H*sum(abs(c) for c in P)) for P in pieces]
    require(norms == rec['cluster_norms'] and sum(norms) == rec['constant_norm'] == 167966530432,
            'exact complete cluster coefficient norm')
    require([P.degree() for P in pieces] == [5,16,6,5,16,5] and
            gcd(*(int(H*c) for P in pieces for c in P)) == 1, 'cluster degrees and primitivity')
    require(pieces[0](W) == fmpq(89,9) and pieces[2](W) != 0 and pieces[5](W) != 0,
            'nonzero low and high clusters supporting the fixed-prefix price limit')
    require([r['d'] for r in rec['checks']] == [13,14,15,16,17,20,24,32,64,128,256],
            'explicit boundary finite domain')
    for item in rec['checks']:
        d = item['d']
        F,(q,r),(Q,R),_,ps = fixed_formula(d)
        require(q.gcd(r) == 1 and q[0] == 1, 'coprime integral plateau pair')
        require(q*R-r*Q == -128*Z**(3*d+6), 'new direction monomial cross')
        require(Q == ps[0]+Z**(d-6)*ps[1]+Z**(2*d-6)*ps[2] and
                R == ps[3]+Z**(d-6)*ps[4]+Z**(2*d-6)*ps[5], 'complete cluster decomposition')
        U = H*Q,H*R
        contact(U,F,2*d,3*d+11)
        require(Q.degree() == 2*d and R.degree() < 2*d and
                [int(c) for c in U[0]] == item['Q'] and [int(c) for c in U[1]] == item['R'],
                'actual grade and retained exact primitive pair')
        require(gcd(*(int(c) for P in U for c in P)) == 1, 'complete formal primitivity')
        norm = sum(abs(int(c)) for P in U for c in P)
        require(norm == item['norm'] and (d < 17 or norm == rec['constant_norm']),
                'constant complete norm at disjoint-support grades')
        for p,eta in ((3,1),(3,-1),(5,1)):
            A = image((q,eta*r),2*d,p)
            B = image((U[0],eta*U[1]),2*d,p)
            require(A[0]*B[1]-A[1]*B[0] == -eta*H*2**(3*d+13)*p**(d-6),
                    'signed and quinary specialized cross controls')
    for d in (13,14,16,20,24,32,48):
        F,(q,r),_,_,_ = fixed_formula(d)
        for n in sorted({d+12,2*d-1}):
            proposed = [(Z**s*q,Z**s*r) for s in range(5,n-d-6)]
            same_lattice(proposed,contacts(F,n,3*d+11),n)
        require(len(hnf([image(U,2*d) for U in contacts(F,2*d,3*d+11)])) == 2,
                'first independent tested boundary has rank-two image')


def boundary_prices():
    records = data('boundary_prices.json')
    require([r['d'] for r in records] == [17,24,32,64,128,256,512], 'fixed-head price domain')
    for rec in records:
        d,start,a,E = rec['d'],int(rec['start']),rec['a'],rec['E']
        x = start
        for bit in rec['head']:
            require(x % 2 == bit, 'complete fixed-head parity')
            x = (3*x+1)//2 if bit else x//2
        N = 3*d+11
        F,(q,r),U,_,_ = fixed_formula(d)
        require(source(x,N)[0] == F, 'fixed boundary is the full literal local source')
        _,_,es,_ = orbit(x,N)
        for item in rec['prices']:
            old = item['kind'] == 'old'
            n = d+12 if old else 2*d
            V = (Z**5*q,Z**5*r) if old else tuple(2**7*3**11*P for P in U)
            _,originals = prefix(start,x,a,E,n,N,[V])
            O = originals[0]
            measured = price(O,a+n,start+1)
            gg = measured['image_content']
            require(gg == 2**item['image_v2']*3**item['image_v3'], 'complete fixed-head image content')
            height = sum(abs(c) for c in measured['primitive_image']).bit_length()
            floor = a+E+N+es[N-n]
            require(measured['margin'] == item['actual_margin'] and
                    measured['raw_value_v2'] == item['actual_v2'] and
                    floor == item['guaranteed_v2'] and
                    floor-v2(gg)-height == item['guaranteed_margin'], 'actual and common-floor prices')
            require(sum(abs(int(c)) for P in O for c in P).bit_length() == item['full_pair_norm_bits'],
                    'entire original pair norm')


def prefix_witnesses():
    records = data('prefix_witnesses.json')
    require([r['prefix_length'] for r in records] == [0,20,40,60], 'two-run prefix witness domain')
    for rec in records:
        start,x = int(rec['start']),int(rec['local_start'])
        a,E = rec['odd_prefix'],rec['even_prefix']
        d,n,N = 10,11,21
        F,_ = source(x,N)
        A,B = int(F[d]),int(F[2*d])
        h = gcd(A,B)
        U0,Ud,V = (fmpq_poly([1]),1+A*Z**d),(Z**d,Z**d),(Z-A*Z**(d+1),Z)
        T = tuple((A//h)*U0[j]-(B//h)*Ud[j] for j in range(2))
        bs = [T,V]
        same_lattice(bs,contacts(F,n,N),n)
        HH,originals = prefix(start,x,a,E,n,N,bs)
        ims = [image(U,n) for U in bs]
        require([list(image(U,a+n)) for U in originals] == rec['exact_original_images'],
                'complete prefix images of full two-run basis')
        box = []
        for s,t in product(range(-32,33),repeat=2):
            if not s and not t:
                continue
            la,lb = [s*ims[0][j]+t*ims[1][j] for j in range(2)]
            oa,ob = 3**a*la,HH*la+2**(a+E)*lb
            value = oa*(start+1)+ob
            if value:
                gg = gcd(oa,ob)
                box.append(v2(value)-v2(gg)-((abs(oa)+abs(ob))//gg).bit_length())
        require(max(box) == rec['best_original_margin'], 'exact stated coefficient-box comparison')
        delta = gcd(*(A*(x+1)+B for A,B in ims))
        for item in rec['joint']:
            cs = item['coefficients']
            la,lb = [sum(c*im[j] for c,im in zip(cs,ims)) for j in range(2)]
            require((HH*la+2**(a+E)*lb) % 3**item['r'] == 0 and la % 3 == 1 and
                    ((la*(x+1)+lb)//delta) % 2**(item['j']+1) == 2**item['j'],
                    'exact retained unit-stratum prefix class')
            O = combine(cs,originals)
            measured = price(O,a+n,start+1)
            require(measured['margin'] == item['margin'] and
                    measured['primitive_image'] == item['primitive_image'] and
                    sum(abs(int(c)) for P in O for c in P).bit_length() == item['full_pair_norm_bits'],
                    'complete selected prefix witness price')


def affine_solution(equations, target):
    matrix = fmpz_mat(equations).transpose()
    H,U = matrix.hnf(transform=True)
    require(H == U*matrix and abs(U.det()) == 1, 'unimodular affine image HNF')
    rank = len(equations)
    B = fmpq_mat([[int(H[i,j]) for j in range(rank)] for i in range(rank)])
    cs = fmpq_mat([target])*B.inv()
    if any(x.denominator != 1 for x in cs.entries()):
        return None
    sol = [sum(int(cs[0,i])*int(U[i,j]) for i in range(rank)) for j in range(U.ncols())]
    require([sum(c*t for c,t in zip(row,sol)) for row in equations] == target,
            'complete affine integer solution')
    return sol


def ternary_strata():
    rng = random.Random(3332)
    count = 0
    require(all(a % 3 == 0 for a,b in [(3,0),(0,1)]), 'unit-slope obstruction survives common normalization')
    for _ in range(100):
        k = rng.randrange(2,6)
        ims = [[rng.randrange(-20,21),rng.randrange(-20,21)] for _ in range(k)]
        ih = hnf(ims)
        if len(ih) != 2:
            continue
        gg = gcd(*(x for pair_ in ims for x in pair_))
        ims = [[x//gg for x in pair_] for pair_ in ims]
        ih = hnf(ims)
        determinant = abs(ih[0][0]*ih[1][1])
        s = 0
        while determinant % 3 == 0:
            determinant //= 3
            s += 1
        a,E = rng.randrange(7),rng.randrange(7)
        Corig,Clocal = rng.randrange(1,100),rng.randrange(1,100)
        HH = 2**(a+E)*Clocal-3**a*Corig
        aa = [x[0] for x in ims]
        ff = [HH*x+2**(a+E)*y for x,y in ims]
        vv = [x*Clocal+y for x,y in ims]
        delta = gcd(*vv)
        nu = [v//delta for v in vv]
        for r,j in product(sorted({0,a}),(0,3,8)):
            sol = affine_solution([[*ff,-3**(s+r),0,0],
                                   [*nu,0,-2**(j+1),0],
                                   [*aa,0,0,-3**(s+1)]],[0,2**j,3**s])
            require(sol is not None, 'saturated ternary stratum always has a solution')
            modulus = 3**(s+max(r,1))*2**(j+1)
            cs = [(v+modulus//2)%modulus-modulus//2 for v in sol[:k]]
            require(max(map(abs,cs)) <= modulus//2 and
                    sum(c*f for c,f in zip(cs,ff)) % 3**(s+r) == 0 and
                    sum(c*v for c,v in zip(cs,nu)) % 2**(j+1) == 2**j and
                    sum(c*x for c,x in zip(cs,aa)) % 3**(s+1) == 3**s,
                    'bounded coefficient CRT representative satisfies all conditions')
            count += 1
    require(count == 555, 'full deterministic ternary-stratum test domain')



def series_division(numer,denom,order):
    require(denom[0] != 0, 'nonzero finite-jet denominator')
    coeff=[]
    for j in range(order):
        coeff.append((numer[j]-sum(denom[i]*coeff[j-i] for i in range(1,j+1)))/denom[0])
    return fmpq_poly(coeff)


def bezout_boundary(F,d,N):
    z=fmpq_poly([0,1]);t=z**d
    A=fmpq_poly([F[i] for i in range(d,2*d)])
    B=fmpq_poly([F[i] for i in range(2*d,3*d)])
    CC=fmpq_poly([F[i] for i in range(3*d,N)])
    require(F == 1+A*t+B*t*t+CC*t**3,'complete three-boundary split')
    gg,S,T=A.xgcd(B)
    if gg.degree() != 0:
        return None,dict(coprime=False,common_polynomial_degree=gg.degree())
    S/=gg[0];T/=gg[0]
    require(S*A+T*B == 1,'exact rational boundary Bezout identity')
    q=A-B*t;r=A+(A*A-B)*t
    residual=q*F-r;m=min(i for i,c in enumerate(residual) if c)
    ell=max(0,N-m);v=m-3*d
    require(v>=0,'boundary cross exponent')
    Q=z**v*(S*t+T)**2
    cap=max(m-q.degree()+1,q.degree()+ell,r.degree()+ell)
    while Q.degree() >= cap:
        c=Q[Q.degree()]/q[q.degree()];shift=Q.degree()-q.degree()
        Q-=c*z**shift*q
    RR,rem=divmod(r*Q-z**m,q)
    require(not rem,'exact inverse-square pair division')
    if ell:
        J=fmpq_poly(residual.coeffs()[m:])
        wanted=series_division(fmpq_poly([-1]),J,ell)
        h=series_division(wanted-Q,q,ell)
        Q+=q*h;RR+=r*h
    require(q*RR-r*Q == -z**m,'general boundary monomial cross')
    require(all((Q*F-RR)[i]==0 for i in range(N)),'general boundary all contact rows')
    denominator=lcm(*(int(c.denominator) for P in(Q,RR) for c in P))
    Q*=denominator;RR*=denominator
    content=gcd(*(int(c) for P in(Q,RR) for c in P))
    Q/=content;RR/=content
    require(all(c.denominator==1 for P in(Q,RR) for c in P),'fully reduced general boundary output')
    grade=max(Q.degree(),RR.degree()+1)
    norm=int(sum(abs(c) for P in(Q,RR) for c in P))
    return (Q,RR),dict(coprime=True,boundary_degrees=[A.degree(),B.degree(),CC.degree()],
                       base_contact=m,low_jet_length=ell,grade=grade,
                       denominator_bits=denominator.bit_length(),formal_content=str(content),
                       pair_norm_bits=norm.bit_length(),Q=[int(c) for c in Q],R=[int(c) for c in RR])


def general_boundaries():
    sources = data('selected_boundaries.json')['wide']
    records = data('bezout_witnesses.json')
    require([r['d'] for r in records] == [10,16,24], 'growing-boundary Bezout domain')
    for source_rec,rec in zip(sources,records):
        d = rec['d']
        F = fmpq_poly(source_rec['source_coefficients'])
        N = source_rec['N']
        U,computed = bezout_boundary(F,d,N)
        require(U is not None and all(computed[k] == rec[k] for k in computed),
                'complete rational boundary construction and exact denominator')
        n = computed['grade']
        start,x,a,E = int(source_rec['start']),int(source_rec['localstart']),source_rec['a'],source_rec['E']
        _,originals = prefix(start,x,a,E,n,N,[U])
        O = originals[0]
        measured = price(O,a+n,start+1)
        _,_,es,_ = orbit(x,N)
        floor = a+E+N+es[N-n]
        height = sum(abs(c) for c in measured['primitive_image']).bit_length()
        require(measured['primitive_image'] == rec['primitive_image'] and
                measured['image_content'] == int(rec['image_content']) and
                measured['margin'] == rec['actual_margin'] and
                floor-v2(measured['image_content'])-height == rec['floor_margin'] and
                sum(abs(int(c)) for P in O for c in P).bit_length() == rec['original_norm_bits'],
                'entire original Bezout output and both prices')
    for d in (16,32,64):
        F,_,_,_,_ = fixed_formula(d)
        _,info = bezout_boundary(F,d,3*d+11)
        require(info['grade'] == 2*d+1 and info['denominator_bits'] == 30 and
                info['pair_norm_bits'] == 44, 'fixed-pattern general construction control')


def finished_orbit(start):
    xs = [start]
    for _ in range(20000):
        if xs[-1] == 1:
            break
        x = xs[-1]
        xs.append((3*x+1)//2 if x % 2 else x//2)
    require(xs[-1] == 1, 'complete control trajectory reaches the known cycle')
    ds = [v2(x+1) for x in xs]
    scores = [3*d-2*t for t,d in enumerate(ds)]
    suffix = scores[:]
    for t in range(len(xs)-2,-1,-1):
        suffix[t] = max(scores[t],suffix[t+1])
    anchors = [t for t in range(len(xs)-1) if ds[t] and (not t or not ds[t-1])]
    pd = [t for t in anchors if scores[t] == suffix[t]]
    return xs,ds,suffix,pd


def chain_controls():
    records = data('chain_controls.json')
    require([int(r['start']) for r in records['chains']] ==
            [27,62,703,6171,837799,63728126,9780657630,2**40-1,2**80-2], 'complete chain-control domain')
    total = 0
    for rec in records['chains']:
        xs,ds,suffix,pd = finished_orbit(int(rec['start']))
        total += len(xs)
        count = 0
        witnesses = []
        for i,c0 in enumerate(pd):
            f = 0
            for j in range(i+1,len(pd)):
                prev,c = pd[j-1],pd[j]
                if 3*ds[c]-2*(c-prev-ds[prev]) <= 0:
                    break
                f += ds[c]
                N = c+ds[c]-c0-ds[c0]
                require(5*f > 2*N, 'exact positive-clearance chain inequality')
                count += 1
                witnesses.append((j-i,f,N,c0,c))
        require(len(xs)-1 == rec['steps'] and len(pd) == rec['pd_anchors'] and count == rec['chains'],
                'full finite control trajectory and chain counts')
        if rec['best']:
            r = rec['best']
            require(tuple(r[k] for k in ('k','F','N','first_time','last_time')) in witnesses,
                    'retained finite chain is an actual witness, without an optimality claim')
    require(total == records['total_states'], 'all finite chain states checked')
    require(len(records['controls']) == 5, 'five complete inflated-bank controls')
    for rec in records['controls']:
        xs,ds,suffix,pd = finished_orbit(int(rec['start']))
        d = rec['d']
        bank = (xs[1]+1)//2**d
        require(ds[1] == ds[d+2] == d and 1 in pd and d+2 in pd and
                rec['first_pd'] and rec['second_pd'], 'both inflated-bank anchors really are present-dominated')
        require(bank.bit_length() == rec['first_bank_bits'] and len(xs)-1 == rec['steps'] and
                suffix[d+1]+2*(d+1) == rec['clearance'], 'exact bank size and original clearance')
        require(bank > 2**d, 'local present domination does not bound log bank by next depth')
    require(any(int(rec['first_bank_bits']) > 33*rec['d']+1 for rec in records['controls']),
            'a retained present-dominated pair has bank exceeding two to thirty-three times its next depth')


def run():
    zero_windows()
    image_counterexample()
    two_pulses()
    selected_boundaries()
    fixed_boundary()
    boundary_prices()
    prefix_witnesses()
    ternary_strata()
    general_boundaries()
    chain_controls()
