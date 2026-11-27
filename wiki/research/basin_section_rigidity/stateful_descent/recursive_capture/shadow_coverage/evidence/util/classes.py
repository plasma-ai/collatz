"""2-adic class tree of the packet length t for the family n_t = q 8^t - 3.
For t = c mod 2^K, x_t = q 9^t - 3 is fixed mod 2^(K+3), so the post-packet
word is determined while the bits last.  A class is covered when a determined
prefix w has w(-3) in T(-1).  Count uncovered classes per level."""
import sys, json
from fractions import Fraction as F
sys.setrecursionlimit(10000)
import shadow
def det_word(r, L):
    """letters determined by y = r mod 2^L"""
    w = ''
    while True:
        if L >= 1 and r & 1:
            w += 'o'; r = ((3*r+1)//2) % (1 << (L-1)) if L > 1 else 0; L -= 1
        elif L >= 2:
            if r % 4 == 0: w += 'u'; r = (3*r//4) % (1 << (L-2)) if L > 2 else 0
            else: w += 'p'; r = ((r-2)//4) % (1 << (L-2)) if L > 2 else 0
            L -= 2
        else: return w
        if L <= 0: return w
cache = {}
def covered(w):
    z = F(-3)
    for j in range(len(w)+1):
        key = w[:j]
        if key in cache: res = cache[key]
        else:
            res = shadow.member(z) is not None; cache[key] = res
        if res: return j
        if j < len(w): z = shadow.FWD[w[j]](z)
    return None
