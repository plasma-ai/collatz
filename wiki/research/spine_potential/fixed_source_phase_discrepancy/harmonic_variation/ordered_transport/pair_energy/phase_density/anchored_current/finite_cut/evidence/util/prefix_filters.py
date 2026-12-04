"""Growing-pole prices and signed endpoint filters, all exact.

Finite block realizers calibrate identities only. Each case keeps its original
source throughout all prefix/filter checks; no limiting realizer is inferred.
"""
from fractions import Fraction as F
from math import comb, gcd
import json

from .arithmetic_boundary import affine, valuation
from .finite_centers import require as check, trajectory as native_trajectory


def trajectory(m, horizon, a=3, c=1):
    result, odds = [], 0
    for x, _, lam, theta in native_trajectory(m, horizon, multiplier=a, carry=c):
        result.append((x, lam, theta, odds))
        odds += x % 2
    return result


def realizer(word):
    power, carry, denominator = affine(word)
    residue = (-carry * pow(power, -1, denominator)) % denominator
    return residue or denominator


FAMILIES = [
    ('110', '101'),
    ('1101110', '1110110'),
    ('11110111000', '11110110100'),
]


def pole_price(m, x, P, Q, C):
    check(P > Q and x > m and C > 0, 'expanding positive prefix')
    g = gcd(C, P-Q)
    p, q = C//g, (P-Q)//g
    check(g == gcd(x-m, P-Q), 'primitive content as endpoint gcd')
    check((x-m) % g == 0, 'whole odd content divides endpoint difference')
    unit = (x-m)//g
    check(q*m+p == Q*unit, 'full original source form')
    check(g % 2 == 1 and g % 3 != 0, 'pole content has no 2 or 3')
    check(valuation(q*m+p, 2) == valuation(Q, 2)+valuation(unit, 2), 'full precision')
    check(F(q*m+p, Q) == unit >= 1, 'remaining positive integer height')
    return {'g': g, 'p': p, 'q': q, 'unit': unit}


def block_case(words, tape):
    joined = ''.join(words[i] for i in tape)
    m = realizer(joined)
    P, C0, Q = affine(words[0])
    P1, C1, Q1 = affine(words[1])
    check((P, Q) == (P1, Q1), 'common multiplier')
    Cs = [C0, C1]
    A = F(P, Q)
    ell = len(words[0])
    raw = trajectory(m, ell*len(tape))
    xs = [raw[ell*k][0] for k in range(len(tape)+1)]
    check(''.join(str(row[0] % 2) for row in raw[:-1]) == joined, 'native guards')
    carries, poles, prices = [0], [], []
    C = 0
    for k, bit in enumerate(tape):
        C = P*C+Q**k*Cs[bit]
        carries.append(C)
        check(Q**(k+1)*xs[k+1] == P**(k+1)*m+C, 'native endpoint identity')
        pole = F(C, P**(k+1)-Q**(k+1))
        prices.append(pole_price(m, xs[k+1], P**(k+1), Q**(k+1), C))
        check(min(F(c,P-Q) for c in Cs) <= pole <= max(F(c,P-Q) for c in Cs), 'pole convex hull')
        if poles:
            old = poles[-1]
            step = (A-1)*(F(Cs[bit],P-Q)-old)/(A**(k+1)-1)
            check(pole-old == step, 'signed growing-pole averaging')
            check(A**(k+1)*(m+pole) == xs[k+1]+pole, 'weighted terminal height')
            check((xs[k+1]+pole)-A*(xs[k]+old) == A**(k+1)*(pole-old), 'weighted pole current')
        poles.append(pole)
    variation = sum(abs(poles[k+1]-poles[k]) for k in range(len(poles)-1))
    span = abs(F(C1-C0,P-Q))
    check(variation <= span/(A-1), 'uniform total-variation estimate')
    return {'words':words, 'source':m, 'tape':tape, 'P':P, 'Q':Q,
            'Cs':Cs, 'A':A, 'xs':xs, 'carries':carries,
            'poles':poles, 'prices':prices, 'variation':variation}


def filter_price(case, k, coeffs):
    """All shifted endpoints, both coefficients, whole primitive content."""
    P,Q,m,xs,Cs = (case[name] for name in ('P','Q','source','xs','carries'))
    h = len(coeffs)-1
    check(k+h < len(xs), 'filter endpoints exist')
    Acoef = sum(a*P**(k+j)*Q**(h-j) for j,a in enumerate(coeffs))
    Bcoef = sum(a*Q**(h-j)*Cs[k+j] for j,a in enumerate(coeffs))
    S = sum(a*xs[k+j] for j,a in enumerate(coeffs))
    modulus = Q**(k+h)
    check(Acoef*m+Bcoef == modulus*S, 'entire filtered endpoint identity')
    g = gcd(Acoef, Bcoef)
    if g == 0:
        check(Acoef == Bcoef == S == 0, 'zero primitive pair')
        return {'zero_pair':True, 'S':0, 'evaluation':F(0)}
    ap, bp = Acoef//g, Bcoef//g
    v = valuation(g,2)
    K = valuation(modulus,2)
    odd_g = g >> v
    check(S % odd_g == 0, 'odd content divides terminal filter value')
    primitive_value = ap*m+bp
    if primitive_value:
        check(valuation(primitive_value,2) == K+valuation(S,2)-v, 'precision after full content')
        check(abs(primitive_value) >= 2**max(0,K-v), 'nonzero integer-size price')
    else:
        check(S == 0, 'primitive zero value has zero terminal')
    evaluation = sum(F(a)*case['A']**j for j,a in enumerate(coeffs))
    check(F(Acoef,P**k*Q**h) == evaluation, 'true specialized evaluation')
    return {'zero_pair':False, 'S':S, 'evaluation':evaluation,
            'A':Acoef,'B':Bcoef,'g':g, 'primitive':[ap,bp],
            'K_before':K,'K_after_lower':max(0,K-v),
            'primitive_value':primitive_value,
            'terminal_odd_quotient':S//odd_g}


def kernel(coeffs, A):
    h = len(coeffs)-1
    b = [sum(F(coeffs[j])*A**(j-1-i) for j in range(i+1,h+1)) for i in range(h)]
    FA = sum(F(a)*A**j for j,a in enumerate(coeffs))
    F1 = sum(coeffs)
    check(FA-F1 == (A-1)*sum(b), 'exact signed-kernel mass')
    return FA, F1, b


def main():
    out = {'actual_sources':[], 'families':[], 'filters':[], 'difference_norms':[],
           'all_odd':[], 'controls':[]}
    for m in (27,31):
        rows = trajectory(m,2000)
        prices=[]
        first_growth=None
        last=None
        for H,(x,lam,theta,o) in enumerate(rows[1:],1):
            P,Q=3**o,2**H
            if P<=Q:
                continue
            C=Q*x-P*m
            price=pole_price(m,x,P,Q,C)
            pole=F(price['p'],price['q'])
            if last is not None and last[0] == H-1:
                oldH, oldP, oldQ, oldC, oldpole, oldprice=last
                e=rows[H-1][0]%2
                numerator=oldQ*((2-3**e)*oldC+e*(oldP-oldQ))
                determinant=price['p']*oldprice['q']-oldprice['p']*price['q']
                check(determinant == F(numerator,price['g']*oldprice['g']), 'primitive adjacent determinant')
                if first_growth is None and price['unit']>oldprice['unit']:
                    first_growth={'H0':oldH,'H1':H,'old':oldprice['unit'],'new':price['unit']}
            last=(H,P,Q,C,pole,price)
            prices.append((H,price))
        out['actual_sources'].append({'m':m,'checked':len(prices),
            'first_unit_growth':first_growth,'max_unit':max(v['unit'] for _,v in prices),
            'selected':[{'H':H,**v} for H,v in prices if H in (1,2,22,45,55,60)]})

    tapes = [[0,1]*24, [0]*12+[1]*12+[0,1]*12,
             [int(i.bit_count()%2) for i in range(48)]]
    for words in FAMILIES:
        for tape in tapes:
            case=block_case(words,tape)
            P,Q,A=case['P'],case['Q'],case['A']
            last=case['prices'][-1]
            out['families'].append({'words':words,'tape':tape,'source':case['source'],
                'last_x':case['xs'][-1], 'last_pole':str(case['poles'][-1]),
                'total_variation':str(case['variation']),
                'variation_bound':str(abs(F(case['Cs'][1]-case['Cs'][0],P-Q))/(A-1)),
                'terminal_content':last['g'],'terminal_unit':last['unit'],
                'first_unit':case['prices'][0]['unit'],
                'max_unit':max(x['unit'] for x in case['prices'])})
            for k in (0,6,16):
                filters=[[-P,Q],[-1,1]]
                filters += [[(-1)**(h-j)*comb(h,j) for j in range(h+1)] for h in (2,3,4,8)]
                # Carry cancellation: coefficient row (C_(k+1), -Q C_k).
                filters.append([case['carries'][k+1],-Q*case['carries'][k]])
                for a in filters:
                    value=filter_price(case,k,a)
                    FA,F1,b=kernel(a,A)
                    if value['evaluation']==0 and not value['zero_pair']:
                        check(value['primitive'][0] == 0 and abs(value['primitive'][1]) == 1,
                              'annihilator leaves primitive constant')
                        check(value['K_after_lower']==0, 'exact annihilator spends precision')
                    if not value['zero_pair'] and value['B']==0:
                        # Every source here is odd, and the common numerator P is odd.
                        check(FA.denominator == 1 and FA.numerator % Q**k == 0,
                              'carry-kernel evaluation retains original divisibility')
                    out['filters'].append({'words':words,'source':case['source'],
                        'k':k,'coeffs':a,**value})
        for h in range(1,17):
            a=[(-1)**(h-j)*comb(h,j) for j in range(h+1)]
            FA,F1,b=kernel(a,F(P,Q))
            width=F(P-Q,Q)*sum(abs(t) for t in b)
            # The normalized integral chart has digit size P-Q.
            out['difference_norms'].append({'words':words,'h':h,'evaluation':FA,
                'signed_mass':F(P-Q,Q)*sum(b),'width':width,
                'positive_sum':F(P-Q,Q)*sum(t for t in b if t>0),
                'negative_sum':F(P-Q,Q)*sum(t for t in b if t<0)})

    for H in (6,12,30,60):
        m=2**H-1
        rows=trajectory(m,H)
        records=[]
        for n,(x,lam,theta,o) in enumerate(rows[1:],1):
            P,Q=3**o,2**n
            value=pole_price(m,x,P,Q,Q*x-P*m)
            check(value['p']==value['q']==1, 'constant all-odd pole')
            check(value['unit']==2**(H-n), 'all-odd source reserve exact')
            records.append(value['unit'])
        out['all_odd'].append({'H':H,'source':m,'units':records})

    for m,a,c,H in ((5,3,-1,3),(17,3,-1,11),(13,5,1,7),(17,5,1,7)):
        rows=trajectory(m,H,a=a,c=c)
        returns=[n for n,row in enumerate(rows[1:],1) if row[0]==m]
        if not returns:
            # Retain only a true full first return; scan the fixed source further.
            rows=trajectory(m,100,a=a,c=c)
            returns=[n for n,row in enumerate(rows[1:],1) if row[0]==m]
        check(bool(returns),'control first return exists')
        n=returns[0]
        x,lam,theta,o=rows[n]
        P,Q=a**o,2**n
        C=Q*x-P*m
        pole=F(C,P-Q)
        check(pole==-m and pole.denominator*m+pole.numerator==0, 'cycle has zero pole form')
        out['controls'].append({'a':a,'c':c,'source':m,'period':n,'P':P,'Q':Q,'carry':C,
                                'pole':pole,'source_form':0,'lambda':lam})

    print(json.dumps(out, indent=2, default=str))
