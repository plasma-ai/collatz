"""Exact finite reset, predictor-enclosure and revelation checks for L1405.

Full deterministic check; no external inputs or outputs. The limiting
and all-coefficient arguments remain in the written proof.
"""

from fractions import Fraction as F

from tools import Checker, evidence_parser


def parity(x):
    return x.numerator % 2 if isinstance(x, F) else x % 2


def step(x):
    if isinstance(x, F):
        return (3*x+1)/2 if parity(x) else x/2
    return (3*x+1)//2 if x % 2 else x//2


def val(x, p):
    if isinstance(x, F):
        return val(x.numerator, p)-val(x.denominator, p)
    if not x:
        raise ValueError('The valuation at zero is not finite.')
    x, count = abs(x), 0
    while x % p == 0:
        x //= p
        count += 1
    return count


def bracket(x, prime, discount, length):
    bound = (x+1).bit_length()
    total, weight = F(0), F(1)
    for _ in range(length):
        total += (1-discount)*weight*val(x+1, prime)
        x = step(x)
        weight *= discount
    tail = weight*(bound+length+discount/(1-discount))
    return total, total+tail


def energy(x, y, d):
    r = val(x+1, 2)-val(y+1, 2)
    return (d+r)**2+r*r


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    for jj in (5, 7, 9):
        kk = 2**jj
        u, w = 3**kk-1, 3**(kk+1)-1
        check.check(f'binary reset depths {jj}',
                    (val(u,2),val(w,2),val(w//2-1,2)) == (jj+2,1,jj+1))
        check.check(f'positive adjacent realization {jj}',
                    (step(2*u),step(2*u+1)) == (u,w))
        x, good = u//2, True
        for j in range(jj+1):
            good &= x % 2 == 0 and val(x+1,3) == val(2**(j+1)-1,3)
            x = step(x)
        check.check(f'zero anchor after reset {jj}', good)
        y, constant, odds, good = w//2, F(-1,2), 0, True
        for j in range(jj):
            bit = 1-j%2
            good &= y%2 == bit and constant > -1
            good &= (y-constant)*2**(j+1) == 3**(kk+1+odds)
            good &= val(y+1,3) == val(constant+1,3)
            constant = (3*constant+1)/2 if bit else constant/2
            odds += bit
            y = step(y)
        check.check(f'one anchor after reset {jj}', good)
        check.check(f'reset energy {jj}',
                    (energy(u,w,-1),energy(u//2,w//2,-1)) == (1,5))
        for disc in (F(1,4),F(1,2),F(3,4)):
            for x in (u,w,u//2,w//2):
                lo, hi = bracket(x,3,disc,220)
                longer, _ = bracket(x,3,disc,300)
                check.check(f'rational ternary enclosure {jj} {disc} {x%17}',
                            lo <= longer <= hi and hi-lo < F(1,10**6))
        for ell in range(4):
            x = 2**ell*3**(kk-ell)-1
            y = 3*x+2
            check.check(f'incoming valuation coordinates {jj} {ell}',
                        (val(x+1,2),val(y+1,2),val(x+1,3),val(y+1,3))
                        == (ell,ell,kk-ell,kk-ell+1))
            check.check(f'incoming positive realization {jj} {ell}',
                        (step(2*x),step(2*x+1)) == (x,y))
            z = x
            for _ in range(ell):
                z = step(z)
            check.check(f'incoming run reaches reset {jj} {ell}', z == u)
    for kk in (41,101,401):
        x,y,d = 2**(kk+1)-2,2**(kk+1)-1,0
        d += x%2-y%2
        x,y = step(x),step(y)
        good = True
        for j in range(kk+1):
            good &= (x,y,d) == (3**j*2**(kk-j)-1,3**(j+1)*2**(kk-j)-1,-1)
            good &= energy(x,y,d) == 1 and (val(x+1,3),val(y+1,3)) == (j,j+1)
            d += x%2-y%2
            x,y = step(x),step(y)
        check.check(f'whole common-odd segment {kk}',good)
        n = 2**kk-5
        x1,y1,d1 = step(n),step(n+1),1
        x2,y2,d2 = step(x1),step(y1),2
        check.check(f'revelation coordinates {kk}',
                    (x1,y1,x2,y2) == (3*2**(kk-1)-7,2**(kk-1)-2,
                                      9*2**(kk-2)-10,2**(kk-2)-1))
        check.check(f'revelation energy {kk}',
                    (energy(x1,y1,d1),energy(x2,y2,d2)) == (5,(kk-4)**2+(kk-2)**2))
        check.check(f'pre-revelation ternary depth {kk}',
                    val(y1+1,3) == 1+val((kk-1)//2,3))
        z, good = x1, True
        for j in range(kk-5):
            good &= val(z+1,3) == (1,2,0)[j%3]
            z = step(z)
        check.check(f'non-revealing ternary cycle {kk}',good)
    print('Exact reset anchors, rational enclosures and three valuation families checked.')
    print('All limiting and uniform exclusions require the written author proof.')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
