"""Claim-local helpers for the L167 evidence: exact symbolic
arithmetic in Q[L3] (L3 = log2 3, signed via an integer-power
enclosure), the honest 2-branch map and its 3n-1 twin, exact window
increment vectors over a template (K, m, U), the kill families, and
the Farkas combination checker.

No floats anywhere: integers, fractions.Fraction, and polynomials in
L3 with Fraction coefficients. Sign decisions evaluate the polynomial
over the certified interval 84/53 < L3 < 485/306 (re-proved from
2^84 < 3^53 and 3^306 < 2^485 at import check time) and return a
verdict only when the interval decides it.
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


def window(x0, k, step):
    """Orbit segment [x0, x1, ..., xk] under the given step map."""
    xs = [x0]
    for _ in range(k):
        xs.append(step(xs[-1]))
    return xs


# Primary observable set: linear forms u(x) = c*x + a as (c, a) pairs.
U_PRIMARY = ((1, 0), (1, 1), (1, -1), (1, 3), (3, 1))
U_XX1 = ((1, 0), (1, 1))


def increment_vector(x0, k, step, m, forms):
    """Exact endpoint increment data of the K-window from x0.

    Returns dict with:
      o      -- number of odd steps (the exact limit log2-coefficient
                of the class is o*L3 - k, carried symbolically),
      d      -- {form: nu2(u(x_k)) - nu2(u(x_0))},
      h      -- (x_0 mod 2^m, x_k mod 2^m),
      xk     -- the window endpoint (for realizability bookkeeping).
    """
    xs = window(x0, k, step)
    o = sum(1 for x in xs[:-1] if x % 2)
    d = {}
    for (c, a) in forms:
        u0, uk = c * xs[0] + a, c * xs[-1] + a
        if u0 == 0 or uk == 0:
            raise ValueError('form vanishes on a window endpoint')
        d[(c, a)] = nu2(uk) - nu2(u0)
    mod = 1 << m
    return {'o': o, 'd': d, 'h': (xs[0] % mod, xs[-1] % mod), 'xk': xs[-1]}


# -- constraint rows ---------------------------------------------------

class Row:
    """A Farkas row <c, v> <= rhs over coefficients
    c = (alpha, beta_u for u in forms, gamma_h for h in Z/2^m).

    alpha  -- Qt coefficient multiplying alpha,
    beta   -- {form: Fraction} multiplying beta_u,
    gamma  -- {class: Fraction} multiplying gamma_h,
    rhs    -- Qt right-hand side.
    """

    def __init__(self, alpha, beta, gamma, rhs):
        self.alpha = alpha if isinstance(alpha, Qt) else Qt.of(alpha)
        self.beta = {u: Fraction(b) for u, b in beta.items() if b != 0}
        self.gamma = {h: Fraction(g) for h, g in gamma.items() if g != 0}
        self.rhs = rhs if isinstance(rhs, Qt) else Qt.of(rhs)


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
    """Recession inequality <c, d> <= 0 for a realized direction
    (a {form: coeff} dict; directions carry no alpha or gamma)."""
    return Row(Qt.of(0), direction, {}, Qt.of(0))


def farkas_combination(rows, weights):
    """Sum w_i * row_i coordinatewise. Returns (alpha_total,
    beta_totals, gamma_totals, rhs_total) with Qt entries."""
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
    return alpha, beta, gamma, rhs


def combination_kills(rows, weights):
    """True iff the weighted combination cancels every coordinate
    exactly and leaves a certified-negative right-hand side."""
    alpha, beta, gamma, rhs = farkas_combination(rows, weights)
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
    while (( (1 << (t + 1)) * wt - sign) % 3) != 0 or \
            ((((1 << (t + 1)) * wt - sign) // 3) % 2) == 0:
        wt += 2
    z = ((1 << (t + 1)) * wt - sign) // 3
    return (1 << (k - 1)) * z


def even3x1_start(t, w):
    """EVEN3X1 (K = 1 compound family, honest map only): one even
    step x0 = 2z -> z with 3z + 1 = 2^(t+1) * wt, wt odd."""
    wt = 2 * w + 1
    while (((1 << (t + 1)) * wt - 1) % 3) != 0:
        wt += 2
    z = ((1 << (t + 1)) * wt - 1) // 3
    return 2 * z
