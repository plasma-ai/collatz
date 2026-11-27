"""Exact translation, cofactor-boundary and one-integer obligations."""
import math
from fractions import Fraction as F
from math import comb, gcd

from flint import fmpq, fmpq_poly, fmpz_mat
import experiments as A
import selection as S
from experiments import require
from util.checks import word_residue


def residue_value(coefficients, root, bits):
    modulus = 1 << bits
    value = 0
    for coefficient in reversed(coefficients):
        value = (value * root + coefficient) % modulus
    require(value != 0, 'nonzero modular value below declared precision')
    return (value & -value).bit_length() - 1


def translations():
    bits = 200000
    eps = A.SOURCES['pow2']
    root0 = A.fast_residue(bits, A.SOURCES['base'])
    rooteps = A.fast_residue(bits, eps)
    states0 = A.perturbed_states(100, A.SOURCES['base'])
    states1 = A.perturbed_states(100, eps)
    q, alpha = F(243, 64), F(512, 6561)
    out = []
    for M in (8, 16, 32):
        h, j = M // 2, M + 1
        w0, _ = A.polynomial_det(j, h, states0)
        we, _ = A.polynomial_det(j, h, states1)
        shift = F(1, 4) * sum(alpha**k / q**comb(k + 1, 2)
                              for k in range(1, M + 1) if eps(k))
        translated = fmpq_poly(w0)(fmpq_poly([fmpq(shift.numerator, shift.denominator), 1]))
        rational = [F(int(c.numerator), int(c.denominator)) for c in translated]
        denominator = math.lcm(*(c.denominator for c in rational))
        integral = [int(c * denominator) for c in rational]
        content = gcd(*integral)
        primitive = [c // content for c in integral]
        if primitive[-1] * we[-1] < 0:
            primitive = [-c for c in primitive]
        require(primitive == we, 'complete translated polynomial equals full perturbed determinant')
        scalar = F(content, denominator)
        other = scalar / F(2)**A.valuation(scalar, 2) / F(3)**A.valuation(scalar, 3)
        require(other == 1, 'complete content outside two and three is trivial in this window')
        modulus = 1 << bits
        y = (rooteps + shift.numerator * pow(shift.denominator, -1, modulus)) % modulus
        tail = (root0 - y) % modulus
        require(tail != 0, 'future tail has a certified nonzero residue')
        vt = (tail & -tail).bit_length() - 1
        require(vt == 12*M*M + 24*M - 2, 'first omitted reset gives exact future-tail valuation')
        require(A.valuation(shift, 3) == -8*M - 5*comb(M+1, 2), 'last past reset gives exact ternary denominator')
        value0 = residue_value(w0, root0, bits)
        value1 = residue_value(w0, y, bits)
        derivative_values = [residue_value([comb(d,k)*w0[d] for d in range(k,len(w0))], root0, bits)
                             for k in range(1,h+1)]
        margins = [v+k*vt-value0 for k,v in enumerate(derivative_values,1)]
        nu3 = min(A.valuation(c,3) for c in rational if c)
        require(A.valuation(rational[0],3) == nu3, 'constant coefficient attains the complete ternary minimum')
        contributions = [(A.valuation(F(c)*shift**k,3), k)
                         for k,c in enumerate(w0) if c]
        contributions.sort()
        require(len(contributions)==1 or contributions[0][0]<contributions[1][0],
                'the least ternary constant contribution is unique')
        require(contributions[0][0]==nu3, 'identified term pays the entire ternary loss')
        if min(margins)<0:
            require(margins.count(min(margins))==1, 'negative Taylor minimum is unique')
            require(value1-value0==min(margins), 'unique Taylor minimum gives actual value loss')
        primitive_value = residue_value(we,rooteps,bits)
        out.append(dict(M=M,h=h,deriv_margins=margins,nu3_P=nu3,
                        v2_t=vt,v3_c=A.valuation(shift,3),
                        v2_W0_C2=value0,v2_W0_at_C2minus_t=value1,
                        consuming_power=contributions[0][1],
                        primitive_margin=primitive_value-sum(map(abs,we)).bit_length()))
    return out


def future_value(n, eps, bits=2000):
    modulus = 1 << bits
    inverse = pow(3,-1,modulus)
    value = 0
    for ell in range(1,200):
        nn = n + ell
        tri = ell*n + ell*(ell+1)//2
        e1, e2 = 9*nn+6*tri-1, 7*nn+6*tri
        if min(e1,e2)>=bits:
            break
        value -= (8+eps(nn)) * (pow(inverse,8*nn+5*tri,modulus) << e1)
        value += 3 * (pow(inverse,7*nn+5*tri,modulus) << e2)
    else:
        raise ArithmeticError('future-tail cutoff did not converge at declared precision')
    return value % modulus


def cofactor_controls():
    isolated = lambda n: int(n==3)
    matrix = fmpz_mat([[future_value(1+i+j,isolated) for j in range(2)] for i in range(2)])
    raw = int(matrix.det()) % (1<<2000)
    require(raw != 0 and A.valuation(raw,2)==85, 'full-rank forcing with an even cofactor has the stated cancellation')
    out = []
    for name,eps in [('isolated_three',isolated),('pow2',A.SOURCES['pow2']),('tm',A.SOURCES['tm'])]:
        states = A.perturbed_states(20,eps)
        vs = {n:tuple(c*F(2**(13*(n+1)),3**(8*n)) for c in states[n+1]) for n in range(18)}
        for h in (2,4,6,8):
            _,scale = A.determinant_polynomial([[vs[1+i+j] for j in range(h)] for i in range(h)])
            minor = int(fmpz_mat([[1-eps(1+i+j) for j in range(h)] for i in range(h)]).det())%3
            actual = A.valuation(scale,3)
            require(actual>=-8*h*h, 'complete coefficientwise ternary lower bound')
            if minor:
                require(actual==-8*h*h, 'ternary unit determinant attains the exact content bound')
            out.append(dict(source=name,h=h,minor_mod3=minor,raw_nu3=actual))
    return out


def integer_chains():
    out=[]
    for name,eps in A.SOURCES.items():
        stages=['O'*(4*i+8)+'E'+'OE'*(i-1)+('EO' if eps(i) else 'OE') for i in range(1,10)]
        word=''.join(stages)
        C=word_residue(word)
        require(C>1,'one positive ordinary finite realizer')
        x=C-1
        values=[]
        for i,stage in enumerate(stages,1):
            require(A.valuation(x+1,2)==4*i+8,'exact deep-start depth at the same ordinary integer')
            values.append((x+1)//2**(4*i+8))
            for letter in stage:
                require(x%2==int(letter=='O'),'every literal parity step is realized')
                x=(3*x+1)//2 if letter=='O' else x//2
                require(x>0,'positive ordinary trajectory')
        for i in range(1,9):
            K=4**(i+1)-3**(i+1)+eps(i)*2**(2*i-1)
            require(2**(6*i+13)*values[i]-3**(5*i+8)*values[i-1]==K,
                    'complete integer recurrence with the same original source')
            require(K%gcd(values[i],values[i-1])==0,'adjacent gcd divides the exact forcing')
        core=values[0]
        while core%3==0:
            core//=3
        require(core>1,'normalized integer values are not restricted to two-three units')
        out.append(dict(source=name,C_bits=C.bit_length(),length=len(word),outside_core_bits=core.bit_length()))
    return out


def wider_grade_certificate():
    H=S.H
    S.common.kernel=S.fast_kernel
    eps=A.SOURCES['pow2']
    H.F=fmpq_poly(A.literal_source(eps,1881))
    H.C0=A.fast_residue(7404,eps)
    n,N,t=661,1302,1532
    H.G=n
    H.wc=1<<n
    setup=H.setup(n,N)
    basis,_=H.klass(setup,t)
    maximum=max(int(H.dot(b,b)) for b in basis)
    bound=t+1-(maximum.bit_length()+1)//2
    require(bound>=339,'fully paid larger-grade basis certifies at least339 bits')
    return dict(n=n,N=N,t=t,rank=len(basis),basis_theta_bits=bound)
