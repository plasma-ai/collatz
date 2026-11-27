"""Replay complete linear/quadratic contacts and prescribed integer images.

The saved arrays are inputs, never saved verdicts. No lattice reduction is
needed to check their full convolution, evaluated cost, or original roots.
Finite module tests supplement, but do not establish, cofinal normality.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import isqrt
from flint import fmpz_mat, fmpz_poly

from .sources import coefficients, mod_evaluate, v2


def require(condition, message):
    if not condition:
        raise ValueError(message)


def valuation_or_none(value):
    return v2(value) if value else None


def cubic_root(bits):
    value = 1
    for k in range(1, bits):
        if (value**3 + 2*value - 1) % (1 << (k+1)):
            value += 1 << k
    require((value**3 + 2*value - 1) % (1 << bits) == 0, 'Cubic root lift')
    return value


@lru_cache(maxsize=None)
def source(kind, order):
    if kind.startswith(('transition:', 'constant_gap:')):
        parameter = int(kind.split(':')[1])
        result = [1] + [0]*order
        total = gaps = j = 0
        while True:
            depth = j + (max(4, parameter) if kind.startswith('constant_gap:') else 4)
            gap = parameter if kind.startswith('constant_gap:') else (
                1 if total < parameter else 58*depth//100)
            require(1 <= gap <= depth, 'Complete gap')
            total += depth
            if total > order:
                return result
            result[total] = 2**gaps*(2**gap-1)
            gaps += gap
            j += 1
    if kind == 'cubic_bank':
        state = cubic_root(order+2)
        result = []
        for k in range(order+1):
            digit = state % 2
            result.append(digit)
            state = 3*((state-digit)//2) % (1 << (order+1-k))
        require(mod_evaluate(result, order+1) == cubic_root(order+1), 'Cubic bank digits')
        return result
    return coefficients(kind, order)


def convolution(left, right, order):
    result = [0]*(order+1)
    for i, a in enumerate(left[:order+1]):
        if a:
            for j, b in enumerate(right[:order+1-i]):
                if b:
                    result[i+j] += a*b
    return result


def powers(series, degree, order):
    result = [[1]+[0]*order]
    for _ in range(degree):
        result.append(convolution(result[-1], series, order))
    return result


def image_and_norm(polynomials, degree):
    require(all(len(a) == degree+1 for a in polynomials), 'Full coefficient domain')
    require(all(type(c) is int for a in polynomials for c in a), 'Integer coefficients')
    weights = [2**i*3**(degree-i) for i in range(degree+1)]
    image = [sum(c*w for c, w in zip(a, weights)) for a in polynomials]
    norms = [sum(abs(c)*w for c, w in zip(a, weights)) for a in polynomials]
    require(sum(norms) > 0, 'Nonzero formal polynomial')
    return image, norms


def check_contact(polynomials, source_powers, order):
    value = [0]*(order+1)
    for a, f in zip(polynomials, source_powers):
        row = convolution(a, f, order)
        value = [x+y for x, y in zip(value, row)]
    require(not any(value), 'Every full formal contact equation')


def linear_replay(groups):
    counts = Counter()
    for group in groups:
        kind, degree, order = (group[k] for k in ('kind', 'L', 'N'))
        precision = 3*order+100
        f = source(kind, precision)
        eta = mod_evaluate(f, precision)
        modulus = 1 << precision
        images, contacts = [], []
        for row in group['vectors']:
            a_coeff, b_coeff = row['A'], row['B']
            full = convolution(a_coeff, f, order)
            require(full[:degree+1] == b_coeff and not any(full[degree+1:]), 'Linear full contact')
            image, norms = image_and_norm([a_coeff, b_coeff], degree)
            a, b = image
            require([a, b, sum(norms)] == [row['a'], row['b'], row['W']], 'Linear raw image and cost')
            residual = (a*eta-b) % modulus
            contact = valuation_or_none(residual)
            require(contact == row['v'], 'Linear exact residual valuation')
            root = 7*a+b == 0
            require(root == row['bank7_zero'], 'Literal root seven test')
            if contact is None:
                require(kind == 'digit_minus_seven' and root, 'Zero is an exact bank root')
            else:
                require(contact >= order+1, 'Linear formal-to-dyadic contact')
                contacts.append(contact)
            if kind == 'digit_minus_seven':
                require(eta == -7 % modulus, 'Original digit bank')
                counts['digit_bank_roots'] += root
                if not root:
                    require(2**contact <= abs(7*a+b) <= 7*sum(norms), 'Original integer ceiling')
            images.append(image)
            counts['vectors'] += 1
        determinants = [a*d-b*c for (a,b), (c,d) in combinations(images, 2)]
        require(any(determinants), 'Exact image rank two')
        alpha = min(v2(a) for a, _ in images if a)
        beta = min(v2(d) for d in determinants if d)
        contact_min = min(contacts)
        require(contact_min <= beta-alpha, 'Finite-character determinant precision')
        short_precision = beta-alpha+1
        short_bank = mod_evaluate(source(kind, short_precision), short_precision)
        require(min(v2(r) for a,b in images
                    if (r := (a*short_bank-b) % (1 << short_precision))) == contact_min,
                'Finite prefix computes the minimum contact')
        counts['groups'] += 1
    require(counts == {'groups':11, 'vectors':257, 'digit_bank_roots':24}, 'Linear retained scope')


def quadratic_replay(groups):
    counts = Counter()
    cubic = fmpz_poly([-1,2,0,1])
    for group in groups:
        kind, degree, order = (group[k] for k in ('kind', 'L', 'N'))
        precision = 4*order+100
        f = source(kind, precision)
        source_powers = powers(f, 2, order)
        eta, modulus = mod_evaluate(f, precision), 1 << precision
        images = []
        known = {'digit_minus_seven':-7, 'plus_cycle':-1}.get(kind)
        if known is not None:
            require(eta == known % modulus, 'Quadratic original control bank')
        for row in group['rows']:
            polynomials = row['P']
            require(len(polynomials) == 3, 'Quadratic chart')
            check_contact(polynomials, source_powers, order)
            image, norms = image_and_norm(polynomials, degree)
            require(image == row['image'] and norms == row['norms'] and sum(norms) == row['W'],
                    'Quadratic literal image and cost')
            bank7 = sum(c*(-7)**j for j,c in enumerate(image))
            bank1 = sum(c*(-1)**j for j,c in enumerate(image))
            require(bank7 == row['bank7'] and bank1 == row['bank_plus'], 'Preserved original roots')
            residual = sum(c*pow(eta,j,modulus) for j,c in enumerate(image)) % modulus
            contact = valuation_or_none(residual)
            require(contact == row['v'], 'Quadratic exact residual valuation')
            if contact is None:
                require(known is not None and sum(c*known**j for j,c in enumerate(image)) == 0,
                        'Infinite contact is an exact original root')
            else:
                require(contact >= order+1, 'Quadratic formal-to-dyadic contact')
                if known is not None:
                    value = sum(c*known**j for j,c in enumerate(image))
                    paid = sum(n*abs(known)**j for j,n in enumerate(norms))
                    require(2**contact <= abs(value) <= paid, 'Quadratic integer ceiling')
            discriminant = None
            irreducible = False
            if any(polynomials[2]):
                at_one = [sum(a) for a in polynomials]
                discriminant = at_one[1]**2-4*at_one[0]*at_one[2]
                irreducible = discriminant < 0 or isqrt(discriminant)**2 != discriminant
            require(discriminant == row['discriminant_at_one'] and irreducible == row['irreducible'],
                    'Formal irreducibility certificate, without a specialization inference')
            if kind == 'cubic_bank':
                resultant = int(fmpz_poly(image).resultant(cubic))
                paid = sum(2**j*n for j,n in enumerate(norms))
                require(resultant != 0 and resultant % (1 << contact) == 0
                        and abs(resultant) <= paid**3, 'Cubic conjugate norm bound')
            if kind.startswith('constant_gap:'):
                blocked = [3] if kind == 'constant_gap:2' else [3,5]
                for prime in blocked:
                    require(all(c % prime == 0 for c in f[1:]) and sum(image) % prime == 0,
                            'Fixed-prime alphabet obstruction')
            images.append(image)
            counts['vectors'] += 1
            counts['formally_irreducible'] += irreducible
            counts['digit_bank_roots'] += kind == 'digit_minus_seven' and bank7 == 0
            counts['cycle_bank_roots'] += kind == 'plus_cycle' and bank1 == 0
        require(fmpz_mat(images).rank() == group['image_rank'], 'Exact quadratic image rank')
        counts['groups'] += 1
    require(counts == {'groups':11, 'vectors':173, 'formally_irreducible':100,
                       'digit_bank_roots':17, 'cycle_bank_roots':48}, 'Quadratic retained scope')


def adaptive_replay(groups, quadratic_groups):
    lookup = {(g['kind'],g['L'],g['N']):g for g in quadratic_groups}
    checked = deficient = 0
    margins = {('tm',24):20, ('tm',40):35, ('tm',60):56, ('shallow',32):5,
               ('subcritical_log',32):3, ('constant_gap:2',32):25,
               ('constant_gap:4',40):18, ('cubic_bank',32):25,
               ('digit_minus_seven',8):3, ('digit_minus_seven',40):3}
    for group in groups:
        kind, degree, order = (group[k] for k in ('kind', 'L', 'N'))
        original = lookup[kind,degree,order]
        if group['rank'] != 3:
            require(kind == 'plus_cycle' and group['rank'] == original['image_rank'] == 2,
                    'Retained deficient cycle image')
            deficient += 1
            continue
        chosen, cs = group['chosen'], group['coefficients']
        require(len(set(chosen)) == len(cs) == 3, 'Three input images')
        rows = [original['rows'][i] for i in chosen]
        delta = int(fmpz_mat([r['image'] for r in rows]).det())
        prime = group['prime']
        require(delta == group['determinant'] != 0 and delta % prime != 0, 'Paid determinant')
        require(prime > 2 and all(prime % d for d in range(2,isqrt(prime)+1)), 'Odd prime')
        require(prime <= 4*((2*abs(delta)).bit_length()+2)**2, 'Elementary variable-prime bound')
        require(all(2*abs(c) < prime for c in cs), 'Balanced integer coefficients')
        nonresidue = group['nonresidue']
        require(all(t*t % prime != nonresidue for t in range(prime)), 'Quadratic nonresidue')
        polynomials = [[sum(c*r['P'][j][i] for c,r in zip(cs,rows))
                        for i in range(degree+1)] for j in range(3)]
        require(polynomials == group['P'], 'Literal polynomial combination')
        check_contact(polynomials, powers(source(kind,order),2,order), order)
        image, norms = image_and_norm(polynomials, degree)
        require(image == group['image'] and norms == group['norms'] and sum(norms) == group['W'],
                'Full adaptive image and cost')
        require(sum(norms) < 2**(order+1-margins[kind,degree]), 'Exact displayed margin bound')
        upper = sum(abs(c)*r['W'] for c,r in zip(cs,rows))
        require(upper == group['paid_combination_upper'] and sum(norms) <= upper
                and 2*upper < prime*sum(r['W'] for r in rows), 'Paid combination bound')
        require([c % prime for c in image] == [-nonresidue % prime,0,1], 'Prescribed nonsplit image')
        require(all(sum(c*t**j for j,c in enumerate(image)) % prime != 0 for t in range(prime)),
                'All integer residue classes excluded')
        if kind == 'digit_minus_seven':
            value = sum(c*(-7)**j for j,c in enumerate(image))
            paid = sum(n*7**j for j,n in enumerate(norms))
            require(2**(order+1) <= abs(value) <= paid, 'Root escape pays the digit-bank ceiling')
        checked += 1
    require((checked,deficient) == (10,1), 'Adaptive retained scope')


def module_updates():
    def trim(polynomial):
        while len(polynomial) > 1 and polynomial[-1] == 0:
            polynomial.pop()
        return polynomial

    def subtract(left, right, scalar, prime):
        return trim([((left[i] if i < len(left) else 0)
                     - scalar*(right[i] if i < len(right) else 0)) % prime
                     for i in range(max(len(left),len(right)))])

    def multiply(left, right, prime):
        return trim([c % prime for c in convolution(left,right,len(left)+len(right)-2)])

    def degree(vector):
        return max(map(len,vector))-1

    def discrepancy(vector, series, order, prime):
        a,b = vector
        return (sum(a[i]*series[order-i] for i in range(min(order+1,len(a))))
                - (b[order] if order < len(b) else 0)) % prime

    def run(series, prime):
        basis = [[[1],[0]],[[0],[1]]]
        for n in range(len(series)):
            ds = [discrepancy(e,series,n,prime) for e in basis]
            available = [i for i,d in enumerate(ds) if d]
            require(bool(available), 'Nonzero discrepancy exists')
            pivot = min(available,key=lambda i:degree(basis[i]))
            other = 1-pivot
            scalar = ds[other]*pow(ds[pivot],-1,prime) % prime
            basis[other] = [subtract(basis[other][j],basis[pivot][j],scalar,prime) for j in range(2)]
            basis[pivot] = [trim([0]+a) for a in basis[pivot]]
            require(sum(map(degree,basis)) == n+1, 'Reduced degree sum')
            require(all(discrepancy(e,series,k,prime) == 0 for e in basis for k in range(n+1)),
                    'Basis full contact')
            determinant = subtract(multiply(basis[0][0],basis[1][1],prime),
                                   multiply(basis[0][1],basis[1][0],prime),1,prime)
            require(len(determinant) == n+2 and not any(determinant[:-1]) and determinant[-1],
                    'Basis determinant is a nonzero monomial')
        return basis

    for word in range(1024):
        run([(word >> j) & 1 for j in range(10)],2)
    basis = run([1]+[0]*10+[1]+[0]*6,1009)
    require(sorted(map(degree,basis)) == [7,11], 'Expected-dimension counterexample degrees')
    require(sum(max(0,11-degree(e)) for e in basis) == 4, 'Expected dimension four')
    require(all(e[0] == e[1] for e in basis if degree(e) <= 10),
            'Only equal-component images fit degree ten')


def specialization_counterexample():
    polynomials = [[0,1,0,2,1,-1,4,1], [1,-2,1,-3,-1,4,-5,-1], [-1,1,-1,2,0,-1,1,1]]
    check_contact(polynomials, powers(source('digit_minus_seven',20),2,20), 20)
    image, norms = image_and_norm(polynomials, 7)
    require(image == [3794,-2069,-373] and sum(norms) == 21582, 'Counterexample raw coefficients')
    require(49*sum(norms) == 1057518 < 2**21, 'Counterexample full integer-bank cost')
    require(sum(c*(-7)**j for j,c in enumerate(image)) == 0, 'Original root retained')
    at_one = [sum(a) for a in polynomials]
    require(at_one[1]**2-4*at_one[0]*at_one[2] == -28, 'Formal irreducibility')


def growing_branches():
    outer = [(5,False,{0:1}), (11,False,{2:2}), (17,False,{5:2,6:2}),
             (17,True,{5:2,6:-2}), (23,False,{10:4,11:4}), (23,True,{10:4,11:-4})]
    limit = 6000
    expected = [2*c for c in source('tm',limit)]
    for size in (1,4,16):
        total = [1]+[0]*limit
        degree = content = x_exp = y_exp = extra = 0
        for phase,signed,polynomial in outer:
            for r in range(size):
                eps = -1 if signed and r.bit_count() % 2 else 1
                shift = 12*r*r+phase*r
                degree = max(degree,max(polynomial)+shift)
                content += 16**r*sum(abs(v) for v in polynomial.values())
                kappa = 24*size*r+phase*size
                x_exp += 12*size*size
                y_exp += kappa
                extra += 4*size
                n = 0
                while 12*size*size*n*n+kappa*n+shift+min(polynomial) <= limit:
                    sign = -1 if signed and n.bit_count() % 2 else 1
                    exponent = 12*size*size*n*n+kappa*n+shift
                    for offset,coefficient in polynomial.items():
                        if exponent+offset <= limit:
                            total[exponent+offset] += coefficient*eps*sign*16**(r+size*n)
                    n += 1
        require(total == expected, 'All original TM coefficients through degree 6000')
        require(degree == 12*size*size-size and content == 27*(16**size-1)//15,
                'Literal branch degree and coefficient height')
        require((x_exp,y_exp,extra) == (72*size**3,72*size**3+24*size*size,24*size*size),
                'All branch-point denominator and numerator charges')
