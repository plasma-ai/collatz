"""Numerators at every actual odd phase of a complete source."""
from mixing_test_lib import rho

def phase_numerators(h):
    m=len(h); E=sum(h); D=2**E-3**m
    ns=[rho(h)]
    for e in h[:-1]:
        value=3*ns[-1]+D
        if value%(1<<e):
            raise ArithmeticError('phase division')
        ns.append(value>>e)
    return D, ns
