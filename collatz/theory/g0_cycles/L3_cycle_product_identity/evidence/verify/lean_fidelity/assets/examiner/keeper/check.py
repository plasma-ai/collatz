#!/usr/bin/env python3
"""Exact finite fidelity probes. Python 3 standard library; normally under 1 s.

This checks named witnesses and interpretation counterexamples, not all cycles
and not Collatz.L3.claim. See README.md for the independent interval derivation.
"""
from fractions import Fraction as Q
from pathlib import Path
import argparse
import hashlib
import json
import math

EXPECTED = {
    'ASSIGNMENT_DRAFT.md': (2556, 'fe6b7da50709050b0987f6f23fcab3c5aa2f4cd4b6cd1f5286a4dd4ebc7af56e'),
    'PROSE_STATEMENT.yaml': (868, 'c3123a2fc02198ae292b9a8c0688be3a885c23e276b3dee6d339c01bfbe64e00'),
    'FORMAL_SURFACE.lean': (3072, '3810edde7879bdf18a265b23b5d4446a32518888cb81c874b649ea9e40a60d3f'),
    'SUBJECT_ORIGIN.json': (3882, '74eea54bab058a30684217dfb758a108d4d9ed15a187fa43a0b743e51805a2e7'),
    'TIER_LAW.md': (1751, 'e59ab2629cb91c79a4c790110d20e7087f411a8fa26963b2344f7059933b2eba'),
    'VERIFICATION_POLICY.md': (24138, '69a3df62553e7efe5ac002c9312fb4957f0a9d2cc949a4071875310fb169262e'),
}

def require(condition, message):
    if not condition:
        raise AssertionError(message)


def traversal(xs):
    if len(xs) < 2 or 0 in xs or xs[0] != xs[-1]:
        return False
    # Exact branch equations, avoiding the Lean map's division primitive.
    return all(2*b == (a if a % 2 == 0 else 3*a+1)
               for a, b in zip(xs, xs[1:]))


def log_interval(x, terms):
    """Rigorous rational bounds for ln(x); no floating point."""
    require(x > 0 and terms > 0, 'positive log argument and term count required')
    x = Q(x)
    if x < 1:
        lo, hi = log_interval(1/x, terms)
        return -hi, -lo
    if x == 1:
        return Q(0), Q(0)
    y = (x-1)/(x+1)
    lo = 2*sum((y**(2*i+1)/Q(2*i+1) for i in range(terms)), Q(0))
    tail = 2*y**(2*terms+1)/(Q(2*terms+1)*(1-y*y))
    return lo, lo+tail


def cf_from_interval(lo, hi, count):
    coeffs, convs = [], []
    p2, p1, q2, q1 = 0, 1, 1, 0
    for _ in range(count):
        a = math.floor(lo)
        if a != math.floor(hi):
            raise ArithmeticError('interval does not certify next continued-fraction coefficient')
        coeffs.append(a)
        p, q = a*p1+p2, a*q1+q2
        convs.append(Q(p, q))
        p2, p1, q2, q1 = p1, p, q1, q
        lo, hi = lo-a, hi-a
        if lo <= 0:
            raise ArithmeticError('interval reaches a terminating/uncertain reciprocal')
        lo, hi = 1/hi, 1/lo
    return coeffs, convs


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs', type=Path, default=here/'witnesses.json')
    args = parser.parse_args()
    for name, (size, sha) in EXPECTED.items():
        b = (here/'subject'/name).read_bytes()
        require(len(b) == size and hashlib.sha256(b).hexdigest() == sha,
                'frozen subject identity mismatch: '+name)
    surface = (here/'subject/FORMAL_SURFACE.lean').read_bytes()
    require((here/'FidelityChecks.lean').read_bytes().startswith(surface),
            'Lean check prefix differs from frozen formal surface')
    w = json.loads(args.inputs.read_text())
    nterms = w['log_terms']
    l2, u2 = log_interval(Q(2), nterms)
    l3, u3 = log_interval(Q(3), nterms)
    require(l2 > Q(2, 3), 'ln(2)>2/3 certificate failed')
    alo, ahi = l3/u2, u3/l2
    require(Q(3, 2) < alo < ahi < Q(8, 5), 'alpha interval certificate failed')
    coeffs, convs = cf_from_interval(alo, ahi, w['cf_terms'])
    require(coeffs == w['expected_cf_coefficients'], 'continued-fraction coefficient mismatch')
    require(convs == [Q(x) for x in w['expected_cf_convergents']], 'convergent mismatch')
    for c in w['cycles']:
        xs = c['values']
        require(traversal(xs), 'invalid asserted traversal: '+c['name'])
        n = len(xs)-1
        odd = [j for j, a in enumerate(xs[:-1]) if a % 2 == 1]
        k, m = len(odd), min(xs)
        require(k == c['k'] and m == c['minimum'], 'count/minimum mismatch: '+c['name'])
        require(min(xs[:-1]) == m, 'endpoint minimum mismatch')
        factors = [1+Q(1, 3*xs[j]) for j in odd]
        product = math.prod(factors)
        require(product == Q(2**n, 3**k) == Q(c['product']), 'product mismatch: '+c['name'])
        if m > 0:
            require(k > 0 and all(f > 1 for f in factors), 'positive factor failure')
            require(2**n > 3**k, 'positive power failure')
            # Monotonic ln makes this exact rational test equivalent to A<=k ln(1+1/(3m)).
            require(product <= (1+Q(1, 3*m))**k, 'logarithmic middle bound failure')
            flo, fhi = log_interval(1+Q(1, 3*m), nterms)
            require(k*fhi < Q(k, 3*m), 'strict last logarithmic bound failure')
            require(Q(n, k)-ahi > 0 and Q(n, k)-alo < 1/(3*m*u2), 'approximation bound failure')
            if 2*k*k <= 3*m*l2:
                require(Q(n, k) in convs, 'activated main convergent window failed')
            elif 2*k*k > 3*m*u2:
                pass  # Antecedent certified false, so this fixture tests no implication conclusion.
            else:
                raise ArithmeticError('log bracket cannot decide window antecedent')
            if k*k <= m:
                require(2*k*k <= 3*m*l2 and Q(n, k) in convs,
                        'in-particular window or its advertised sufficiency failed')
        else:
            require(all(a <= -1 for a in xs) and k > 0, 'negative hypotheses failure')
            require(all(0 < f < 1 for f in factors), 'negative factor failure')
            require(2**n < 3**k and Q(n,k) < alo, 'negative sign failure')
            require(2*k*k > 3*m*l2 and k*k > m, 'negative window should be impossible')
            require(Q(n,k) in convs, 'negative convergent counter-reading witness failed')
    for xs in w['invalid_traversals']:
        require(not traversal(xs), 'invalid-traversal control unexpectedly accepted')
    controls = w['negative_controls']
    require(Q(controls['wrong_distinct_value_product']) != Q(16,9), 'deduplication control ineffective')
    require(controls['wrong_positive_repeated_k'] != 2, 'wrong-count control ineffective')
    require(controls['wrong_negative_remainder'] != (-5)%2, 'negative-remainder control ineffective')
    require(controls['wrong_cf_first_coefficient'] != coeffs[0], 'CF-index control ineffective')
    try:
        cf_from_interval(Q(1), Q(2), 1)
    except ArithmeticError:
        pass
    else:
        raise AssertionError('uncertain bracket did not fail loudly')
    print('PASS: six frozen input identities; six exact cycle witnesses; rejection controls;')
    print('certified ln(2)>2/3 and 3/2<log_2(3)<8/5; eight certified CF coefficients/convergents.')
    print('Finite semantic probes only; no universal cycle theorem or author proof verified.')

if __name__ == '__main__':
    main()
