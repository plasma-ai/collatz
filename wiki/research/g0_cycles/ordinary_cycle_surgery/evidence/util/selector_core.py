"""Exact word decoding and affine composition for finite selector censuses."""
from fractions import Fraction as F
from functools import lru_cache

from .core import require as need
from .sparse_surgery import numerator


def cycle(word):
    a, rho = 0, 0
    for e in word:
        rho = 3*rho + 2**a
        a += e
    delta = 2**a - 3**len(word)
    need(delta != 0, "nonzero selector determinant")
    x = F(rho, delta)
    start, xs = x, []
    for e in word:
        xs.append(x)
        x = (3*x+1)/2**e
    need(x == start, "selector source/target closes")
    return xs, delta


@lru_cache(maxsize=None)
def decoder_constants(k, a):
    modulus = 1 << a
    multiplier = 3**k
    return modulus, multiplier, pow(multiplier, -1, modulus)

def decode(K,A,N):
    """Unique word at these counts/numerator, or None; uses no word census."""
    if K<1 or A<K or N<1 or N%2==0: return None
    M, power, inverse = decoder_constants(K, A)
    x=(-N*inverse)%M
    initial=x
    bits=[]
    for _ in range(A):
        b=x%2;bits.append(b)
        x=(3*x+b)//2 if b else x//2
    if sum(bits)!=K or bits[0]!=1:return None
    positions=[i for i,b in enumerate(bits) if b]
    positions.append(A)
    word=tuple(positions[i+1]-positions[i] for i in range(K))
    if numerator(word)!=N:return None
    need((power*initial+N)==M*x,'decoder affine endpoint')
    return word
