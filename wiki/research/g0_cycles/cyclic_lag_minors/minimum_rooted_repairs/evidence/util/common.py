"""Exact affine rows and norm arithmetic; no cached result is a premise."""
from fractions import Fraction as F
from pathlib import Path
import json

WIKI = Path(__file__).resolve().parents[6]
L2171 = json.loads((WIKI / "theory/g0_cycles/L2171_bounded_combination_hybrid_obstruction/evidence/assets/fixture.json").read_text())
if isinstance(L2171, dict):
    for key in ("word", "exponents", "a"):
        if key in L2171:
            L2171 = L2171[key]
            break

def need(condition, message):
    if not condition:
        raise RuntimeError(message)

req = need

def v2(n):
    n = abs(n)
    req(n != 0, "v2(0)")
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def cycle_of(word, mult=3, c=1):
    S, A = 0, 0
    for a in word:
        S = mult * S + (1 << A)
        A += a
    D = (1 << A) - mult ** len(word)
    x = F(c * S, D)
    labs = []
    for a in word:
        labs.append(x)
        x = (mult * x + c) / (1 << a)
    req(x == labs[0], "closure")
    return D, c * S, labs


def rotate_to_min(word, mult=3, c=1):
    _, _, labs = cycle_of(word, mult, c)
    i = min(range(len(word)), key=lambda k: labs[k])
    return word[i:] + word[:i], labs[i]


def first_contraction(word, mult=3):
    B = 0
    for j, e in enumerate(word, 1):
        B += e
        if (1 << B) > mult ** j:
            return j, B
    return None, None


def prefix_S(word, j, mult=3):
    S, B = 0, 0
    for e in word[:j]:
        S = mult * S + (1 << B)
        B += e
    return S, B

def contexts(word, i, j, cap):
    K = len(word)
    t, Fw = 0, 0
    while t < cap and word[(i + t) % K] == word[(j + t) % K]:
        Fw += word[(i + t) % K]
        t += 1
    h = 0
    while h < cap and word[(i - 1 - h) % K] == word[(j - 1 - h) % K]:
        h += 1
    return Fw, h


def christoffel(K, A):
    return [((i + 1) * A) // K - (i * A) // K for i in range(K)]

def core(n, primes=(2, 3)):
    n = abs(n)
    for p in primes:
        while n and n % p == 0:
            n //= p
    return n


def norm(z):
    z = F(z)
    return F(core(z.numerator), core(z.denominator))
