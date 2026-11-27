"""Exact word and series inputs for complete quadratic fiber controls."""
import math
import random
from fractions import Fraction as Q

from .common import need
from .lattice import integer_source
from .literal_words import literal


def evaluate(p):
    return sum(Q(x)*Q(2,3)**a for a,x in enumerate(p))


def point(A):
    return (evaluate(A[0]),-evaluate(A[1]),evaluate(A[2]))


def long_window(stages=3):
    word=[1]*8
    ends=[8]
    ordinals=[8]
    for i in range(1,stages+1):
        U=ordinals[-1]
        word += [0,1,1]*U+[0]+[1]*(2*U+2*i+4)
        ends.append(len(word))
        ordinals.append(5*U+2*i+4)
    return word+[0],ends,ordinals


def floor_log2_ratio(a,b):
    e=a.bit_length()-b.bit_length()
    if e>=0 and a<b*(1<<e):
        e-=1
    elif e<0 and a*(1<<(-e))<b:
        e-=1
    return e


def critical_word(stages=50):
    word=[1,0,1,1,0,0,1,0]
    U=E=4
    for j in range(1,stages+1):
        word += [1]*(j+3)
        U += j+3
        newE=max(E+1,floor_log2_ratio(3**U,2**U*(j+2)**2))
        word += [0]*(newE-E)
        E=newE
    return word


def random_word(seed=2,stages=30):
    rng=random.Random(seed)
    word=[1,0,1,1,0,0,1,0]
    for s in range(1,stages+1):
        middle=[0]
        while len(middle)<4*s+6:
            middle.append(rng.randrange(2))
        if middle[-1]:
            middle.append(0)
        word += middle+[1]*math.ceil((2*len(middle)+5*s+6)/3)
    return word+[0]


def two_point(n):
    c=[0]*n
    B=0
    M=3
    T=1
    j=0
    while B+1<n:
        h=j+2
        modulus=2**(2*j+3)
        a=(-3*M+2*T)%modulus
        b=(3*M-3*T)%modulus
        need(a%2**j==b%2**j==0,'two-point deposits have the stated divisibility')
        need((3*M+3*a+2*b)%modulus==0,'two-point ordinary-source recurrence divides exactly')
        need((T+a+b)%modulus==0,'two-point unit-evaluation recurrence divides exactly')
        c[B]=a
        c[B+1]=b
        T += a+b
        M=3**(h-1)*(3*M+3*a+2*b)//2**h
        need(M%2**(j+1)==0 and T in (modulus,2*modulus),'two-point induction and pair-boundary power of two')
        B += h
        j += 1
        if B<=n:
            need(3+evaluate(c[:B])==Q(2,3)**B*M,'exact ordinary-source residual at pair boundary')
            need(1+sum(c[:B])==T,'exact unit-source residual at pair boundary')
    need(c[:4]==[1,6,26,30] and 1+sum(c[:3])==34,'literal law fails at the stated third deposit')
    return c


def source(kind,count=700):
    if kind=='critical':
        return literal(critical_word()),None
    if kind=='seed2':
        return literal(random_word()),None
    if kind=='two_point':
        return two_point(count),3
    need(kind.startswith('x') and kind[1:].isdigit(),'declared source family')
    c,C,_=integer_source(int(kind[1:]),count)
    return c,C
