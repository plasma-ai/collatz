"""(a) joint (q,t) class tree: q 9^t ranges over all odd residues, so the joint
cover is the cover of 2-adic x with x+3 odd (x even), by the class-determined
exit word of x.  (d) for uncovered nodes, record whether some prefix returns to
-3/-4 without surplus (trivial or deficient return) vs never returns.
(b) excess potential b - 1.5 a along the exit at the first (A)/(B) return."""
import sys, json
from fractions import Fraction as F
import shadow
from classes import det_word
from collections import Counter
def v2(d): return d.bit_length() - 1
FW = {'o': (F(3,2), 1), 'u': (F(3,4), 1), 'p': (F(1,4), 0)}
def scan(z, a, rho):
    """kind: 'A','B' if a uniform production exists; else 'R' if a return to
    -3/-4 exists without surplus; else None"""
    stack = [(z, 0, F(1))]; ret = None
    while stack:
        x, f, s = stack.pop()
        if x.denominator == 1:
            if x == -1: return 'A'
            if x in (-3, -4):
                if x == -4: f += 1; s *= F(2,3)
                e = f - a; c = (e+1)//2 if e > 0 else -((-e)//2)
                if rho*s*F(9,8)**c < 1: return 'B'
                ret = 'R'
            continue
        d = v2(x.denominator)
        if abs(x+1)*2**d > 4*3**d: continue
        r = shadow.mod3(x)
        stack.append((4*x+2, f, s*4))
        if r == 0: stack.append((4*x/3, f+1, s*F(4,3)))
        if r == 2: stack.append(((2*x-1)/3, f+1, s*F(2,3)))
    return ret
cache = {}
def cover(w):
    z = F(-3); a = 0; b = 0; rho = F(1); seenR = False
    for j in range(len(w)+1):
        k = w[:j]
        if k not in cache: cache[k] = scan(z, a, rho)
        res = cache[k]
        if res in ('A','B'): return res, j, b - 1.5*a
        if res == 'R': seenR = True
        if j < len(w):
            m, tr = FW[w[j]]; z = shadow.FWD[w[j]](z); a += tr; b += 1 if w[j]=='o' else 2; rho *= m
    return ('R' if seenR else None), None, None
