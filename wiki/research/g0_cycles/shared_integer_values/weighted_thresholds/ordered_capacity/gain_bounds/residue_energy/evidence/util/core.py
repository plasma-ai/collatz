"""Exact finite tests of the L10328 valuation reduction and large-residue bound.

The uniform valuation assertion remains open as L10318. Literal paths,
shared integer cofactors, normalization and native offset controls are checked.
"""
from fractions import Fraction as F


def need(test, message):
    if not test:
        raise ValueError(message)


def v2(x):
    need(x > 0, 'positive valuation')
    return (x & -x).bit_length()-1


def parameters(a, b, e, f, q=1):
    P = 3**(a+b+2)
    B = 2**(b+e+f)
    C = q*(3**(b+1)*(2**(e-1)-1)+(2**(f-1)-1)*2**(b+e))
    r = -C*pow(P, -1, B) % B
    W, rem = divmod(P*r+C, B)
    need(rem == 0 and r > 0 and W > 0, 'base source')
    vp, remp = divmod(3**(a+1)*r+q*(2**(e-1)-1), 2**(b+e))
    need(remp == 0 and vp > 0 and r % 2 and vp % 2, 'shared middle integer')
    need(3**(b+1)*vp+q*(2**(f-1)-1) == 2**f*W,
         'same middle integer in both descents')
    return P, B, C, r, W


def literal(a, b, e, f, r, length, q=1):
    x = 2**(a+1)*r-q
    need(x > 0 and x % 2, 'positive odd source')
    start = x
    for exponent in [1]*a+[e]+[1]*b+[f]+[1]*length:
        y = 3*x+q
        need(v2(y) == exponent, 'literal row exponent')
        x = y >> exponent
    return [start, x]


def check():
    total = eligible = nonprimitive = high = lifts = 0
    largest = F(0)
    largest_arg = None
    stronger = {2: dict(maximum=F(0), argmax=None, failures=0, first_failure=None),
                4: dict(maximum=F(0), argmax=None, failures=0, first_failure=None)}
    examples = []
    for a in range(1, 65):
        for b in range(1, 129):
            for e in range(2, 13):
                for f in range(2, 13):
                    total += 1
                    P, B, C, r, W = parameters(a, b, e, f)
                    ell = v2(W)
                    d = b+ell-2*a
                    if ell >= 1 and d > 0:
                        eligible += 1
                        ratio = F(3**d, 2**d*r*r)
                        need(ratio <= 1, 'core valuation bound failed')
                        if ratio > largest:
                            largest = ratio
                            largest_arg = [a, b, ell, e, f, r, W]
                        for base, rec in stronger.items():
                            val = F(base**d, r*r)
                            if val > rec['maximum']:
                                rec['maximum'] = val
                                rec['argmax'] = [a, b, ell, e, f, r, W]
                            if val > 1:
                                rec['failures'] += 1
                                if rec['first_failure'] is None:
                                    rec['first_failure'] = [a, b, ell, e, f, r, W]
                                    rec['first_failure_endpoints'] = literal(a, b, e, f, r, ell)
                        if r % 3 == 0:
                            h = 0
                            rr = r
                            while rr % 3 == 0:
                                h += 1
                                rr //= 3
                            PP, BB, CC, rnew, Wnew = parameters(a+h, b, e, f)
                            need(rnew == rr and Wnew == W, 'canonical backward normalization')
                            need(F(3**d, 2**d*r*r)*4**h ==
                                 F(3**d, 2**d*rr*rr)*F(2, 3)**(2*h),
                                 'exact normalized ratio')
                            nonprimitive += 1
                    if a in (1, 2, 7, 16, 32, 64) and b in (1, 2, 7, 31, 64, 128) and e in (2, 3, 12) and f in (2, 3, 12):
                        v, w, M = r, W, B
                        for c in range(1, 33):
                            oldv = v
                            v += M*(w % 2)
                            w = (w+P*(w % 2))//2
                            M *= 2
                            need(v == -C*pow(P, -1, M) % M, 'exact residue lift')
                            if v != oldv:
                                lifts += 1
                                need(v >= B, 'first and later lifts leave base interval')
                            dd = b+c-2*a
                            if dd <= 0:
                                continue
                            if 16*v >= B:
                                high += 1
                                need(C < P*v, 'unit-specific constant bound')
                                J = F(3**(5*dd)*w**3, 2**(5*dd)*v**10)
                                upper = F(3**12, 2**22)*F(1024, 2187)**(a-1)*F(6561, 32768)**(b-1)*F(243, 256)**(c-1)*F(1, 1024)**(e+f-4)
                                need(J < upper and upper < 1, 'large-residue energy bound')
                            if c <= ell:
                                need(v == r, 'initial no-lift interval')
                            else:
                                need(v >= B, 'outside initial interval')
                        if ell >= 1 and len(examples) < 12:
                            examples.append(dict(parameters=[a, b, ell, e, f],
                                                 residue=r, quotient=W,
                                                 endpoints=literal(a, b, e, f, r, ell)))
    # a-lift contraction forces beta>=log_2(3)>19/12.  This one
    # initial state violates R*w**beta<=1 already at beta=19/12.
    need(3**12 > 2**19, 'lower bound for log_2(3)')
    need(44**19*3**12 > 1058**12, 'power-energy boundary obstruction')
    need(literal(1, 1, 2, 2, 63, 2) == [251, 719], 'zero-branch source')
    need(literal(1, 2, 2, 2, 23, 1) == [91, 263], 'monomial boundary source')
    need(literal(1, 2, 3, 2, 245, 1) == [979, 1397], 'positive growing branch source')
    need(literal(2, 2, 3, 2, 167, 3) == [1335, 6425], 'positive growing branch target')
    controls = []
    for q in (1, 5):
        a, b, e, f = 2, 3, 2, 3
        P, B, C, r, W = parameters(a, b, e, f, q)
        ell = v2(W)
        d = b+ell-2*a
        ratio = F(3, 2)**d / (r*r)
        controls.append(dict(q=q, a=a, b=b, e=e, f=f, residue=r,
                             quotient=W, ell=ell, ratio=str(ratio),
                             endpoints=literal(a, b, e, f, r, ell, q)))
    need(controls[1]['ratio'] == '3/2', 'offset-five core counterexample')
    for rec in stronger.values():
        rec['maximum'] = str(rec['maximum'])
    result = dict(domain='1<=a<=64, 1<=b<=128, 2<=e,f<=12', checked=total,
                  relevant_core_cases=eligible, normalized_examples=nonprimitive,
                  maximum=str(largest), argmax=largest_arg,
                  sampled_large_residue_bounds=high, sampled_lifts=lifts,
                  stronger_bit_bounds=stronger, literal_examples=examples,
                  controls=controls,
                  monomial_obstruction=dict(old=[1,1,2,2,2,63,40],
                                            boundary=[1,2,1,2,2,23,44],
                                            exact_checks=True))
    need(total == 991232 and eligible == 252121, 'complete valuation box')
    need(largest == F(27, 4232), 'valuation-box maximum')
    need(largest_arg == [1,2,3,2,2,23,88], 'valuation maximizing tuple')
    need(nonprimitive == 84123, 'normalization coverage')
    need(high == 6649 and lifts == 5131, 'sparse extension coverage')
    need(stronger[2]['failures'] == 0, 'squared binary bound finite test')
    need(stronger[4]['failures'] == 16, 'one-bit counterexample count')
    need(stronger[4]['first_failure'] == [1,18,5,2,3,815559,1016978784], 'first one-bit witness')
    return result
