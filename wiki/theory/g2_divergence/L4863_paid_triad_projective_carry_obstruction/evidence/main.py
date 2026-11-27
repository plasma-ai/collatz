"""Fixed-anchor projective carry counterfamily with complete original prefixes.

Run from the repository root; see the owning evidence page for the full
command, domain, expected runtime and limitations. Full and quick modes
check the same cases. No cached result or private input is used.
"""

import sys
from fractions import Fraction as F

from tools import Checker, evidence_parser


def need(condition, message):
    if not condition:
        raise ValueError(message)


def T(x, mult=3, sign=1):
    return (mult*x+sign)//2 if x % 2 else x//2


def run(x, length):
    word = ''
    for _ in range(length):
        word += str(x % 2)
        x = T(x)
    return word, x


def v2(x):
    need(x > 0, 'positive valuation argument')
    return (x & -x).bit_length()-1


def coeff(word):
    a, b = F(1), F(0)
    for e in map(int, word):
        a, b = 3**e*a/2, (3**e*b+e)/2
    return a, b


def residue(word):
    a, b = coeff(word)
    modulus = 2**len(word)
    return -int(modulus*b)*pow(int(modulus*a), -1, modulus) % modulus


def prefix_min(word):
    value = minimum = F(1)
    for e in map(int, word):
        value *= F(3**e, 2)
        minimum = min(minimum, value)
    return minimum


def step(state, ey):
    d, b = state
    ex = (ey+b.numerator) % 2
    dn = d+ex-ey
    bn = (3**ex*b+ex-F(3)**dn*ey)/2
    return (dn, bn), str(ex), str(ey)


def log2_mod3(target,e):
    modulus=3**e
    j=0 if target%3==1 else 1
    value,factor,period,level=2**j,4,2,3
    for _ in range(1,e):
        level*=3
        for _ in range(3):
            if value%level==target%level: break
            value=value*factor%modulus; j+=period
        else: raise ValueError('log lift')
        factor=factor**3%modulus; period*=3
    need(pow(2,j,modulus)==target%modulus,'exact ternary log')
    return j


def track(x,m,steps):
    y=x+m;a=b=F(1);c=F(0)
    for _ in range(steps):
        ex,em,ey=x%2,m%2,y%2
        an=a*F(3)**(ey-ex);bn=b*F(3)**(ey-em)
        cn=(3**ey*c+ey-an*ex-bn*em)/2
        xn=(3**ex*x+ex)//2;mn=(3**em*m+em)//2;yn=(3**ey*y+ey)//2
        need(bn*mn+cn==(3**ey*(b*m+c)+ey-an*ex)/2,'third-track elimination')
        x,m,y,a,b,c=xn,mn,yn,an,bn,cn
    need(y==a*x+b*m+c,'literal three-source identity')
    return x,m,y,a,b,c


def run_checks():
    z=track(1,3,5)
    need(z[-1]==F(1,3),'positive carry witness')
    z=track(1,1,1)
    need(z[-1]==F(-1,3),'negative carry witness')
    P='11111011000';ap,bp=coeff(P);cp=int(bp*2**11)
    need(cp==2219,'original prefix carry')
    R=cp*pow(2**11,-1,3**7)%3**7
    need(R==991,'original endpoint guard')
    rows=[]
    for k in (3,5,7,9,11,21):
        target=(R+1)*pow(2**k-1,-1,3**7)%3**7
        L=log2_mod3(target,7)
        while L<4*k+20:L+=2*3**6
        x0=2**L*(2**k-1)-1
        n=(2**11*x0-cp)//3**7;h=(n-1)//2
        need(run(n,11)==(P,x0),'literal input prefix')
        need(run(h,10)[1]==x0+1 and 0<h<n,'paid half-source reset')
        x,m,y,a,b,c=track(x0,1,L+k)
        need(y==3**k-1,'explicit long output burst endpoint')
        need(a+b<1 and c>F(3,2)**k-2,'projective lower bound')
        projective=c/(1+a+b)
        need(projective>(F(3,2)**k-2)/2,'unbounded normalized carry')
        need(min(coeff(P[:i])[0] for i in range(12))==1,'initial prefix floor')
        need(F(3,2)**L>=2**k,'floor survives the entire displayed continuation')
        need(run(x0,L)[0]=='1'*L,'literal initial input pole run')
        rows.append(dict(k=k,L=L,source_bits=n.bit_length(),anchor=1,
                         normalized_carry_lower=str((F(3,2)**k-2)/2),
                         normalized_carry_approx=float(projective),
                         floor_through=11+L+k,input_D_lower=3*L-22))
    return rows


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        result = run_checks()
        checker.check('six complete fixed-original projective witnesses', len(result) == 6)
        checker.check('largest retained odd parameter', result[-1]['k'] == 21)
    except (ArithmeticError, RuntimeError, TypeError, ValueError) as error:
        checker.check('all exact obligations completed', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
