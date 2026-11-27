"""Exact finite modular and compensated-energy certificates for L1407.

Full deterministic integer/rational check. No floating arithmetic or
external inputs; the arbitrary-horizon conclusion uses the written proof.
"""

from fractions import Fraction as F

from tools import Checker, evidence_parser


def step(x):
    return (3*x+1)//2 if x%2 else x//2


def a(x):
    value = abs(x+1)
    if not value:
        raise ValueError('The valuation at minus one is not finite.')
    return (value & -value).bit_length()-1


def q2(x,y,d):
    r = a(x)-a(y)
    return 2*d*d+2*d*r+r*r


def runend(x):
    return 3**a(x)*((x+1)>>a(x))


def trace(x,y,d,length):
    result = []
    for _ in range(length+1):
        result.append((x,y,d))
        d += x%2-y%2
        x,y = step(x),step(y)
    return result


def exponent(bits):
    ee = 0
    for j in range(3,bits):
        if pow(9,ee,2**(j+1)) != (-55)%2**(j+1):
            ee += 2**(j-3)
    return 2*ee


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    check = Checker(quiet=True)
    check.check('pinned modular progression',
                pow(3,15154,2**16) == (-55)%2**16 and pow(3,16384,2**16) == 1)
    for kk in (15154,31538,47922):
        initial = 3**kk-1
        x = initial//8
        rows = trace(x,2,kk-2,16)
        neg = trace(-7,2,0,16)
        check.check(f'reachable valuation depth {kk}',initial%16 == 8 and x%2**13 == (-7)%2**13)
        check.check(f'finite parity and valuation match {kk}',all(
            rows[j][0]%2 == neg[j][0]%2 and a(rows[j][0]) == a(neg[j][0])
            for j in range(11)))
        differences = []
        good = True
        for j in range(5):
            x0,y0,d0 = rows[j]
            x6,y6,d6 = rows[j+6]
            good &= y6 == y0 and d6 == d0+1 and a(x6) == a(x0)
            good &= 64*(x6-neg[j][0]) == 81*(x0-neg[j][0])
            good &= runend(x6)*runend(y6)>runend(x0)*runend(y0)
            differences.append(F(q2(x6,y6,d6)-q2(x0,y0,d0),2))
        check.check(f'exact six-step affine and height comparison {kk}',good)
        check.check(f'five square differences {kk}',differences == [2*kk-2,2*kk-2,2*kk-1,2*kk-1,2*kk-1])
        old = max(F(q2(*rows[j]),2)-j for j in range(5))
        new = max(F(q2(*rows[j+6]),2)-j for j in range(5))
        check.check(f'exact beta-zero window maximum {kk}',old == kk*kk-2*kk and new-old == 2*kk-1)
    for horizon in (0,1,4,7):
        bits = horizon+12
        kk = exponent(bits)
        rows = trace((3**kk-1)//8,2,kk-2,horizon+6)
        neg = trace(-7,2,0,horizon+6)
        check.check(f'arbitrary horizon modular lift {horizon}',
                    pow(3,kk,2**bits) == (-55)%2**bits and all(
                        a(rows[j][0]) == a(neg[j][0]) for j in range(horizon+7)))
    for n in range(1,1001):
        x,y,d,good,terminal = n,n+1,0,True,True
        for _ in range(30):
            z,r = x%2-y%2,a(x)-a(y)
            w = (a(x//2) if x%2 == 0 else 0)-(a(y//2) if y%2 == 0 else 0)
            xx,yy,dd = step(x),step(y),d+z
            change = q2(xx,yy,dd)-q2(x,y,d)
            good &= change == 2*d*(z+w)+2*r*w+z*z+w*w
            if x in (1,2) and y in (1,2):
                terminal &= change == 0
            x,y,d = xx,yy,dd
        check.check(f'quadratic transport and terminal invariance {n}',good and terminal)
    good = True
    for x in range(1,4097):
        xx = x
        for _ in range(a(x)):
            xx = step(xx)
        good &= xx+1 == runend(x)
        if x%2:
            good &= runend(step(x)) == runend(x)
        else:
            hh = a(x//2)
            good &= runend(step(x))*2**(hh+1) == 3**hh*(x+2)
    check.check('exact run-end product identities',good)
    for kk in (9,17,41,101):
        rows = trace(2**kk-5,2**kk-4,0,2)
        check.check(f'revelation compensated square {kk}',
                    q2(*rows[1]) == 5 and
                    q2(*rows[2])-q2(*rows[1]) == kk*kk-8*kk+15)
    for kk in (3,9,17,41):
        rows = trace(2**kk-4,2**kk-3,0,3)
        energies = []
        for x,y,d in rows[1:]:
            r = a(x)-a(y)
            energies.append((d+r)**2+r*r)
        check.check(f'mirror revelation and exact cancellation {kk}',
                    energies == [1,(kk-3)**2+(kk-2)**2,0] and rows[3][0] == rows[3][1])
    kk = 32
    u,w = 3**kk-1,3**(kk+1)-1
    check.check('ternary reset compensated cost',
                q2(u,w,-1) == 2 and q2(u//2,w//2,-1) == 5)
    print('Exact modular witnesses, quadratic transport, run-end products and revelation costs checked.')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
