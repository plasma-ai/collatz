"""Exact compressed certificate for the two-sided residue-floor countermodel.

The word is Q B^322522, Q=(2,2,24,1,2) in coast lengths and
B_i=floor((i+1)*15601/4563)-floor(i*15601/4563). A coast g means
the literal exponent block 1^(g-1),3. No expanded long word is used.
"""
from fractions import Fraction as F
from math import gcd
from tools import Checker

CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def affine(gaps):
    a, b = F(1), F(0)
    for g in gaps:
        rho = F(3**g, 1 << (2 + g))
        a, b = rho*a, rho*b + F(1, 8)
    return a, b


def floor_residue(gp, g, gn, H=2, d=1):
    # The next cofactor is odd; the previous coast fixes the 3-adic residue.
    Q, R = 1 << (H + 1 + gn), 3**gp
    r = ((Q//2 - d) * pow(3, -g, Q)) % Q
    t = d*pow(2, -(H + g), R) % R
    out = r + Q * ((t-r) * pow(Q, -1, R) % R)
    require(0 < out < Q*R, 'CRT residue is the least positive representative')
    return out


def power_interval(x, n):
    scale = 1 << 128
    lo = x.numerator*scale // x.denominator
    hi = (x.numerator*scale + x.denominator-1) // x.denominator
    lower = upper = scale
    while n:
        if n & 1:
            lower, upper = lower*lo//scale, (upper*hi+scale-1)//scale
        lo, hi = lo*lo//scale, (hi*hi+scale-1)//scale
        n >>= 1
    return F(lower, scale), F(upper, scale)


def main():
    base = [((i+1)*15601)//4563 - (i*15601)//4563 for i in range(4563)]
    qword = [2, 2, 24, 1, 2]
    repeat = 322522
    require(set(base) == {3,4}, 'base alphabet')
    require(sum(base) == 15601, 'base count')
    require(gcd(15601,4563) == 1, 'primitive balanced base')
    require(qword.count(24) == 1 and max(base) < 24,
            'unique longest coast makes the complete physical word primitive')

    # Exact full closed base cycle, without Fraction arithmetic at every row.
    N, B = 0, 1
    for g in base:
        N = 3**g*N + B*(1 << (g-1))
        B <<= 2+g
    D = B - 3**15601
    require(D>0, 'base positive closure')
    require(N % D != 0, 'balanced H2 base is nonordinary in trial cell')
    center, lam = F(N,D), F(3**15601,B)
    T, numerators = N, []
    for g in base:
        require(T % (1 << (g-1)) == 0, 'base cofactor division')
        numerators.append(T >> (g-1))
        raw = 3**g*T + D*(1 << (g-1))
        require(raw % (1 << (2+g)) == 0, 'base adjacent row')
        T = raw >> (2+g)
    require(T == N, 'base closing row')
    for i,g in enumerate(base):
        r=floor_residue(base[i-1],g,base[(i+1)%len(base)])
        require(numerators[i] > 1150*D*r, 'base CRT floor with certified margin')

    # The analogous complete control in the actual consumer cell (3,5).
    base3=[((i+1)*15601)//3042 - (i*15601)//3042 for i in range(3042)]
    require(set(base3) == {5,6} and gcd(15601,3042) == 1,
            'primitive H3 balanced control')
    n3,b3=0,1
    for g in base3:
        n3=3**g*n3+b3*(1 << (g-1))
        b3 <<= 3+g
    require(b3-3**15601 == D and (5*n3) % D != 0,
            'positive nonordinary H3 consumer-cell control')
    z3=n3
    for i,g in enumerate(base3):
        require(z3 % (1 << (g-1)) == 0, 'H3 cofactor division')
        r=floor_residue(base3[i-1],g,base3[(i+1)%len(base3)],H=3,d=5)
        require(5*(z3 >> (g-1)) > 17*D*r, 'H3 CRT floors with certified margin')
        raw=3**g*z3+D*(1 << (g-1))
        require(raw % (1 << (3+g)) == 0, 'H3 adjacent row')
        z3=raw >> (3+g)
    require(z3 == n3, 'H3 complete closing row')

    aq,bq = affine(qword)
    ap,bp = affine(qword[:2])
    lo,hi = power_interval(lam,repeat)
    require(0 < lo <= hi < 1 and aq*hi < 1, 'full positive closing multiplier')
    require((aq-1)*center+bq > 0, 'fixed-point expression increases with the power')
    lower=(center*(1-lo)+lo*bq)/(1-aq*lo)
    upper=(center*(1-hi)+hi*bq)/(1-aq*hi)
    require(center < lower <= upper, 'closed value is above the base center')
    # These enclose the exact rational fixed point of B^repeat composed after Q.
    c_lo,c_hi=ap*lower+bp,ap*upper+bp
    require(F(707049,100000) < c_lo/(1 << 23)
            <= c_hi/(1 << 23) < F(14141,2000), 'central cofactor exact enclosure')
    require(59311622 < c_lo <= c_hi < 59311623 < (1 << 26),
            'a phase lies below 2^(H+g_max)')

    # Four ordinary cofactor transitions explain the small central residue.
    ws=[92792503,52195783,7,247125844421,46336095829]
    for i in range(4):
        require((1 << (2+qword[i+1]))*ws[i+1] == 3**qword[i]*ws[i]+1,
                'ordinary local cofactor transition')
    u=lower
    for i,g in enumerate(qword):
        gp=qword[i-1] if i else base[-1]
        gn=qword[i+1] if i+1<len(qword) else base[0]
        r=floor_residue(gp,g,gn)
        require(100*u > 101*(1 << (g-1))*r, 'inserted coast CRT floor')
        u=F(3**g,1 << (2+g))*u+F(1,8)
    require(u > center, 'every base repetition dominates the closed base cycle')
    # The remaining base phases use its verified floors. Check both changed seams.
    first=floor_residue(qword[-1],base[0],base[1])
    last=floor_residue(base[-2],base[-1],qword[0])
    require(u > 30000*(1 << (base[0]-1))*first, 'first base seam')
    require(numerators[-1] > 30000*D*last, 'last base seam')

    # A larger, phase-dependent local precision does reject the same closed word.
    prefix=[e for g in qword for e in [1]*(g-1)+[3]]
    ul,uh=lower,upper
    for e in prefix[:7]:
        ul,uh=(3*ul+(e==3))/(1 << e),(3*uh+(e==3))/(1 << e)
    require(200176727 < ul <= uh < 200176728, 'adaptive phase real enclosure')
    suffix=prefix[7:]
    require(suffix == [1]*20+[3,3,1,3], 'exact 24-row future context')
    nn,bb,aa=0,1,1
    for e in suffix:
        nn,bb,aa=3*nn+bb*(e==3),bb*(1 << e),3*aa
    require(bb == 1 << 30 and bb > 3*uh, 'adaptive modulus dominates outgoing size')
    rr=(-nn*pow(aa,-1,bb))%bb
    require(rr == 466616320 and rr > uh, 'adaptive least-residue floor is violated')
    print('coasts:',len(qword)+len(base)*repeat)
    print('odd rows:',sum(qword)+sum(base)*repeat)
    print('total exponent:',sum(qword)+sum(base)*repeat+2*(len(qword)+len(base)*repeat))
    print('central cofactor: 7.07049 < w < 7.07050')
    print('adaptive rejection: U < 200176728 < 466616320, modulus 2^30')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
