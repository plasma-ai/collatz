"""Class tree with two exact uniform targets for the shadow g = w(-3):
 (A) an inverse path W with W(g) = -1   (then V^k, k ~ 0.29 t);
 (B) an inverse path W with W(g) in {-3,-4} (then V to -3 if -4, then (UV)^s)
     and slope condition rho * (9/8)^ceil((f-a)/2) < 1, where rho is the slope of
     W o w, a the trits added by w (o,u letters), f the trits used by W (U,V).
Inverse paths stop when the denominator clears (an integer other than the
targets has no inverse path to them)."""
import sys, json
from fractions import Fraction as F
import shadow
from classes import det_word
FW = {'o': (F(3,2), 1), 'u': (F(3,4), 1), 'p': (F(1,4), 0)}
def v2(d): return d.bit_length() - 1
def best(z, a, rho):
    """search inverse paths from dyadic z; return 'A' or 'B' or None"""
    stack = [(z, 0, F(1))]
    while stack:
        x, f, s = stack.pop()
        if x.denominator == 1:
            if x == -1: return 'A'
            if x in (-3, -4):
                if x == -4: f += 1; s *= F(2,3)
                e = f - a; c = (e + 1)//2 if e > 0 else -((-e)//2)
                if rho * s * F(9,8)**c < 1: return 'B'
            continue
        d = v2(x.denominator)
        if abs(x + 1) * 2**d > 4 * 3**d: continue
        r = shadow.mod3(x)
        stack.append((4*x+2, f, s*4))
        if r == 0: stack.append((4*x/3, f+1, s*F(4,3)))
        if r == 2: stack.append(((2*x-1)/3, f+1, s*F(2,3)))
    return None
cache = {}
def covered(w):
    z = F(-3); a = 0; rho = F(1)
    for j in range(len(w)+1):
        key = w[:j]
        if key not in cache: cache[key] = best(z, a, rho)
        if cache[key]: return cache[key]
        if j < len(w):
            m, tr = FW[w[j]]; z = shadow.FWD[w[j]](z); a += tr; rho *= m
    return None
