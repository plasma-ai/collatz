"""A complete variable-cofactor check for bounded initial ascent length.

If V fails, positivity and log_2(3)<8/5 imply
    35 log_2(r) < 24b-6a-15(e-2),
    11b < 50(a-e+2).
In particular e<=a+1 and r<2^b. Thus r is the unique least positive
solution of 3^(a+1)r=1-2^(e-1) mod 2^(b+e). This check enumerates
only a,b,e; r and the entire second descent are reconstructed exactly.
No upper cutoff on r, f, ell or the terminal cofactor is assumed.
"""
from fractions import Fraction
import time

from .common import check, state, v2


def run():
    a_max = 256
    start = time.monotonic()
    enumerated = 0
    cone_hits = []
    terminal_hits = []
    failures = []
    maximum = Fraction(0)
    argmax = None
    for a in range(1, a_max + 1):
        x = 3 ** (a + 1)
        max_bits = (50 * a - 1) // 11 + 2
        mask_all = (1 << max_bits) - 1
        invx = pow(x, -1, 1 << max_bits)
        for e in range(2, a + 2):
            bmax = (50 * (a - e + 2) - 1) // 11
            bmin = max(1, (6*a+15*(e-2))//24+1)
            r_all = ((1-(1 << (e-1))) * invx) & mask_all
            for b in range(bmin, bmax + 1):
                enumerated += 1
                be = b + e
                r = r_all & ((1 << be) - 1)
                power = 24*b-6*a-15*(e-2)
                if 35*(r.bit_length()-1) >= power:
                    continue
                if r**35 >= (1 << power):
                    continue
                w = x*r+(1 << (e-1))-1
                check(w % (1 << be) == 0, 'first congruence')
                if v2(w) != be:
                    continue
                vp = w >> be
                row = state(a, r)
                check(row is not None and row['b'] == b and row['e'] == e,
                      'actual first descent recovered')
                check(row['vp'] == vp, 'same positive intermediate cofactor')
                out = {k:v for k,v in row.items() if k != 'ratio'}
                out['ratio'] = str(row['ratio'])
                cone_hits.append(out)
                if row['ell'] < 1 or row['d'] <= 0:
                    continue
                terminal_hits.append(out)
                if row['ratio'] > maximum:
                    maximum = row['ratio']
                    argmax = out
                if row['ratio'] > 1:
                    failures.append(out)
        if a % 64 == 0:
            pass
    result = dict(a_max=a_max, r_scope='all positive odd integers',
                  enumerated=enumerated, cone_hits=cone_hits,
                  terminal_hits=terminal_hits, failures=failures,
                  maximum=str(maximum),argmax=argmax,
                  elapsed_seconds=time.monotonic()-start)
    pass
    pass
    pass
    check(not failures, 'V counterexample found; inspect exact witness')

    check(enumerated==10104670,'complete a<=256 parameter cone')
    check([(x['a'],x['r'],x['b'],x['e']) for x in cone_hits]==[(11,1,5,5)],'unique cone exception')

    return result
