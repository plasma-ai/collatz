"""Claim-local helpers for the L179 evidence: the exact window
decision (the verdict primitive -- every sign an integer power
comparison), the honest 2-branch map, its 3n-1 twin and the
truncated accelerated maps A_J, exact arithmetic in Q[L3], the kill
families, the Farkas machinery, and the synthetic benchmark system
S7.

No floats anywhere: integers and fractions.Fraction end to end; the
only transcendental constant is L3 = log2 3, carried symbolically
and signed via the integer-power enclosure 84/53 < L3 < 485/306.
"""

from fractions import Fraction


# -- certified enclosure of L3 = log2(3) ------------------------------

L3_LO = Fraction(84, 53)
L3_HI = Fraction(485, 306)


def enclosure_witnesses_hold():
    """The two integer-power comparisons proving L3_LO < L3 < L3_HI."""
    return 2 ** 84 < 3 ** 53 and 3 ** 306 < 2 ** 485


# -- exact polynomials in L3 over Q -----------------------------------

class Qt:
    """Polynomial in L3 with Fraction coefficients (usually degree 1).

    Signs are decided by interval evaluation over [L3_LO, L3_HI];
    sign() raises if the enclosure does not decide (never happens on
    the quantities this evidence checks).
    """

    __slots__ = ('c',)

    def __init__(self, coeffs=()):
        c = [Fraction(x) for x in coeffs]
        while c and c[-1] == 0:
            c.pop()
        self.c = tuple(c)

    @classmethod
    def of(cls, a, b=0):
        return cls((a, b))

    def __add__(self, o):
        o = o if isinstance(o, Qt) else Qt.of(o)
        n = max(len(self.c), len(o.c))
        return Qt(tuple((self.c[i] if i < len(self.c) else 0) +
                        (o.c[i] if i < len(o.c) else 0) for i in range(n)))

    def __sub__(self, o):
        o = o if isinstance(o, Qt) else Qt.of(o)
        return self + o * -1

    def __mul__(self, o):
        o = o if isinstance(o, Qt) else Qt.of(o)
        out = [Fraction(0)] * (len(self.c) + len(o.c) or 1)
        for i, a in enumerate(self.c):
            for j, b in enumerate(o.c):
                out[i + j] += a * b
        return Qt(tuple(out))

    __rmul__ = __mul__

    def is_zero(self):
        return not self.c

    def interval(self):
        """(lo, hi) Fraction bounds over L3 in [L3_LO, L3_HI]."""
        lo = hi = Fraction(0)
        for i, a in enumerate(self.c):
            plo, phi = L3_LO ** i, L3_HI ** i
            if a >= 0:
                lo, hi = lo + a * plo, hi + a * phi
            else:
                lo, hi = lo + a * phi, hi + a * plo
        return lo, hi

    def sign(self):
        if self.is_zero():
            return 0
        lo, hi = self.interval()
        if lo > 0:
            return 1
        if hi < 0:
            return -1
        raise ArithmeticError('enclosure does not decide sign of %r' % self)

    def __eq__(self, o):
        o = o if isinstance(o, Qt) else Qt.of(o)
        return self.c == o.c

    def __hash__(self):
        return hash(self.c)

    def __repr__(self):
        return 'Qt%r' % (self.c,)


# -- maps, valuations, windows ----------------------------------------

def nu2(n):
    if n == 0:
        raise ValueError('nu2(0)')
    n = abs(n)
    return (n & -n).bit_length() - 1


def t_honest(x):
    """Honest 2-branch Collatz map on positive integers."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def t_twin(x):
    """The 3n-1 twin (honest 2-branch)."""
    return (3 * x - 1) // 2 if x % 2 else x // 2


def a_j(j):
    """The truncated accelerated map A_J: even x -> x/2; odd x with
    t = nu2(3x+1) -> (3x+1) / 2^min(t, J)."""
    def step(x):
        if x % 2 == 0:
            return x // 2
        y = 3 * x + 1
        return y >> min(nu2(y), j)
    return step


def window(x0, k, step):
    """Orbit segment [x0, x1, ..., xk] under the given step map."""
    xs = [x0]
    for _ in range(k):
        xs.append(step(xs[-1]))
    return xs


# -- the exact window decision (the verdict primitive) -----------------

def log2_cmp(num, den, r):
    """Sign of log2(num/den) - r for positive ints num, den and a
    Fraction r, by one integer power comparison: with r = p/q
    (q > 0), log2(num/den) ? p/q iff num^q ? 2^p * den^q."""
    p, q = r.numerator, r.denominator
    lhs = num ** q
    rhs = den ** q
    if p >= 0:
        rhs <<= p
    else:
        lhs <<= -p
    return (lhs > rhs) - (lhs < rhs)


def window_violates(cert, x0, step):
    """Exact decision: does the K-window from x0 witness a violation
    of the decrease condition (D)?  Returns True (violates: Delta R +
    delta > 0), False (does not), or None (window exempt: an atom
    vanishes at an endpoint, so R is undefined there).

    cert fields: K, m, alpha (Fraction), atoms (tuple of (c, a)),
    beta (Fractions, one per atom), gamma (Fractions, 2^m table),
    delta (Fraction), n0 (int).  x0 must exceed n0.
    """
    xs = window(x0, cert['K'], step)
    xa, xb = xs[0], xs[-1]
    s = cert['delta']
    for (c, a), b in zip(cert['atoms'], cert['beta']):
        ua, ub = c * xa + a, c * xb + a
        if ua == 0 or ub == 0:
            return None
        if b:
            s += b * (nu2(ub) - nu2(ua))
    mod = 1 << cert['m']
    s += cert['gamma'][xb % mod] - cert['gamma'][xa % mod]
    alpha = cert['alpha']
    # Violation iff alpha*log2(x_K/x_0) + s > 0.
    if alpha == 0:
        return s > 0
    # alpha*log2(rho) > -s iff log2(rho) ? -s/alpha with the
    # inequality direction set by sign(alpha).
    cmp = log2_cmp(xb, xa, -s / alpha)
    return cmp > 0 if alpha > 0 else cmp < 0


# -- constraint rows and the Farkas combination -------------------------

class Row:
    """A Farkas row <c, v> <= rhs over coefficients
    c = (alpha, beta_u for u in forms, gamma_h for h in Z/2^m)."""

    def __init__(self, alpha, beta, gamma, rhs):
        self.alpha = alpha if isinstance(alpha, Qt) else Qt.of(alpha)
        self.beta = {u: Fraction(b) for u, b in beta.items() if b != 0}
        self.gamma = {h: Fraction(g) for h, g in gamma.items() if g != 0}
        self.rhs = rhs if isinstance(rhs, Qt) else Qt.of(rhs)


def increment_vector(x0, k, step, m, forms):
    """Exact endpoint increment data of the K-window from x0: odd-step
    count o, per-form nu2 increments d, endpoint residues h, and the
    endpoint xk. Valid for maps whose every step divides by exactly 2
    (the alpha coefficient of the class limit is o*L3 - k)."""
    xs = window(x0, k, step)
    o = sum(1 for x in xs[:-1] if x % 2)
    d = {}
    for (c, a) in forms:
        u0, uk = c * xs[0] + a, c * xs[-1] + a
        if u0 == 0 or uk == 0:
            raise ValueError('form vanishes on a window endpoint')
        d[(c, a)] = nu2(uk) - nu2(u0)
    mod = 1 << m
    return {'o': o, 'd': d, 'h': (xs[0] % mod, xs[-1] % mod), 'xk': xs[-1],
            'xs': xs}


def base_row(vec, k):
    """Base inequality of a realized family (delta normalized to 1):
    alpha*(o*L3 - k) + sum beta_u d_u + gamma_{h1} - gamma_{h0} <= -1.
    """
    gamma = {}
    h0, h1 = vec['h']
    gamma[h1] = gamma.get(h1, 0) + 1
    gamma[h0] = gamma.get(h0, 0) - 1
    return Row(Qt.of(-k, vec['o']), vec['d'], gamma, Qt.of(-1))


def direction_row(direction):
    """Recession inequality <c, d> <= 0 for a realized direction."""
    return Row(Qt.of(0), direction, {}, Qt.of(0))


def combination_kills(rows, weights):
    """True iff the weighted combination cancels every coordinate
    exactly and leaves a certified-negative right-hand side."""
    alpha = Qt.of(0)
    beta = {}
    gamma = {}
    rhs = Qt.of(0)
    for row, w in zip(rows, weights):
        w = w if isinstance(w, Qt) else Qt.of(w)
        if w.sign() <= 0:
            raise ValueError('Farkas weights must be positive')
        alpha = alpha + w * row.alpha
        for u, b in row.beta.items():
            beta[u] = beta.get(u, Qt.of(0)) + w * b
        for h, g in row.gamma.items():
            gamma[h] = gamma.get(h, Qt.of(0)) + w * g
        rhs = rhs + w * row.rhs
    if not alpha.is_zero():
        return False
    if any(not b.is_zero() for b in beta.values()):
        return False
    if any(not g.is_zero() for g in gamma.values()):
        return False
    return rhs.sign() < 0


# -- the kill families (start constructors) ----------------------------

def climb_start(t, w, twin=False):
    """CLIMB: parity word 1^K; x ~ -1 (T) / +1 (twin) mod 2^t."""
    base = (1 << t) * (2 * w + 1)
    return base + 1 if twin else base - 1


def desc_start(t, w):
    """DESC: parity word 0^K (both maps agree on even steps)."""
    return (1 << t) * (2 * w + 1)


def jump_x1_start(k, t, w, twin=False):
    """JUMP_X1: K even steps landing on the climb entry point."""
    return (1 << k) * climb_start(t, w, twin)


def jump_x_start(k, t, w, twin=False):
    """JUMP_X: K-1 even steps, then one odd step landing deep in
    nu2(x). Needs z with 3z -+ 1 = 2^(t+1) * wt, wt odd; w indexes
    the choices of wt."""
    sign = -1 if twin else 1
    wt = 2 * w + 1
    while (((1 << (t + 1)) * wt - sign) % 3) != 0 or \
            ((((1 << (t + 1)) * wt - sign) // 3) % 2) == 0:
        wt += 2
    z = ((1 << (t + 1)) * wt - sign) // 3
    return (1 << (k - 1)) * z


# -- the benchmark zoo --------------------------------------------------

ZOO_PATTERNS = (
    ('pure_log', Fraction(1), (Fraction(0), Fraction(0))),
    ('run_killer', Fraction(1), (Fraction(0), Fraction(1))),
    ('balanced', Fraction(1), (Fraction(1, 2), Fraction(1, 2))),
    ('congruence_only', Fraction(0), (Fraction(1, 2), Fraction(1, 2))),
    ('neg_beta_coercive', Fraction(1), (Fraction(-1, 4), Fraction(1, 4))),
    ('noncoercive', Fraction(1, 2), (Fraction(-1), Fraction(0))),
)


def zoo(twin):
    """The 148-row claimed-certificate zoo for one system: 6
    coefficient patterns x K in {1,2,4,8} x m in {0,2} x n0 in
    {4, 100, 10^6}, plus 2 gamma-spiced rows and 2 spot rows (huge
    n0 = 2^68; tiny delta = 1/100). Atoms: x and the trailing-run
    potential (x-1 twin / x+1 honest)."""
    pot = (1, -1) if twin else (1, 1)
    atoms = ((1, 0), pot)
    rows = []
    for name, alpha, beta in ZOO_PATTERNS:
        for k in (1, 2, 4, 8):
            for m in (0, 2):
                for n0 in (4, 100, 10 ** 6):
                    rows.append({
                        'zoo_id': '%s:K%d:m%d:n0=%d' % (name, k, m, n0),
                        'K': k, 'm': m, 'alpha': alpha, 'atoms': atoms,
                        'beta': beta, 'gamma': (Fraction(0),) * (1 << m),
                        'delta': Fraction(1, 10), 'n0': n0})
    for k in (2, 8):
        rows.append({
            'zoo_id': 'gamma_spice:K%d:m2:n0=100' % k,
            'K': k, 'm': 2, 'alpha': Fraction(1), 'atoms': atoms,
            'beta': (Fraction(0), Fraction(0)),
            'gamma': (Fraction(0), Fraction(1, 8), Fraction(-1, 8),
                      Fraction(1, 4)),
            'delta': Fraction(1, 10), 'n0': 100})
    rows.append({
        'zoo_id': 'pure_log:K8:m2:n0=2^68',
        'K': 8, 'm': 2, 'alpha': Fraction(1), 'atoms': atoms,
        'beta': (Fraction(0), Fraction(0)), 'gamma': (Fraction(0),) * 4,
        'delta': Fraction(1, 10), 'n0': 1 << 68})
    rows.append({
        'zoo_id': 'run_killer:K4:m0:tiny_delta',
        'K': 4, 'm': 0, 'alpha': Fraction(1), 'atoms': atoms,
        'beta': (Fraction(0), Fraction(1)), 'gamma': (Fraction(0),),
        'delta': Fraction(1, 100), 'n0': 100})
    return rows


def coercivity_holds(cert):
    """The coercivity certificate (C): alpha + sum_{beta < 0} beta > 0
    (sufficient for R -> +inf since each nu2 read is <= log2 x + c)."""
    return cert['alpha'] + sum(b for b in cert['beta'] if b < 0) > 0


# -- the synthetic benchmark system S7 ("shiftpay") ---------------------
#
# Branch table (r, s, a, b, e): x = r mod 2^s -> (a*x + b) / 2^e.
# Guards partition Z; one log2-climbing branch (7 mod 8 -> 2x+3)
# fires only at deep-nu2(x+1) sources and pays through the read.

S7_BRANCHES = (
    (1, 2, 1, -1, 1),      # x = 1 mod 4   -> (x-1)/2
    (3, 3, 1, -1, 1),      # x = 3 mod 8   -> (x-1)/2
    (7, 3, 2, 3, 0),       # x = 7 mod 8   -> 2x+3   (the payer)
    (0, 2, 1, 0, 1),       # x = 0 mod 4   -> x/2
    (2, 3, 1, 0, 1),       # x = 2 mod 8   -> x/2
    (6, 4, 1, -2, 2),      # x = 6 mod 16  -> (x-2)/4
    (14, 4, 1, -4, 1),     # x = 14 mod 16 -> (x-4)/2
)


def s7_branch(x):
    for (r, s, a, b, e) in S7_BRANCHES:
        if x % (1 << s) == r:
            return (r, s, a, b, e)
    raise ValueError('no S7 guard matches %d' % x)


def s7_step(x):
    a, b, e = s7_branch(x)[2:]
    y = a * x + b
    if y % (1 << e):
        raise ValueError('S7 step at x = %d: %d is not divisible by 2^%d'
                         % (x, y, e))
    return y >> e
