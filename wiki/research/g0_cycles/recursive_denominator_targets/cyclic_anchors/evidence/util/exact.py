"""Exact word arithmetic and the complete fixed-anchor contraction search."""
from fractions import Fraction as F
from math import gcd

C = (1, 2)
A = (1,) + C*2
B = (2,) + C*2
B2 = (2, 2) + C*2


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def data(w, multiplier=3, forcing=1):
    n = a = 0
    for e in w:
        require(isinstance(e, int) and e >= 1, 'positive integral exponent')
        n, a = multiplier*n + forcing*2**a, a+e
    return len(w), a, n, 2**a-multiplier**len(w)


def valuation(n, prime):
    require(n != 0, 'valuation of nonzero integer')
    n = abs(n)
    out = 0
    while n % prime == 0:
        out += 1
        n //= prime
    return out


def values(w):
    _, _, n, d = data(w)
    require(d != 0 and bool(w), 'nonempty cycle')
    x = F(n, d)
    result = []
    for e in w:
        result.append(x)
        require(x.numerator % 2 and x.denominator % 2, 'odd rational state')
        x = (3*x+1)/2**e
    require(x == result[0], 'complete rational closure')
    return result


def affine(w):
    k, a, n, _ = data(w)
    return F(3**k, 2**a), F(n, 2**a)


def compose(f, g):
    return f[0]*g[0], f[0]*g[1]+f[1]


def root(w):
    for n in range(1, len(w)+1):
        if len(w) % n == 0 and w[:n]*(len(w)//n) == w:
            return w[:n]
    raise ArithmeticError('missing primitive root')


def rank(w):
    r = root(w)
    return sum(r)-len(r), sum(e > 1 for e in r), min(values(r))


def rotations(w, expected):
    _, _, n, d = data(w)
    start = n
    for e in w:
        require(gcd(n, d) == expected, 'full rotation gcd')
        n, rem = divmod(3*n+d, 2**e)
        require(rem == 0 and n % 2, 'rotation numerator transport')
    require(n == start, 'rotation closure')


def periodic(x, k, a):
    y = x
    word = []
    used = 0
    for _ in range(k):
        if y.denominator % 2 == 0 or y.numerator % 2 == 0:
            return None
        z = 3*y+1
        if z <= 0:
            return None
        e = valuation(z.numerator, 2)
        used += e
        if e < 1 or used > a:
            return None
        word.append(e)
        y = z/2**e
    return tuple(word) if y == x and used == a else None


def trace(x, end, limit):
    seen = set()
    word = []
    for _ in range(limit+1):
        if x == end:
            return tuple(word)
        if len(word) == limit or x in seen or not x.numerator % 2 or not x.denominator % 2:
            return None
        seen.add(x)
        z = 3*x+1
        if not z:
            return None
        e = valuation(z.numerator, 2)
        if e < 1:
            return None
        x = z/2**e
        word.append(e)
    raise ArithmeticError('unreachable trace branch')


def contract(w, anchor):
    xs = values(w)
    j = xs.index(min(xs))
    w = w[j:]+w[:j]
    k, a, n, d = data(w)
    ha, hb = anchor.numerator, anchor.denominator
    require(d > 0 and anchor < min(xs), 'positive complete source and lower anchor')
    z = hb
    for prime in (2, 3):
        while z % prime == 0:
            z //= prime
    require(z == 1, 'smooth anchor denominator')
    s_value = hb*n-ha*d
    t2, t3 = valuation(s_value, 2), valuation(s_value, 3)
    umin = (1 if ha % 2 and hb % 2 else 0)-t2
    require(umin <= 0, 'proved lower-bound sign')
    u = umin
    found = []
    count = 0
    while F(2)**u < F(3)**t3:
        for s in range(umin-1, t3+1):
            upper = F(3)**s/F(2)**u
            pmax = (upper.numerator-1)//upper.denominator
            scale = F(2)**u/F(3)**s*s_value
            require(scale.denominator == 1, 'integral numerator scale')
            scale = int(scale)
            modulus = 2*hb
            common = gcd(scale, modulus)
            rhs = hb-ha*d
            if rhs % common:
                continue
            modulus //= common
            residue = ((rhs//common)*pow(scale//common, -1, modulus) % modulus
                       if modulus > 1 else 0)
            pmin = max(1, (-ha*d)//scale+1)
            pstart = pmin+(residue-pmin) % modulus
            for p in range(pstart, pmax+1, modulus):
                if gcd(p, 6) > 1:
                    continue
                alpha = F(p)*F(2)**u/F(3)**s
                nt = (alpha*s_value+ha*d)/hb
                require(nt > 0 and nt.denominator == 1 and nt.numerator % 2,
                        'congruence join gives a positive odd numerator')
                count += 1
                require(count <= 200000, 'candidate limit exhausted: no verdict')
                target = periodic(nt/d, k, a)
                if target is None:
                    continue
                require(data(target)[2] == nt, 'literal target numerator')
                require(nt/d < min(xs), 'minimum-cut contraction')
                g = gcd(n, d)
                require(gcd(int(nt), d) == g*gcd(p, d//g), 'full gcd factor')
                found.append({'p': p, 'u': u, 's': s, 'target': list(target)})
        u += 1
    return {'source': list(w), 'admissible_candidates': count, 'solutions': found}


def compositions(k, a):
    if k == 0:
        if a == 0:
            yield ()
        return
    for e in range(1, a-k+2):
        for rest in compositions(k-1, a-e):
            yield (e,)+rest


def smooth(n):
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n == 1
