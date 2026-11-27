"""Exact finite polynomial and content checks; no infinite claim from the grid."""
from fractions import Fraction as F
from math import comb, gcd
from flint import fmpz_mat, fmpq_poly
from .affine import zs, form, v


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)

def rational_mod(a, modulus):
    return a.numerator * pow(a.denominator, -1, modulus) % modulus

def source_residue(bits):
    modulus = 1 << (bits + 1)
    Q = rational_mod(F(64, 243), modulus)
    xs = [rational_mod(F(2**15, 3**13), modulus),
          rational_mod(F(2**13, 3**12), modulus)]
    ts = []
    for x in xs:
        term = qp = 1
        total = 0
        for n in range(bits):
            total = (total + term) % modulus
            term = term * x * qp % modulus
            qp = qp * Q % modulus
            if 3*(n+1)**2 + 10*(n+1) > bits + 1:
                break
        ts.append(total)
    numerator = (1 - 4*ts[0] + 3*ts[1]) % modulus
    require(numerator % 2 == 0, 'even numerator')
    return numerator // 2

def polynomial_det(j, h, states):
    # Clear every matrix row before interpolation. Clearing is a global
    # scalar on the determinant and disappears on complete content division.
    rows_a, rows_b = [], []
    row_den2 = 0
    for r in range(h):
        den = 1
        for s in range(h):
            for z in states[j+r+s]:
                den = den*z.denominator//gcd(den, z.denominator)
        rows_a.append([int(states[j+r+s][0]*den) for s in range(h)])
        rows_b.append([int(states[j+r+s][1]*den) for s in range(h)])
        row_den2 += v(den,2)
    values = [int(fmpz_mat([[rows_b[r][s] + x*rows_a[r][s]
                            for s in range(h)] for r in range(h)]).det())
              for x in range(h+1)]
    poly, basis = fmpq_poly([0]), fmpq_poly([1])
    differences = values[:]
    for k in range(h+1):
        poly += basis*differences[0]
        differences = [differences[i+1]-differences[i]
                       for i in range(len(differences)-1)]
        basis = basis*fmpq_poly([-k, 1])/(k+1)
    coefficients = []
    for c in poly:
        require(int(c.denominator) == 1, 'integral determinant coefficients')
        coefficients.append(int(c.numerator))
    require(any(coefficients), 'nonzero polynomial')
    content = 0
    for c in coefficients:
        content = gcd(content, c)
    primitive = [c//content for c in coefficients]
    # An extra evaluation verifies the interpolation with an unused matrix.
    x = h+2
    check = int(fmpz_mat([[rows_b[r][s] + x*rows_a[r][s]
                         for s in range(h)] for r in range(h)]).det())
    require(sum(c*x**k for k,c in enumerate(primitive))*content == check,
            'independent evaluation of interpolated determinant')
    return primitive, dict(raw_v2_scale=v(content,2)-row_den2,
                           raw_v3_content=v(content,3))

def moment_order(h, offset=1):
    nodes=[]
    for ell in range(1,h+1):
        nodes.append((6*ell+7,3*ell*ell+10*ell))
        nodes.append((6*ell+9,3*ell*ell+12*ell+2))
    nodes.sort()
    return sum(weight+(offset+2*(h-1-r))*node
               for r,(node,weight) in enumerate(nodes[:h]))

def ternary_bound(h,offset=1):
    ls=[min(i//2,(h-1+offset)//3) for i in range(h)]
    return 5*(h-1+offset)*sum(ls)-F(15,2)*sum(x*x for x in ls) \
        -8*h*(h-1+offset)-5*sum(ls)

def annihilator_checks():
    q=F(243,64); alphas=(F(512,6561),F(128,2187))
    values=[]
    partial=F(0)
    for n in range(33):
        partial+=(4*alphas[0]**n-3*alphas[1]**n)/q**comb(n+1,2)
        values.append((2*q**comb(n+1,2),q**comb(n+1,2)*(partial-1)))
    count=0
    for L in range(9):
        transformed=values[:]
        offset=0
        for ell in range(L):
            for alpha in alphas:
                beta=alpha*q**ell
                transformed=[tuple(transformed[k+1][s]-beta*transformed[k][s]
                                   for s in range(2))
                             for k in range(len(transformed)-1)]
                offset+=1
        for k,pair in enumerate(transformed):
            n=k+offset
            measured=min(v(c.numerator,3)-v(c.denominator,3)
                         for c in pair if c)
            bound=5*L*n-F(15,2)*L*L-8*n-5*L
            require(measured >= bound,'ternary row annihilation bound')
            count+=1
    return count

def poly_price(j, h, states, root, bits, base=True):
    coefficients, stats = polynomial_det(j,h,states)
    modulus = 1 << bits
    value = 0
    for c in reversed(coefficients):
        value = (value*root+c) % modulus
    require(value != 0, 'precision inadequate for exact valuation')
    valuation = v(value,2)
    cost = sum(abs(c) for c in coefficients).bit_length()
    if base:
        offset=j-1
        raw_v2=valuation+stats['raw_v2_scale']+13*h*(h+offset)
        require(raw_v2 == moment_order(h,offset), 'moment valuation formula')
        raw_v3=stats['raw_v3_content']-8*h*(h-1+offset)
        require(raw_v3 >= ternary_bound(h,offset), 'full ternary coefficient bound')
    return dict(j=j, h=h, degree=len(coefficients)-1, valuation=valuation,
                height_bits=cost, surplus=valuation-cost,
                surplus_per_degree=F(valuation-cost,len(coefficients)-1).__str__())

def word_residue(word):
    odd, add = 0, 0
    for k,s in enumerate(word):
        if s == 'O':
            add = 3*add + 2**k
            odd += 1
    modulus = 2**len(word)
    return (-add*pow(3**odd,-1,modulus)+1) % modulus

def family_checks():
    out=[]
    for a,b,c,e in [(4,8,1,0),(1,2,1,0),(3,1,2,1),(2,3,0,2)]:
        for stages in (2,3,5):
            p, cc = F(1,2**(a+b)), F(0)
            word=''
            total=F(0)
            prod=F(1)
            for i in range(1,stages+1):
                d=a*i+b; ell=c*i+e; dn=d+a
                aa=F(3**(d+ell),2**(1+2*ell+dn))
                bb=(2-F(3,2)*F(3,4)**ell)/2**dn
                p,cc=aa*p,aa*cc+bb
                prod *= aa; total += bb/prod
                word += 'O'*d + 'E' + 'OE'*ell
            approx=-cc/p
            require(approx == -2**(a+b)*total,'general source telescope')
            residue=rational_mod(approx, 2**len(word))
            require(residue==word_residue(word),'general direct cylinder')
            out.append([a,b,c,e,stages,len(word)])
    return out

def perturbed_states(J,epsilon):
    states={1:(F(1,2**12),F(0))}
    for i in range(1,J):
        aa=F(3**(5*i+8),2**(6*i+13))
        bb=(2-F(3,2)*F(3,4)**i)/2**(4*i+12)
        bb += epsilon(i)*F(1,2**(4*i+14))
        p,b=states[i]
        states[i+1]=(aa*p,aa*b+bb)
    return states

def perturbed_residue(bits,epsilon):
    modulus=1<<bits
    root=source_residue(bits)
    term=rational_mod(F(2**13,3**13),modulus)
    ratio=rational_mod(F(2**21,3**18),modulus)
    Q=rational_mod(F(64,243),modulus)
    for k in range(bits):
        if epsilon(k+1): root=(root-term)%modulus
        term=term*ratio%modulus
        ratio=ratio*Q%modulus
        if 3*(k+1)**2+18*(k+1)+13 >= bits:
            break
    return root

def perturbation_checks():
    out=[]
    for bitsel in ([],[1],[2],[1,2,4,8]):
        p,cc=F(1,2**12),F(0); word=''; delta=F(0); prod=F(1)
        for i in range(1,9):
            aa=F(3**(5*i+8),2**(6*i+13))
            bb=(2-F(3,2)*F(3,4)**i)/2**(4*i+12)
            eps=int(i in bitsel)
            bb += eps*F(1,2**(4*i+14))
            p,cc=aa*p,aa*cc+bb
            prod *= aa
            delta += eps*F(1,2**(4*i+14))/prod
            word += 'O'*(4*i+8)+'E'+'OE'*(i-1)+('EO' if eps else 'OE')
        approx=-cc/p
        orig=zs(9)[9]
        require(approx == -orig[1]/orig[0]-2**12*delta,'perturbed exact telescope')
        require(rational_mod(approx,2**len(word)) == word_residue(word),
                'perturbed direct cylinder')
        out.append(dict(swaps=bitsel, length=len(word)))
    return out

def run():
    states=zs(60)
    contents=[]
    for j,h in [(1,6),(2,6),(9,6),(10,6),(7,8),(10,8),(20,8)]:
        a,b=form(j,h,states)
        den=a.denominator*b.denominator//gcd(a.denominator,b.denominator)
        g=gcd(int(a*den),int(b*den))
        g6=g//(2**v(g,2)*3**v(g,3))
        contents.append(dict(j=j,h=h,content_away_6=str(g6)))
    require(contents[2]['content_away_6'] != contents[3]['content_away_6'],
            'anchor-dependent content counterexample')
    require(3**5 < 2**8 and F(4,3) < F(189,116),'Rochev window certificate')
    ratio=F(512,6561)/F(128,2187); q=F(243,64)
    ratio_orders=[v(ratio.numerator,p)-v(ratio.denominator,p) for p in (2,3)]
    q_orders=[v(q.numerator,p)-v(q.denominator,p) for p in (2,3)]
    require(ratio_orders[0]*q_orders[1]-ratio_orders[1]*q_orders[0] != 0,
            'points are in distinct q cosets')
    result=dict(contents=contents, families=family_checks(),
                perturbations=perturbation_checks(), unnormalized=[],
                ternary_rows_checked=annihilator_checks())
    precision=50000; root=source_residue(precision)
    for h in (2,3,4,6,8,10,12,16):
        row=poly_price(2,h,states,root,precision)
        result['unnormalized'].append(row)
    result['perturbed_prices']=[]
    for name,epsilon in [('powers_of_two',lambda i:int(i&(i-1)==0)),
                         ('alternating',lambda i:i%2),
                         ('thue_morse',lambda i:i.bit_count()%2)]:
        root_eps=perturbed_residue(precision,epsilon)
        states_eps=perturbed_states(60,epsilon)
        # Independent direct prefix checks on each fixed infinite source.
        short=perturbed_states(9,epsilon)[9]
        require(root_eps%2**288 == rational_mod(-short[1]/short[0],2**288),
                'perturbed infinite residue against exact prefix')
        for h in (4,8,12,16):
            row=poly_price(2,h,states_eps,root_eps,precision,base=False)
            row['source']=name
            result['perturbed_prices'].append(row)
    return result
