"""Exact closed-word formulas used by the full-U selection evidence.

No discovery routines, cached results, or mathematical assertions live here.
The callers use Checker to test the properties stated on their own pages.
"""

from fractions import Fraction as F


def core(value, primes=(2, 3)):
    value = abs(value)
    if not value:
        raise ValueError('zero has no nonzero smooth core')
    for prime in primes:
        while value % prime == 0:
            value //= prime
    return value


def norm(value, primes=(2, 3)):
    value = F(value)
    return F(core(value.numerator, primes), core(value.denominator, primes))


def rho(word, multiplier=3):
    total, result, n = 0, 0, len(word)
    for i, exponent in enumerate(word):
        result += multiplier**(n-1-i) * 2**total
        total += exponent
    return result


def closed_word(word, multiplier=3, forcing=1):
    word = tuple(word)
    denominator = 2**sum(word)-multiplier**len(word)
    return [F(forcing*rho(word[i:]+word[:i], multiplier), denominator)
            for i in range(len(word))]


def profile(word):
    w = tuple(word)
    n, s = len(w), sum(w)
    if n % 2 or s % 2:
        raise ValueError('an even-even word is required')
    t, a = n//2, s//2
    x = closed_word(w)
    h = [sum(w[(i+j) % n] for j in range(t))-a for i in range(n)]
    ell, rr = [max(-z, 0) for z in h], [max(z, 0) for z in h]
    P = [2**ell[i]*x[i] for i in range(n)]
    Q = [2**rr[i]*x[(i+t) % n] for i in range(n)]
    U, S = [u-v for u,v in zip(P,Q)], [u+v for u,v in zip(P,Q)]
    alpha = [w[i]+ell[i]-ell[(i+1) % n] for i in range(n)]
    c = [3**(t-1-i)*2**sum(alpha[:i]) for i in range(t)]
    return dict(w=w, n=n, s=s, t=t, a=a, D=2**a-3**t, M=2**a+3**t,
                x=x, h=h, ell=ell, rr=rr, P=P, Q=Q, U=U, S=S,
                alpha=alpha, c=c)


def primitive(word):
    w = tuple(word)
    return all(w != w[d:]+w[:d] for d in range(1,len(w)) if len(w) % d == 0)


def minimum_pair(values, plus=False):
    """All unordered pairs; include diagonal pairs when plus=True."""
    best, count = None, 0
    for i in range(len(values)):
        for j in range(i if plus else i+1, len(values)):
            value = values[i]+values[j] if plus else values[i]-values[j]
            if not value:
                continue
            count += 1
            candidate = norm(value), i, j
            if best is None or candidate < best:
                best = candidate
    return best, count


def wrapped_word(alpha, q):
    n = len(q)
    return tuple(alpha[i]+q[(i+1) % n]-q[i] for i in range(n))
