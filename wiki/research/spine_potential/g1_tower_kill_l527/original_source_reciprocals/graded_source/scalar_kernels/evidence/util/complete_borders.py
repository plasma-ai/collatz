"""Whole contact borders, exact image fibers and source-value index splitting.

Author-recorded exact finite checks. Neither formal source is asserted to be an
infinite ordinary integer orbit. No shortest-lift or cofinal estimate claimed.
"""
from fractions import Fraction
from math import comb, gcd
from pathlib import Path
import importlib.util
import json
import time

from flint import fmpz_mat

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('triangular', HERE/'triangular_image.py')
t = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t)
p = t.p
CHECKS = 0
from tools import Checker, evidence_parser
CHECKER = Checker(quiet=True)
OUTPUT = HERE.parent / "output"


def need(ok, message):
    global CHECKS
    CHECKS += 1
    if not CHECKER.check(message, bool(ok)):
        raise ArithmeticError(message)


def hnf(basis, width):
    return t.rows(fmpz_mat(basis).hnf()) if basis else []


def kernel(columns, width):
    if not columns:
        return []
    mat = fmpz_mat(columns)
    h, u = mat.hnf(transform=True)
    need(u*mat == h, 'integer kernel transformation')
    out = [[int(u[i,j]) for j in range(len(columns))]
           for i in range(len(columns)) if not any(h[i,j] for j in range(width))]
    need(len(out) == len(columns)-mat.rank(), 'whole rational nullity')
    if out:
        primitive = t.rows(fmpz_mat(out).transpose().hnf())
        need(primitive == [[int(i==j) for j in range(len(out))] for i in range(len(out))],
             'whole integer kernel saturated')
    return out


def combination(v, rows, width):
    return [sum(x*r[j] for x,r in zip(v, rows)) for j in range(width)]


def member(vector, basis):
    rest = list(vector)
    for row in basis:
        pivot = next(i for i,x in enumerate(row) if x)
        q,r = divmod(rest[pivot], row[pivot])
        if r:
            return False
        rest = [x-q*y for x,y in zip(rest,row)]
    return not any(rest)


def odd_image(image, width):
    if len(image) != width:
        return None
    a = p.v2(abs(int(fmpz_mat(image).det())))
    out = hnf(image+[[2**a*int(i==j) for j in range(width)] for i in range(width)], width)
    need(abs(int(fmpz_mat(out).det())) == 2**a, 'whole odd saturation')
    return out


def contact(d, s, N, columns, variables):
    ker = kernel([v[:N] for v in columns], N)
    images = [t.image_row(v, variables, d, s) for v in ker]
    image = hnf(images, d+1)
    return dict(kernel=ker, image=image, odd=odd_image(image,d+1))


def blocks(d, s, cap, kind, seed):
    fs,gs = t.source(kind,cap,seed)
    powers = [p.pow_series(gs,j,cap) for j in range(d+1)]
    variables = [(j,i) for j in range(d+1) for i in range(s+j+1)]
    columns = [[powers[j][k-i] if k>=i else 0 for k in range(cap)]
               for j,i in variables]
    return fs,gs,variables,columns


def value_order(poly, kind, seed):
    if kind == 'actual':
        value = p.eval_poly(poly,seed+1)
        return None if value == 0 else p.v2(value)
    precision = 256
    while True:
        rho = p.source_residue(precision,kind)
        value = p.eval_poly(poly,rho) % 2**precision
        if value:
            return p.v2(value)
        precision *= 2
        need(precision <= 8192, 'source order resolved at finite precision')


def root_data(image, C):
    values = [p.eval_poly(v,C) for v in image]
    delta = gcd(*values)
    if not delta:
        return {'delta': 0}
    ker = kernel([[v] for v in values], 1)
    quotients = []
    for v in ker:
        poly = combination(v,image,len(image[0]))
        quotient = [0]*(len(poly)-1)
        current = poly[-1]
        for k in range(len(poly)-2,-1,-1):
            quotient[k] = current
            current = poly[k]+C*current
        need(current == 0, 'entire root lattice divided by the same X-C')
        quotients.append(quotient)
    qb = hnf(quotients,len(image[0])-1)
    need(len(qb) == len(image[0])-1, 'full rank of the root quotient')
    return {'delta': delta, 'root_det': abs(int(fmpz_mat(qb).det()))}


def jet_data(image, kind, seed):
    a = p.v2(abs(int(fmpz_mat(image).det())))
    rho = seed+1 if kind == 'actual' else p.source_residue(a+1,kind)
    precision = a+1
    def orders(poly):
        ans = []
        for r in range(len(poly)):
            value = sum(comb(k,r)*poly[k]*pow(rho,k-r,2**precision)
                        for k in range(r,len(poly))) % 2**precision
            ans.append(p.v2(value) if value else precision)
        return ans
    valuations = [orders(v) for v in image]
    exponents = [min(v[r] for v in valuations) for r in range(len(image))]
    need(sum(exponents) <= a, 'separate Hasse jets define a superlattice of the full image')
    normalized = []
    for poly in image:
        jet = [sum(comb(k,r)*poly[k]*rho**(k-r) for k in range(r,len(poly)))
               for r in range(len(poly))]
        need(all(x % 2**e == 0 for x,e in zip(jet,exponents)), 'normalized complete Hasse row integral')
        normalized.append([x//2**e for x,e in zip(jet,exponents)])
    mixed = hnf(normalized,len(image))
    need(abs(int(fmpz_mat(mixed).det())) == 2**(a-sum(exponents)),
         'mixed jet lattice retains the entire residual binary index')
    for poly in image:
        jet = [sum(comb(k,r)*poly[k]*rho**(k-r) for k in range(r,len(poly)))
               for r in range(len(poly))]
        need(member([x//2**e for x,e in zip(jet,exponents)],mixed), 'entire original image maps into mixed jets')
    return {'exponents':exponents,'index_bits':a,'missing_index_bits':a-sum(exponents),
            'rho_modulus_bits':precision,'rho':str(rho),
            'mixed_jet_hnf':mixed}, orders


def priced_value_one(image, jets, C):
    """Exact value 2^E, then paid reduction by an explicit root sublattice."""
    e = jets['exponents']
    eta = jets['mixed_jet_hnf'][0]
    d = len(image)-1
    need(eta[0] == 1, 'full odd image has the primitive normalized value ideal')
    raw = [sum(2**e[r]*eta[r]*comb(r,k)*(-C)**(r-k) for r in range(k,d+1))
           for k in range(d+1)]
    need(member(raw,image) and p.eval_poly(raw,C) == 2**e[0],
         'mixed-jet section has exactly the first positive value')
    b = jets['missing_index_bits']+max(e[1:])
    for k in range(d):
        root = [0]*(d+1)
        root[k],root[k+1] = -C*2**b,2**b
        need(member(root,image), 'entire paid root correction sublattice is present')
    reduced = raw[:]
    den = C*2**b
    for k in range(d):
        q = (2*reduced[k]+den)//(2*den)
        reduced[k] -= q*den
        reduced[k+1] += q*2**b
        need(2*abs(reduced[k]) <= den, 'balanced coefficient reduction')
    need(member(reduced,image) and p.eval_poly(reduced,C) == 2**e[0],
         'complete correction preserves exact nonzero original value')
    norm = sum(map(abs,reduced))
    lower = Fraction(2**e[0],C**d)
    upper = lower+Fraction(2**b,2)*(d*C+Fraction(C,C-1))
    need(lower <= norm <= upper, 'explicit complete selected-value norm interval')
    primitive,content = p.primitive(reduced)
    need(content & (content-1) == 0, 'exact power-of-two value permits only binary content')
    primitive_e = e[0]-p.v2(content)
    primitive_bits = sum(map(abs,primitive)).bit_length()
    return {'E':e[0],'root_correction_exponent':b,
            'polynomial':list(map(str,reduced)),'norm':str(norm),
            'lower_bound':str(lower),'upper_bound':str(upper),
            'primitive_polynomial':list(map(str,primitive)),
            'primitive_order':primitive_e,'primitive_norm_bits':primitive_bits,
            'conservative_gain':str(Fraction(primitive_e-primitive_bits,max(1,len(primitive)-1)))}


def border(d,s,N,N1,kind,seed=None):
    start = time.monotonic()
    fs,gs,variables,cols = blocks(d,s,N1+2,kind,seed)
    old = contact(d,s,N,cols,variables)
    new = contact(d,s,N1,cols,variables)
    lowvars = [(j,i) for j in range(d+1) for i in range(s+j)]
    pos = {v:i for i,v in enumerate(variables)}
    lowcols = [cols[pos[v]] for v in lowvars]
    lowker = kernel([v[:N] for v in lowcols],N)
    ell = N1-N
    B = [combination(v,[c[N:N1] for c in lowcols],ell) for v in lowker]
    Bhnf = hnf(B,ell)
    outcomes = {'count': 0, 'unrestricted_integral': 0, 'capped_compatible': 0,
                'integral_but_capped_fail': 0}
    finite_failure = None
    for vector in old['kernel']:
        b = combination(vector,[c[N:N1] for c in cols],ell)
        image = t.image_row(vector,variables,d,s)
        r = []
        previous = Fraction(0)
        for x in b:
            previous = (3*previous-x)/2
            r.append(previous)
        integral = all(x.denominator == 1 for x in r)
        weighted = sum(3**(ell-1-i)*2**i*x for i,x in enumerate(b))
        need(integral == (weighted % 2**ell == 0), 'single exact block divisibility criterion')
        capped = integral and member([int(x) for x in r],Bhnf)
        need(capped == member(image,new['image']), 'whole-image membership equals complete capped border repair')
        need(sum(map(abs,r)) <= (Fraction(3,2)**ell-1)*sum(map(abs,b)),
             'bidiagonal inverse l1 price')
        outcomes['count'] += 1
        outcomes['unrestricted_integral'] += int(integral)
        outcomes['capped_compatible'] += int(capped)
        outcomes['integral_but_capped_fail'] += int(integral and not capped)
        if integral and not capped and finite_failure is None:
            finite_failure = {'image': list(map(str,image)), 'border': list(map(str,b)),
                              'target': [str(x) for x in r], 'source_order':value_order(image,kind,seed)}
    report = {'D':d,'s':s,'N':N,'N1':N1,'source':kind,'seed':seed,
              'rank_old':len(old['image']),'rank_new':len(new['image']),
              'correction_rank':len(Bhnf),'ell':ell,'fiber_checks':outcomes,
              'capped_failure':finite_failure}
    if old['odd'] is not None and new['odd'] is not None:
        oldb,newb = old['odd'],new['odd']
        det0 = abs(int(fmpz_mat(oldb).det()))
        det1 = abs(int(fmpz_mat(newb).det()))
        need(det1 % det0 == 0 and all(member(v,oldb) for v in newb),
             'complete odd images nested at fixed caps')
        report['image_index_bits'] = p.v2(det1//det0)
        jet0,_ = jet_data(oldb,kind,seed)
        jet1,jet_orders = jet_data(newb,kind,seed)
        report['jets_before'] = jet0
        report['jets_after'] = jet1
        new_orders = [value_order(v,kind,seed) for v in newb]
        E = min(e for e in new_orders if e is not None)
        report['complete_common_precision'] = E
        new_reduced, transform = fmpz_mat(newb).lll(transform=True)
        need(transform*fmpz_mat(newb) == new_reduced and abs(int(transform.det())) == 1,
             'complete new-image reduction is unimodular')
        first_layer = []
        for v in t.rows(new_reduced):
            if value_order(v,kind,seed) != E:
                continue
            primitive,content = p.primitive(v)
            e = E-p.v2(content)
            need(value_order(primitive,kind,seed) == e,
                 'first nonzero value layer retains its exact primitive precision')
            height = sum(map(abs,primitive)).bit_length()
            first_layer.append({'polynomial':list(map(str,primitive)),
                                'raw_content':str(content),'order':e,'norm_bits':height,
                                'score':str(Fraction(e-height,max(1,len(primitive)-1)))})
        need(first_layer, 'some basis output meets the first nonzero value layer')
        report['selected_first_layer'] = max(first_layer,key=lambda w:Fraction(w['score']))
        reduced = t.rows(fmpz_mat(oldb).lll())
        failures = []
        common_failures = []
        for v in reduced:
            order = value_order(v,kind,seed)
            power = max(0,N1-order) if order is not None else 0
            priced = [2**power*x for x in v]
            if not member(priced,newb):
                failures.append({'image':list(map(str,priced)), 'old_order':order,
                                 'binary_scaling':power,
                                 'new_order':value_order(priced,kind,seed)})
            fullpower = max(0,E-order) if order is not None else 0
            fullpriced = [2**fullpower*x for x in v]
            if not member(fullpriced,newb):
                common_failures.append({'image':list(map(str,fullpriced)),
                                        'old_order':order,'binary_scaling':fullpower,
                                        'new_order':value_order(fullpriced,kind,seed),
                                        'required_common_precision':E,
                                        'jet_orders':jet_orders(fullpriced),
                                        'individual_jet_constraints_pass':all(
                                            x>=y for x,y in zip(jet_orders(fullpriced),jet1['exponents']))})
        report['value_compatible_not_image_count'] = len(failures)
        report['value_compatible_failure'] = failures[0] if failures else None
        report['common_value_compatible_not_image_count'] = len(common_failures)
        report['common_value_compatible_failure'] = common_failures[0] if common_failures else None
        if kind == 'actual':
            r0,r1 = root_data(oldb,seed+1),root_data(newb,seed+1)
            need(r0['delta'] and r1['delta'], 'full image has nonzero integer evaluation ideal')
            need(r1['delta'] % r0['delta'] == 0 and r1['root_det'] % r0['root_det'] == 0,
                 'nested value and root ideals')
            ratio = r1['delta']//r0['delta']
            roots = r1['root_det']//r0['root_det']
            need(det1//det0 == ratio*roots, 'complete index splits into root and nonroot value indices')
            report['value_index_bits'] = p.v2(ratio)
            report['root_index_bits'] = p.v2(roots)
            report['value_exponent_before'] = p.v2(r0['delta'])
            report['value_exponent_after'] = p.v2(r1['delta'])
            report['constructed_value_one'] = priced_value_one(newb,jet1,seed+1)
    report['seconds'] = round(time.monotonic()-start,3)
    return report


def inverse_controls():
    for a in (3,5):
        for ell in (1,2,4,8,16,32):
            b = [2**ell]+[0]*(ell-1)
            r,previous = [],0
            for x in b:
                numerator = a*previous-x
                need(numerator % 2 == 0, 'sharp integral inverse witness')
                previous = numerator//2
                r.append(previous)
            bound = (Fraction(a,2)**ell-1)*sum(map(abs,b))/(a-2)
            need(sum(map(abs,r)) == bound, 'inverse l1 factor is attained exactly')
    return {'multipliers':[3,5],'lengths':[1,2,4,8,16,32]}


def cycle_controls():
    cases = []
    d,s,N = 4,4,15
    variables = [(j,i) for j in range(d+1) for i in range(s+j+1)]
    for name,a,C in (('positive_three',3,2),('signed_three',3,-4),('positive_five',5,4)):
        gs = [2**k if name == 'positive_three' else
              2**(k//2) if name == 'signed_three' else 2**(3*(k//2))
              for k in range(N)]
        powers = [p.pow_series(gs,j,N) for j in range(d+1)]
        columns = [[powers[j][k-i] if k>=i else 0 for k in range(N)] for j,i in variables]
        ker = kernel(columns,N)
        images = []
        for v in ker:
            poly = [0]*(d+1)
            for coefficient,(j,i) in zip(v,variables):
                scale = coefficient*2**i*a**(s+j-i)*(a-2)**(d-j)
                for k in range(j+1):
                    poly[k] += scale*comb(j,k)*(-1)**k
            need(p.eval_poly(poly,C) == 0, 'entire cycle contact image remains in its exact root kernel')
            images.append(poly)
        image = hnf(images,d+1)
        need(len(image) == d, 'cycle control has no nonzero original value layer')
        cases.append({'source':name,'a':a,'C':C,'D':d,'s':s,'N':N,'image_rank':len(image)})
    return cases


def main():
    args = evidence_parser(__doc__).parse_args()
    if args.quick:
        print('--quick retains the complete finite domain.', flush=True)
    OUTPUT.mkdir(exist_ok=True)
    controls = inverse_controls()
    cycles = cycle_controls()
    cases = []
    orders = (12,20,27,35,44,54,62,65)
    for kind,seed in (('ramp',None),('half',None),('actual',62),('actual',27)):
        for N,N1 in zip(orders,orders[1:]):
            item = border(6,6,N,N1,kind,seed)
            cases.append(item)
            print(json.dumps({k:item[k] for k in ('source','seed','N','N1','rank_new','seconds')}
                             | {'fiber':item['fiber_checks'],
                                'index':item.get('image_index_bits'),
                                'value':item.get('value_index_bits'),
                                'root':item.get('root_index_bits'),
                                'precision_only_fail':item.get('value_compatible_not_image_count'),
                                'complete_precision_fail':item.get('common_value_compatible_not_image_count')}),flush=True)
            OUTPUT.joinpath('complete_borders.json').write_text(json.dumps(
                {'checks':CHECKS,'controls':controls,'cycle_controls':cycles,'cases':cases},indent=2)+'\n')
    print(json.dumps({'checks':CHECKS,'helper_checks':t.CHECKS,'cases':len(cases)}),flush=True)

    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
