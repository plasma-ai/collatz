"""Exact cyclic affine sources and explicit, optimization-safe obligations."""

from fractions import Fraction as F
from math import gcd

from tools import Checker

CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def affine(word, multiplier=3, offset=1):
    p, q, b = 1, 1, 0
    for exponent in word:
        require(exponent >= 1, 'positive exponent')
        b = multiplier*b + offset*q
        p *= multiplier
        q <<= exponent
    return F(p, q), F(b, q)


def numerators(word, multiplier=3, offset=1):
    """Return the original positive conductor and all rotation numerators."""
    require(bool(word), 'nonempty word')
    raw = 2**sum(word)-multiplier**len(word)
    require(raw != 0, 'nonzero conductor')
    d = abs(raw)
    a, b = 0, 0
    for exponent in word:
        b = multiplier*b + offset*2**a
        a += exponent
    first = b if raw > 0 else -b
    rho = first
    result = []
    for exponent in word:
        require(rho % 2 == 1, 'odd original numerator')
        result.append(rho)
        value = multiplier*rho + offset*d
        require(value % 2**exponent == 0, 'exact source division')
        rho = value // 2**exponent
    require(rho == first, 'complete source closure')
    return d, result


def blocks(word):
    ends = [i for i, e in enumerate(word) if e >= 2]
    return [((ends[j-1]+1) % len(word),
             (end-ends[j-1]) % len(word) or len(word), word[end]-1)
            for j, end in enumerate(ends)]


def full_list(word, multiplier=3, offset=1):
    d, rs = numerators(word, multiplier, offset)
    result = list(rs)
    for start, length, _ in blocks(word):
        value = (multiplier-2)*rs[start]+offset*d
        require(value % 2**length == 0, 'exact native quotient')
        result.append(value // 2**length)
    require(all(n % 2 for n in result), 'odd complete-list numerators')
    return d, result


def even_image(nums):
    result = 2*nums[0]
    for value in nums[1:]:
        result = gcd(result, value-nums[0])
    return abs(result)


def compositions(total, length):
    if length == 1:
        yield (total,)
    else:
        for value in range(1, total-length+2):
            for tail in compositions(total-value, length-1):
                yield (value,)+tail


def first_passage_words(length, weight):
    ceilings = [(3**j).bit_length()-1 for j in range(length)]

    def visit(word, total):
        j = len(word)+1
        if j == length:
            if weight > total:
                yield word+(weight-total,)
            return
        maximum = min(ceilings[j]-total, weight-total-(length-j))
        for exponent in range(1, maximum+1):
            yield from visit(word+(exponent,), total+exponent)

    yield from visit((), 0)


def word_of(start, length):
    word = []
    value = start
    for _ in range(length):
        n = 3*value+1
        exponent = (n & -n).bit_length()-1
        value = n >> exponent
        word.append(exponent)
    return tuple(word), value


def margin(word, offset=1):
    d, rs = numerators(word)
    rho = offset*rs[0]
    modulus = 2**(sum(word)+1)
    r = rho*pow(d, -1, modulus) % modulus
    require((d*r-rho) % modulus == 0, 'integer return margin')
    return d, rho, modulus, r, (d*r-rho)//modulus


def energy(block_words, weights=None, multiplier=3, offset=1):
    """Evaluate the identity and compile a literal witness when certified."""
    m = len(block_words)
    hs = list(weights) if weights is not None else [1]*m
    require(m >= 1 and len(hs) == m, 'cyclic weight dimensions')
    require(all(h > 0 and h % 2 for h in hs), 'positive odd weights')
    maps = [affine(w, multiplier, offset) for w in block_words]
    word = sum(block_words, ())
    lam, beta = affine(word, multiplier, offset)
    require(lam != 1, 'unique affine cyclic source')
    x = beta/(1-lam)
    starts = []
    for a, b in maps:
        starts.append(x)
        x = a*x+b
    require(x == starts[0], 'joined block source closes')
    z = [h*x for h, x in zip(hs, starts)]
    delta = [z[(i+1) % m]-z[i] for i in range(m)]
    mus = [a*F(hs[(i+1) % m], hs[i]) for i, (a, b) in enumerate(maps)]
    if any(mu >= 1 for mu in mus):
        return None, delta
    ps = [b*hs[(i+1) % m]/(1-mus[i]) for i, (a, b) in enumerate(maps)]
    alphas = [(1+mu)/(1-mu) for mu in mus]
    low = max(p-a for p, a in zip(ps, alphas))
    high = min(p+a for p, a in zip(ps, alphas))
    require(sum(delta) == 0, 'closed first difference')
    require(sum(a*d*d for a, d in zip(alphas, delta)) ==
            2*sum(p*d for p, d in zip(ps, delta)), 'quadratic energy identity')
    require((len(set(ps)) == 1) == all(d == 0 for d in delta), 'exact zero fibre')
    cert = len(set(ps)) > 1 and low < high
    result = {'mu': mus, 'p': ps, 'alpha': alphas, 'interval': (low, high),
              'certificate': cert, 'values': starts}
    if cert:
        indices = [i for i, d in enumerate(delta) if 0 < abs(d) < 2]
        require(bool(indices), 'nonzero strict energy residual')
        i = min(indices, key=lambda j: abs(delta[j]))
        j = (i+1) % m
        d, rs = numerators(word, multiplier, offset)
        cuts = [sum(map(len, block_words[:i])) for i in range(m)]
        n = hs[j]*rs[cuts[j]]-hs[i]*rs[cuts[i]]
        require(F(n, d) == delta[i], 'literal original-conductor equality')
        require(0 < abs(n) < 2*d, 'strict full-numerator band')
        require((hs[j]-hs[i]) % 2 == 0, 'even coefficient sum')
        result.update(residual=delta[i], mass=hs[i]+hs[j],
                      height=max(hs[i], hs[j]), edge=i)
    return result, delta


def root_floor(n, degree):
    low, high = 0, 1 << ((n.bit_length()+degree-1)//degree)
    while low+1 < high:
        mid = (low+high)//2
        if mid**degree <= n:
            low = mid
        else:
            high = mid
    return low


def balanced_weights(block_words, scale):
    m = len(block_words)
    lambdas = [affine(w)[0] for w in block_words]
    total = F(1)
    for lam in lambdas:
        total *= lam
    prefix = F(1)
    hs = []
    for i, lam in enumerate(lambdas):
        power = scale**m*total**i/prefix**m
        q = root_floor(power.numerator//power.denominator, m)
        require(q**m <= power < (q+1)**m, 'exact algebraic rounding')
        hs.append(2*(q//2)+1)
        prefix *= lam
    return tuple(hs)
