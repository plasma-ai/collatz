"""Exhaustive excess-zero search of a whole binary unit class."""

from fractions import Fraction
from util.common import require, shortcut, valuation


def search_class(j, v, root, node_cap=2000000):
    H = 2**j*v-1
    a, b, M = root['a'], root['b'], root['n']
    h = a-j
    require(h >= 1 and 0 < v < 2**h and v % 2 and v % 3, 'unit class')
    c0 = Fraction(root['c'])
    require(c0.denominator == 2**h, 'full dyadic denominator')
    beta = Fraction(2)**(b-a)
    denom = beta*(H+1)-1
    require(denom > 0, 'uniform affine even bound')
    bound = Fraction(H)/denom
    max_two = (bound.numerator-1)//bound.denominator
    dmax = max_two.bit_length()-1
    p3 = [3**r for r in range(b+1)]
    H_step = 2**a
    pending = [(M, 0, 0, ())]
    visited = 0
    while pending:
        n, q, d, blocks = pending.pop()
        visited += 1
        if visited > node_cap:
            return {'found': False, 'complete': False, 'visited': visited,
                    'dmax': dmax, 'remaining': len(pending)+1}
        remaining = b-q
        # All-O relaxation is a lower bound at every parameter z>=0.
        # Its source slope after applying the relaxation is >= that of H
        # iff b+d>=a. Both slope and intercept must exclude a crossing.
        if (b+d >= a and
                2**remaining*(n+1) >= p3[remaining]*(H+1)):
            continue
        run = min(valuation(n+1, 3), remaining)
        nn = n
        for r in range(run+1):
            qq = q+r
            partner_step = 2**(qq+d)*p3[b-qq]
            diff_step = partner_step-H_step
            if diff_step < 0 or nn < H:
                inverse = blocks+((r, False),)
                word = ''.join('1'*rr+('0' if even else '')
                               for rr, even in inverse)[::-1]
                if diff_step < 0:
                    zmin = max(0, (nn-H)//(-diff_step)+1)
                    zmax = None
                elif diff_step == 0:
                    zmin, zmax = 0, None
                else:
                    zmin, zmax = 0, (H-nn-1)//diff_step
                for z in (zmin, zmin+1, zmin+3, zmin+27):
                    vv = v+2**h*z
                    if vv % 3 == 0 or (zmax is not None and z > zmax):
                        continue
                    p = nn+partner_step*z
                    require(0 < p < 2**j*vv-1, 'family height')
                    t = p
                    for letter in word:
                        require(t % 2 == int(letter), 'family literal word')
                        t = shortcut(t)
                    require(t == M+3**b*z, 'family endpoint')
                return {'found': True, 'complete': False, 'visited': visited,
                        'dmax': dmax, 'q': qq, 'd': d, 'word': word,
                        'partner0': nn, 'partner_step': partner_step,
                        'unit_step': 2**h, 'zmin': zmin, 'zmax': zmax}
            if d < dmax:
                pending.append((2*nn, qq, d+1, blocks+((r, True),)))
            nn = (2*nn-1)//3
    return {'found': False, 'complete': True, 'visited': visited,
            'dmax': dmax}
