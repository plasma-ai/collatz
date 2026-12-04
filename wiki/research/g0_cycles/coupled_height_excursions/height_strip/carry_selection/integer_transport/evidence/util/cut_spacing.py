"""Exact cyclic cuts and source reconstruction; no universal cut supplier."""

from fractions import Fraction as F
from math import gcd

from .model import rho


def valuation(n, prime):
    n = abs(n)
    if not n:
        raise ValueError('valuation requires a nonzero integer')
    if prime == 2:
        return (n & -n).bit_length() - 1
    result = 0
    while n % prime == 0:
        n //= prime
        result += 1
    return result


def source_values(word, need):
    """Linear-time rational reconstruction, recorded at reduced odd forcing."""
    den = 2**sum(word) - 3**len(word)
    need(den > 0, 'positive rational source denominator')
    numerator = rho(word)
    common = gcd(numerator, den)
    forcing, x = den // common, numerator // common
    xs = []
    for exponent in word:
        need(x > 0 and x % 2 == 1, 'positive odd forcing-f phase')
        xs.append(x)
        value = 3*x + forcing
        need(valuation(value, 2) == exponent, 'exact source valuation')
        x = value >> exponent
    need(x == xs[0], 'closed physical source')
    need(len(set(xs)) == len(xs), 'primitive physical source')
    return forcing, xs


def signed_coordinates(word, forcing, xs, need):
    t, a = len(word)//2, sum(word)//2
    need(len(word) == 2*t and sum(word) == 2*a, 'even-even source totals')
    h = [sum(word[:t])-a]
    for i in range(2*t-1):
        h.append(h[-1]+word[(i+t) % (2*t)]-word[i])
    U, S = [], []
    for i in range(2*t):
        P = 2**max(-h[i], 0)*xs[i]
        Q = 2**max(h[i], 0)*xs[(i+t) % (2*t)]
        U.append(F(P-Q, forcing))
        S.append(F(P+Q, forcing))
    alpha = [word[i]-max(-h[(i+1) % (2*t)], 0)+max(-h[i], 0)
             for i in range(2*t)]
    need(alpha[:t] == alpha[t:] and sum(alpha[:t]) == a and min(alpha) >= 1,
         'periodic positive normalized exponents')
    need(h[t:] == [-v for v in h[:t]] and U[t:] == [-v for v in U[:t]],
         'full antiperiodic signed seam')
    return dict(t=t, a=a, D=2**a-3**t, M=2**a+3**t,
                h=h, H=list(map(abs, h)), U=U, S=S, alpha=alpha[:t])


def context_exponent(word, i, j):
    common = total = 0
    size = len(word)
    while common < size and word[(i+common) % size] == word[(j+common) % size]:
        total += word[(i+common) % size]
        common += 1
    if common == size:
        raise ValueError('distinct primitive phases must eventually disagree')
    return common, total, min(word[(i+common) % size], word[(j+common) % size])


def cut_determinant(word, i, j):
    rotated = word[i:]+word[:i]
    cut = (j-i) % len(word)
    A, B = rotated[:cut], rotated[cut:]
    return rho(A)*(2**sum(B)-3**len(B))-rho(B)*(2**sum(A)-3**len(A))


def check_cut(word, forcing, xs, i, j, need, remove_three=False):
    t, a = len(word)//2, sum(word)//2
    D, M = 2**a-3**t, 2**a+3**t
    J = cut_determinant(word, i, j)
    delta = xs[j]-xs[i]
    need(F(J, D*M) == F(delta, forcing), 'independent complete two-arc determinant')
    length, prefix, mismatch = context_exponent(word, i, j)
    two = valuation(delta, 2)
    three = valuation(delta, 3) if remove_three else 0
    need(two == prefix+mismatch, 'first-mismatch exact dyadic valuation')
    quotient = F(delta, forcing*2**two*3**three)
    need(0 < abs(quotient) < 1, 'strict unit cut inequality')
    actual = forcing*quotient
    need(actual.denominator == 1 and actual.numerator % 2 == 1,
         'actual-forcing quotient is an ordinary odd integer')
    if remove_three:
        need(actual.numerator % 3 != 0, 'actual-forcing core is coprime to six')
    cut_u = F(J, M)
    if gcd(forcing, M) == 1:
        need(cut_u.denominator == 1, 'entire U conductor gives an integral cut')
    return dict(i=i, j=j, length=length, total=prefix, mismatch=mismatch,
                quotient=str(quotient), m_denominator=cut_u.denominator)


def find_cut(word, forcing, xs, need, half_only=False, remove_three=False):
    size = len(word)
    for i in range(size//2 if half_only else size):
        choices = [i+size//2] if half_only else range(i+1, size)
        for j in choices:
            gap = abs(xs[j]-xs[i])
            factor = gap & -gap
            if remove_three:
                factor *= 3**valuation(gap, 3)
            if gap < forcing*factor:
                return check_cut(word, forcing, xs, i, j, need, remove_three)
    return None


def width_length(xs, scale):
    length, power = 0, 1
    width = max(xs)-min(xs)
    while power*scale <= width:
        length += 1
        power *= 3
    return length


def context_cut(word, forcing, xs, need, global_only=False):
    """Sort endpoint values within each context; return the first close pair."""
    maximum = width_length(xs, forcing)
    lengths = [maximum] if global_only else range(1, min(len(word)-1, maximum)+1)
    doubled = word+word
    for length in lengths:
        if length >= len(word):
            continue
        groups = {}
        for i in range(len(word)):
            groups.setdefault(doubled[i:i+length], []).append(i)
        for context, phases in groups.items():
            phases.sort(key=lambda i: xs[(i+length) % len(word)])
            for i, j in zip(phases, phases[1:]):
                gap = xs[(j+length) % len(word)]-xs[(i+length) % len(word)]
                if gap < forcing*3**length:
                    total = sum(context)
                    need(2**total*gap == 3**length*(xs[j]-xs[i]),
                         'identical-context exact difference identity')
                    J = cut_determinant(word, i, j)
                    den = 2**sum(word)-3**len(word)
                    carry = F(xs[j]-xs[i], forcing*2**total)
                    need(F(J, den*2**total) == carry, 'both arcs give context carry')
                    need(0 < carry < 1, 'strict context spacing')
                    need((forcing*carry).denominator == 1 and forcing*carry >= 1,
                         'actual-forcing context spacing accepted')
                    return dict(i=i, j=j, length=length, total=total, carry=str(carry))
    return None


def check_residue_gap(xs, forcing, need):
    for i in range(len(xs)):
        for j in range(i+1, len(xs)):
            gap = F(abs(xs[j]-xs[i]), forcing)
            if gap.denominator == 1:
                continue
            modulus = 1 << gap.numerator.bit_length()
            residue = gap.numerator*pow(gap.denominator, -1, modulus) % modulus
            need(residue > gap, 'complete residue detects a nonintegral gap')
            return
    need(forcing == 1, 'all integral phase gaps force integrality when an exponent is one')
