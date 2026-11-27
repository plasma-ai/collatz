"""Guarded returns and mergers of one paid original half-source.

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


E='000111110';EE='101101100'
C='110';CC='101'
FWORD='0101000';FF='0000011'


def edge(state,u,v):
    need(len(u)==len(v),'synchronous edge length')
    rho=residue(u); ry=residue(v); a=F(3)**state[0]; b=state[1]
    # Relation X=aY+b; choosing input X in its literal cylinder forces Y's
    # output bits whenever the actual starting Y is an ordinary integer.
    modulus=2**len(u)
    need(((F(rho)-b)/a-F(ry)).numerator%modulus==0,'whole edge guard')
    s=state
    for ex,ey in zip(u,v):
        s,xx,yy=step(s,int(ey));need((xx,yy)==(ex,ey),'actual parity-edge identity')
    return s


def generalized_coeff(word,p,sign):
    a=F(1);b=F(0)
    for e in map(int,word):a=p**e*a/2;b=(p**e*b+sign*e)/2
    return a,b


def until_one(n):
    values=[]
    while n!=1:
        need(len(values)<10000,'finite complete-history control')
        values.append(n);n=T(n)
    return values+[1,2,1,2]


def run_checks():
    need(edge((0,F(-1)),E,EE)==(0,F(2)),'entry to negative-cycle difference')
    need(edge((0,F(2)),C,CC)==(0,F(2)),'actual expanding return loop')
    need(edge((0,F(2)),FWORD,FF)==(0,F(-1)),'return to translation by one')
    need(edge((0,F(-1)),'001','100')==(0,F(0)),'actual merger exit')
    u29=E+C*29+FWORD;v29=EE+CC*29+FF
    need(F(3)**65/F(2)**103>1,'q=29 return expands')
    need(F(3)**63/F(2)**100<1,'q=28 return contracts')
    need(min(coeff(u29[:i])[0] for i in range(len(u29)+1))==F(1,8),'return prefix floor')
    need(max(map(len,(u29*3).split('0')))==5,'input depth in arbitrary repeated returns')
    need(max(map(len,(v29*3).split('0')))==3,'output depth in arbitrary repeated returns')
    examples=[]
    for r in (2,5,9,10,13):
        P='1'*r+'011000';Q='1'*(r-1)+'001101'
        for qs in ([],[0],[1],[29],[29,30],[40,29,35]):
            u=P+''.join(E+C*q+FWORD for q in qs)+'001'
            v=Q+''.join(EE+CC*q+FF for q in qs)+'100'
            au,bu=coeff(u);av,bv=coeff(v)
            need(au==av/2 and bu==bv-av/2,'whole original merger identity')
            rho=residue(u)
            for j in (0,1,3):
                n=rho+j*2**len(u);h=(n-1)//2
                need(0<h<n and run(n,len(u))[0]==u,'ordinary paid source')
                need(run(h,len(v))[0]==v and run(n,len(u))[1]==run(h,len(v))[1],'same original, actual merger')
            floor=min(coeff(u[:i])[0] for i in range(len(u)+1))
            if r>=10 and all(q>=29 for q in qs):need(floor==1,'whole original prefix floor')
            examples.append(dict(r=r,qs=qs,length=len(u),source_bits=rho.bit_length(),minimum_prefix_multiplier=str(floor)))
    # The same arithmetic labels do not intertwine the cousin maps.
    cousin=[]
    for p,sign in ((3,-1),(5,1)):
        ax,bx=generalized_coeff(u29,p,sign);ay,by=generalized_coeff(v29,p,sign)
        defect=bx-ay-by+1 # X'=Y'-1 for Y=X+1 would require zero.
        need(ax==ay and defect!=0,'cousin loop identity fails')
        cousin.append(dict(multiplier=p,sign=sign,return_defect=str(defect)))
    # The empty-list original word has the sharper r>=9 floor.
    need(prefix_min('1'*9+'011000001') == 1, 'empty-list r9 floor')
    need(residue('1'*9+'011000001') == 236031, 'whole-original r9 witness')
    # Complete same-original controls for the accompanying continuation
    # sketch. Stop only after both actual tracks reach their verified cycle.
    for n in (27, 1819, 23547):
        x, y = T(n), (n-1)//2
        state = (1, F(2))
        first_merge = None
        first_state = None
        balanced_before_merge = False
        t = 0
        while x not in (1, 2) or y not in (1, 2):
            need(t < 10000, 'complete actual control terminates')
            need(x == F(3)**state[0]*y+state[1], 'actual state evaluation')
            if state[0] == 0 and first_merge is None:
                balanced_before_merge = True
            if x == y and first_merge is None:
                first_merge, first_state = t, state
            state, _, _ = step(state, y % 2)
            x, y = T(x), T(y)
            t += 1
        if x == y and first_merge is None:
            first_merge, first_state = t, state
        if n == 27:
            need(first_merge == 68 and first_state == (8, F(-13120)),
                 'actual merger without the formal identity state')
            need(not balanced_before_merge, 'no odd-count-balance shortcut on 27')
        else:
            need(first_merge is None and x != y and T(T(x)) == x and T(T(y)) == y,
                 'opposite verified terminal phases at the fixed clock')
            if n == 23547:
                need(balanced_before_merge, 'balance without fixed-clock merger')
    return len(examples), len(cousin)


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        result = run_checks()
        checker.check('whole-original merger and cousin controls', result == (30, 2))
    except (ArithmeticError, RuntimeError, TypeError, ValueError) as error:
        checker.check('all exact obligations completed', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
