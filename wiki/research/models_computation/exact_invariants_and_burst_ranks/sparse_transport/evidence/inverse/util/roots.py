"""Exact finite arithmetic checks for the inverse transport construction."""

from fractions import Fraction
from util.common import height, pi, require, shortcut


def roots(j,v,count):
    h=2**j*v-1
    n=h
    a=b=0
    c=Fraction(1)
    for layer in range(1,count+1):
        while n%2:
            n=shortcut(n)
            a+=1
            b+=1
            c=(3*c-1)/2
        while not n%2:
            n=shortcut(n)
            a+=1
            c/=2
        require(Fraction(3**b,2**a)*(h+1)-c==n,'affine root')
        yield {'layer':layer,'n':n,'a':a,'b':b,'c':str(c),
               'state_height':height(pi(n))}
