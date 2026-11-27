"""Native words, literal certificates, and complete odd/even runs."""

from tools import Checker

CHECK = Checker(quiet=True)


def require(ok, label):
    if not CHECK.check(str(label), bool(ok)):
        raise ValueError(label)


def step(x, a=3, c=1):
    return (a * x + c) // 2 if x & 1 else x // 2


def v2(x):
    if x <= 0:
        raise ValueError('v2 requires a positive integer')
    return (x & -x).bit_length() - 1


def affine(word, a=3, c=1):
    A, C, D = 1, 0, 1
    for bit in word:
        if bit == 'O':
            A, C = a * A, a * C + c * D
        elif bit != 'E':
            raise ValueError(bit)
        D *= 2
    return A, C, D


def follow(x, word, a=3, c=1):
    """Return None on the first nonnative letter, without formal substitution."""
    for bit in word:
        if bool(x & 1) != (bit == 'O'):
            return None
        x = step(x, a, c)
    return x


def native(x, word):
    require(x > 0, 'positive native start')
    for bit in word:
        require(bool(x & 1) == (bit == 'O'), 'literal native letter')
        x = step(x)
    return x


def source(word):
    """Least positive full native guard with the additional n=0 mod 9 guard."""
    A, C, D = affine(word)
    residue = -C * pow(A, -1, D) % D
    n = residue + D * (-residue * pow(D, -1, 9) % 9)
    require(n > 0 and n % 9 == 0, 'original ternary source guard')
    return n


def head_orbit(h, cap=2_000_000):
    """Actual first-arrival certificate, including its terminal 1 or 2."""
    out = [h]
    while out[-1] not in (1, 2) and len(out) <= cap:
        out.append(step(out[-1]))
    require(out[-1] in (1, 2), 'finite head certificate within declared cap')
    return out


def stopping(n, budget=2_000_000):
    """First physical descent, or the endpoint of a bounded number of runs.

    Every odd step increases an odd x>1. Within an even run the minimum
    exponent giving x/2**e<n is computed exactly, so descent can occur
    inside the final run. The returned tuple is (shortcut clock, x, runs).
    An unpaid return is not silently treated as a stopping certificate.
    """
    if n < 3 or not n & 1:
        raise ValueError('stopping requires an odd n>=3')
    x, clock, runs = n, 0, 0
    while x >= n and runs < budget:
        a = v2(x + 1)
        x = 3**a * ((x + 1) >> a) - 1
        clock += a
        runs += 1
        e = v2(x)
        first = max(0, x.bit_length() - n.bit_length())
        if (x >> first) >= n:
            first += 1
        e = min(e, first)
        x >>= e
        clock += e
    return clock, x, runs


def paid_prefix(n, h, budget):
    """Literal S_n check, including every point inside every allowed run."""
    targets = set(head_orbit(h)) | {1, 2}
    x, clock = n, 0
    for run in range(budget):
        a = v2(x + 1)
        for _ in range(a):
            x = step(x)
            clock += 1
            if x < n or x in targets:
                return run + 1, clock, x
        e = v2(x)
        for _ in range(e):
            x = step(x)
            clock += 1
            if x < n or x in targets:
                return run + 1, clock, x
    return None, clock, x


def repeat(x, word):
    A, C, D = affine(word)
    J = (A - D) * x + C
    if J == 0:
        require(follow(x, word) == x, 'zero displacement native cycle')
        return None, x
    count = v2(abs(J)) // len(word)
    y = x
    for _ in range(count):
        y = follow(y, word)
        require(y is not None, 'native repeated word')
    require(follow(y, word) is None, 'first failed repeated-word guard')
    require((A - D) * y + C == A**count * (J >> (len(word) * count)),
            'exact displacement transport')
    return count, y


def conditioned_displacement(n, prefix, word):
    b = n.bit_length() - 1
    h = n - (1 << b)
    orbit = head_orbit(h)
    G = ''.join('O' if y & 1 else 'E' for y in orbit[:-1])
    AG, CG, DG = affine(G)
    require(AG * h + CG == DG * orbit[-1], 'original terminal equation')
    AF, CF, DF = affine(prefix)
    x = native(n, prefix)
    A, C, D = affine(word)
    N = ((A - D) * (AF * (AG * (1 << b) + DG * orbit[-1] - CG)
                    + AG * CF) + AG * C * DF)
    J = (A - D) * x + C
    require(N == AG * DF * J, 'complete original-conditioned carry identity')
    if J:
        require(v2(abs(N)) - len(prefix) == v2(abs(J)),
                'original-conditioned valuation')
    return len(orbit) - 1, None if J == 0 else v2(abs(J))
