"""Exact author evidence for complete-source branching specialization.

Default: replay 225 homogeneous, 46 weighted, 257 full linear and 173
quadratic polynomial certificates, with ten prescribed quadratic images;
check the ordinary-integer packing inequalities, complete-word controls,
actual cycles, cubic resultant bounds and finite theta constructions.
Also replay 66 bivariate and 27 univariate specialization contacts,
prescribed-support integer banks, exact maximal-order determinants,
complete-word quadratic transports and conjugate denominator controls.
Integer/Fraction/FLINT arithmetic decides checks. Displayed logarithms in
optional discovery routines are not used to certify a surplus.
No finite check proves a cofinal height theorem, L8888, or L527.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd
from pathlib import Path
import json
import sys

REPO = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
sys.path.insert(0, str(REPO))
from tools import Checker, evidence_parser
from flint import fmpz_mat, fmpz_poly
from util.sources import coefficients, bank_mod, logarithmic_word, mod_evaluate, sparse_bank, v2
from util.kernel import chain_control
from util import theta, differences, contact, specialization
from util.weighted import section

ASSETS = Path(__file__).parent / 'assets'
Q = Fraction(2, 3)


def require(condition, message):
    if not condition:
        raise ValueError(message)


@lru_cache(maxsize=None)
def weights(degree):
    return [2**j * 3**(degree - j) for j in range(degree + 1)]


def replay(rows, homogeneous):
    counts = Counter()
    kinds = Counter()
    signatures = set()
    for row in rows:
        kind, degree, order, cutoff = (row[k] for k in ('kind', 'L', 'N', 'J'))
        a_coeff, b_coeff = row['A'], row['B']
        require(len(a_coeff) == len(b_coeff) == degree + 1, 'Coefficient domain')
        require(all(type(x) is int for x in a_coeff + b_coeff), 'Integer coefficients')
        signature = kind, degree, order, tuple(a_coeff), tuple(b_coeff)
        if homogeneous:
            require(signature not in signatures, 'Duplicated homogeneous certificate')
        signatures.add(signature)
        source = coefficients(kind, order)
        convolution = [sum(a_coeff[j] * source[n-j] for j in range(min(n, degree)+1))
                       for n in range(order+1)]
        require(convolution[:degree+1] == b_coeff and not any(convolution[degree+1:]),
                'Complete original contact equations')
        require(not any(a_coeff[1:cutoff+1]), 'Prescribed missing low coefficients')
        w = weights(degree)
        a = sum(c * weight for c, weight in zip(a_coeff, w))
        b = sum(c * weight for c, weight in zip(b_coeff, w))
        cost = sum((abs(c) + abs(d)) * weight for c, d, weight in zip(a_coeff, b_coeff, w))
        require(cost > 0, 'Nonzero source norm')
        content = gcd(a, b)
        require(content > 0, 'Nonzero image pair')
        variation = sum(abs(a_coeff[j]) * w[j] for j in range(1, degree+1))
        near = variation < a_coeff[0] * 3**degree
        require(near == row['near_constant'], 'Near-constant certificate')
        require((a*b > 0) == row['positive_pair'], 'Exact image signs')
        if near:
            require(a > 0 and b > 0, 'Finite positive-sign implication')
        if a_coeff[0] > 0:
            finite = Fraction(sum(c * weight for c, weight in zip(source, w)), 3**degree)
            variation_ratio = Fraction(variation, a_coeff[0] * 3**degree)
            require(cost <= a_coeff[0]*(1+variation_ratio)*3**degree*(1+finite),
                    'Full coefficient convolution norm bound')
        if homogeneous:
            require(a_coeff[0] == row['constant'] >= 0, 'Paid constant coordinate')
            height = max(map(abs, a_coeff))
            require(height == row['height'], 'Ordinary coefficient height')
            require([a,b] == row['image'] and content == row['image_content'], 'Raw image')
            simple = (degree-cutoff)*height*2**(cutoff+1) < a_coeff[0]*3**(cutoff+1)
            require(simple == row['simple_guard'] and (not simple or near), 'Crude finite guard')
            evaluated_a, evaluated_b = a, b
            regular = {('per2',80):(1,320,8), ('per2',160):(2,4032,16),
                       ('per2',240):(3,39808,25), ('tm',80):(1,256,8),
                       ('tm',160):(3,8960,16), ('tm',240):(9,114688,23),
                       ('tm',320):(1,367616,36), ('tm',480):(40,13037568,49)}
            if (kind,degree) in regular:
                constant, expected_height, surplus = regular[kind,degree]
                require(a_coeff[0] == constant and height == expected_height, 'Regular table witness')
                require(2**(order+1-surplus) > cost and near, 'Exact table surplus')
                if degree >= 160:
                    require(simple and height**10 <= 2**degree, 'Large regular simple guard')
            if kind == 'tm':
                require(height**10 <= 2**degree, 'Finite strict-TM height bound')
                require(near and 2**(order+1) > cost, 'TM raw paid surplus')
        else:
            require(a_coeff[0] == 1, 'Prescribed unit constant')
            require(content == row['full_image_content'], 'Whole image content')
            require([a//content,b//content] == row['primitive_image'], 'Primitive image')
            evaluated_a, evaluated_b = a//content, b//content
        precision = 4*order+256
        eta = bank_mod(kind, precision)
        known = {'digit_minus_seven':-7, 'sparse_bank':-7, 'plus_cycle':-1}.get(kind)
        is_root = known is not None and known*a-b == 0
        if known is not None:
            require(eta == known % (1 << precision), 'Original control bank')
        residual = (evaluated_a*eta-evaluated_b) % (1 << precision)
        contact = row['exact_contact']
        if contact is None:
            require(is_root and residual == 0, 'Exact bank root, not a precision cutoff')
        else:
            require(residual != 0 and v2(residual) == contact, 'Exact dyadic contact')
            require(contact >= order+1-(0 if homogeneous else v2(content)),
                    'Formal-to-dyadic contact')
        if known is not None and not is_root:
            value = evaluated_a*known-evaluated_b
            paid = Fraction(cost, 1 if homogeneous else content)
            require(2**v2(value) <= abs(value) <= max(1,abs(known))*paid, 'Integer ceiling')
        if not homogeneous and kind == 'subcritical_log':
            require((degree,order,cutoff,contact) == (80,136,16,201)
                    and cost < content*2**147 and not near, 'Logarithmic finite sign instance')
        if is_root:
            require(not near and a*b <= 0, 'Preserved zero fails sign guard')
        if homogeneous:
            require(is_root == row['bank_zero'], 'Root flag')
        elif a*b > 0:
            require(contact is not None and content*2**contact > cost, 'Weighted exact surplus')
        counts['witnesses'] += 1
        counts['bank_roots'] += int(is_root)
        counts['same_sign'] += int(a*b > 0)
        counts['near_constant'] += int(near)
        kinds[kind] += 1
    print(json.dumps({'family':'homogeneous' if homogeneous else 'weighted',
                      'counts':dict(counts),'kinds':dict(kinds)},sort_keys=True))
    if homogeneous:
        require(counts['witnesses'] == 225 and counts['bank_roots'] == 209
                and counts['same_sign'] == 16 and counts['near_constant'] == 14, 'Homogeneous scope')
        require(kinds['tm'] == 5 and kinds['per2'] == 3, 'Eight regular witnesses')
    else:
        require(counts['witnesses'] == 46 and counts['bank_roots'] == 9
                and counts['same_sign'] == 36, 'Weighted scope including logarithmic control')


def covering_tests():
    tested = 0
    for kind in ('per2','tm'):
        for degree in (80,160,240,320,480):
            cutoffs = (degree//10,degree//5) if degree <= 240 else (degree//5,)
            for cutoff in cutoffs:
                row = section(kind,degree,17*degree//10,False,cutoff)
                require(row.get('integer_section',False), 'Integral restricted section')
                require(row.get('covering_guarantees_near_constant',False)
                        and row.get('near_constant',False), 'Restricted exact covering bound')
                require(row.get('positive_pair',False), 'Covered image signs')
                tested += 1
    require(tested == 16, 'Sixteen regular restricted covering cases')


def orbit_runs(n):
    while n % 2 == 0:
        n //= 2
    seen, rows, clock = set(), [], 0
    while n not in seen:
        require(len(rows) < 10000, 'Finite test termination guard')
        seen.add(n)
        depth = v2(n+1)
        rows.append((n,depth,clock))
        even = 3**depth*((n+1)//2**depth)-1
        gap = v2(even)
        require(gap >= 1, 'Complete even gap')
        n = even//2**gap
        clock += depth+gap
    return rows


def packing():
    tested = 0
    for n in list(range(1,501))+[6171,77031,837799]:
        rows = orbit_runs(n)
        choices = []
        maximum = max(y for y,d,t in rows)
        for i,(_,depth,clock) in enumerate(rows):
            j = max(range(i,len(rows)),key=lambda k:3*rows[k][1]-2*rows[k][2])
            choices.append(j)
            require(4*(j-i) <= 3*(rows[j][1]-depth), 'Witness coverage distance')
        grouped = Counter(choices)
        require(all(c <= 3*rows[j][1]//4+1 for j,c in grouped.items()), 'Witness capacity')
        for depth in range(1,max(d for y,d,t in rows)+1):
            covered = sum(rows[j][1] >= depth for j in choices)
            direct = sum(3*rows[j][1]//4+1 for j in grouped if rows[j][1] >= depth)
            require(covered <= direct <= Fraction((maximum+1)*(3*depth+7),4*2**depth),
                    'Finite packing inequality')
            tested += 1
    require(tested == 1855, 'Packing domain: 503 orbits and 1855 inequalities')
    for maximum in range(1,1000):
        for depth in range(1,11):
            lhs = sum(Fraction(3*v2(y+1),4)+1 for y in range(1,maximum+1)
                      if v2(y+1) >= depth)
            require(lhs <= Fraction((maximum+1)*(3*depth+7),4*2**depth),
                    'Ordinary integer progression count')


def word_controls():
    for precision in (120,240,480,960):
        require(mod_evaluate(sparse_bank(precision),precision) == -7 % (1 << precision),
                'Sparse negative bank')
    for beta in (0,2):
        finite = Fraction(1)
        for j,(depth,gap,total,gaps) in enumerate(logarithmic_word(256,beta)):
            scale = 2**gaps*Q**total
            require(Fraction(1,2*(j+1)**beta) < scale <= Fraction(1,(j+1)**beta),
                    'Logarithmic source scale')
            require(1 <= gap <= depth, 'Logarithmic gap')
            if beta == 0:
                require(2**depth*scale-finite <= 65536, 'Pointwise-size control')
            following = 2**(gaps+gap)*Q**(total+depth)
            finite += following*(1-Fraction(1,2**gap))
    # Reindexing of two complete Thue-Morse branch levels.
    for n in range(1024):
        for j in range(4):
            require((-1)**((4*n+j).bit_count()%2)
                    == (-1)**(n.bit_count()%2)*(-1)**(j.bit_count()%2), 'TM sign splitting')
            require((4*n+j)**2 == 16*n*n+8*j*n+j*j, 'TM exponent splitting')
    require(chain_control()['minimum_height_if_constant_nonzero'] == 2**32,
            'Nonnegative unit-pivot chain control')


def cyclic_controls():
    for multiplier,offset,start,word in (
        (3,1,1,[(1,1)]),(3,-1,5,[(2,1)]),
        (3,-1,17,[(4,1),(3,3)]),(5,1,1,[(2,3)])):
        value,odd,even,finite = start,0,0,Fraction(1)
        q = Fraction(2,multiplier)
        for depth,gap in word:
            for _ in range(depth):
                require(value%2 == 1, 'Actual cyclic odd step')
                value = (multiplier*value+offset)//2
            for _ in range(gap):
                require(value%2 == 0, 'Actual cyclic even step')
                value //= 2
            odd += depth
            finite += 2**even*(2**gap-1)*q**odd
            even += gap
        scale = 2**even*q**odd
        require(value == start and (finite-scale)/(1-scale) == -offset*(multiplier-2)*start,
                'Cyclic original-bank identity')
    require(Fraction(9*(7-7),4096) == 0, 'Retained Delta root seven')


def cubic():
    polynomial = fmpz_poly([-1,2,0,1])
    eta = 1
    for k in range(1,1000):
        if int(polynomial(eta)) % (1 << (k+1)):
            eta += 1 << k
    require(int(polynomial(eta)) % (1 << 1000) == 0, 'Cubic Hensel root')
    for precision in (60,120,240,480,960):
        modulus = 1 << precision
        basis = [[modulus,0,0],[-eta%modulus,1,0],[-eta*eta%modulus,0,1]]
        reduced = fmpz_mat([[r[0],3*r[1],9*r[2]] for r in basis]).lll()
        for i in range(3):
            require(int(reduced[i,1])%3 == int(reduced[i,2])%9 == 0, 'Cubic coefficient lattice')
            cs = [int(reduced[i,0]),int(reduced[i,1])//3,int(reduced[i,2])//9]
            value = fmpz_poly(cs)
            resultant = int(value.resultant(polynomial))
            norm = sum(abs(c)*3**j for j,c in enumerate(cs))
            require(any(cs) and int(value(eta))%modulus == 0, 'Cubic precision')
            require(resultant != 0 and resultant%modulus == 0 and abs(resultant) <= norm**3,
                    'Cubic norm ceiling')


def coupled_tests():
    theta.product_identity(30)
    theta.formal_h1(160)
    for r,m in ((12,6),(24,14),(40,22),(64,36)):
        theta.exact_simultaneous(r,m)
    for r,m in ((6,4),(12,8),(24,16),(36,24)):
        theta.conjugate_forms(r,m)
    for total in (16,24,32,48):
        theta.product_pade(total)
    for precision in (120,240,480):
        theta.aw_product(precision)


def difference_tests():
    precision = 30000
    eta = theta.value_mod(precision)
    tested = 0
    for r,m in ((12,6),(20,12),(32,18)):
        hmax = min(m,r//2)
        sources = [differences.source(r+i,m) for i in range(hmax+1)]
        base = None
        for upper in (False,True):
            for h in range(hmax+1):
                cs = differences.difference_weights(h,upper,m)
                a = sum((c*sources[i][0] for i,c in enumerate(cs)),differences.zero)
                b = sum((c*sources[i][1] for i,c in enumerate(cs)),differences.zero)
                row = differences.assess(a,b,eta,precision)
                require(row.get('positive_pair',False), 'Shift-filter nonzero signs')
                # Compare full cost/precision using exact integer powers, not rounded ratios.
                degree = row['degree']
                monomial = row['monomial_deflation']
                aa,bb = a.right_shift(monomial),b.right_shift(monomial)
                numerator = int((fmpz_poly([abs(c) for c in aa.coeffs()])(differences.q)
                                 + fmpz_poly([abs(c) for c in bb.coeffs()])(differences.q))*3**degree)
                content = gcd(int(aa(differences.q)*3**degree),int(bb(differences.q)*3**degree))
                ratio = Fraction(numerator,content)
                require(ratio > 2**row['contact'], 'Shift-filter paid deficit')
                power = 64
                lower = Fraction((ratio.numerator**power).bit_length()-1
                                 -(ratio.denominator**power).bit_length(),power)
                upper_bound = lower+Fraction(2,power)
                if h == 0:
                    base = upper_bound,row['contact']
                else:
                    require(base[0]*row['contact'] <= lower*base[1],
                            'No tested filter improves ratio, with exact log intervals')
                tested += 1
    require(tested == 70, 'Complete shift-filter box')


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    checker = Checker()
    quadratic_groups = json.loads((ASSETS/'quadratic_contacts.json').read_text())
    specialized = json.loads((ASSETS/'specialization_contacts.json').read_text())
    stages = [
        ('225 homogeneous certificates, preserving 209 bank roots',
         lambda:replay(json.loads((ASSETS/'homogeneous.json').read_text()),True)),
        ('46 weighted certificates, preserving nine bank roots',
         lambda:replay(json.loads((ASSETS/'weighted.json').read_text()),False)),
        ('16 regular restricted integral covering cases',covering_tests),
        ('ordinary pd coverage and 9990 progression counts',packing),
        ('complete words, sparse bank, branching and hyperplane controls',word_controls),
        ('actual cyclic controls and original affine root',cyclic_controls),
        ('15 cubic precision and resultant tests',cubic),
        ('coupled Gaussian, trace and theta-product first tests',coupled_tests),
        ('70 full-cost shift-filter tests',difference_tests),
        ('257 full linear contacts, finite characters and 24 original roots',
         lambda:contact.linear_replay(json.loads((ASSETS/'linear_contacts.json').read_text()))),
        ('1024 binary module prefixes and the expected-dimension counterexample',contact.module_updates),
        ('173 quadratic contacts, cubic norms and 65 original roots',
         lambda:contact.quadratic_replay(quadratic_groups)),
        ('ten variable-prime images and the deficient cycle image',
         lambda:contact.adaptive_replay(json.loads((ASSETS/'adaptive_images.json').read_text()),
                                        quadratic_groups)),
        ('degree-seven formally irreducible original-bank counterexample',contact.specialization_counterexample),
        ('three complete growing TM expansions through degree 6000',contact.growing_branches),
        ('66 full bivariate contacts, mixed jets, exact roots and root denominators',
         lambda:specialization.replay_bivariate(specialized['bivariate'])),
        ('27 univariate Newton certificates, preserving all five exact bank roots',
         lambda:specialization.replay_univariate(specialized['univariate'])),
        ('prescribed-support integer banks and nine exact maximal-order tests',
         lambda:specialization.analytic_controls(specialized['orders'])),
        ('84 full-word transports, conjugate controls and paid counting geometry',
         specialization.algebra_controls),
    ]
    for name,function in stages:
        try:
            function()
        except Exception as error:
            checker.check(name,False,repr(error))
        else:
            checker.check(name,True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
