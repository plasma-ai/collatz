"""Check the original-source integer-cone hole, repairs and price controls.

Run with uv run --no-sync python -O and this path from the repository root.
Full and quick modes coincide; expected under one minute and 1 GiB.
Dependencies: the repository tools and SymPy. All arithmetic is exact.
No LP/MILP discovery solver, cached verdict or private file is used.
The finite certificates do not prove a growing-width source supplier.
"""
from fractions import Fraction as F
from heapq import heappop, heappush
from math import gcd, lcm
from pathlib import Path
import json

from sympy import Matrix, Rational, ZZ
from sympy.matrices.normalforms import smith_normal_form
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def require(ok, why):
    if not ok:
        raise ValueError(why)


def mat(rows):
    return Matrix([[Rational(x) for x in row] for row in rows])


def vec(row):
    return Matrix(list(map(Rational, row)))


def integral(A):
    return all(x.q == 1 for x in A)


def actual(n, count, p=3, sigma=1):
    a, y, x, t = [], [], n, 0
    while len(a) < count:
        if x & 1:
            a.append(t)
            y.append(x)
        x = (p*x+sigma)//2 if x & 1 else x//2
        t += 1
    c = [2**(v-j) for j, v in enumerate(a)]
    previous = n
    for j in range(len(c)-1):
        carry = c[j+1]*y[j+1]
        require(c[j] == (previous & -previous), 'maximal original lowbit')
        require(2*carry == p*previous+sigma*c[j], 'actual integral carry')
        previous = carry
    return a, y, c


def system(n, d, m, p=3, sigma=1):
    a, y, c = actual(n, d+m+3, p, sigma)
    C = Matrix([[c[k-i] for i in range(d+1)] for k in range(d+1, d+m+1)])
    E = Matrix([[2**(i+a[d+1-i])*y[d+1-i] for i in range(d+1)]])
    V = Matrix([[2**i*p**(d-i) for i in range(d+1)]])
    return c, C, E, V


def tail(q, p=3):
    return sum(abs(q[i])*Rational(2, p)**i for i in range(1, len(q)))


def norm(q, p=3):
    return abs(q[0])+tail(q, p)


def evaluated(q, c, n, p=3, sigma=1):
    d = len(q)-1
    P = [sum(q[i]*c[k-i] for i in range(k+1)) for k in range(d+1)]
    U = sum(P[i]*2**i*p**(d-i) for i in range(d+1))
    V = sum(q[i]*2**i*p**(d-i) for i in range(d+1))
    return U, V, sigma*U+p*n*V


def check_form(f, c, n=27, p=3, sigma=1):
    q = vec(f['integer_q'])
    require(integral(q), 'integer polynomial')
    U, V, E = map(int, evaluated(q, c, n, p, sigma))
    g = gcd(U, V)
    require(g > 0 and g == int(f['content']), 'complete numerical content')
    require((U//g, V//g) == (int(f['U']), int(f['V'])), 'primitive evaluated pair')
    require(E//g == int(f['error']), 'primitive original-source error')
    if E:
        precision = (abs(E//g) & -abs(E//g)).bit_length()-1
        require(precision == f['precision'], 'all extra error bits')
        require(abs(E//g)//2**precision == int(f['odd_error']), 'odd error factor')
        require(F(2**precision, max(abs(U//g), abs(V//g))) == F(f['quality']), 'primitive quality')
    qr = vec(f['q'])
    den = lcm(*[int(x.q) for x in qr])
    require(q == den*qr and tail(qr, p) == Rational(f['weighted_tail']), 'coefficient clearing and norm')
    return q


def saturated_basis(A, B):
    require(integral(B) and A*B == Matrix.zeros(A.rows, B.cols), 'integer kernel equations')
    require(B.cols == A.cols-A.rank() and B.rank() == B.cols, 'full rational kernel')
    smith = smith_normal_form(B, domain=ZZ)
    require(all(abs(smith[i, i]) == 1 for i in range(B.cols)), 'saturated integer kernel')


def image_certificate(C, A, B, H, pre):
    require(H.rows == H.cols and H.det() != 0, 'full image rank')
    require(integral(H.inv()*A*B), 'image contained in displayed lattice')
    require(integral(pre) and C*pre == Matrix.zeros(C.rows, pre.cols), 'integral lattice preimages')
    require(A*pre == H, 'displayed lattice contained in image')


def l1_certificate(A, rhs, x, dual, weights, expected):
    require(A*x == rhs, 'rational metric primal')
    value = sum(abs(v)*w for v, w in zip(x, weights))
    require(all(abs(v) <= w for v, w in zip(A.T*dual, weights)), 'rational metric dual')
    require((rhs.T*dual)[0] == value == Rational(expected), 'sharp rational metric')


def image_and_metric(data):
    cache = {}
    old = vec([2,0,0,0,1,0,0,0,1,9,-1,-8,0,-52,16,-144,-8,16,400,-592,-112])/2
    primitive = Matrix([2**38, 3126931225])
    for item in data['joint']['images']:
        d, m = item['degree'], item['width']
        c, C, E, V = system(27, d, m)
        B, H, pre = mat(item['saturated_kernel']), mat(item['lattice']), mat(item['lattice_preimages'])
        saturated_basis(C, B)
        image_certificate(C, E.col_join(V), B, H, pre)
        expected = {(20,10):39, (20,11):41, (21,10):40, (21,11):42}[d,m]
        require(H == Matrix([[2**expected,0],[0,1]]), 'exact joint image')
        coords = H.inv()*primitive
        scale = lcm(*[int(x.q) for x in coords])
        require(scale == item['primitive_pair_minimum_scale'], 'least algebraic pair content')
        q = check_form(item['scalar_witness_form'], c)
        require(C*q == Matrix.zeros(m,1) and E.col_join(V)*q == scale*primitive, 'least-scale integral preimage')
        a, y, _ = actual(27, d+m+3)
        require(a[d+m] <= 44 and min(y[:d+m+1]) >= 27, 'unchanged source before descent')
        cache[d,m] = (c,C,E,V,B,H)
    for m in (10,11):
        _,C,E,V,B,H = cache[20,m]
        _,Cn,En,Vn,_,Hn = cache[21,m]
        shifted = Matrix.zeros(1,B.cols).col_join(B)
        padded = B.col_join(Matrix.zeros(1,B.cols))
        require(Cn*shifted == Matrix.zeros(m,B.cols), 'degree shift retains every row')
        require(En.col_join(Vn)*shifted == 2*E.col_join(V)*B, 'degree shift full evaluation')
        require(Cn[:-1,:]*padded == Matrix.zeros(m-1,B.cols), 'padding retains overlapping rows only')
        require(En.col_join(Vn)*padded == 3*E.col_join(V)*B, 'padding evaluation uses cancelled boundary coefficient')
    for item in data['joint']['transitions']:
        d, m = item['degree'], item['width']
        c,C,E,V,_,_ = cache[d,m]
        start = old.col_join(Matrix.zeros(d-20,1))
        target = E.col_join(V)*start
        require(target == vec(item['target']), 'same old pair after degree change')
        A = C.col_join(E).col_join(V)
        weights = [Rational(2,3)**i for i in range(1,d+1)]
        q = vec(item['fixed_pair_q'])
        rhs = Matrix([0]*m+list(target))-A[:,0]
        l1_certificate(A[:,1:], rhs, q[1:,:], vec(item['fixed_pair_dual']), weights, item['fixed_pair_minimum_tail'])
        require(q[0] == 1 and tail(q) < 1, 'strict rational fixed-pair fiber')
        l1_certificate(A[:,1:], Matrix(list(-C*start)+[0,0]), vec(item['joint_correction']),
                       vec(item['joint_correction_dual']), weights, item['joint_minimum_correction_norm'])
        corrected = start+Matrix([0]+list(vec(item['joint_correction'])))
        require(tail(corrected) > 1, 'least-norm correction loses dominance')
        ray = target[0]*V-target[1]*E
        rayA = C.col_join(ray)
        rayq = vec(item['ray_q'])
        l1_certificate(rayA[:,1:], -rayA[:,0], rayq[1:,:], vec(item['ray_dual']), weights, item['ray_minimum_tail'])
        freeq = vec(item['free_q'])
        l1_certificate(C[:,1:], -C[:,0], freeq[1:,:], vec(item['free_dual']), weights, item['free_minimum_tail'])
        for key in ('fixed_pair_form','corrected_form','ray_form','free_form'):
            qi = check_form(item[key],c)
            require(C*qi == Matrix.zeros(m,1), 'whole metric form retains cancellations')
    return cache


def fibers(data, cache):
    for item in data['fibers']['fibers']:
        d,m = item['degree'],item['width']
        c,C,E,V,B,_ = cache[d,m]
        lead = Matrix([[1]+[0]*d])
        A = E.col_join(V).col_join(lead)
        H,pre = mat(item['joint_lattice']),mat(item['joint_lattice_preimages'])
        image_certificate(C,A,B,H,pre)
        require(H == Matrix([[2**(41+d-20),0,0],[0,2,1],[0,0,1]]), 'full leading-coordinate lattice')
        qstar = vec(item['reference_q'])
        sigma = lcm(*[int(x.q) for x in H.inv()*A*qstar])
        require(sigma == item['least_joint_scale'], 'exact triple-image order')
        J = mat(item['basis'])
        saturated_basis(C.col_join(A),J)
        require(all(x == 0 for x in J.row(0)), 'rounding preserves leading coefficient')
        radius = sum(norm(J[:,j]) for j in range(J.cols))/2
        margin = qstar[0]-tail(qstar)
        require(radius == Rational(item['covering_radius']) and margin == Rational(item['reference_margin']) > 0,
                'exact fiber radius and margin')
        for case in item['cases']:
            k = case['multiplier']
            q = check_form(case['form'],c)
            require(C*q == Matrix.zeros(m,1) and A*q == k*sigma*A*qstar, 'rounded full fiber')
            require(norm(q-k*sigma*qstar) == Rational(case['rounding_loss']) <= radius, 'rounding cost bound')
            actual_margin = q[0]-tail(q)
            require(actual_margin == Rational(case['margin']) >= k*sigma*margin-radius, 'guaranteed cone margin')
            if k == item['guaranteed_multiplier']:
                require(actual_margin > 0, 'constructive integral cone repair')
            require(case['form']['precision'] == 38 and
                    (case['form']['U'],case['form']['V']) == ('21596477719','3126931225'), 'fixed primitive pair retained')


def integer_hole(data, cache):
    d,m = 20,11
    _,C,E,V,_,_ = cache[d,m]
    weights = [Rational(2,3)**i for i in range(1,d+1)]
    cert = data['hole']['leading_exclusion']
    dual = vec(cert['whole_cone_error_dual'])
    coneA = C[:,1:].row_join(-C[:,1:]).col_join(Matrix([weights+weights]))
    objective = Matrix([-x for x in E[0,1:]]+list(E[0,1:]))
    require(dual[-1] <= 0 and all(x <= y for x,y in zip(coneA.T*dual,objective)), 'global cone error dual')
    bound = E[0]-((-C[:,0]).col_join(Matrix([1])).T*dual)[0]
    require(bound == Rational(cert['whole_cone_error_bound']) and 7*bound < 2**41, 'all leading integers below eight excluded')
    A = C.col_join(E).col_join(V)
    target = Matrix([0]*m+[2**41,8*3126931225])
    y = vec(cert['dual'])
    require(all(abs(v) <= w for v,w in zip(A[:,1:].T*y,weights)), 'global fixed-pair tail dual')
    slope,intercept = -(A[:,0].T*y)[0]-1,(target.T*y)[0]
    require(slope == Rational(cert['margin_lower_slope']) > 0 and intercept == Rational(cert['margin_lower_intercept']), 'affine leading-price bound')
    require(-intercept/slope == Rational(cert['upper_leading_bound']) < 9, 'only q0 eight can be integral and dominant')
    item = next(t for t in data['joint']['transitions'] if t['degree'] == d)
    y = vec(item['fixed_pair_dual'])
    slopes = A[:,1:].T*y
    active = [i for i in range(d) if abs(slopes[i]) == weights[i]]
    free = [i for i in range(d) if i not in active]
    require(len(active) == A.rows and A[:,1:][:,active].det() != 0, 'complete dual active basis')
    R = A[:,1:][:,active].inv()*A[:,1:][:,free]
    reference = vec(item['fixed_pair_q'])
    require(all(reference[i+1] == 0 for i in free), 'dual optimum support')
    rhs = Matrix([8*reference[i+1] for i in active])
    gap = 8*(1-Rational(item['fixed_pair_minimum_tail']))
    plus = [weights[i]-slopes[i] for i in free]
    minus = [weights[i]+slopes[i] for i in free]
    unit = lcm(*[int(x.q) for x in plus+minus+[gap]])
    pp,nn = [int(x*unit) for x in plus],[int(x*unit) for x in minus]
    limit = int(gap*unit)
    require(min(pp+nn) > 0 and limit > 0, 'positive exact slack prices')
    cut = data['hole']['complete_conductor']
    i = active.index(cut['basic_coefficient_index']-1)
    den = lcm(*[int(x.q) for x in list(R.row(i))+[rhs[i]]])
    coefficients = [int(x*den) for x in R.row(i)]
    target_residue = int(rhs[i]*den)
    common = gcd(den,*coefficients,target_residue)
    modulus = den//common
    coefficients = [(x//common)%modulus for x in coefficients]
    target_residue = (target_residue//common)%modulus
    for a in coefficients:
        if gcd(a,modulus) == 1:
            inverse = pow(a,-1,modulus)
            coefficients = [(x*inverse)%modulus for x in coefficients]
            target_residue = (target_residue*inverse)%modulus
            break
    require(modulus == int(cut['modulus']) == 19217688 and coefficients == list(map(int,cut['coefficients']))
            and target_residue == int(cut['target']), 'complete integrality conductor, without dropped factors')
    require([j+1 for j in free] == cut['free_indices'] and pp == list(map(int,cut['positive_costs']))
            and nn == list(map(int,cut['negative_costs'])) and unit == int(cut['cost_denominator'])
            and limit == int(cut['strict_margin_numerator']), 'exact graph prices from the dual')
    steps = list(zip(coefficients,pp))+[((-a)%modulus,c) for a,c in zip(coefficients,nn)]
    distance,heap,settled = {0:0},[(0,0)],{}
    while heap:
        cost,v = heappop(heap)
        if distance[v] != cost:
            continue
        require(v != target_residue, 'strict-cone target must be unreachable below margin')
        settled[v] = cost
        for jump,price in steps:
            w,nc = (v+jump)%modulus,cost+price
            if nc < limit and nc < distance.get(w,limit):
                require(w in distance or len(distance) < 100000, 'exact cut capacity exhausted')
                distance[w] = nc
                heappush(heap,(nc,w))
    require(len(settled) == cut['settled_states'] == 58065, 'complete finite sublevel cut')
    for v,cost in settled.items():
        for jump,price in steps:
            if cost+price < limit:
                require(settled.get((v+jump)%modulus,limit) <= cost+price, 'sublevel set closed under every affordable edge')
    print('Content 8 excluded for the fixed primitive pair: complete 58065-state integer cut.')


def quality_endpoints(data,cache):
    for item in data['quality']:
        d,m = item['degree'],item['width']
        c,C,E,V,_,_ = cache[d,m]
        def split(row):
            return Matrix([[row[0]]+list(row[1:])+[-x for x in row[1:]]+[0]])
        rows = [list(split(row)/max(abs(x) for x in row)) for row in C.tolist()]
        rows.append(list(split(E/3**(d+1))))
        weights = [Rational(2,3)**i for i in range(1,d+1)]
        rows.append([-1]+weights+weights+[1])
        A = Matrix(rows)
        rhs = Matrix([0]*m+[1,0])
        # E is strictly positive on the nonzero closed coefficient cone,
        # so this normalization covers every projective direction.
        require(E[0] > max(E[i]/Rational(2,3)**i for i in range(1,d+1)), 'coercive positive error on the closed cone')
        for label,sign,boundkey in [('lower',-1,'minimum_error_to_V'),('upper',1,'maximum_error_to_V')]:
            q = vec(item[label+'_endpoint_q'])
            dual = vec(item[label+'_dual'])
            x = Matrix([q[0]]+[max(v,0) for v in q[1:]]+[max(-v,0) for v in q[1:]]+[q[0]-tail(q)])
            objective = Matrix([sign*v for v in split(V/3**d)])
            require(all(v >= 0 for v in x) and A*x == rhs, 'projective endpoint primal')
            require(all(a <= b for a,b in zip(A.T*dual,objective)), 'projective endpoint dual')
            require((objective.T*x)[0] == (rhs.T*dual)[0], 'sharp projective endpoint')
            require((E*q)[0]/(V*q)[0] == Rational(item[boundkey]), 'exact error-to-denominator endpoint')
        lower = Rational(item['minimum_error_to_V'])
        quality = lower/(lower-81)
        require(lower > 82 and quality == Rational(item['sharp_primitive_quality_supremum']), 'all cone pairs positive with U greater than V')
        q = vec(item['mixed_integer_q'])
        r,h = vec(item['integral_error_direction']),vec(item['integral_zero_error_direction'])
        eq,vq = int((E*q)[0]),int((V*q)[0])
        e = int((E*r)[0])
        require(e > 0 and e & (e-1) == 0 and eq%e == 0, 'dyadic error-image generator')
        require(C*r == C*h == Matrix.zeros(m,1) and (V*r)[0] == (E*h)[0] == 0 and (V*h)[0] == 1,
                'integral error and zero-error directions')
        require(integral(q) and integral(r) and integral(h), 'integral precision construction')
        margin = q[0]-tail(q)
        correction = Rational(eq,e)*norm(r)+norm(h)
        require(margin == Rational(item['mixed_margin']) > 0 and correction == Rational(item['correction_bound']), 'precision repair margin and price')
        require(Rational(eq,eq-81*vq) == Rational(item['limiting_quality']), 'exact quality limit')
        for case in item['cases']:
            s,k = case['exponent'],int(case['k'])
            residual,delta = 2**s-k*eq,case['parity_correction']
            require(k == 2**s//eq and residual == int(case['residual']) and residual%e == 0 and delta in (0,1), 'bounded residual construction')
            qi = k*q+(residual//e)*r+delta*h
            recorded = check_form(case['form'],c)
            require(qi == recorded and C*qi == Matrix.zeros(m,1), 'complete repaired form')
            require((E*qi)[0] == 2**s and int((V*qi)[0])%2 == 1 and case['form']['content'] == '1', 'every error bit survives full content')
            require(qi[0]-tail(qi) >= k*margin-correction > 0, 'strict coefficient dominance after repair')
            require(Rational(case['form']['quality']) <= quality, 'sharp fixed-cone upper quality')


def controls_and_scope(data):
    for n,p,sigma,q0 in [(5,3,-1,[1,0,-2]),(13,5,1,[1,0,0,-16])]:
        c,C,E,V = system(n,20,11,p,sigma)
        # Rational row-span membership shows E vanishes on the whole kernel.
        solution,parameters = C.T.gauss_jordan_solve(E.T)
        solution = solution.subs({x:0 for x in parameters})
        require(solution.T*C == E, 'cycle error lies in the cancelled row span')
        q = Matrix(q0+[0]*(21-len(q0)))
        require(C*q == Matrix.zeros(11,1) and (V*q)[0] != 0 and (E*q)[0] == 0, 'cycle augmented image has rank exactly one')
    case = data['primitive_scope']
    q = vec(case['q'])
    c,C,E,V = system(27,12,6)
    require(C*q == Matrix.zeros(6,1), 'primitive-norm counterexample retains all rows')
    U0,V0,raw = map(int,evaluated(q,c,27))
    g = gcd(U0,V0)
    require((g,U0//g,V0//g) == (3888,12829,12787), 'exact primitive-scope witness')
    precision = (abs(raw//g)&-abs(raw//g)).bit_length()-1
    quality = Rational(2**precision,max(abs(U0//g),abs(V0//g)))
    cap = E[0]/3**13
    weight = 3**13*norm(q)
    raw_bits = (abs(raw)&-abs(raw)).bit_length()-1
    require(quality == Rational(case['primitive_quality']) > cap and Rational(2**raw_bits,weight) <= cap,
            'raw completion norm cannot be replaced by primitive evaluated height')
    for K in (4,16,32):
        carry = F(2**K)
        for j in range(K+1):
            carry = (3*carry+2**(K+1))/2
            require((carry.denominator == 1) == (j < K), 'sharp finite delay for a wrong nested correction')


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    data = json.loads((HERE/'assets/certificates.json').read_text())
    require(data['original_source'] == 27, 'fixed source domain')
    checker = Checker()
    cache = image_and_metric(data)
    checker.check('exact saturated images, degree transport and full-coordinate rational metrics', True)
    fibers(data,cache)
    checker.check('quantitative integer-fiber repairs with full content', True)
    integer_hole(data,cache)
    checker.check('complete-conductor exclusion of content eight for every leading coefficient', True)
    quality_endpoints(data,cache)
    checker.check('sharp fixed-cone quality endpoints and primitive integer precision repairs', True)
    controls_and_scope(data)
    checker.check('cycle rank controls, raw-norm counterexample and nested-carry guard', True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
