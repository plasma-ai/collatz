"""Phase-floor content bound for shifted gcds, L10136.

Checks the content identity Y_j=(M/d)*w_j, the bound G/(2q)<=min Y_j and its
equality cases, coast constancy, the coverage threshold and the high-word
relaxation on the q5, q13, q47, six-coast and five-coast controls, the
nonclosed (3,5) prefix cofactors, every binary word of at most five coasts at
H=2 and four coasts at H=3,4 with coast lengths up to 7, 9 and 12, listed
general-alphabet words, and Corollary N on every binary high word found.
Exact integer/rational algebraic checks; the near-critical inequality also
has supplementary floating-logarithm checks, not rigorous certificates.
Default and --quick have identical finite coverage. No output files are written."""
from tools import Checker, evidence_parser
evidence_parser('Phase-floor content bound for shifted gcds, L10136.').parse_args()
CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


from fractions import Fraction as F
from functools import reduce
from itertools import product
from math import gcd, log


def lcm_den(values):
    return reduce(lambda s, f: s * f.denominator // gcd(s, f.denominator),
                  values, 1)


def rational_gcd(values):
    den = lcm_den(values)
    return F(reduce(gcd, [int(v * den) for v in values]), den)


def runs(word):
    m = len(word)
    a, b = [], []
    for j in range(m):
        r = 0
        while word[(j + r) % m] == 1:
            r += 1
        a.append(r)
        r = 0
        while word[(j - 1 - r) % m] == 1:
            r += 1
        b.append(r)
    return a, b


def analyse(word):
    """Exact data of the closed word; None if D<=0."""
    H = reduce(gcd, [e - 1 for e in word])
    if H == 0:
        return None
    M = 2**H - 1
    A, B, N = 1, 1, 0
    for e in word:
        N = 3 * N + B * ((2**(e - 1) - 1) // M)
        A, B = 3 * A, B * 2**e
    D = B - A
    if D <= 0:
        return None
    d, u = D // gcd(D, N), N // gcd(D, N)
    U = []
    for e in word:
        U.append(u)
        nxt = 3 * u + d * ((2**(e - 1) - 1) // M)
        require(nxt % 2**e == 0, 'adjacent ordinary row is integral')
        u = nxt // 2**e
    require(u == U[0], 'complete ordinary closing equality')
    a, b = runs(word)
    xs = [F(2 * M * x, d) - 1 for x in U]
    # literal shifted gcd of the reduced rational cycle
    for j, e in enumerate(word):
        require(xs[(j + 1) % len(word)] == (3 * xs[j] + 1) / 2**e,
                'literal 3x+1 row')
    q = lcm_den(xs)
    G = reduce(gcd, [int(x * q) + q for x in xs])
    ratio = F(G, 2 * q)
    require(ratio == F(M, d), 'G/(2q)=M/d (L2731)')
    w = []
    for j in range(len(word)):
        floor = 2**a[j] * 3**b[j]
        require(U[j] % floor == 0, 'exact phase floor divides U_j')
        require((U[j] >> a[j]) % 2 == 1, 'v2(U_j)=a_j exactly')
        w.append(U[j] // floor)
    Y = [(xs[j] + 1) / (2**(a[j] + 1) * 3**b[j]) for j in range(len(word))]
    require(all(Y[j] == ratio * w[j] for j in range(len(word))),
            'Y_j=(M/d)*w_j')
    require(reduce(gcd, U) == 1, 'gcd of ordinary values is one')
    binary = all(e in (1, H + 1) for e in word)
    require(reduce(gcd, w) == 1, 'every alphabet: gcd(w_j)=1')
    require(rational_gcd(Y) == ratio, 'G/(2q) generates the Y_j')
    for j, e in enumerate(word):
        if e == 1:
            require(Y[(j + 1) % len(word)] == Y[j], 'Y constant on coasts')
    c = min(Y)
    require(ratio <= c, 'G/(2q)<=min Y_j')
    require((ratio == c) == (min(w) == 1), 'equality iff some w_j=1')
    high = c >= F(M, M - 2) if M > 2 else False
    if M > 2:
        require((d < M) <= high, 'failure forces high')
    return dict(H=H, M=M, d=d, D=D, U=U, xs=xs, Y=Y, c=c, ratio=ratio,
                w=w, high=high, binary=binary, E=sum(word), K=len(word))


def relaxation(word, r):
    """For a high word every odd d'<=M-2 with d'>=M/c gives real cofactors >=1."""
    M = r['M']
    for dd in range(1, M - 1, 2):
        if F(dd) * r['c'] < M:
            continue
        Uq = [F(dd) * (x + 1) / (2 * M) for x in r['xs']]
        for j, e in enumerate(word):
            t = (2**(e - 1) - 1) // M
            require(2**e * Uq[(j + 1) % len(word)] == 3 * Uq[j] + dd * t,
                    'relaxed real row')
        require(all(F(dd) * y / M >= 1 for y in r['Y']), 'relaxed floors hold')


def coasts(H, gaps, ks=None):
    ks = ks or (1,) * len(gaps)
    return tuple(e for g, k in zip(gaps, ks)
                 for e in (1,) * (g - 1) + (1 + H * k,))


def corollary_n(H, gaps, r):
    lam = r['E'] * log(2) - r['K'] * log(3)
    bound = sum(-log(1 - (r['M'] - 2) / 2**(H + g)) for g in gaps)
    return lam, bound


# Controls
controls = {
    'q5': ((1, 1, 3), 5, F(3, 5)),
    'q13': ((4, 1, 1, 1, 1), 13, F(7, 13)),
    'q47': ((1, 1, 1, 4), 47, F(7, 47)),
}
for name, (word, dexp, rexp) in controls.items():
    r = analyse(word)
    require(r['d'] == dexp and r['ratio'] == rexp and r['c'] == rexp,
            f'{name}: equality case')
for word, dexp, rexp in [((2,), 1, F(1)),
                        ((1, 2, 2), 5, F(1, 5)),
                        ((1, 3, 1, 1, 1, 3), 59, F(3, 59))]:
    r = analyse(word)
    require(r['d'] == dexp and r['ratio'] == rexp,
            'unit and offset-five/59 clearing controls')
for cycle, exponents, multiplier, offset in [
        ((5, 7), (1, 2), 3, -1),
        ((13, 33, 83), (1, 1, 5), 5, 1)]:
    for j, e in enumerate(exponents):
        require(multiplier * cycle[j] + offset
                == 2**e * cycle[(j+1) % len(cycle)],
                'changed sign and multiplier controls remain closed')
six = analyse(coasts(3, (3, 3, 3, 7, 7, 7)))
require(six['d'] == 5814141893539, 'six-coast d')
require(min(six['xs']) == F(5063577195259, 830591699077), 'six-coast minimum')
require(six['c'] == F(46048194487, 830591699077), 'six-coast min Y')
require(F(7) / six['c'] > 5 and not six['high'], 'six-coast covered')
five = analyse(coasts(3, (4, 4, 4, 4, 5)))
require(five['d'] == 58259123533 and not five['high'], 'five-coast covered')
# Nonclosed (3,5) prefix: cofactors after the big letter are all one.
prefix = [169, 32, 48, 72, 108, 162, 243]
require(2**4 * 32 == 3 * 169 + 5, 'prefix big row')
require(all(2 * prefix[i + 1] == 3 * prefix[i] for i in range(1, 6)),
        'prefix one rows')
cof = []
for i, u in enumerate(prefix):
    a = 6 - i if i >= 1 else 0
    b = i - 1 if i >= 1 else 0
    require(u % (2**a * 3**b) == 0, 'prefix floor')
    cof.append(u // (2**a * 3**b))
require(cof == [169, 1, 1, 1, 1, 1, 1], 'prefix cofactors attain equality')

# Exhaustive binary domains and listed general-alphabet words
domains = ((2, 5, 7), (3, 4, 9), (4, 4, 12))
counts = {}
for H, mmax, gmax in domains:
    tot = high = 0
    least = None
    for m in range(1, mmax + 1):
        for gaps in product(range(1, gmax + 1), repeat=m):
            word = coasts(H, gaps)
            if any(word == word[p:] + word[:p]
                   for p in range(1, len(word)) if len(word) % p == 0):
                continue
            r = analyse(word)
            if r is None or r['H'] != H or min(r['xs']) <= 1:
                continue
            tot += 1
            require(r['d'] >= r['M'], 'no failure in the finite domain')
            if r['high']:
                high += 1
                relaxation(word, r)
                lam, bound = corollary_n(H, gaps, r)
                require(0 < lam < bound, 'Corollary N on a high word')
                least = bound / lam if least is None else min(least, bound / lam)
    counts[H] = (tot, high, least)
require(counts[2][1] > 0, 'the H=2 domain contains high words')
listed = [(2, (7, 2, 5, 6, 4, 6, 2, 6, 3), (1, 1, 2, 1, 2, 1, 2, 1, 1)),
          (3, (6, 7, 7, 6, 8, 3, 4), (1, 1, 1, 1, 2, 1, 1)),
          (3, (8, 4, 8, 3, 4, 4, 3, 7), None),
          (3, (4, 5, 4, 6, 4, 8, 2, 8), None)]
for H, gaps, ks in listed:
    word = coasts(H, gaps, ks)
    r = analyse(word)
    require(r['H'] == H and r['high'] and min(r['xs']) > 1, 'listed high word')
    require(r['d'] >= r['M'], 'listed high word is no failure')
    relaxation(word, r)
for H, (tot, high, least) in counts.items():
    print(f'H={H}: {tot} words, {high} high, least Corollary N ratio '
          f'{least if least is None else round(least, 3)}')
raise SystemExit(CHECKER.finish())
