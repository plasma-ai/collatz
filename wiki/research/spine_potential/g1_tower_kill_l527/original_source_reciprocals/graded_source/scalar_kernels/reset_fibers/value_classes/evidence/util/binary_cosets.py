"""Complete binary-value cosets; exact rational Euclidean closest vectors.

All contact equations and the full integral coefficient lattice are retained.
Finite actual or formal sources are controls, not infinite integer H1 orbits.
"""
from fractions import Fraction
from pathlib import Path
from math import gcd, isqrt, log2
import importlib.util
import json
import time

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / 'output'
spec = importlib.util.spec_from_file_location('full_value', HERE/'full_value.py')
x = importlib.util.module_from_spec(spec)
spec.loader.exec_module(x)
c, b, t, p = x.c, x.b, x.t, x.p
CHECKS = 0


def need(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise ArithmeticError(message)


def full_data(kind, seed, d, s, N, precision=512):
    fs, gs, variables, columns = b.blocks(d, s, N+2, kind, seed)
    columns = [v[:N] for v in columns]
    K = c.lll_basis(b.kernel(columns, N))
    images = [t.image_row(v, variables, d, s) for v in K]
    C = seed+1 if kind == 'actual' else p.source_residue(precision, kind)
    values = [p.eval_poly(v, C) for v in images]
    delta = gcd(*values)
    need(delta > 0, 'test has a nonzero actual/residue value ideal')
    old_count = sum(s+j+1 for j in range(d))
    oldK = b.kernel(columns[:old_count], N)
    old_values = [p.eval_poly(t.image_row(v, variables[:old_count], d-1, s), C)
                  for v in oldK]
    olddelta = gcd(*old_values)
    need(olddelta > 0 and olddelta % delta == 0, 'whole nested value ideals')
    nu, oldnu = p.v2(delta), p.v2(olddelta)
    need(nu < precision and oldnu < precision, 'formal binary orders resolved before cutoff')
    return dict(kind=kind, seed=seed, d=d, s=s, N=N, C=C, precision=precision,
                fs=fs, gs=gs, variables=variables, columns=columns, K=K,
                images=images, values=values, delta=delta, nu=nu,
                olddelta=olddelta, oldnu=oldnu, width=oldnu-nu)


def class_lattice(K, values, level):
    """All S in K with f(S)=2^level modulo 2^(level+1)."""
    modulus, target = 1 << (level+1), 1 << level
    residues = [v % modulus for v in values]
    h, zeros = c.transformed_hnf([[v] for v in residues]+[[modulus]],
                                 K+[[0]*len(K[0])])
    need(len(h) == 1, 'whole modular image is cyclic')
    divisor = h[0][0][0]
    if target % divisor:
        return None
    offset = [v*(target//divisor) for v in h[0][1]]
    lattice = c.lll_basis([v for _, v in zeros])
    need(len(lattice) == len(K), 'congruence kernel has the complete coefficient rank')
    # Full HNF and its unimodular transform prove equality, not just containment.
    # The modular map has image of order modulus/divisor.
    gramK = x.fmpz_mat(K)*x.fmpz_mat(K).transpose()
    gramL = x.fmpz_mat(lattice)*x.fmpz_mat(lattice).transpose()
    need(int(gramL.det()) == int(gramK.det())*(modulus//divisor)**2,
         'full modular-kernel index, with no saturation or omitted direction')
    return offset, lattice, modulus, divisor


def exact_cvp(target, basis, max_nodes=1000000):
    """Exhaust the closed Euclidean sphere of a Babai witness, rationally.

    Branch intervals use an integer square root of an exact rational bound.
    A node cap raises an exception, never certifies an incomplete search.
    """
    gram = c.gram_schmidt(basis)
    reduced, initial_correction = c.balance(target, basis, gram)
    need(all(isinstance(v, int) for v in reduced), 'initial coset witness is integral')
    orth, norms = gram
    alpha = [x.dot(reduced, v)/norms[i] for i, v in enumerate(orth)]
    mu = [[x.dot(row, orth[i])/norms[i] for i in range(j)]
          for j, row in enumerate(basis)]
    projection = c.combine(alpha, orth)
    need(projection == reduced, 'target has no unpaid perpendicular component')
    best2 = Fraction(x.dot(reduced, reduced))
    initial2 = best2
    best_coefficients = [0]*len(basis)
    coefficients = [0]*len(basis)
    nodes, leaves, updates = 0, 0, 0
    started = time.monotonic()

    def descend(i, partial):
        nonlocal best2, best_coefficients, nodes, leaves, updates
        nodes += 1
        if nodes > max_nodes:
            raise RuntimeError('CVP node budget exhausted; no optimum certified')
        if i < 0:
            leaves += 1
            if partial < best2:
                best2 = partial
                best_coefficients = list(coefficients)
                updates += 1
            return
        remain = best2-partial
        if remain < 0:
            return
        center = alpha[i]-sum(coefficients[j]*mu[j][i]
                              for j in range(i+1, len(basis)))
        radius2 = remain/norms[i]
        bound2 = radius2*center.denominator**2
        bound = isqrt(bound2.numerator//bound2.denominator)
        lo = -((-(center.numerator-bound))//center.denominator)
        hi = (center.numerator+bound)//center.denominator
        if hi-lo > 100000:
            raise RuntimeError('CVP interval budget exhausted; no optimum certified')
        for z in sorted(range(lo, hi+1), key=lambda z: abs(Fraction(z)-center)):
            term = (Fraction(z)-center)**2*norms[i]
            if partial+term <= best2:
                coefficients[i] = z
                descend(i-1, partial+term)
        coefficients[i] = 0

    descend(len(basis)-1, Fraction(0))
    correction = c.combine(best_coefficients, basis)
    witness = [v-w for v, w in zip(reduced, correction)]
    need(x.dot(witness, witness) == best2, 'exact enumerated minimum matches full coefficients')
    return dict(witness=witness, squared=int(best2), initial_squared=int(initial2),
                nodes=nodes, leaves=leaves, updates=updates,
                gram_norms=[str(v) for v in norms],
                seconds=round(time.monotonic()-started, 3))


def solve_layer(data, h, exact=True):
    level = data['nu']+h
    cls = class_lattice(data['K'], data['values'], level)
    need(cls is not None, 'every binary value layer above the full ideal is occupied')
    offset, lattice, modulus, divisor = cls
    need(modulus//divisor == 1 << (h+1), 'class index is the exact layer index')
    if exact:
        ans = exact_cvp(offset, lattice)
    else:
        v, _ = c.balance(offset, lattice)
        ans = dict(witness=v, squared=x.dot(v, v), exact=False)
    v = ans['witness']
    need(all(x.dot(v, row) == 0 for row in zip(*data['columns'])),
         'selected coset witness retains every literal contact row')
    poly = t.image_row(v, data['variables'], data['d'], data['s'])
    value = p.eval_poly(poly, data['C'])
    need(value % modulus == modulus//2, 'exact selected binary value class')
    need(p.v2(value) == level, 'no unpaid extra precision in the selected class')
    primitive, content = p.primitive(poly)
    need(abs(p.eval_poly(primitive, data['C']))*content == abs(value),
         'entire original-image content is retained')
    ans.update(h=h, level=level, modulus=str(modulus), norm_l1=x.norm(v),
               polynomial=poly, primitive=primitive, content=content,
               value=str(value), value_multiple=str(value//data['delta']),
               scaled_squared=str(Fraction(ans['squared'], 1 << (2*h))),
               raw_coefficient_gain=level-0.5*log2(ans['squared']),
               primitive_original_gain=(p.v2(p.eval_poly(primitive, data['C']))
                                        -log2(x.norm(primitive)))/data['d'])
    multiple=ans['value_multiple']
    shown_multiple=multiple if len(multiple)<50 else str(abs(int(multiple)).bit_length())+'-bit multiple'
    print('LAYER', data['kind'], data['seed'], data['d'], data['s'], data['N'],
          h, ans['squared'], shown_multiple,
          round(ans['raw_coefficient_gain'], 6),
          ans.get('nodes'), ans.get('seconds'), flush=True)
    return ans


def trial(kind, seed, d, s, N, all_layers=True):
    data = full_data(kind, seed, d, s, N)
    width = data['width']
    need(width > 0, 'this deciding test has a nonempty boundary window')
    hs = list(range(width)) if all_layers else [width-1]
    answers = [solve_layer(data, h) for h in hs]
    if all_layers:
        need(all(Fraction(a['scaled_squared']) >= Fraction(v['scaled_squared'])
                 for a, v in zip(answers, answers[1:])),
             'complete optimal gains do not fall under dyadic layer inclusion')
    report = {k:data[k] for k in ['kind', 'seed', 'd', 's', 'N', 'nu', 'oldnu', 'width']}
    report.update(C=str(data['C']), delta=str(data['delta']),
                  olddelta=str(data['olddelta']), layers=answers)
    return report


def main():
    OUT.mkdir(exist_ok=True)
    reports = []
    for args in [('actual', 62, 5, 4, 29), ('actual', 27, 7, 6, 62)]:
        reports.append(trial(*args))
        (OUT/'binary_cosets.json').write_text(json.dumps(dict(cases=reports, checks=CHECKS,
            helper_checks=x.CHECKS+c.CHECKS+b.CHECKS+t.CHECKS+p.CHECKS), indent=2)+'\n')
    print('PASS', CHECKS, 'direct checks', flush=True)


if __name__ == '__main__':
    main()
