"""Exact finite prefix, return and reservoir-boundary certificates for L1406.

Full deterministic integer/rational check with no external inputs or outputs.
The asymptotic contraction and continuity arguments are not finite tests.
"""

from fractions import Fraction as F

from tools import Checker, evidence_parser


def parity(x):
    return x.numerator % 2 if isinstance(x,F) else x%2


def step(x):
    if isinstance(x,F):
        return (3*x+1)/2 if parity(x) else x/2
    return (3*x+1)//2 if x%2 else x//2


def val(x,p):
    if isinstance(x,F):
        return val(x.numerator,p)-val(x.denominator,p)
    if not x:
        raise ValueError('The valuation at zero is not finite.')
    x,count = abs(x),0
    while x%p == 0:
        x //= p
        count += 1
    return count


def word(x,length):
    result = []
    for _ in range(length):
        result.append(parity(x))
        x = step(x)
    return result


def residue(x,modulus):
    return x.numerator*pow(x.denominator,-1,modulus)%modulus


ALPHA = F(-2124746,117733)
MULT = F(3**14,2**22)


def shadow(ell,eps):
    k = ell-2
    rr = ((1-eps/2)*k).__ceil__()
    rr = (rr+21)//22
    p,mm = 22*rr,k-22*rr
    if mm <= 0:
        raise ValueError('This finite witness must have a positive shadow length.')
    sigma = residue((F(-18)-ALPHA)/3**(14*rr),2**mm)
    n = (residue(ALPHA,2**k)+2**p*sigma)%2**k+2**(k+1)
    return n,p,mm


def recover(bits):
    slope,offset,den = 1,0,1
    for bit in bits:
        if bit:
            slope,offset = 3*slope,3*offset+den
        den *= 2
    return (-offset*pow(slope,-1,den))%den


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    check = Checker(quiet=True)
    wa,wb = word(ALPHA,22),word(ALPHA+1,22)
    check.check('pinned rational words',
                ''.join(map(str,wa)) == '0111111111001101101000' and
                ''.join(map(str,wb)) == '1111111111011000000011')
    cycles = []
    for base in (ALPHA,ALPHA+1):
        x,aa,bb = base,[],[]
        for _ in range(22):
            aa.append(val(x+1,2))
            bb.append(val(x+1,3))
            x = step(x)
        check.check('rational return',x == base)
        cycles.append((aa,bb))
    check.check('cycle valuation maxima',
                max(v for row,_ in cycles for v in row) == 12 and
                max(v for _,row in cycles for v in row) == 12)
    x,y,d,good = -18,-17,0,True
    for t in range(161):
        if t>=6:
            good &= abs(F(d)-F(t,33))<=4
        d += x%2-y%2
        x,y = step(x),step(y)
    check.check('mixed-cycle discrepancy remainder',good)
    for eps in (F(1,10),F(1,5),F(1,2)):
        for ell in (4000,10000):
            n,p,mm = shadow(ell,eps)
            h = ((1-eps)*ell).__floor__()
            check.check(f'shadow bit length and observed prefix {eps} {ell}',
                        n.bit_length() == ell and h<p)
            x,y,d,good = n,n+1,0,True
            splice = []
            for t in range(p+mm):
                if t<p:
                    good &= x%2 == wa[t%22] and y%2 == wb[t%22]
                if t in (p-2,p-1,p):
                    splice.append((val(y+1,2),cycles[1][0][t%22]))
                if t == p:
                    good &= (x+18)%2**mm == 0 and (y+17)%2**mm == 0 and d == 0
                d += x%2-y%2
                x,y = step(x),step(y)
            check.check(f'exact prefixed shadow {eps} {ell}',good and abs(F(d)-F(mm,33))<=4)
            check.check(f'Y boundary valuations {eps} {ell}',splice == [(6,12),(5,11),(4,10)])
            k = ell-2
            nr = residue(ALPHA,2**k)+2**(k+1)
            rr = (eps*k/44).__floor__()
            x = nr
            for _ in range(22*rr):
                x = step(x)
            ell2 = x.bit_length()
            h2 = ((1-eps)*ell2).__floor__()
            check.check(f'exact expanding return {eps} {ell}',
                        F(x)-ALPHA == MULT**rr*(nr-ALPHA) and ell2>ell)
            check.check(f'retained return words {eps} {ell}',
                        k-22*rr>=h2+13 and
                        word(x,h2) == (wa*(h2//22+1))[:h2] and
                        word(x+1,h2) == (wb*(h2//22+1))[:h2])
    q3 = 3**13
    for ell,eps in ((4000,F(1,5)),(10000,F(1,10))):
        n,p,_ = shadow(ell,eps)
        k = ell-2
        correction = (residue(ALPHA,q3)-n)*pow(2**k,-1,q3)%q3
        n += 2**k*correction
        good = 0<=correction<q3
        for endpoint in (0,1):
            x = n+endpoint
            for t in range(p-13):
                good &= val(x+1,3) == cycles[endpoint][1][t%22]
                x = step(x)
        check.check(f'additional ternary congruence {ell}',good)
    check.check('full-prefix reconstruction',
                all(recover(word(n,n.bit_length())) == n for n in range(1,4097)))
    print('Exact rational cycles, six positive prefix/return pairs, ternary repair and full-prefix reconstruction checked.')
    print('The asymptotic exclusion and continuous/top-bit extensions require the written proofs.')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
