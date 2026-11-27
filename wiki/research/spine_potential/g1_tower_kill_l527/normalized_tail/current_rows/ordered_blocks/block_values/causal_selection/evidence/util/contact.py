"""Separate full contact kernel: unbounded potential and complete image cost."""
from fractions import Fraction as F
from math import log2
from flint import fmpq_mat, fmpq
from common import check

def matrix(rows):
    return fmpq_mat([[fmpq(F(x).numerator,F(x).denominator) for x in row] for row in rows])


def rational(q):
    return F(int(q.numerator),int(q.denominator))


def log(q):
    return log2(q.numerator)-log2(q.denominator)


def case(a,eta,g):
    mod=2**(g+3)
    m=((4-a)*eta+2**(g+2))*pow(a**3,-1,mod)%mod
    if a == 5:
        m=next(m+j*mod for j in range(3) if (4*(m+j*mod)-eta)%3 == 0)
    Y=4*m
    x=(Y-eta)//(a-2)
    check(x > 0 and (a-2)*x+eta == Y, 'positive integer bank')
    word=[]
    xx=x
    for _ in range(g+5):
        odd=xx%2
        word.append(odd)
        xx=(a*xx+eta)//2 if odd else xx//2
    check(word == [1,1,0,1]+[0]*g+[1], 'entire prescribed actual prefix')
    t=2*(2**g-1)
    delta=F(4*eta,a*a)
    c=F(2*t,a)
    T=matrix([[1,0],[1,0],[1,delta]])
    h=matrix([[0],[F(eta,2*a)],[F(eta*t,a*a)]])
    C=matrix([[int(i==j) for j in range(3)] for i in range(3)])
    C-=h*h.transpose()/(h.transpose()*h)[0,0]
    H=T.transpose()*C*T
    check(H.det() != 0, 'contact retains rank two at every gap')
    Q=H.inv()
    expected=matrix([[1,(c-1)/delta],[(c-1)/delta,((c-1)**2+c*c+1)/delta**2]])
    check(Q == expected, 'complete contact-kernel metric')
    root=matrix([[1,-Y]])
    alpha=rational((root*Q*root.transpose())[0,0])
    detq=rational(Q.det())
    chi=alpha*alpha/detq
    AA=(delta-(c-1)*Y)**2+c*c*Y*Y+Y*Y
    check(chi == AA*AA/(delta*delta*(c*c+1)), 'exact contacted chi')
    chi0=F((2*Y*Y+(Y+delta)**2)**2,2*delta*delta)
    raw=(T.transpose()*T).inv()
    rawalpha=rational((root*raw*root.transpose())[0,0])
    check(rawalpha*rawalpha/rational(raw.det()) == chi0, 'correct initial chi')
    ratio=chi/chi0
    check(ratio >= c*c/36, 'all-order relative lower bound')
    check(chi0 >= Y*Y and Y >= abs(delta), 'absolute lower bound')
    # P=(1,-t,0),(0,0,1) is the entire integer contact kernel.
    # Its image index is 16, with no hidden odd index. In Gamma_4,
    # D<4 would force |v|<2 and 4|v, hence v=0 and 4|u, impossible.
    first=(a*a-2*a*t,4*eta)
    second=(4,0)
    check(first[0]*second[1]-first[1]*second[0] == -16*eta,
          'complete integer image index')
    check((Y*first[0]+first[1])%16 == 0 and Y%8 == 4,
          'integer contact image equals Gamma_4')
    check(4*abs(delta)<2, 'complete D<4 exclusion of nonzero intercept')
    price=Y+abs(delta)
    paid_ratio=F(4)/price
    return dict(a=a,eta=eta,g=g,Y_bits=Y.bit_length(),
                log2_chi=log(chi), log2_relative=log(ratio),
                log2_proved_relative_lower=log(c*c/36),
                rank=2, contacts=1, raw_precision=4,effective_precision=2,
                exact_raw_minimum=4,log2_paid_ratio=log(paid_ratio))
