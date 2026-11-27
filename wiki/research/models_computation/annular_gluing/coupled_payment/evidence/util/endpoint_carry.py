"""Exact targeted tests of weighted carry on small endpoint drops."""

import json
from fractions import Fraction as F

from burst_native import check, orbit



def scan(cutoff):
    out = {'cutoff': cutoff, 'count': 0, 'wc_failures': [], 'close': [],
           'max_carry_ratio': None, 'duration_failures': []}
    max_ratio = F(0)
    for p in range(3, cutoff, 2):
        n, t, A, base = p, 0, 0, 1
        while n >= p and t < 10000:
            v = 3*n+1
            a = (v & -v).bit_length()-1
            n = v >> a
            t += 1
            A += a
            base *= 3
        check(n < p, 'first descent did not finish within the test cap')
        d = p-n
        C = (1 << A)*n-base*p
        out['count'] += 1
        # All comparisons are coefficient-cleared integer inequalities.
        if C > (2*d-1)*base:
            rows = orbit(p)
            out['wc_failures'].append([p,n,t,A,str(F(C,base)),
                                       [r[-1] for r in rows[1:]]])
        if C*max_ratio.denominator > base*d*max_ratio.numerator:
            max_ratio = F(C,base*d)
            out['max_carry_ratio'] = [p,n,t,A,str(max_ratio),str(F(C,base))]
        if d <= 12 and t > 1:
            out['close'].append([p,n,t,A,str(F(C,base))])
        if t > p:
            out['duration_failures'].append([p,n,t])
        if p % 2**21 == 1:
            print(json.dumps({'through':p,'wc_failures':len(out['wc_failures']),
                              'close':len(out['close'])}), flush=True)
    check(not out['wc_failures'], 'native WC counterexample')
    check(out['count'] == cutoff//2-1, 'native WC coverage')
    check(out['duration_failures'] == [[27,23,37],[31,23,35]], 'duration exceptions')
    return out


def alternating_tail(limit):
    # (12)^k followed by valuation-2 steps. Find the first possible
    # coefficient crossing s for each k, then test endpoint drop d=2.
    candidates, exact, native, failures = [], [], [], []
    for k in range(1,limit+1):
        u, v = 8**k, 9**k
        b, alpha, s = u, v, 0
        while b <= alpha:
            b *= 4
            alpha *= 3
            s += 1
        delta = b-alpha
        C = 5*alpha+b-6*u*3**s
        check(C > 0, 'alternating-tail carry')
        # An additional 2 can be necessary if additive carry prevents
        # integer descent at the first crossing. Test several later s too.
        for extra in range(4):
            ss = s+extra
            bb = u*4**ss
            aa = v*3**ss
            dd = bb-aa
            cc = 5*aa+bb-6*u*3**ss
            P = F(cc+2*bb,dd)
            least_initial_factor = F(4**(ss+1)-3**(ss+1),dd)
            check(P+5 == 2*u*least_initial_factor, 'close-source formula')
            if least_initial_factor >= 1:
                candidates.append([k,ss,str(P),str(least_initial_factor)])
            if P.denominator == 1 and P > 1 and P.numerator % 2:
                p = P.numerator
                exact.append([k,ss,p])
                rows = orbit(p,cap=2*k+ss+1)
                word = [1,2]*k+[2]*ss
                if [r[-1] for r in rows[1:]] == word:
                    check(rows[-1][1] == p-2,'native close endpoint')
                    native.append([k,ss,p,str(F(cc,aa))])
                    if cc > 3*aa:
                        failures.append([k,ss,p,str(F(cc,aa))])
    return {'k_limit':limit,'s_extras':4,'initial_factor_at_least_one':candidates,
            'integral_algebraic_sources':exact,'native_first_descents':native,
            'wc_failures':failures}
