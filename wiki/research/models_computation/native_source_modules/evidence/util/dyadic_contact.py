"""Exact dyadic-contact relaxation and positive-contact support tests.

Author evidence. The output is finite evidence, not a height theorem.
Run from the repository root. All checks remain active under python -O.
"""
from fractions import Fraction as F
import json
import math

from flint import fmpq, fmpq_mat, fmpz_mat

from util.modules import native
from util.lattices import normalize
from util.full_conductor import unit_hankel, poly_product, exact_odd_minimum
from util.checks import require as _require


def require(ok, message):
    _require(message, ok)


def val2(x):
    x = F(x)
    if not x:
        return math.inf
    n, den = abs(x.numerator), x.denominator
    return ((n & -n).bit_length() - 1) - ((den & -den).bit_length() - 1)


def evaluate(coeff):
    return sum(x * 2**j for j, x in enumerate(coeff))


def norm(coeff):
    return sum(abs(x) * 2**j for j, x in enumerate(coeff))


def baseline(source, a, b, d, normalized):
    m = 2*d
    states, full, parity = native(source, a, b, m)
    yy, ff, counts = normalize(source, a, b, m)
    require(unit_hankel(states, d), "unit order needed for baseline")
    z = yy if normalized else list(map(F, states))
    f = ff if normalized else list(map(F, full))
    matrix = [[f[k-j] for j in range(d+1)] for k in range(d+1, m)]
    matrix += [[F(2**j) for j in range(d+1)], [z[m-j] for j in range(d+1)]]
    mat = fmpq_mat([[fmpq(t.numerator, t.denominator) for t in r] for r in matrix])
    inverse = mat.inv()
    A = [F(str(inverse[j, d-1]+inverse[j, d])) for j in range(d+1)]
    product = poly_product(A, f)
    require(all(product[k] == 0 for k in range(d+1, m)), "baseline high contact")
    P = product[:d+1]
    require(evaluate(A) == 1, "baseline slope")
    require(source*evaluate(A)+evaluate(P) == 2**m, "baseline value")
    return states, f, yy, ff, counts, A, P


def modular_seed(source, a, b, d, normalized):
    """Solve the finite congruences independently, including nonunit orders."""
    m=2*d
    states,full,_=native(source,a,b,m)
    yy,ff,counts=normalize(source,a,b,m)
    f=ff if normalized else list(map(F,full))
    modulus=2**m
    nvars=2*d+2
    constraints=[]
    for k in range(m):
        r=[f[k-j] if k>=j else F(0) for j in range(d+1)]
        r += [F(-int(k==j)) for j in range(d+1)]
        constraints.append([(t.numerator*pow(t.denominator,-1,modulus)*2**k)%modulus for t in r])
    constraints += [[2**j for j in range(d+1)]+[0]*(d+1),
                    [0]*(d+1)+[2**j for j in range(d+1)]]
    nr=len(constraints)
    rows=[[constraints[k][j] for k in range(nr)] for j in range(nvars)]
    rows += [[modulus*int(j==k) for k in range(nr)] for j in range(nr)]
    C=fmpz_mat(rows)
    H,U=C.hnf(transform=True)
    require(U*C==H and abs(int(U.det()))==1,"modular image HNF transformation")
    basis=fmpq_mat([[H[i,j] for j in range(nr)] for i in range(nr)])
    rhs=fmpq_mat([[0]*m+[1,modulus-source]])
    coeff=rhs*basis.inv()
    require(all(F(str(coeff[0,i])).denominator==1 for i in range(nr)),"modular useful class exists")
    c=[int(coeff[0,i]) for i in range(nr)]
    row=[sum(c[i]*int(U[i,j]) for i in range(nr)) for j in range(nvars)]
    A=list(map(F,row[:d+1])); P=list(map(F,row[d+1:]))
    A[0]+=1-evaluate(A)
    P[0]+=modulus-source-evaluate(P)
    prod=poly_product(A,f)
    require(all(val2(prod[k]-(P[k] if k<=d else 0))>=m-k for k in range(m)),
            "independent modular seed")
    return states,f,yy,ff,counts,A,P


def positive_perturbation(coeff, target_value, d, m, T):
    """Move in the zero-evaluation directions (X^j-2^j)."""
    delta = F(2**m, T)
    out = coeff[:]
    shifts = []
    for j in range(1, d+1):
        goal = F(target_value, (d+1)*2**j)
        q = (goal-out[j])/delta
        k = (q+F(1, 2)) // 1
        shifts.append(k)
        out[j] += delta*k
        out[0] -= delta*k*2**j
    require(evaluate(out) == target_value, "prescribed evaluation preserved")
    require(all(x > 0 for x in out), "strict positive coefficients")
    return out, shifts


def exact_row(source, a, b, d, normalized, modular=False):
    m = 2*d
    maker=modular_seed if modular else baseline
    states, f, yy, ff, counts, A0, P0 = maker(source, a, b, d, normalized)
    beta = 2**m-source
    require(beta > 0, "positive primitive constant")
    # A fixed explicit odd denominator suffices; no numerical search.
    T = (d+1)*2**(m+d+2)+1
    A, Ashifts = positive_perturbation(A0, 1, d, m, T)
    P, Pshifts = positive_perturbation(P0, beta, d, m, T)
    prod = poly_product(A, f)
    residual = [prod[k]-(P[k] if k <= d else 0) for k in range(m)]
    require(all(val2(x) >= m-k for k, x in enumerate(residual)), "all dyadic contacts")
    require(any(residual), "relaxation did change exact contact")
    require(all(x.denominator % 2 for x in A+P), "odd coefficient denominators")
    D = math.lcm(*(x.denominator for x in A+P))
    integral = [int(D*x) for x in A+P]
    require(D % 2 == 1 and math.gcd(*integral) == 1, "least clearing and polynomial content")
    alpha = evaluate(integral[:d+1])
    beta_raw = evaluate(integral[d+1:])
    content = math.gcd(alpha, beta_raw)
    require(content == D, "entire affine content equals clearing")
    require((alpha//D, beta_raw//D) == (1, beta), "primitive original pair")
    require((source*norm(integral[:d+1])+norm(integral[d+1:]))/F(D) == 2**m,
            "complete refunded floor price")

    # Positive exact contacts can use only zero columns in the high block.
    zero_columns = [j for j in range(d+1) if all(f[k-j] == 0 for k in range(d+1, m))]
    support = [[k for k in range(d+1, m) if f[k-j]] for j in range(d+1)]
    lower = None
    exact_norm = source*norm(A0)+norm(P0)
    if b == 1 and not zero_columns and not modular:
        # Work in weighted head coefficients a_j=2^j A_j.
        g = [f[k]*2**k for k in range(m)]
        r = [sum(g[k-j] for k in range(d+1, m)) for j in range(d+1)]
        lo, hi = min(r), max(r)
        t = [z*2**k for k, z in enumerate(yy if normalized else list(map(F, states)))]
        tmax = max(t[m-j] for j in range(d+1))
        lower = F(2*source, 1)*lo/(hi*tmax)
        # Source price excess from high-contact sign balance, for v=1.
        require(exact_norm >= F(2**m)*(1+lower), "support certificate lower bound")
    return dict(source=source, multiplier=a, offset=b, d=d, m=m, normalized=normalized,modular_seed=modular,
                original_states=states, normalized_denominator_exponents=counts,
                baseline=[list(map(str,A0)),list(map(str,P0))],
                T=str(T), shifts=[list(map(str,Ashifts)),list(map(str,Pshifts))],
                positive_row=[list(map(str,A)),list(map(str,P))],
                residual=list(map(str,residual)), clearing=str(D), affine_content=str(content),
                primitive_pair=[1,beta], primitive_value=2**m, paid_price=2**m,
                zero_high_columns=zero_columns, high_column_support=support,
                exact_baseline_price=str(exact_norm), support_lower_relative=str(lower) if lower else None)


def native_prime_lift(source, a, b, d, normalized, modular=False):
    """Keep denominator a**o_m; a sufficient residue-budget test, not a minimum."""
    m = 2*d
    maker=modular_seed if modular else baseline
    states, f, yy, ff, counts, A, P = maker(source,a,b,d,normalized)
    beta = 2**m-source
    D = a**counts[-1]
    results = []
    minimum_evaluations = []
    for coeff, target in [(A,D),(P,D*beta)]:
        residues = []
        for j,c in enumerate(coeff):
            mod=2**(m-j)
            residues.append(D*c.numerator*pow(c.denominator,-1,mod) % mod)
        minimum = evaluate(residues)
        require((target-minimum) % 2**m == 0, "image carry is an exact multiple")
        minimum_evaluations.append(minimum)
        residues[0] += target-minimum
        results.append(residues)
    success = all(c >= 0 for coeff in results for c in coeff)
    sufficient = D >= (d+1)*2**m and beta >= 1
    require(not sufficient or success, "proved native prime sufficient budget")
    AA,PP = results
    require(evaluate(AA)==D and evaluate(PP)==D*beta, "native budget images")
    prod=poly_product(AA,f)
    residual=[prod[k]-(PP[k] if k <= d else 0) for k in range(m)]
    require(all(val2(c)>=m-k for k,c in enumerate(residual)), "native prime full dyadic contacts")
    content=math.gcd(evaluate(AA),evaluate(PP))
    require(content==D, "native prime exact entire content")
    poly_content=math.gcd(*(AA+PP))
    require(D % poly_content == 0, "polynomial content is a divisor of native clearing")
    if success:
        require(source*norm(AA)+norm(PP)==D*2**m, "native prime floor attained")
    return dict(source=source,a=a,b=b,d=d,normalized=normalized,D=str(D),modular_seed=modular,
                source_endpoint=states[-1],o_m=counts[-1],
                D_over_divisor=str(F(D,2**m)),min_evaluations=list(map(str,minimum_evaluations)),
                sufficient=sufficient,success=success,polynomial_content=str(poly_content),
                least_clearing=str(D//poly_content),integral_row=[AA,PP],
                paid_price=str(F(source*norm(AA)+norm(PP),D)))


def floor_support_census():
    results = []
    for source, a, b in [(27,3,1),(871,3,1),(63728127,3,1),(5,3,-1),(17,3,-1),(13,5,1),(17,5,1)]:
        states, f, parity = native(source,a,b,160)
        for d in range(2,81):
            zero = [j for j in range(d+1) if all(f[k-j] == 0 for k in range(d+1,2*d))]
            # Proportional high columns need equal zero/nonzero patterns.
            # Check the stronger necessary parity-pattern criterion exactly.
            buckets = {}
            collisions = []
            for j in range(d+1):
                word=tuple(parity[k-j] for k in range(d+1,2*d))
                for other in buckets.get(word,[]):
                    left,right=d+1-j,d+1-other
                    require((states[left]-states[right]) % 2**(d-1) == 0,
                            "same parity window gives integral source difference")
                    collisions.append([j,other,left,right,states[left]==states[right]])
                buckets.setdefault(word,[]).append(j)
            # x_j+1 <= (N+1)*(3/2)^j for positive ternary paths.
            ternary_condition = a == 3 and 2**(2*d) > (source+1)*3**(d+1)
            require(not ternary_condition or not zero, "fixed source excludes long zero block")
            require(not ternary_condition or all(c[-1] for c in collisions),
                    "source-paid parity repetitions imply an actual cycle")
            for j in zero:
                start = d+1-j
                require(states[start] % 2**(d-1) == 0, "zero column native even run")
                if a == 3:
                    require((states[start]+1)*2**start <= (source+1)*3**start,
                            "literal source growth ceiling")
                    require(2**(2*d) <= (source+1)*3**(d+1), "source-paid necessary condition")
            results.append(dict(source=source,a=a,b=b,d=d,unit=unit_hankel(states,d),
                                zero_columns=zero,ternary_condition=ternary_condition,
                                parity_column_collisions=collisions))
    return results


def ceiling_controls():
    """Fixed ordinary source with bounded boundary, but the wrong even rule."""
    states=[1]
    for _ in range(64):
        states.append((3*states[-1]+1)//2)
    rows=[]
    for d in range(2,33):
        m=2*d
        if not unit_hankel(states,d):
            continue
        z=[F(states[j],3**j) for j in range(m+1)]
        f=[F(states[j]%2,3**(j+1)) for j in range(m)]
        require(all(2*z[j+1]==z[j]+f[j] for j in range(m)),"ceiling normalized recurrence")
        t=[z[j]*2**j for j in range(m+1)]
        require(all(1<=x<2 for x in t),"ceiling bounded boundary")
        mat=[[f[k-j] for j in range(d+1)] for k in range(d+1,m)]
        mat += [[F(2**j) for j in range(d+1)],[z[m-j] for j in range(d+1)]]
        C=fmpq_mat([[fmpq(q.numerator,q.denominator) for q in row] for row in mat])
        inv=C.inv()
        Q=[]
        for col in [d-1,d]:
            A=[F(str(inv[j,col])) for j in range(d+1)]
            prod=poly_product(A,f)
            require(all(prod[k]==0 for k in range(d+1,m)),"ceiling exact high contact")
            P=prod[:d+1]
            Q.append(A+P)
        weights=[2**j for _ in range(2) for j in range(d+1)]
        optimum=exact_odd_minimum(Q[0],Q[1],weights)
        mu=optimum['norm']
        g=[f[j]*2**j for j in range(m)]
        r=[sum(g[k-j] for k in range(d+1,m)) for j in range(d+1)]
        lower=F(0)
        if min(r)>0:
            lower=2*min(r)/(max(r)*t[-1])
            require(mu>=2**m*(1+lower),"ceiling full paid lower bound")
            # L <= 2, N=1, supplies this explicit source-independent bound.
            simple=F(1,3)*F(2,3)**(2*d-1)
            require(lower>=simple,"ceiling exponential support lower bound")
        rows.append(dict(d=d,m=m,states=states[:m+1],norm=str(mu),
                         u=optimum['u'],v=optimum['v'],lower=str(lower),t_m=str(t[-1])))
    return rows


def sparse_directions():
    """All head-support breakpoints of the exact two-dimensional contact space."""
    results=[]
    for source,a,b,maxd in [(27,3,1,40),(871,3,1,40),(63728127,3,1,40),
                            (5,3,-1,16),(17,3,-1,16),(13,5,1,16),(17,5,1,16)]:
        states,_,_=native(source,a,b,2*maxd)
        for d in range(2,maxd+1):
            if not unit_hankel(states,d):
                continue
            for normalized in [False,True]:
                m=2*d
                xs,full,_=native(source,a,b,m)
                yy,ff,counts=normalize(source,a,b,m)
                z=yy if normalized else list(map(F,xs))
                f=ff if normalized else list(map(F,full))
                mat=[[f[k-j] for j in range(d+1)] for k in range(d+1,m)]
                mat += [[F(2**j) for j in range(d+1)],[z[m-j] for j in range(d+1)]]
                inv=fmpq_mat([[fmpq(x.numerator,x.denominator) for x in r] for r in mat]).inv()
                Q=[]
                for col in [d-1,d]:
                    A=[F(str(inv[j,col])) for j in range(d+1)]
                    Q.append(A+poly_product(A,f)[:d+1])
                lines=set()
                for x,y in zip(Q[0][:d+1],Q[1][:d+1]):
                    if not x and not y:
                        continue
                    den=math.lcm(x.denominator,y.denominator)
                    u,v=int(y*den),-int(x*den)
                    g=math.gcd(u,v); u//=g; v//=g
                    if v<0 or (v==0 and u<0):
                        u,v=-u,-v
                    lines.add((u,v))
                generic=sum(bool(x or y) for x,y in zip(Q[0][:d+1],Q[1][:d+1]))
                entries=[]
                for u,v in sorted(lines):
                    R=[u*x+v*y for x,y in zip(*Q)]
                    support=[j for j,x in enumerate(R[:d+1]) if x]
                    paid=source*norm(R[:d+1])+norm(R[d+1:])
                    if v:
                        c=min(val2(u),m) if u else m
                        K=m-c+val2(v)
                        primitive_pair=[u//2**c,(2**m*v-source*u)//2**c]
                        require(all(isinstance(x,int) for x in primitive_pair),"sparse primitive pair")
                        require(math.gcd(*primitive_pair)==1,"sparse original primitive content")
                        require(paid/F(2**c)>=2**K,"sparse paid true conductor")
                        ratio=paid/F(2**(m+val2(v)))
                    else:
                        c=K=primitive_pair=ratio=None
                    entries.append(dict(u=str(u),v=str(v),support=support,
                                        price=str(paid),K=K,primitive_pair=primitive_pair,
                                        true_conductor_ratio=str(ratio) if ratio is not None else None))
                minimum=min([generic]+[len(q['support']) for q in entries])
                minimum_useful=min([generic]+[len(q['support']) for q in entries if q['v']!='0'])
                bound=4**d>(source+1)*3**(d+1) if a==3 else False
                nonrepeat=len(set(states[:d+2]))==d+2
                require(not (bound and nonrepeat) or minimum>=3,"two-term head exclusion")
                filtration=None
                if normalized:
                    unit_columns=[]
                    for k in range(d+1,m):
                        cleared=[a**counts[k+1]*f[k-j] for j in range(d+1)]
                        require(all(q.denominator==1 for q in cleared),"native prime row clearing")
                        units=[j for j,q in enumerate(cleared) if int(q)%a]
                        expected=next(j for j in range(d+1) if xs[k-j]%2)
                        require(units==[expected],"unique most recent odd unit column")
                        unit_columns.extend(units)
                    D=math.lcm(*(q.denominator for row in Q for q in row))
                    rest=D; power=0
                    while rest%a==0:
                        rest//=a; power+=1
                    filtration=dict(unit_columns=unit_columns,rank_mod_prime=len(set(unit_columns)),
                                    basis_clearing=str(D),native_prime_exponent=power,
                                    other_part=str(rest),other_part_bits=rest.bit_length())
                results.append(dict(source=source,a=a,b=b,d=d,normalized=normalized,
                                    minimum_support=minimum,generic_support=generic,
                                    minimum_useful_support=minimum_useful,filtration=filtration,
                                    directions=entries,source_threshold=bound,initial_nonrepeating=nonrepeat))
    return results


def run():
    rows = []
    native_budget = []
    for source,a,b,ds in [
        (27,3,1,[2,4,8,12,24,26]),
        (871,3,1,[6,8,12,24,26]),
        (63728127,3,1,[14,20,24,26]),
        (5,3,-1,list(range(2,13))),
        (17,3,-1,list(range(3,13))),
        (13,5,1,list(range(2,13))),
        (17,5,1,list(range(3,13))),
    ]:
        states,_,_ = native(source,a,b,2*max(ds))
        for d in ds:
            if not unit_hankel(states,d) or 2**(2*d) <= source:
                continue
            for normalized in [False,True]:
                row=exact_row(source,a,b,d,normalized)
                rows.append(row)
                native_budget.append(native_prime_lift(source,a,b,d,normalized))
                print(json.dumps({k:row[k] for k in ["source","multiplier","offset","d","normalized","paid_price","zero_high_columns","support_lower_relative"]}),flush=True)
    for normalized in [False,True]:
        rows.append(exact_row(27,3,1,4,normalized,modular=True))
        native_budget.append(native_prime_lift(27,3,1,4,normalized,modular=True))
    census=floor_support_census()
    ceiling=ceiling_controls()
    sparse=sparse_directions()
    print(json.dumps(dict(paid_floor_rows=len(rows),source_support_census=len(census),
                         native_budget_successes=sum(r['success'] for r in native_budget),
                         ceiling_quotients=len(ceiling),sparse_spaces=len(sparse))),flush=True)

    require(len(rows)==42 and len(census)==553 and len(ceiling)==13 and len(sparse)==120, "complete dyadic domain")
    require(sum(r["success"] for r in native_budget)==31, "31 successful native-prime floor lifts")
    require(sum(r["filtration"] is not None for r in sparse)==60, "60 normalized prime filtrations")
    return dict(rows=rows,census=census,native_budget=native_budget,ceiling=ceiling,sparse=sparse)
