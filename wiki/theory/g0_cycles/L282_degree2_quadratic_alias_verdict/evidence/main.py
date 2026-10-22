"""Machine evidence for L282 (degree-2 quadratic alias verdict).

Lemma D2-1, re-decided from scratch: at every instance (K, m) in
{1, 2, 3, 4, 6, 8, 10, 12} x {0, 2} (T map, c = +1, gauge-fixed
alpha >= 1), NO degree <= 2 certificate beats the linear Farkas bar
B = K(L3 - 1) on every registered family -- ALL SIXTEEN DEATH.

Architecture (floats decide nothing):

- the registered family basis and its response tables come from the
  symbolic window engine (the L281 stepper / row semantics,
  re-implemented here so this warrant stands alone);
- the decision is a lex branch tree: per family the bar-beating
  conditions are the Lemma-R disjunctions sigma ([c_tS < 0] or
  [c_tS = 0, c_S <= 0]) and V ([c_tt < 0] or [c_tt = 0, c_t < 0] or
  [c_tt = 0, c_t = 0, c_0 < B]) (pinned-class families: S-only);
  a candidate q beats the bar iff SOME branch of the product tree
  is satisfiable, so DEATH = every branch infeasible;
- every dead branch carries an EXACT Motzkin certificate over Q(L3):
  weights y >= 0 on inequality rows, free weights on equality rows,
  q-columns cancel identically (polynomial identity in L3), value
  V > 0 -- or V = 0 with positive weight on a strict row; sign
  decisions ride certified dyadic enclosures of L3, never floats;
- a float LP (own two-phase simplex, stdlib only) proposes branch
  verdicts and certificate supports; every DEAD verdict is then
  reconstructed exactly (Gauss over Q(L3)) and finally re-verified
  by an INDEPENDENT pass that rebuilds each branch's rows from the
  path labels and re-checks the certificate from scratch.

Checks:
  D1  catalog registration: family counts per instance (12 at K=1,
      14 at K=2, 16 at K=3, 18 at K >= 4; +1 named CUT generator at
      (1, 2)), stepper words, class families fully pinned;
  D2  grid verification of every registered family (incl. the CUT):
      realized members reproduce the family word, and realized
      responses match the symbolic table (exact for log-free
      monomials, certified-enclosure containment otherwise);
  D3  the verdict: per instance the branch tree closes with zero
      FEASIBLE and zero UNDECIDED leaves -- DEATH;
  D4  every dead leaf's certificate verified exactly, twice
      (construction-time check + the independent rebuild pass);
  D5  provenance pin: dead-leaf counts equal the recorded verdict
      table of the source decision (1654/6134/1410/4998/2130/11370/
      1962/4794/1962/5178/1962/4986/1962/5178/1962/5178), certifying
      that the registered basis and branch semantics are the same;
  D6  the alias reading: the all-ones-face Farkas value -K(L3-1) is
      itself attained by the linear certificate q = a_L (its CLIMB
      response equals the bar exactly), so death of every strict
      improvement means degree 2 ALIASES the linear bar.

Deterministic; exact arithmetic in every verdict-bearing statement.
Runtime: the default decides all sixteen instances (documented in
_index.md); --quick decides the four m = 0 instances K in {1, 2, 3, 4},
reduced coverage. --full is accepted and runs the default.
Exit 0 iff every check passes.
"""

import random
import sys
from fractions import Fraction


def require(condition, message):
    """Raise ValueError unless ``condition`` holds.

    Unlike assert, this survives ``python -O``.
    """
    if not condition:
        raise ValueError(message)


# ---------------------------------------------------------------
# polynomials in L3 over Q
# ---------------------------------------------------------------

def _norm(cs):
    cs = [Fraction(c) for c in cs]
    while cs and cs[-1] == 0:
        cs.pop()
    return tuple(cs)


class Pol:
    """Polynomial in L3 with Fraction coefficients, low degree first."""

    __slots__ = ("c",)

    def __init__(self, cs=()):
        self.c = _norm(cs if isinstance(cs, (list, tuple)) else (cs,))

    def is_zero(self):
        return not self.c

    def __eq__(self, o):
        return self.c == o.c

    def __hash__(self):
        return hash(self.c)

    def __add__(self, o):
        a, b = self.c, o.c
        n = max(len(a), len(b))
        return Pol([(a[i] if i < len(a) else 0)
                    + (b[i] if i < len(b) else 0) for i in range(n)])

    def __neg__(self):
        return Pol([-x for x in self.c])

    def __sub__(self, o):
        return self + (-o)

    def __mul__(self, o):
        if not self.c or not o.c:
            return Pol()
        out = [Fraction(0)] * (len(self.c) + len(o.c) - 1)
        for i, x in enumerate(self.c):
            for j, y in enumerate(o.c):
                out[i + j] += x * y
        return Pol(out)

    def scale(self, q):
        return Pol([x * Fraction(q) for x in self.c])

    def const(self):
        return self.c[0] if self.c else Fraction(0)

    def eval_interval(self, lo, hi):
        """Exact interval Horner bounds of self on [lo, hi], lo >= 0."""
        vlo = vhi = Fraction(0)
        for coef in reversed(self.c):
            cands = (vlo * lo, vlo * hi, vhi * lo, vhi * hi)
            vlo, vhi = min(cands) + coef, max(cands) + coef
        return vlo, vhi


PZERO = Pol()
L3 = Pol((0, 1))


def pc(q):
    return Pol((Fraction(q),))


# ---------------------------------------------------------------
# certified dyadic log2 enclosures (integer-only), sign decisions
# ---------------------------------------------------------------


def log2_enc(n: int, p: int):
    """(lo, hi) with lo <= log2 n <= hi, by directed-rounding
    repeated squaring in fixed point; proved by integer comparisons
    only."""
    require(n >= 1, 'log2_enc: n >= 1 fails')
    if n == 1:
        return Fraction(0), Fraction(0)
    e = n.bit_length() - 1
    F = p + 16
    two = 2 << F

    def run(up: bool):
        num = n << F
        x = -((-num) >> e) if up else num >> e
        out = Fraction(e)
        scale = Fraction(1)
        for _ in range(p):
            scale /= 2
            sq = x * x
            x = -((-sq) >> F) if up else sq >> F
            if x >= two:
                x = -((-x) >> 1) if up else x >> 1
                out += scale
        return out + (scale if up else 0)

    lo, hi = run(False), run(True)
    require(lo <= hi, 'log2_enc: lo <= hi fails')
    return lo, hi


_L3E = {}


def l3_enc(p: int):
    if p not in _L3E:
        _L3E[p] = log2_enc(3, p)
    return _L3E[p]


def sign_pol(poly: Pol) -> int:
    """Sign of poly(L3): 0 for syntactic zero, else decided on an
    escalating enclosure ladder."""
    if poly.is_zero():
        return 0
    for p in (64, 128, 256, 512):
        lo, hi = l3_enc(p)
        vlo, vhi = poly.eval_interval(lo, hi)
        if vlo > 0:
            return 1
        if vhi < 0:
            return -1
    raise ArithmeticError(f"enclosure ladder exhausted: {poly.c}")


# ---------------------------------------------------------------
# atoms and the symbolic family stepper (Lemma T)
# ---------------------------------------------------------------


def nu2(n: int) -> int:
    require(n != 0, 'nu2: n != 0 fails')
    return (n & -n).bit_length() - 1


def atoms_U(K: int):
    return (("x", (1, 0)), ("x1", (1, 1)), ("xm1", (1, -1)),
            ("xp3", (1, 3)), ("t3x1", (3, 1)), ("x2K", (1, 1 << K)))


class St:
    __slots__ = ("o", "sh", "B", "D")

    def __init__(self, o, sh, B, D):
        self.o, self.sh, self.B, self.D = o, sh, B, D


class Val:
    """Endpoint atom value cG*G + cS*S + c0, c0 in Q[L3]."""

    __slots__ = ("cG", "cS", "c0")

    def __init__(self, cG, cS, c0):
        self.cG, self.cS, self.c0 = Fraction(cG), Fraction(cS), c0


class Fam:
    """A committed window family, symbolically stepped (Lemma T).

    x_0 = (2^(t+g_off) u + B0)/D0.  u_mode 'odd': u odd free
    (S = log2 u recessive, t recessive; deep reads legal).
    u_mode ('class', M, u*): pinned-class family, u = the progression
    variable v (floored at 8*3^K), t frozen at t_fixed; every read
    must be pinned."""

    def __init__(self, name, K, m, g_off, B0, D0, u_mode, sign=1,
                 t_fixed=None):
        self.name, self.K, self.m, self.sign = name, K, m, sign
        self.g_off, self.B0, self.D0 = g_off, B0, D0
        self.u_mode, self.t_fixed = u_mode, t_fixed
        sts = [St(0, 0, B0, D0)]
        for _ in range(K):
            s = sts[-1]
            if s.B % 2:
                B2 = 3 * s.B + sign * s.D
                require(B2 % 2 == 0, 'Fam.__init__: B2 % 2 == 0 fails')
                sts.append(St(s.o + 1, s.sh + 1, B2 // 2, s.D))
            else:
                sts.append(St(s.o, s.sh + 1, s.B // 2, s.D))
        self.states = sts
        self.word = tuple(s.B % 2 for s in sts[:-1])
        self.o = sum(self.word)
        maxread = 0
        for s in sts:
            for _n, (c, a) in atoms_U(K):
                v = c * s.B + a * s.D
                if v:
                    maxread = max(maxread, nu2(v))
        maxbits = max(abs(s.B) for s in sts).bit_length()
        self.t_min = maxread + maxbits + m + 8 + K - g_off

    def d3(self, s):
        return {1: 0, 3: 1}[s.D]

    def atom_val(self, s, c, a):
        v = c * s.B + a * s.D
        if v == 0:
            require(
                self.u_mode == "odd",
                (
                    'Fam.atom_val: self.u_mode == "odd" fails',
                    (self.name, "deep read in class"),
                ),
            )
            return Val(1, 0, pc(-s.sh))
        return Val(0, 0, pc(nu2(v)))

    def aL_val(self, s):
        return Val(1, 1, pc(-s.sh) + Pol((0, s.o - self.d3(s))))

    def gamma_class(self, s):
        if self.m == 0:
            return 0
        mod = 1 << self.m
        return (s.B * pow(s.D, -1, mod)) % mod

    def u_of(self, t, w):
        if self.u_mode == "odd":
            if self.D0 == 3:
                r = (-self.B0 * pow(1 << (t + self.g_off), -1, 3)) % 3
                return 6 * w + {0: 3, 1: 1, 2: 5}[r]
            return 2 * w + 1
        return w + (3 ** self.K << 3)

    def member(self, t, w):
        tt = t if self.u_mode == "odd" else self.t_fixed
        num = (1 << (tt + self.g_off)) * self.u_of(t, w) + self.B0
        require(
            num % self.D0 == 0 and num > 0,
            'Fam.member: num % self.D0 == 0 and num > 0 fails',
        )
        return num // self.D0


def catalog(K, m, sign=1):
    """The pre-registered family basis (_proof.md)."""
    s = sign
    fams = [
        Fam("CLIMB", K, m, 0, -s, 1, "odd", s),
        Fam("DESC", K, m, 0, 0, 1, "odd", s),
        Fam("JUMP_X1", K, m, K, -s * (1 << K), 1, "odd", s),
        Fam("JUMP_X", K, m, K, -s * (1 << (K - 1)), 3, "odd", s),
        Fam("EVEN3X1K", K, m, K + 1, -s * (1 << K), 3, "odd", s),
        Fam("JUMP_2K", K, m, 2 * K, -(1 << (2 * K)), 1, "odd", s),
        Fam("DEEP_XM1", K, m, 0, s, 1, "odd", s),
        Fam("DEEP_XP3", K, m, 0, -3 * s, 1, "odd", s),
        Fam("DEEP_3X1", K, m, 0, -s, 3, "odd", s),
        Fam("CRASH_2K", K, m, 0, -(1 << K), 1, "odd", s),
    ]
    M = 2 * K + m + 12
    for t0 in sorted({1, 2, 3, K} & set(range(1, K + 1))):
        picked = 0
        for ustar in (1, 3, 5, 7, 9, 11, 13, 15):
            B = (1 << t0) * ustar - s
            fam = Fam(f"CRASH_X1_t{t0}_u{ustar}", K, m, 0, B, 1,
                      ("class", M, ustar), s, t_fixed=M + t0)
            if all(c * st.B + a * st.D != 0
                   for st in fam.states for _n, (c, a) in atoms_U(K)):
                fams.append(fam)
                picked += 1
                if picked == 2:
                    break
        require(picked == 2, ('catalog: picked == 2 fails', (K, m, t0)))
    return fams


# ---------------------------------------------------------------
# monomial basis and symbolic responses (Lemma R)
# ---------------------------------------------------------------


def monomials(K, m):
    names = ["aL"] + [n for n, _ in atoms_U(K)]
    zero_pairs = {("x", "x1"), ("x", "xm1"), ("x", "xp3"), ("x", "t3x1")}
    mono = [("lin", n) for n in names]
    for i, a in enumerate(names):
        for b in names[i:]:
            if (a, b) in zero_pairs or (b, a) in zero_pairs:
                continue
            mono.append(("quad", a, b))
    if m > 0:
        for h in range(1 << m):
            mono.append(("glin", h))
            for n in names:
                mono.append(("gcross", h, n))
    return mono


def zero_monomials():
    return [("quad", "x", u) for u in ("x1", "xm1", "xp3", "t3x1")]


GSKEYS = ("GG", "GS", "SS", "G", "S", "one")


def _val_of(fam, s, name):
    if name == "aL":
        return fam.aL_val(s)
    for n, (c, a) in atoms_U(fam.K):
        if n == name:
            return fam.atom_val(s, c, a)
    raise KeyError(name)


def _lin_gs(v):
    return {"GG": PZERO, "GS": PZERO, "SS": PZERO,
            "G": pc(v.cG), "S": pc(v.cS), "one": v.c0}


def _prod_gs(v1, v2):
    return {"GG": pc(v1.cG * v2.cG),
            "GS": pc(v1.cG * v2.cS + v1.cS * v2.cG),
            "SS": pc(v1.cS * v2.cS),
            "G": v2.c0.scale(v1.cG) + v1.c0.scale(v2.cG),
            "S": v2.c0.scale(v1.cS) + v1.c0.scale(v2.cS),
            "one": v1.c0 * v2.c0}


def _endpoint(fam, s, mono):
    kind = mono[0]
    if kind == "lin":
        return _lin_gs(_val_of(fam, s, mono[1]))
    if kind == "quad":
        return _prod_gs(_val_of(fam, s, mono[1]), _val_of(fam, s, mono[2]))
    if kind == "glin":
        e = {k: PZERO for k in GSKEYS}
        e["one"] = pc(1 if fam.gamma_class(s) == mono[1] else 0)
        return e
    if kind == "gcross":
        if fam.gamma_class(s) == mono[1]:
            return _lin_gs(_val_of(fam, s, mono[2]))
        return {k: PZERO for k in GSKEYS}
    raise KeyError(kind)


def response(fam, mono):
    """Delta(mono) over the window as {tt,tS,t,S,one} -> Pol, after
    G = t + g_off (odd mode) or G = t_fixed + g_off (class mode).
    S^2 must cancel exactly."""
    e0 = _endpoint(fam, fam.states[0], mono)
    eK = _endpoint(fam, fam.states[-1], mono)
    d = {k: eK[k] - e0[k] for k in GSKEYS}
    require(
        d["SS"].is_zero(),
        ('response: d["SS"].is_zero() fails', (fam.name, mono, "S^2 fails to cancel")),
    )
    if fam.u_mode == "odd":
        g = fam.g_off
        return {"tt": d["GG"], "tS": d["GS"],
                "t": d["G"] + d["GG"].scale(2 * g),
                "S": d["S"] + d["GS"].scale(g),
                "one": d["one"] + d["G"].scale(g) + d["GG"].scale(g * g)}
    gf = fam.t_fixed + fam.g_off
    return {"tt": PZERO, "tS": PZERO, "t": PZERO,
            "S": d["S"] + d["GS"].scale(gf),
            "one": d["one"] + d["G"].scale(gf) + d["GG"].scale(gf * gf)}


RKEYS = ("tt", "tS", "t", "S", "one")


def resp_eq(r1, r2):
    return all(r1[k] == r2[k] for k in RKEYS)


def resp_zero(r):
    return all(r[k].is_zero() for k in RKEYS)

# ---------------------------------------------------------------
# Q(L3): exact rational functions of L3 (num/den pairs of Pol)
# ---------------------------------------------------------------


def _pmod(a, b):
    """Remainder of a / b over Q[L3]."""
    r = list(a.c)
    bc = b.c
    while True:
        while r and r[-1] == 0:
            r.pop()
        if len(r) < len(bc):
            break
        f = r[-1] / bc[-1]
        off = len(r) - len(bc)
        for i, x in enumerate(bc):
            r[off + i] -= f * x
        r.pop()
    return Pol(r)


def _pgcd(a, b):
    """Monic gcd over Q[L3] (Euclid)."""
    while not b.is_zero():
        a, b = b, _pmod(a, b)
    if a.is_zero():
        return pc(1)
    return Pol([x / a.c[-1] for x in a.c])


def _pdiv(a, b):
    """Exact division over Q[L3] (remainder must vanish)."""
    r = list(a.c)
    bc = b.c
    out = [Fraction(0)] * max(1, len(r) - len(bc) + 1)
    while True:
        while r and r[-1] == 0:
            r.pop()
        if len(r) < len(bc):
            break
        f = r[-1] / bc[-1]
        off = len(r) - len(bc)
        out[off] = f
        for i, x in enumerate(bc):
            r[off + i] -= f * x
        r.pop()
    require(all(x == 0 for x in r), "non-exact polynomial division")
    return Pol(out)


class QL3:
    """Q(L3) as a gcd-reduced num/den pair (den monic, never zero)."""

    __slots__ = ("n", "d")

    def __init__(self, n, d=None):
        d = pc(1) if d is None else d
        require(not d.is_zero(), 'QL3.__init__: not d.is_zero() fails')
        if n.is_zero():
            d = pc(1)
        elif len(n.c) > 1 or len(d.c) > 1:
            g = _pgcd(n, d)
            if len(g.c) > 1:
                n, d = _pdiv(n, g), _pdiv(d, g)
        if d.c != (Fraction(1),):
            lead = d.c[-1]
            n = Pol([x / lead for x in n.c])
            d = Pol([x / lead for x in d.c])
        self.n, self.d = n, d

    @staticmethod
    def zero():
        return QL3(PZERO)

    def is_zero(self):
        return self.n.is_zero()

    def __add__(self, o):
        return QL3(self.n * o.d + o.n * self.d, self.d * o.d)

    def __sub__(self, o):
        return QL3(self.n * o.d - o.n * self.d, self.d * o.d)

    def __mul__(self, o):
        return QL3(self.n * o.n, self.d * o.d)

    def __truediv__(self, o):
        require(not o.n.is_zero(), 'QL3.__truediv__: not o.n.is_zero() fails')
        return QL3(self.n * o.d, self.d * o.n)

    def sign(self):
        return sign_pol(self.n) * sign_pol(self.d)

    def as_float(self):
        return _pf(self.n) / _pf(self.d)


# ---------------------------------------------------------------
# rows, the bar, and the lex branch slots (Lemma R)
# ---------------------------------------------------------------


def bar(K):
    return Pol((-K, K))                            # K*(L3 - 1)


class Row:
    """Linear row in q: sum coeffs[mono]*q_mono + const REL 0,
    kind in {'lt', 'le', 'eq'}."""

    __slots__ = ("rid", "coeffs", "const", "kind")

    def __init__(self, rid, coeffs, const, kind):
        self.rid = rid
        self.coeffs = {m: p for m, p in coeffs.items() if not p.is_zero()}
        self.const, self.kind = const, kind


def family_table(fam, monos):
    return {mo: response(fam, mo) for mo in monos}


def coeff_form(table, key, monos):
    return {mo: table[mo][key] for mo in monos}


def family_choices(fam, table, monos, B):
    """The Lemma-R lex slots of one family: list of (slot_name,
    [(label, [Row...]), ...])."""
    f = fam.name
    z = PZERO

    def form(key):
        return coeff_form(table, key, monos)

    if fam.u_mode == "odd":
        sig = [("A1", [Row(f + ".tS", form("tS"), z, "lt")]),
               ("A2", [Row(f + ".tS", form("tS"), z, "eq"),
                       Row(f + ".S", form("S"), z, "le")])]
        vee = [("B1", [Row(f + ".tt", form("tt"), z, "lt")]),
               ("B2", [Row(f + ".tt", form("tt"), z, "eq"),
                       Row(f + ".t", form("t"), z, "lt")]),
               ("B3", [Row(f + ".tt", form("tt"), z, "eq"),
                       Row(f + ".t", form("t"), z, "eq"),
                       Row(f + ".c0", form("one"), -B, "lt")])]
        return [(f + ":sigma", sig), (f + ":V", vee)]
    sig = [("A1", [Row(f + ".S", form("S"), z, "lt")]),
           ("A2", [Row(f + ".S", form("S"), z, "eq"),
                   Row(f + ".c0", form("one"), -B, "lt")])]
    return [(f + ":sigma", sig)]


def global_rows(monos):
    """alpha >= 1 plus the gauge rows (L281 Lemma G): the gamma-cross
    lineality makes the literal q_aL gameable; gauge-fixing
    sum_h q_{gamma_h M} = 0 per atom M (and sum_h q_{gamma_h} = 0)
    makes alpha the well-defined mean log-slope."""
    rows = [Row("alpha_ge_1", {("lin", "aL"): pc(-1)}, pc(1), "le")]
    names = sorted({mo[2] for mo in monos if mo[0] == "gcross"})
    hs = sorted({mo[1] for mo in monos if mo[0] == "gcross"})
    for nm in names:
        rows.append(Row("gauge_" + nm,
                        {("gcross", h, nm): pc(1) for h in hs},
                        PZERO, "eq"))
    if hs:
        rows.append(Row("gauge_glin",
                        {("glin", h): pc(1) for h in hs}, PZERO, "eq"))
    return rows


# ---------------------------------------------------------------
# float LP finder (two-phase dense simplex, stdlib; SEARCH ONLY --
# every DEAD verdict below is re-established exactly)
# ---------------------------------------------------------------

L3F = 1.5849625007211562


def _pf(poly):
    return sum(float(c) * L3F ** i for i, c in enumerate(poly.c))


def _simplex(A, b, c):
    """max c.x s.t. A x = b, x >= 0 (b >= 0 required); two-phase
    dense tableau. Returns (value, x) or None if infeasible; the
    unbounded case surfaces as a finite vertex (the probe only reads
    supports, and the exact layer re-verifies everything).

    Rows and columns are equilibrated to unit max-abs before phase 1
    (the m = 2 systems mix coefficient scales badly enough that raw
    1e-9 thresholds stall the pivoting), and the pivot rule is
    Dantzig with a largest-pivot ratio tie-break, falling back to
    Bland's rule on an objective plateau -- see _optimize."""
    m, n = len(A), len(A[0])
    A = [row[:] for row in A]
    b = list(b)
    # row equilibration (b >= 0 is preserved: scales are positive)
    for i in range(m):
        s = max(abs(v) for v in A[i])
        if s > 0.0 and s != 1.0:
            inv = 1.0 / s
            A[i] = [v * inv for v in A[i]]
            b[i] *= inv
    # column equilibration: substitute x'_j = cs_j * x_j
    cs = [1.0] * n
    for j in range(n):
        s = max(abs(A[i][j]) for i in range(m))
        if s > 0.0 and (s > 4.0 or s < 0.25):
            cs[j] = s
            inv = 1.0 / s
            for i in range(m):
                A[i][j] *= inv
    csc = [c[j] / cs[j] for j in range(n)]
    # phase 1: artificials (T carries a trailing reduced-cost row)
    T = [A[i][:] + [1.0 if j == i else 0.0 for j in range(m)] + [b[i]]
         for i in range(m)]
    T.append([0.0] * (n + m + 1))
    basis = [n + i for i in range(m)]
    cost = [0.0] * n + [1.0] * m + [0.0]
    _optimize(T, basis, cost)
    if sum(T[i][-1] for i in range(m) if basis[i] >= n) > 1e-7:
        return None
    # drive remaining artificials out where possible
    for i in range(m):
        if basis[i] >= n:
            for j in range(n):
                if abs(T[i][j]) > 1e-9:
                    _pivot(T, basis, i, j)
                    break
    # drop artificial columns and redundant rows (stuck artificials)
    keep = [i for i in range(m) if basis[i] < n]
    T = [T[i][:n] + [T[i][-1]] for i in keep]
    basis = [basis[i] for i in keep]
    m = len(T)
    if m == 0:
        return (0.0, [0.0] * n)
    T.append([0.0] * (n + 1))
    cost2 = [-x for x in csc] + [0.0]
    _optimize(T, basis, cost2)
    x = [0.0] * n
    for i, bi in enumerate(basis):
        if bi < n:
            x[bi] = T[i][-1] / cs[bi]               # undo column scale
    return (sum(c[j] * x[j] for j in range(n)), x)


def _pivot(T, basis, r, col):
    pr = T[r]
    pv = pr[col]
    T[r] = [v / pv for v in pr]
    pr = T[r]
    for i in range(len(T)):
        if i != r and T[i][col] != 0.0:
            f = T[i][col]
            T[i] = [a - f * p for a, p in zip(T[i], pr)]
    basis[r] = col


def _optimize(T, basis, cost):
    """min cost.x on the tableau T, whose LAST row is the reduced-cost
    row ((re)built here for this phase's cost vector and maintained by
    _pivot; its rhs entry is -objective, nondecreasing). Entering rule
    is Dantzig (most negative reduced cost); after 500 pivots without
    objective progress -- the degenerate-stall signature -- it switches
    to Bland's rule until progress resumes. The leaving rule breaks
    near-ties in the min ratio toward the largest pivot element."""
    m = len(T) - 1
    n = len(T[0]) - 1
    red = list(cost[:n]) + [0.0]
    for i in range(m):
        cb = cost[basis[i]]
        if cb:
            red = [a - cb * t for a, t in zip(red, T[i])]
    T[m] = red
    plateau = 0
    last = T[m][-1]
    for _round in range(60000):
        red = T[m]
        col = -1
        if plateau < 500:                           # Dantzig
            best = -1e-9
            for j in range(n):
                if red[j] < best:
                    best, col = red[j], j
        else:                                       # Bland (anti-cycle)
            for j in range(n):
                if red[j] < -1e-9:
                    col = j
                    break
        if col < 0:
            return
        r, bestr = -1, None
        for i in range(m):
            a = T[i][col]
            if a > 1e-9:
                ratio = T[i][-1] / a
                if bestr is None or ratio < bestr - 1e-12:
                    r, bestr = i, ratio
                elif (ratio <= bestr + 1e-9 * (1.0 + abs(bestr))
                        and a > T[r][col]):
                    r = i                           # stabler pivot
        if r < 0:
            return                                  # unbounded
        _pivot(T, basis, r, col)
        obj = T[m][-1]
        if obj > last + 1e-12:
            last, plateau = obj, 0
        else:
            plateau += 1
    raise ArithmeticError("simplex round cap hit")


def probe(rows, perm=0, tol=1e-9):
    """Float probe of the Motzkin dual: does a certificate
    plausibly exist? Returns ('dead', supp_i, supp_e, strict_norm)
    or ('alive',). perm > 0 permutes the ineq row order (a different
    pivot path lands on a different optimal vertex -- the
    retry knob when a degenerate float support defeats the exact
    reconstruction); tol is the support cutoff."""
    ineq = [r for r in rows if r.kind != "eq"]
    eq = [r for r in rows if r.kind == "eq"]
    if perm:
        idx = list(range(len(ineq)))
        rng = random.Random(perm)
        rng.shuffle(idx)
        ineq = [ineq[i] for i in idx]
    else:
        idx = None
    monos = sorted({m for r in rows for m in r.coeffs},
                   key=lambda mo: str(mo))
    ni, ne = len(ineq), len(eq)
    nv = ni + 2 * ne
    # columns: y_i, then z_j+, z_j-
    A = []
    b = []
    for mo in monos:
        row = [_pf(r.coeffs.get(mo, PZERO)) for r in ineq]
        row += [_pf(r.coeffs.get(mo, PZERO)) for r in eq]
        row += [-v for v in row[ni:ni + ne]]
        A.append(row)
        b.append(0.0)
    A.append([1.0] * ni + [0.0] * 2 * ne)           # sum y = 1
    b.append(1.0)
    cv = [_pf(r.const) for r in ineq] + [_pf(r.const) for r in eq] \
        + [-_pf(r.const) for r in eq]
    res = _simplex(A, b, cv)
    if res is None:
        return ("alive",)
    v, x = res
    if v > 1e-7:
        return _supp(x, ni, ne, False, tol, idx)
    if v > -1e-7:
        # V = 0 face: maximize strict mass
        A2 = A + [cv]
        b2 = b + [0.0]
        cs = [1.0 if r.kind == "lt" else 0.0 for r in ineq] \
            + [0.0] * 2 * ne
        res2 = _simplex(A2, b2, cs)
        if res2 is not None and res2[0] > 1e-7:
            return _supp(res2[1], ni, ne, True, tol, idx)
    return ("alive",)


def _supp(x, ni, ne, strict_norm, tol, idx):
    si = [i for i in range(ni) if abs(x[i]) > tol]
    se = [j for j in range(ne)
          if abs(x[ni + j] - x[ni + ne + j]) > tol]
    if idx is not None:
        si = sorted(idx[i] for i in si)     # back to original order
    return ("dead", si, se, strict_norm)


# ---------------------------------------------------------------
# exact Motzkin certificates over Q(L3)
# ---------------------------------------------------------------


def gauss_solve(Amat, bvec):
    """Solve A y = b exactly over Q(L3); overdetermined rows are
    consistency-checked. Returns y or None."""
    rows = [r[:] + [bv] for r, bv in zip(Amat, bvec)]
    ncols = len(Amat[0])
    piv = []
    rix = 0
    for col in range(ncols):
        sel = None
        for i in range(rix, len(rows)):
            if rows[i][col].sign() != 0:
                sel = i
                break
        if sel is None:
            continue
        rows[rix], rows[sel] = rows[sel], rows[rix]
        pr = rows[rix]
        pv = pr[col]
        for i in range(len(rows)):
            if i != rix and rows[i][col].sign() != 0:
                f = rows[i][col] / pv
                rows[i] = [a - f * c for a, c in zip(rows[i], pr)]
        piv.append((rix, col))
        rix += 1
        if rix == len(rows):
            break
    for i in range(rix, len(rows)):
        if rows[i][-1].sign() != 0:
            return None
    y = [QL3.zero()] * ncols
    for r, c in piv:
        y[c] = rows[r][-1] / rows[r][c]
    return y


def exact_cert(rows, supp_i, supp_e, strict_norm):
    """Reconstruct + verify an exact Motzkin certificate on the
    given support. Returns cert dict or None."""
    ineq = [r for r in rows if r.kind != "eq"]
    eq = [r for r in rows if r.kind == "eq"]
    for widen in range(2):
        if widen:
            supp_i, supp_e = list(range(len(ineq))), list(range(len(eq)))
        cols = sorted({m for i in supp_i for m in ineq[i].coeffs}
                      | {m for j in supp_e for m in eq[j].coeffs},
                      key=lambda mo: str(mo))
        Amat, bvec = [], []
        for mo in cols:
            Amat.append([QL3(ineq[i].coeffs.get(mo, PZERO))
                         for i in supp_i]
                        + [QL3(eq[j].coeffs.get(mo, PZERO))
                           for j in supp_e])
            bvec.append(QL3.zero())
        norm = []
        for i in supp_i:
            w = 1 if (not strict_norm or ineq[i].kind == "lt") else 0
            norm.append(QL3(pc(w)))
        norm += [QL3.zero()] * len(supp_e)
        Amat.append(norm)
        bvec.append(QL3(pc(1)))
        y = gauss_solve(Amat, bvec)
        if y is None:
            continue
        yi = y[:len(supp_i)]
        zj = y[len(supp_i):]
        if any(v.sign() < 0 for v in yi):
            continue
        cert = {"weights": {ineq[i].rid: v for i, v in zip(supp_i, yi)
                            if not v.is_zero()},
                "eq_weights": {eq[j].rid: v for j, v in zip(supp_e, zj)
                               if not v.is_zero()}}
        if check_cert(rows, cert):
            return cert
    return None


def check_cert(rows, cert):
    """EXACT verification: weights nonneg on ineq rows, q-columns
    cancel identically, V > 0 or (V = 0 with strict support)."""
    w, ew = cert["weights"], cert["eq_weights"]
    byid = {r.rid: r for r in rows}
    if set(w) - set(byid) or set(ew) - set(byid):
        return False
    used = [(byid[rid], v) for rid, v in w.items()]
    usede = [(byid[rid], v) for rid, v in ew.items()]
    if any(r.kind == "eq" for r, _ in used):
        return False
    if any(r.kind != "eq" for r, _ in usede):
        return False
    if any(v.sign() < 0 for _, v in used):
        return False
    cols = {m for r, _ in used + usede for m in r.coeffs}
    for mo in cols:
        s = QL3.zero()
        for r, v in used + usede:
            if mo in r.coeffs:
                s = s + v * QL3(r.coeffs[mo])
        if not s.is_zero():
            return False
    V = QL3.zero()
    for r, v in used + usede:
        V = V + v * QL3(r.const)
    sv = V.sign()
    strict = any(v.sign() > 0 for r, v in used if r.kind == "lt")
    return sv > 0 or (sv == 0 and strict)


# ---------------------------------------------------------------
# the branch tree
# ---------------------------------------------------------------


def trivial_dead(rows, new_rows):
    """Fast path: a newly added row with identically-zero form and a
    hopeless constant is its own unit-weight certificate."""
    for r in new_rows:
        if r.coeffs or r.kind == "eq":
            continue
        sv = sign_pol(r.const)
        if sv > 0 or (sv == 0 and r.kind == "lt"):
            return {"weights": {r.rid: QL3(pc(1))}, "eq_weights": {}}
    return None


def decide(fams, tables, monos, K):
    """DFS of the product tree; returns (tree, stats)."""
    B = bar(K)
    slots = []
    for fam in fams:
        slots.extend(family_choices(fam, tables[fam.name], monos, B))
    base = global_rows(monos)
    stats = {"dead": 0, "feasible": 0, "undecided": 0, "lp": 0}

    def dfs(rows, new_rows, depth):
        cert = trivial_dead(rows, new_rows)
        if cert is None:
            stats["lp"] += 1
            verdict = probe(rows)
            if verdict[0] == "dead":
                cert = exact_cert(rows, verdict[1], verdict[2],
                                  verdict[3])
                # a degenerate optimal vertex can defeat the exact
                # reconstruction: retry from permuted row orders /
                # tighter support cutoffs (different vertex, cleaner
                # support) before giving up
                if cert is None:
                    for pm, tl in ((1, 1e-9), (2, 1e-9), (3, 1e-9),
                                   (0, 1e-12), (1, 1e-12), (4, 1e-11)):
                        v2 = probe(rows, perm=pm, tol=tl)
                        if v2[0] != "dead":
                            continue
                        cert = exact_cert(rows, v2[1], v2[2], v2[3])
                        if cert is not None:
                            break
                if cert is None:
                    stats["undecided"] += 1
                    return {"status": "UNDECIDED", "depth": depth}
        if cert is not None:
            stats["dead"] += 1
            return {"status": "DEAD", "depth": depth, "cert": cert}
        if depth == len(slots):
            stats["feasible"] += 1
            return {"status": "FEASIBLE", "depth": depth}
        slot_name, choices = slots[depth]
        kids = {}
        for label, bundle in choices:
            kids[label] = dfs(rows + bundle, bundle, depth + 1)
        return {"status": "SPLIT", "slot": slot_name,
                "children": kids}

    tree = dfs(base, base, 0)
    return tree, stats, slots, base


def reverify(tree, slots, base):
    """Independent pass: rebuild each dead leaf's row set from its
    path labels alone and re-check the certificate exactly."""
    bundles = {(sn, lab): rows for sn, chs in slots
               for lab, rows in chs}
    n = [0]

    def walk(node, path):
        st = node["status"]
        if st == "SPLIT":
            for lab, kid in node["children"].items():
                walk(kid, path + [(node["slot"], lab)])
        elif st == "DEAD":
            rows = list(base)
            for key in path:
                rows.extend(bundles[key])
            # a failed re-check is not counted: the count check fails
            if check_cert(rows, node["cert"]):
                n[0] += 1
            else:
                print(f"  certificate re-check failed at {path}")
        else:
            raise AssertionError("non-dead leaf in reverify: " + st)

    walk(tree, [])
    return n[0]


# ---------------------------------------------------------------
# instances, the named CUT generator, and the checks battery
# ---------------------------------------------------------------

GRID = [(1, 0), (1, 2), (2, 0), (2, 2), (3, 0), (3, 2), (4, 0),
        (4, 2), (6, 0), (6, 2), (8, 0), (8, 2), (10, 0), (10, 2),
        (12, 0), (12, 2)]

# recorded dead-leaf counts of the source decision (provenance pin)
RECORDED_DEAD = {(1, 0): 1654, (1, 2): 6134, (2, 0): 1410,
                 (2, 2): 4998, (3, 0): 2130, (3, 2): 11370,
                 (4, 0): 1962, (4, 2): 4794, (6, 0): 1962,
                 (6, 2): 5178, (8, 0): 1962, (8, 2): 4986,
                 (10, 0): 1962, (10, 2): 5178, (12, 0): 1962,
                 (12, 2): 5178}

BASE_FAMS = {1: 12, 2: 14, 3: 16}                  # 18 for K >= 4


def instance_catalog(K, m):
    """The registered basis of the instance: the pre-registered
    catalog plus, at (1, 2), the single named CUT generator -- the
    pinned residue-class window family that refutes the iteration-0
    LP-life (registered and grid-verified like every other family)."""
    fams = catalog(K, m)
    if (K, m) == (1, 2):
        fams.append(Fam("CUT_i0_r458_M19", 1, 2, 0, 332459, 1,
                        ("class", 19, 332459), 1, t_fixed=19))
    return fams


CHECKS = []


def check(name, ok, detail=""):
    CHECKS.append((name, bool(ok)))
    tag = "PASS" if ok else "FAIL"
    print(f"  [{tag}] {name}" + (f" -- {detail}" if detail else ""))


# ---------- D2: grid verification of a family ----------


def t_step(x, sign):
    return (3 * x + sign) // 2 if x % 2 else x // 2


class IVal:
    """Closed rational interval."""

    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        self.lo = Fraction(lo)
        self.hi = self.lo if hi is None else Fraction(hi)

    def __add__(self, o):
        return IVal(self.lo + o.lo, self.hi + o.hi)

    def __sub__(self, o):
        return IVal(self.lo - o.hi, self.hi - o.lo)

    def __mul__(self, o):
        c = (self.lo * o.lo, self.lo * o.hi, self.hi * o.lo,
             self.hi * o.hi)
        return IVal(min(c), max(c))


def ival_log2(n):
    lo, hi = log2_enc(n, 96)
    return IVal(lo, hi)


def direct_atoms(x, K, m):
    """Atom values of a raw window: a_L interval, exact nu2 reads,
    gamma class."""
    vals = {"aL": ival_log2(x)}
    for n, (c, a) in atoms_U(K):
        vals[n] = IVal(nu2(c * x + a)) if c * x + a else None
    vals["_h"] = x % (1 << m) if m else 0
    return vals


def mono_ival(v0, mono):
    if mono[0] == "lin":
        return v0[mono[1]]
    if mono[0] == "quad":
        return v0[mono[1]] * v0[mono[2]]
    if mono[0] == "glin":
        return IVal(1 if v0["_h"] == mono[1] else 0)
    if mono[0] == "gcross":
        if v0["_h"] == mono[1]:
            return v0[mono[2]]
        return IVal(0)
    raise KeyError(mono)


def eval_resp_ival(resp, t, S):
    out = IVal(0)
    for key, mult in (("tt", IVal(t * t)), ("tS", S.__mul__(IVal(t))),
                      ("t", IVal(t)), ("S", S), ("one", IVal(1))):
        lo, hi = resp[key].eval_interval(*l3_enc(96))
        out = out + IVal(lo, hi) * mult
    return out


def grid_verify_family(fam, monos, table):
    """Realized members reproduce the word; realized responses land
    inside the symbolic prediction enclosure (with the eta slack of
    the a_L reads)."""
    K, m = fam.K, fam.m
    # large t (odd mode) / large w (class mode) make the neglected
    # eta terms < 2^-18, dominated by the 1/64 containment slack
    if fam.u_mode == "odd":
        pts = [(fam.t_min + 20, 1), (fam.t_min + 40, 5)]
    else:
        pts = [(0, 1 << 20), (0, (1 << 22) + 3)]
    for t, w in pts:
        x0 = fam.member(t, w)
        xs = [x0]
        for _ in range(K):
            xs.append(t_step(xs[-1], fam.sign))
        word = tuple(x % 2 for x in xs[:-1])
        if word != fam.word:
            return False
        v0 = direct_atoms(xs[0], K, m)
        vK = direct_atoms(xs[-1], K, m)
        if v0["_h"] != fam.gamma_class(fam.states[0]):
            return False
        if vK["_h"] != fam.gamma_class(fam.states[-1]):
            return False
        u = fam.u_of(t, w)
        S = ival_log2(u)
        tt = t if fam.u_mode == "odd" else 0
        for mono in monos:
            pred = eval_resp_ival(table[mono], tt, S)
            real = mono_ival(vK, mono) - mono_ival(v0, mono)
            slack = Fraction(1, 64)
            if pred.lo - slack > real.hi or real.lo > pred.hi + slack:
                return False
    return True


# ---------- D6: the alias reading ----------


def alias_check(K, m):
    """q = a_L attains the bar exactly on CLIMB: its CLIMB response
    is K*L3 - K + (eta terms) -> constant row equals the bar."""
    fams = instance_catalog(K, m)
    climb = fams[0]
    require(climb.name == "CLIMB", 'alias_check: climb.name == "CLIMB" fails')
    r = response(climb, ("lin", "aL"))
    return (r["tt"].is_zero() and r["tS"].is_zero()
            and r["t"].is_zero() and r["S"].is_zero()
            and r["one"] == bar(K))


# ---------- the instance runner ----------


def run_instance(K, m, verbose=True):
    fams = instance_catalog(K, m)
    monos = monomials(K, m)
    tables = {f.name: family_table(f, monos) for f in fams}

    nfam = BASE_FAMS.get(K, 18) + (1 if (K, m) == (1, 2) else 0)
    check(f"D1 catalog K{K}_m{m}: {len(fams)} families",
          len(fams) == nfam, f"expected {nfam}")
    ok = all(all(c * st.B + a * st.D != 0 for st in f.states
                 for _n, (c, a) in atoms_U(K))
             for f in fams if f.u_mode != "odd")
    check(f"D1 class families fully pinned K{K}_m{m}", ok)

    ok = all(grid_verify_family(f, monos, tables[f.name])
             for f in fams)
    check(f"D2 grid verification K{K}_m{m}: {len(fams)} families", ok)

    check(f"D6 alias reading K{K}_m{m}: q = a_L attains the bar "
          "on CLIMB exactly", alias_check(K, m))

    tree, stats, slots, base = decide(fams, tables, monos, K)
    check(f"D3 verdict K{K}_m{m}: DEATH",
          stats["feasible"] == 0 and stats["undecided"] == 0,
          f"dead={stats['dead']} lp={stats['lp']}")
    check(f"D5 provenance pin K{K}_m{m}: dead-leaf count",
          stats["dead"] == RECORDED_DEAD[(K, m)],
          f"{stats['dead']} vs recorded {RECORDED_DEAD[(K, m)]}")
    nver = reverify(tree, slots, base)
    check(f"D4 independent re-verification K{K}_m{m}: "
          f"{nver} exact certificates", nver == stats["dead"])


def main():
    import time
    quick = "--quick" in sys.argv[1:]
    inst = [(1, 0), (2, 0), (3, 0), (4, 0)] if quick else GRID
    t0 = time.time()
    for K, m in inst:
        run_instance(K, m)
    npass = sum(1 for _, ok in CHECKS if ok)
    print(f"\n{npass}/{len(CHECKS)} checks pass "
          f"({time.time() - t0:.1f} s, "
          f"{'quick' if quick else 'full'} mode)")
    if npass != len(CHECKS):
        sys.exit(1)
    print("exit 0 = green (quick subset, reduced coverage; the default runs all sixteen)"
          if quick else
          "exit 0 = green: ALL SIXTEEN DEATH re-established")


if __name__ == "__main__":
    main()
