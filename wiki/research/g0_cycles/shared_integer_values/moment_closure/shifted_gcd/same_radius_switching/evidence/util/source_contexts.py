"""Exact asymmetric full-context residues at an explicit per-case offset."""
from .checks import require
K = 1551848006402113504948370330097145984603738386486617026684794267558205
require(K % 5 == 0, 'K % 5 == 0')
C = K // 5
S0, R0 = (422, 266)
s = lambda x: S0 + x
r = lambda x: R0 + x

def future_residue(fut):
    """z mod 2^(1+sum s) with exact valuations along fut (list of letters)."""
    mod_bits = s(fut[-1]) + 1
    z = 1 << s(fut[-1])
    for x in reversed(fut[:-1]):
        nb = mod_bits + s(x)
        m = 1 << nb
        inv3 = pow(3 ** r(x), -1, m)
        z = (z - C) * inv3 % m * (1 << s(x)) % m
        mod_bits = nb
    return (z, mod_bits)

def past_residue(past):
    """z_0 mod 3^(266+sum r) given past letters past=[x_{-1}, x_{-2}, ..., x_{-j}]."""
    e = R0 + sum((r(x) for x in past))
    m = 3 ** e
    z = C % m
    for x in reversed(past):
        z = (pow(3, r(x)) * z * pow(2, -s(x), m) + C) % m
    return (z, e)

def rho(window, j):
    fut = window[j:]
    past = window[:j][::-1]
    a, nb = future_residue(fut)
    b, e = past_residue(past)
    m2, m3 = (1 << nb, 3 ** e)
    t = (b - a) * pow(m2, -1, m3) % m3
    z = a + m2 * t
    return (z, m2 * m3)
