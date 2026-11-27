"""Finite comparisons with a separate exhaustive forward-source oracle."""

from util.common import require, shortcut, valuation
from util.guards import parse
from util.cuts import fixed_cuts
from util.roots import roots
from util.oracle import forward_oracle


def parser_checks():
    cases = checked = positives = 0
    for H in range(3, 64, 2):
        j = valuation(H+1, 2)
        v = (H+1)//2**j
        if v % 3 == 0:
            continue
        for root in roots(j, v, 2):
            h = root['a']-j
            if h < 1 or v >= 2**h:
                continue
            fixed = fixed_cuts(j, v, root)
            for hit in fixed['hits']:
                if hit['k'] >= 1:
                    p = hit['canonical']
                    for letter in '1'*hit['k']+hit['word']:
                        require(p % 2 == int(letter), 'fixed-cut oracle word')
                        p = shortcut(p)
                    require(p == root['n'], 'fixed-cut oracle endpoint')
            for E in (0, 2, 4):
                for D in (0, 1):
                    result = parse(j, v, root, E, initial_depth=D)
                    require(result['complete'], 'small symbolic parser complete')
                    cases += 1
                    for z in range(4):
                        vv = v+2**h*3**D*z
                        HH = 2**j*vv-1
                        if vv % 3 == 0 or HH >= 256:
                            continue
                        M = root['n']+3**(root['b']+D)*z
                        expected = forward_oracle(HH, M, root['b']+E)
                        matches = []
                        unresolved_finite_exception = False
                        for c in result['certificates']+result['finite_certificates']:
                            if z % c['modulus'] != c['s']:
                                continue
                            t = (z-c['s'])//c['modulus']
                            if t < c['tmin']:
                                if c['tmax'] is None:
                                    unresolved_finite_exception = True
                                continue
                            if c['tmax'] is not None and t > c['tmax']:
                                continue
                            p = c['partner0']+c['partner_step']*t
                            require(0 < p < HH, 'guard test source range')
                            n = p
                            for letter in c['word']:
                                require(n % 2 == int(letter), 'guard test literal word')
                                n = shortcut(n)
                            require(n == M, 'guard test endpoint')
                            matches.append(c)
                        if not unresolved_finite_exception:
                            require(bool(matches) == bool(expected),
                                    'independent full forward oracle')
                        else:
                            require(not matches or expected, 'positive oracle')
                        checked += 1
                        positives += bool(expected)
    return {'symbolic_searches': cases, 'forward_comparisons': checked,
            'forward_positive': positives}
