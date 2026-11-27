"""Exact first departures, initial rational-anchor prices and scoped later controls.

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


def clear(a,kappa):
    y=F(3**a-kappa,2*3**a)
    need(0<y<F(1,2),'positive rational anchor')
    w=''
    while y.denominator!=1:
        e=y.numerator%2; w+=str(e); y=(3*y+1)/2 if e else y/2
        need(len(w)<100000,'finite test horizon')
    need(w.count('1')==a,'exact ternary denominator clearing')
    need(y+1<F(3,2)**(a+1),'real height estimate')
    return int(y),w


def first_departures():
    counts={'direct':0,'tau':0,'sigma':0}; witnesses={}
    for n in range(3,40000,2):
        h=(n-1)//2; r=v2(n+1); z=run(h,r)[1]; X=run(n,r+1)[1]
        need(X==3*z+1,'initial exact relation')
        if z%2:
            need(T(X)==T(z),'direct fixed-original merger')
            counts['direct']+=1
            continue
        v=v2(z); q=v//2; core=z//4**q
        xx=run(X,2*q)[1]; yy=run(z,2*q)[1]
        need(yy==core and xx==3**(q+1)*core+1,'variable zero-pair loop')
        if v%2==0:
            # q>=1; core is odd. It does NOT merge unless q=0.
            d=q; b=F(1-3**q,2); off=2*q+1; family='tau'
        else:
            d=q+2; b=F(7-3**(q+2),2); off=2*q+2; family='sigma'
        xx=run(X,off)[1]; yy=run(z,off)[1]
        need(xx==3**d*yy+b,'complete first-escape normal form')
        need(yy%3==2,'post-odd output unit')
        need(xx!=yy,'escape not immediate merger')
        # Entire original prefix remains fixed, with input clock one ahead.
        need(xx==run(n,r+1+off)[1] and yy==run(h,r+off)[1],'fixed originals')
        counts[family]+=1
        witnesses.setdefault((family,d),dict(n=n,h=h,r=r,q=q,x=xx,y=yy,
                                           input_time=r+1+off,output_time=r+off,b=str(b)))
    need(counts == {'direct': 10000, 'tau': 3337, 'sigma': 6662}, 'complete first-departure domain')
    return counts


def valuation(n):
    need(n>0,'positive valuation input')
    return (n & -n).bit_length()-1


def clear_plus(a):
    c=F(3**a+1,2*3**a);word=''
    while c.denominator!=1:
        e=c.numerator%2;word+=str(e);c=(3*c+1)/2 if e else c/2
    need(word.count('1')==a,'exact denominator clearing')
    need(c+1<=F(3**(a+1)+1,2**(a+1)),'anchor height bound')
    return int(c),word


def negative_center_exit(X):
    Y=X-2;need(Y>0,'positive pair')
    v=valuation(X+5);q,s=divmod(v,3)
    wx,x=run(X,3*q);wy,y=run(Y,3*q)
    need((wx,wy)==('110'*q,'101'*q) and x==y+2,'maximal actual negative-cycle loops')
    need(valuation(x+5)==s,'exact first-exit residue')
    if s==0:
        wx,x=run(x,1);wy,y=run(y,1)
        need((wx,wy)==('0','0') and x==y+1,'reversed unit-translation return')
    elif s==1:
        wx,x=run(x,2);wy,y=run(y,2)
        need((wx,wy)==('10','11') and y==3*x-4,'positive rational center 4/3')
    else:
        wx,x=run(x,3);wy,y=run(y,3)
        need((wx,wy)==('111','100') and x==9*y+8,'fixed common-pole center')
        r=valuation(x+1);need(r==valuation(y+1),'identical actual odd runs')
        wx,x=run(x,r+1);wy,y=run(y,r+1)
        need(wx==wy=='1'*r+'0' and x==9*y+4,'complete common-pole excursion')
        ex=x%2;ey=y%2;need(ex==ey,'common first gamma bit')
        x,y=T(x),T(y);need(x==9*y+2,'gamma bit independent of its value')
        ex=x%2;ey=y%2;need(ex==ey,'common second gamma bit')
        x,y=T(x),T(y);need(x==9*y+(1 if ex==0 else -1),'two exact gamma exits')
    return q,s


def continuation_checks():
    counts=[0,0,0]
    for X in range(3,20003):
        q,s=negative_center_exit(X);counts[s]+=1
    for q in range(1,31):
        for s in range(3):
            X=2**(3*q+s)*3-5
            need(negative_center_exit(X)==(q,s),'unbounded actual repeat parameter')
    # Initial sigma_2: these parameters describe the same ordinary original.
    # No forward-floor premise is used in this additional anchor payment.
    anchors={a:clear_plus(a) for a in range(1,201)}
    need(3**5<2**3*2**5,'log_2(3/2)<3/5')
    need(3**3<2**5 and 9**3*4**5<15**5,'uniform original-size comparison')
    initial=[]
    for r in range(2,21):
        for u in range(1,1000,2):
            if (3**r*u+1)%8:continue
            n=2**r*u-1;h=(n-1)//2
            y0=(3**r*u+1)//8;a=valuation(y0)+1
            wx,x=run(n,r+a+3);wy,y=run(h,r+a+2)
            need(wx.startswith('1'*r+'011'),'actual initial sigma2 guard')
            need(x==3**a*y-F(3**a+1,2),'same originals reach the new center')
            m,w=anchors[a]
            need(0<m<n,'additional original anchor price')
            initial.append((r,u,a,m))
    need(clear_plus(8)[0]==3,'not always a power-of-two anchor')
    need(clear_plus(28)[0]==12,'terminal subfamily not always anchor one')
    # Later occurrences: a finite control, not a payment theorem outside the
    # preceding initial-sigma2 calculation.
    hits=withfloor=0;failures=[];maxa=0;maxm=0;sample=[]
    for n in range(3,20002,2):
        x,y=T(n),(n-1)//2;state=(1,F(2));floor=True
        for j in range(1500):
            if x<n:floor=False
            a,b=state
            if a>=1 and 2*b==-3**a-1:
                m,w=anchors[a];hits+=1;withfloor+=int(floor);maxa=max(maxa,a);maxm=max(maxm,m)
                if m>=n:failures.append([n,j+1,a,m,floor])
                if floor and len(sample)<12:sample.append([n,j+1,a,m])
            if x in (1,2) and y in (1,2):break
            state,_,_=step(state,y%2);x,y=T(x),T(y)
        else:raise ValueError('complete finite test history did not terminate')
    need(counts == [11428, 5714, 2858], 'complete exit domain')
    need(len(initial) == 2375, 'initial additional-anchor grid')
    need((hits, withfloor, maxa, maxm) == (10795, 1704, 12, 4),
         'complete later-anchor control domain')
    need(not failures, 'later prices in the finite control only')
    return len(initial), hits


def run_checks():
    counts = first_departures()
    anchors = {}
    for a in range(1, 501):
        for kappa in (1, 7):
            if 3**a > kappa:
                anchors[a, kappa] = clear(a, kappa)
    maxima = []
    for r in range(2, 15):
        choices = []
        for q in range(2*r):
            if 3**(r+q) < 2**(r+2*q):
                continue
            for a, kappa in [(q+2, 7)]+([(q, 1)] if q else []):
                m, _ = anchors[a, kappa]
                need(m < 2**r-1 or (r == 2 and m == 3), 'small original price')
                choices.append(m)
        maxima.append(max(choices))
    need(maxima == [3,4,4,7,7,7,12,12,12,12,12,16,16], 'small price table')
    need(3**51 < 2**81 and 3**3 < 2**5, 'large-r base and induction')
    need(clear(2, 7) == (1, '101'), 'sigma2 clearing word')
    need(clear(6, 1) == (6, '0011001111'), 'non-power-of-two anchor')
    # A rational center may lose positivity for the opposite sign.
    c = F(1, 9)
    for _ in range(2):
        c = (3*c-1)/2 if c.numerator % 2 else c/2
    need(c == -1, 'signed positive-center control')
    c = F(1, 9)
    quinary = []
    for _ in range(9):
        quinary.append(c)
        c = (5*c+1)/2 if c.numerator % 2 else c/2
    need(c == F(1,9) and all(z.denominator == 9 for z in quinary),
         'quinary nonclearing rational cycle')
    initial, later = continuation_checks()
    return sum(counts.values()), initial, later


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        result = run_checks()
        checker.check('first departures and anchor controls', result == (19999, 2375, 10795))
    except (ArithmeticError, RuntimeError, TypeError, ValueError) as error:
        checker.check('all exact obligations completed', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
