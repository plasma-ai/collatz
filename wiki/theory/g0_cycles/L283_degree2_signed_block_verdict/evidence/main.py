"""Machine evidence for L283 (degree-2 signed block verdict).

Lemma D2-3, re-decided from scratch: adjoining the r-uniform
order-coupled chain columns (a_r, a_E, their squares and window
products) and the attainment-AP guard columns to the pure degree-2
block (m = 0, K in {2, 4}, both signs c = +-1) produces LP-life on
the sound INTO-1-realized sub-family rows -- and every such life is
100 pct GATE-REJECTED: its support is coboundary chain columns or
gap x a_L (c = -1 guarded-only: pure-only, the committed-row
artifact resolved by the leg-E plain-row re-adjunction), it survives
the sign-blind ablation envelope (gate (b): sign-blind = pseudo-life),
and its canonical exact representative R = a_L + a_E (margin exactly
K above the Farkas bar at BOTH signs) has validity Collatz-EQUIVALENT
to the conjecture at c = +1 (the coboundary lemma; recorded, never
consumed) and realized-FALSE at c = -1 (cycle-ring exact Motzkin
refutation, 6/6 INFEASIBLE).

Architecture (floats decide nothing): the plain-family engine (the
L281 stepper / row semantics, re-implemented so this warrant stands
alone) is extended by INTO-1-realized sub-families whose cell data
is PROVEN per grid member by running the actual orbit; the signed
decision runs the same lex branch tree over the sub-family slots;
every DEATH leaf carries an exact Motzkin certificate over Q(L3),
independently re-verified; LIFE leaves are float LP objects only
(LIFE-CANDIDATE, never a validity claim) whose support classes are
the gate inputs.

Legs (mirroring the executed source battery):
  A  the three c = -1 cycles (tuples (1,1,1,1)/(2,3,5,5)/
     (7,11,17,2363)) + the K-window cycle-ring exhibits: syntactic
     telescoping makes weight-1-each an exact Motzkin refutation of
     full validity at n0 = 1 -- 6/6 INFEASIBLE (twin soundness gate);
  B  sub-family grid verification: every committed Aff form (window
     atoms, chain cells, guards) checked per member by direct orbit
     computation, incl. the coboundary lemma (Delta a_E = -K) on
     every verified window;
  C  the sixteen signed decisions (K in {2,4} x sign x full/
     guarded-only x ap/apu): LIFE-CANDIDATE everywhere with the
     recorded dead/feasible counts (321/360 at c=+1; 141/180 full,
     121/120 guarded-only at c=-1); full-mode life is chain-carried,
     and at every guarded-only decision (BOTH signs) the pure-only
     decision has identical counts -- the guard block is decision-
     inert and the life is the pure committed-row artifact (vertex
     support classes are diagnostic, not asserted: the LP vertex
     varies with the pivot path); exact death certificates
     independently re-verified, and ablation invariance of verdicts
     and counts (gate (b) rejection);
  D  the canonical exhibit R = a_L + a_E: exact margin K above the
     bar at both signs (sign-blindness), plus certified-interval
     violation hunts (HUNT-CLEAN; a refuting window at c = +1 would
     BE a non-INTO-1 orbit witness);
  E  the twin plain-catalog decisions at c = -1 (K in {2,4}, m = 0):
     DEATH with the recorded counts 494/710 -- re-adjoining the plain
     rows kills the pure-only c = -1 guarded-only life, closing the
     gate-rejection over all sixteen decisions.

Deterministic; exact arithmetic in every verdict-bearing statement.
Runtime: the default runs the whole battery, K in {2, 4} (documented in
_index.md); --quick runs the K = 2 battery, under a minute, reduced
coverage. --full is accepted and runs the default.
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
        (
            'response: d["SS"].is_zero() fails',
            (fam.name, mono, "S^2 fails to cancel"),
        ),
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
# the checks battery and interval scaffolding
# ---------------------------------------------------------------

CHECKS = []


def check(name, ok, detail=""):
    CHECKS.append((name, bool(ok)))
    tag = "PASS" if ok else "FAIL"
    print(f"  [{tag}] {name}" + (f" -- {detail}" if detail else ""))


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


# ---------------------------------------------------------------
# chain cells and guards (first-hit-of-1 semantics)
# ---------------------------------------------------------------


def cell_of(y, sign, cap=10 ** 7):
    """(r, E) of the T-orbit of y to its FIRST hit of 1; None if a
    value repeats before reaching 1 (a cycle: proven never-INTO-1);
    raises on cap exhaustion (a cap artifact is never certified).
    Revisit detection stores small values only (every known cycle is
    small; a hypothetical huge cycle exhausts the cap and raises)."""
    require(y >= 1, 'cell_of: y >= 1 fails')
    r = E = 0
    x = y
    seen = set()
    while x != 1:
        if x < (1 << 64):
            if x in seen:
                return None                    # cycle: never INTO-1
            seen.add(x)
        if E >= cap:
            raise ArithmeticError(f"cell_of cap exhausted at y={y}")
        if x % 2:
            x = (3 * x + sign) // 2
            r += 1
        else:
            x //= 2
        E += 1
    return r, E


def chain_stats(v, sign, cap=10 ** 7):
    """Odd INTO-1 head v > 1: (r, E, rho) with the generator
    identities asserted -- residual identity 2^E - 3^r v = c*rho with
    rho > 0, blind bar rho >= 3^r - 2^r, and the realization
    congruence rho == c * 2^E (mod 3^r)."""
    require(v % 2 == 1 and v > 1, 'chain_stats: v % 2 == 1 and v > 1 fails')
    cell = cell_of(v, sign, cap)
    require(
        cell is not None,
        ('chain_stats: cell is not None fails', (v, "not INTO-1")),
    )
    r, E = cell
    require(r >= 1, 'chain_stats: r >= 1 fails')
    rho = sign * ((1 << E) - 3 ** r * v)
    require(rho > 0, ('chain_stats: rho > 0 fails', (v, r, E, rho)))
    require(
        rho >= 3 ** r - 2 ** r,
        (
            'chain_stats: rho >= 3 ** r - 2 ** r fails',
            (v, "blind bar violated"),
        ),
    )
    require(
        (rho - sign * pow(2, E, 3 ** r)) % (3 ** r) == 0,
        (
            'chain_stats: (rho - sign * pow(2, E, 3 ** r)) % (3 ** r) == 0 '
            'fails',
            (v, "realization congruence violated"),
        ),
    )
    return r, E, rho


def on_ap(r, E, sign):
    """The sign-variant attainment-AP cell guard: c=+1 demands
    E == r + 3^(r-1) (mod 2*3^(r-1)), c=-1 demands E == r. r = 0
    (pure powers of 2 and the value 1) is off every AP."""
    if r < 1:
        return False
    M = 2 * 3 ** (r - 1)
    if sign > 0:
        return (E - r - 3 ** (r - 1)) % M == 0
    return (E - r) % M == 0


def guard_of(y, sign, kind, cap=10 ** 7):
    """Guard value at y: 'ap' = the sign's own AP guard, 'apu' = the
    sign-blind union guard (the ablation envelope). 0 off INTO-1."""
    cell = cell_of(y, sign, cap)
    if cell is None:
        return 0
    r, E = cell
    if kind == "ap":
        return 1 if on_ap(r, E, sign) else 0
    if kind == "apu":
        return 1 if (on_ap(r, E, 1) or on_ap(r, E, -1)) else 0
    raise KeyError(kind)


# ---------------------------------------------------------------
# affine forms over the sub-family parameters (t, s)
# ---------------------------------------------------------------

# Sub-family responses live over the key basis KEYS6: 2-parameter
# families in (t, s) with the realized coupling s in an AP of step
# 2*3^(t-1); 1-parameter families in the inner variable j alone
# (t-keys identically zero). Coefficients live in Q[L3]: the parent's
# log-slope substitution S = s - t*L3 + eta' mixes L3 into the
# t-coefficient, and the eta' correction (|eta'| <= 2^(1-s)) vanishes
# along both recession rays exactly like the stepper's eta.

KEYS6 = ("ss", "ts", "tt", "s", "t", "one")


class Aff:
    """cT*t + cS*s + c0, all three coefficients Q[L3] polynomials."""

    __slots__ = ("cT", "cS", "c0")

    def __init__(self, cT=None, cS=None, c0=None):
        def as_p(v):
            if isinstance(v, Pol):
                return v
            return pc(v) if v is not None else PZERO
        self.cT, self.cS, self.c0 = as_p(cT), as_p(cS), as_p(c0)

    def eval_exact(self, t, s):
        """Value at integer (t, s) as a Q[L3] polynomial."""
        return self.c0 + self.cT.scale(t) + self.cS.scale(s)


def val_to_aff(val, g_off):
    """A stepper Val (cG*G + cS*S_p + c0 with G = t + g_off and
    S_p = log2 u = s - t*L3 + eta') as an Aff in (t, s)."""
    return Aff(Pol((val.cG, -val.cS)), pc(val.cS),
               val.c0 + pc(val.cG * g_off))


def aff_mul(a, b):
    return {"tt": a.cT * b.cT,
            "ts": a.cT * b.cS + a.cS * b.cT,
            "ss": a.cS * b.cS,
            "t": a.cT * b.c0 + a.c0 * b.cT,
            "s": a.cS * b.c0 + a.c0 * b.cS,
            "one": a.c0 * b.c0}


def aff_lin(a):
    return {"tt": PZERO, "ts": PZERO, "ss": PZERO,
            "t": a.cT, "s": a.cS, "one": a.c0}


def zero6():
    return {k: PZERO for k in KEYS6}


def sub6(a, b):
    return {k: a[k] - b[k] for k in KEYS6}


# ---------------------------------------------------------------
# the INTO-1 sub-families
# ---------------------------------------------------------------

# Integrality behind CLIMB_IN1 (machine-checked here for t <= 40;
# classical lifting-the-exponent in general): the order of 2 mod 3^t
# is 2*3^(t-1) and 2^(3^(t-1)) == -1 (mod 3^t), so (2^s + 1)/3^t is
# an integer exactly for s == 3^(t-1) (mod 2*3^(t-1)) and
# (2^s - 1)/3^t exactly for s == 0 (mod 2*3^(t-1)).
for _t in range(1, 41):
    _M = 3 ** _t
    require(
        pow(2, 3 ** (_t - 1), _M) == _M - 1,
        ('module: pow(2, 3 ** (_t - 1), _M) == _M - 1 fails', _t),
    )
    require(
        pow(2, 2 * 3 ** (_t - 1), _M) == 1,
        ('module: pow(2, 2 * 3 ** (_t - 1), _M) == 1 fails', _t),
    )
del _t, _M


class SubFam:
    """Base: a realized window class with window-atom, chain-atom and
    guard endpoint values as exact Aff forms in the family parameters,
    every claim verified per grid member by running the actual orbit
    (verify_subfam)."""

    kind = None          # "2p" (t, s coupled) or "1p" (inner var j)

    def atom_end(self, name, end):
        raise NotImplementedError

    def chain_end(self, end):
        raise NotImplementedError    # -> (Aff a_r, Aff a_E)

    def guard_end(self, gkind, end):
        raise NotImplementedError    # gkind in ("ap", "apu")

    def member(self, t, j):
        raise NotImplementedError

    def s_of(self, t, j):
        raise NotImplementedError    # the exact inner variable value


class ClimbIn1(SubFam):
    """The attainment-witness family as a CLIMB sub-family.
    c=+1: x_0 = 2^t u - 1, u = (2^s + 1)/3^t, s = 3^(t-1)(2j+1);
    c=-1: x_0 = 2^t u + 1, u = (2^s - 1)/3^t, s = 2*3^(t-1)(j+1).
    Window = K odd steps (the all-ones face); cell(x_i) =
    (t - i, t + s - i); guard ON at every state, both kinds."""

    kind = "2p"

    def __init__(self, K, sign, parent):
        self.K, self.sign, self.parent = K, sign, parent
        require(
            parent.name == "CLIMB" and parent.sign == sign,
            'ClimbIn1.__init__: parent.name == "CLIMB" and parent.sign == '
            'sign fails',
        )
        # CLIMB states carry B_i = -sign throughout, so every pinned
        # read is of an integer with small nu2 and pins for
        # t - K >= 3; the free part u = (2^s + sign)/3^t is
        # 2^(s - t L3)-scale, so the eta ratios are microscopic at
        # every t. The guard derivations need 2*3^(t-1) > K + 1.
        self.t_min = max(K + 3, 4)
        self.name = "CLIMB_IN1"

    def s_of(self, t, j):
        return (3 ** (t - 1) * (2 * j + 1) if self.sign > 0
                else 2 * 3 ** (t - 1) * (j + 1))

    def member(self, t, j):
        s = self.s_of(t, j)
        num = (1 << s) + self.sign
        require(num % 3 ** t == 0, 'ClimbIn1.member: num % 3 ** t == 0 fails')
        u = num // 3 ** t
        require(u % 2 == 1, 'ClimbIn1.member: u % 2 == 1 fails')
        return (1 << t) * u - self.sign

    def atom_end(self, name, end):
        st = self.parent.states[-1 if end else 0]
        if name == "aL":
            return val_to_aff(self.parent.aL_val(st), self.parent.g_off)
        for n, (c, a) in atoms_U(self.K):
            if n == name:
                return val_to_aff(self.parent.atom_val(st, c, a),
                                  self.parent.g_off)
        raise KeyError(name)

    def chain_end(self, end):
        i = self.K if end else 0
        return (Aff(1, 0, -i), Aff(1, 1, -i))

    def guard_end(self, gkind, end):
        # cell (t - i, t + s - i): E - r = s; c=+1: s == 3^(t-1) ==
        # 3^(t-i-1) mod 2*3^(t-i-1) (i <= K < t): ON the + AP;
        # c=-1: s == 0: ON the - AP. The union inherits.
        return 1


class JumpX1In1(SubFam):
    """x_0 = 2^K * (CLIMB_IN1 member): window = 0^K (K halvings into
    the climb head). cell(x_i) = (t, t + s + K - i); guard OFF at
    every state except the endpoint (E - r = s + K - i is on an AP
    only when i = K, for 2*3^(t-1) > K)."""

    kind = "2p"

    def __init__(self, K, sign, parent, climb_in1):
        self.K, self.sign, self.parent = K, sign, parent
        self.inner = climb_in1
        require(
            parent.name == "JUMP_X1" and parent.sign == sign,
            'JumpX1In1.__init__: parent.name == "JUMP_X1" and parent.sign == '
            'sign fails',
        )
        self.t_min = max(K + 4, 4)
        self.name = "JUMP_X1_IN1"

    def s_of(self, t, j):
        return self.inner.s_of(t, j)

    def member(self, t, j):
        return (1 << self.K) * self.inner.member(t, j)

    def atom_end(self, name, end):
        st = self.parent.states[-1 if end else 0]
        if name == "aL":
            return val_to_aff(self.parent.aL_val(st), self.parent.g_off)
        for n, (c, a) in atoms_U(self.K):
            if n == name:
                return val_to_aff(self.parent.atom_val(st, c, a),
                                  self.parent.g_off)
        raise KeyError(name)

    def chain_end(self, end):
        i = self.K if end else 0
        return (Aff(1, 0, 0), Aff(1, 1, self.K - i))

    def guard_end(self, gkind, end):
        return 1 if end else 0


class CurveFam(SubFam):
    """Generic 1-parameter family: per-end declared Aff forms in the
    single inner variable j (stored in the cS slot; cT = 0), plus a
    member constructor. Used for R1_WINDOW, DESC_IN1, AP_WRONG."""

    kind = "1p"

    def __init__(self, name, K, sign, j_min, j_step, member_fn,
                 atoms0, atomsK, chain0, chainK, guards):
        self.name, self.K, self.sign = name, K, sign
        self.j_min, self.j_step = j_min, j_step
        self._member = member_fn
        self._atoms = (atoms0, atomsK)
        self._chain = (chain0, chainK)
        self._guards = guards           # {("ap",0): v, ("apu",1): v..}
        self.t_min = None

    def s_of(self, t, j):
        return j

    def member(self, t, j):
        require(
            (j - self.j_min) % self.j_step == 0 and j >= self.j_min,
            'CurveFam.member: (j - self.j_min) % self.j_step == 0 and j >= '
            'self.j_min fails',
        )
        return self._member(j)

    def atom_end(self, name, end):
        return self._atoms[1 if end else 0][name]

    def chain_end(self, end):
        return self._chain[1 if end else 0]

    def guard_end(self, gkind, end):
        return self._guards[(gkind, 1 if end else 0)]


def _const_read(x_of_j, probes):
    """Evaluate x_of_j on the probes and assert constancy."""
    vals = {x_of_j(j) for j in probes}
    require(
        len(vals) == 1,
        (
            '_const_read: len(vals) == 1 fails',
            ("non-constant read", sorted(vals)[:3]),
        ),
    )
    return vals.pop()


def r1_head(j, sign):
    """The r = 1 heads: c=+1: (4^j - 1)/3 (cell (1, 2j), rho = 1);
    c=-1: (2^(2j+1) + 1)/3 (cell (1, 2j+1), rho = 1)."""
    if sign > 0:
        num = (1 << (2 * j)) - 1
    else:
        num = (1 << (2 * j + 1)) + 1
    require(num % 3 == 0, 'r1_head: num % 3 == 0 fails')
    v = num // 3
    require(v % 2 == 1, 'r1_head: v % 2 == 1 fails')
    return v


def make_r1_window(K, sign):
    """Window from the r = 1 head v(j): one odd step then powers of
    two. All reads affine in j; j_min keeps every read pinned and 1
    outside the window."""
    j_min = max(K + 2, 4)
    probes = tuple(range(j_min, j_min + 4))

    def mem(j):
        return r1_head(j, sign)

    a0 = {}
    for name, (c, a) in atoms_U(K):
        if sign > 0 and name == "t3x1":
            a0[name] = Aff(0, 2, 0)          # nu2(3v+1) = 2j
            continue
        if sign < 0 and name == "t3x1":
            # 3v + 1 = 2^(2j+1) + 2: nu2 = 1
            a0[name] = Aff(0, 0, _const_read(
                lambda j: nu2(3 * mem(j) + 1), probes))
            continue
        a0[name] = Aff(0, 0, _const_read(
            lambda j, c=c, a=a: nu2(c * mem(j) + a), probes))
    # log2 v: c=+1: 2j - L3 + eta; c=-1: 2j + 1 - L3 + eta
    a0["aL"] = Aff(0, 2, Pol((0 if sign > 0 else 1, -1)))
    # endpoint x_K = 2^(E0 - K) with E0 = 2j (c=+1) / 2j+1 (c=-1)
    e0 = 0 if sign > 0 else 1

    def xk(j):
        return 1 << (2 * j + e0 - K)

    aK = {}
    for name, (c, a) in atoms_U(K):
        if name == "x":
            aK[name] = Aff(0, 2, e0 - K)     # deep read: nu2 = 2j+e0-K
            continue
        if name == "x2K":
            aK[name] = Aff(0, 0, K)          # nu2(2^big + 2^K) = K
            continue
        aK[name] = Aff(0, 0, _const_read(
            lambda j, c=c, a=a: nu2(c * xk(j) + a), probes))
    aK["aL"] = Aff(0, 2, e0 - K)             # exact: log2 2^(2j+e0-K)
    chain0 = (Aff(0, 0, 1), Aff(0, 2, e0))        # (r, E) = (1, 2j+e0)
    chainK = (Aff(0, 0, 0), Aff(0, 2, e0 - K))    # r = 0 past the head
    guards = {("ap", 0): 1, ("apu", 0): 1,        # head on its AP
              ("ap", 1): 0, ("apu", 1): 0}        # r = 0: off
    return CurveFam("R1_WINDOW", K, sign, j_min, 1, mem,
                    a0, aK, chain0, chainK, guards)


def make_desc_in1(K, sign, T0):
    """x_0 = 2^T0 * r1_head(j): pure descent window, chain constant
    r = 1, aE = T0 + E(head) - i. The sign's own AP guard is a
    constant per family (K even); the union guard is identically 1
    (r = 1 cells lie on AP_+ or AP_- by E-parity). T0-parity variants
    realize BOTH guard values with gapu = 1: the rows that make the
    ablation envelope non-vacuous on descent."""
    j_min = max(4, (K + 4) // 2)
    probes = tuple(range(j_min, j_min + 4))
    e0 = 0 if sign > 0 else 1

    def mem(j):
        return (1 << T0) * r1_head(j, sign)

    ends = []
    for i in (0, K):
        av = {}
        for name, (c, a) in atoms_U(K):
            if name == "x":
                av[name] = Aff(0, 0, T0 - i)
                continue
            av[name] = Aff(0, 0, _const_read(
                lambda j, c=c, a=a, i=i: nu2(
                    c * ((1 << (T0 - i)) * r1_head(j, sign)) + a),
                probes))
        av["aL"] = Aff(0, 2, Pol((T0 - i + e0, -1)))
        ends.append(av)
    chain0 = (Aff(0, 0, 1), Aff(0, 2, T0 + e0))
    chainK = (Aff(0, 0, 1), Aff(0, 2, T0 + e0 - K))

    # cell (1, T0 - i + 2j + e0): AP_+ iff E even, AP_- iff E odd
    def gap(i):
        on_plus = (T0 - i + e0) % 2 == 0
        return (1 if on_plus else 0) if sign > 0 else (
            0 if on_plus else 1)

    guards = {("ap", 0): gap(0), ("ap", 1): gap(K),
              ("apu", 0): 1, ("apu", 1): 1}
    return CurveFam(f"DESC_IN1_T{T0}", K, sign, j_min, 1, mem,
                    ends[0], ends[1], chain0, chainK, guards)


def make_ap_wrong(K, sign):
    """c=+1 only, K in {2, 4}: heads v(j) = (2^6 4^j - 67)/9 with
    j == 1 mod 3 (cell (2, 6 + 2j), rho = 67, NOT attaining, and
    E - r == 0 mod 6 = the c=-1 AP): realized rows where the sign
    guard (OFF at the head) and the union guard (ON) differ, plus an
    in-window sign-guard transition (endpoint cell (1, 6 - K + 2j)
    with E even: AP_+ ON)."""
    require(
        sign > 0 and K in (2, 4),
        'make_ap_wrong: sign > 0 and K in (2, 4) fails',
    )
    j_min, j_step = 4, 3
    probes = (4, 7, 10, 13)

    def mem(j):
        num = (1 << (6 + 2 * j)) - 67
        require(num % 9 == 0, 'make_ap_wrong.mem: num % 9 == 0 fails')
        v = num // 9
        require(v % 2 == 1, 'make_ap_wrong.mem: v % 2 == 1 fails')
        return v

    def xk(j):                               # x_K = 2^(6-K) * h(j)
        return (1 << (6 - K)) * r1_head(j, 1)

    a0, aK = {}, {}
    for name, (c, a) in atoms_U(K):
        if name == "t3x1":
            a0[name] = Aff(0, 0, 6)          # 3v + 1 = 2^6 h
        else:
            a0[name] = Aff(0, 0, _const_read(
                lambda j, c=c, a=a: nu2(c * mem(j) + a), probes))
        if name == "x":
            aK[name] = Aff(0, 0, 6 - K)
        else:
            aK[name] = Aff(0, 0, _const_read(
                lambda j, c=c, a=a: nu2(c * xk(j) + a), probes))
    a0["aL"] = Aff(0, 2, Pol((6, -2)))       # 2j + 6 - 2 L3
    aK["aL"] = Aff(0, 2, Pol((6 - K, -1)))   # 2j + 6-K - L3
    chain0 = (Aff(0, 0, 2), Aff(0, 2, 6))
    chainK = (Aff(0, 0, 1), Aff(0, 2, 6 - K))
    guards = {("ap", 0): 0, ("apu", 0): 1,   # head: on AP_- only
              ("ap", 1): 1, ("apu", 1): 1}   # endpoint: AP_+ (E even)
    return CurveFam("AP_WRONG", K, sign, j_min, j_step, mem,
                    a0, aK, chain0, chainK, guards)


def build_sfams(K, sign):
    """The committed sub-family set for the signed decision, in
    registration order (the order is part of the tree shape)."""
    fams = catalog(K, 0, sign)
    parents = {f.name: f for f in fams}
    sfams = [ClimbIn1(K, sign, parents["CLIMB"])]
    sfams.append(JumpX1In1(K, sign, parents["JUMP_X1"], sfams[0]))
    sfams.append(make_r1_window(K, sign))
    sfams.append(make_desc_in1(K, sign, K + 2))
    sfams.append(make_desc_in1(K, sign, K + 3))
    if sign > 0 and K in (2, 4):
        sfams.append(make_ap_wrong(K, sign))
    return sfams


# ---------------------------------------------------------------
# the signed column set and its responses
# ---------------------------------------------------------------


def signed_monomials(K, unguarded=True, guarded=True):
    """(pure_monos, ext_monos): pure = the m = 0 degree-2 basis;
    ext = the chain/guard block."""
    pure = monomials(K, 0)
    ext = []
    if unguarded:
        ext += [("clin", "ar"), ("clin", "aE"),
                ("cquad", "ar", "ar"), ("cquad", "ar", "aE"),
                ("cquad", "aE", "aE")]
        ext += [("cprod", c, w) for c in ("ar", "aE")
                for w in ("aL", "x1", "xm1")]
    if guarded:
        ext += [("glin2", "gap")]
        ext += [("gprod", "gap", z)
                for z in ("aL", "x1", "xm1", "ar", "aE")]
    return pure, ext


def _end_form(sf, mono, end, gkind):
    """{KEYS6: Pol} of the monomial's VALUE at the window end."""
    kind = mono[0]

    def atom(nm):
        return sf.atom_end(nm, end)

    def chain(nm):
        ar, aE = sf.chain_end(end)
        return ar if nm == "ar" else aE

    if kind == "lin":
        return aff_lin(atom(mono[1]))
    if kind == "quad":
        return aff_mul(atom(mono[1]), atom(mono[2]))
    if kind == "clin":
        return aff_lin(chain(mono[1]))
    if kind == "cquad":
        return aff_mul(chain(mono[1]), chain(mono[2]))
    if kind == "cprod":
        return aff_mul(chain(mono[1]), atom(mono[2]))
    g = sf.guard_end(gkind, end)
    if kind == "glin2":
        z = zero6()
        z["one"] = pc(g)
        return z
    if kind == "gprod":
        if g == 0:
            return zero6()
        nm = mono[2]
        return aff_lin(chain(nm) if nm in ("ar", "aE") else atom(nm))
    raise KeyError(kind)


def response6(sf, mono, gkind="ap"):
    d = sub6(_end_form(sf, mono, 1, gkind),
             _end_form(sf, mono, 0, gkind))
    if sf.kind == "1p":
        for k in ("tt", "ts", "t"):
            require(
                d[k].is_zero(),
                ('response6: d[k].is_zero() fails', (sf.name, mono, k)),
            )
    return d


def subfam_tables(sfams, monos_all, gkind="ap"):
    return {sf.name: {mo: response6(sf, mo, gkind)
                      for mo in monos_all} for sf in sfams}


# ---------------------------------------------------------------
# slots and the signed decision
# ---------------------------------------------------------------

# Slot semantics: 2-parameter sub-families admit the exhaustive lex
# recession slot C1 ss<0 | C2 ss=0, ts<0, ts*t_min+s<=0 | C3
# ss=ts=0, s<0 | C4 ..., tt<0 | C5 ..., t<0 | C6 ..., one<B (strict
# constant row: realized responses approach the limit value, so
# sup >= one). 1-parameter families use D1 ss<0 | D2 ss=0, s<0 |
# D3 ss=s=0, one<B.


def subfam_slots(sfams, tables, monos_all, K):
    B = bar(K)
    z = PZERO
    slots = []
    for sf in sfams:
        f = sf.name
        tab = tables[f]

        def form(key, tab=tab):
            return {mo: tab[mo][key] for mo in monos_all}

        if sf.kind == "2p":
            tm = sf.t_min
            n1b = {mo: p.scale(tm) for mo, p in form("ts").items()}
            n1b = {mo: n1b[mo] + form("s")[mo] for mo in n1b}
            slots.append((f + ":lex", [
                ("C1", [Row(f + ".ss", form("ss"), z, "lt")]),
                ("C2", [Row(f + ".ss", form("ss"), z, "eq"),
                        Row(f + ".ts", form("ts"), z, "lt"),
                        Row(f + ".n1b", n1b, z, "le")]),
                ("C3", [Row(f + ".ss", form("ss"), z, "eq"),
                        Row(f + ".ts", form("ts"), z, "eq"),
                        Row(f + ".s", form("s"), z, "lt")]),
                ("C4", [Row(f + ".ss", form("ss"), z, "eq"),
                        Row(f + ".ts", form("ts"), z, "eq"),
                        Row(f + ".s", form("s"), z, "eq"),
                        Row(f + ".tt", form("tt"), z, "lt")]),
                ("C5", [Row(f + ".ss", form("ss"), z, "eq"),
                        Row(f + ".ts", form("ts"), z, "eq"),
                        Row(f + ".s", form("s"), z, "eq"),
                        Row(f + ".tt", form("tt"), z, "eq"),
                        Row(f + ".t", form("t"), z, "lt")]),
                ("C6", [Row(f + ".ss", form("ss"), z, "eq"),
                        Row(f + ".ts", form("ts"), z, "eq"),
                        Row(f + ".s", form("s"), z, "eq"),
                        Row(f + ".tt", form("tt"), z, "eq"),
                        Row(f + ".t", form("t"), z, "eq"),
                        Row(f + ".c0", form("one"), -B, "lt")]),
            ]))
        else:
            slots.append((f + ":lex", [
                ("D1", [Row(f + ".ss", form("ss"), z, "lt")]),
                ("D2", [Row(f + ".ss", form("ss"), z, "eq"),
                        Row(f + ".s", form("s"), z, "lt")]),
                ("D3", [Row(f + ".ss", form("ss"), z, "eq"),
                        Row(f + ".s", form("s"), z, "eq"),
                        Row(f + ".c0", form("one"), -B, "lt")]),
            ]))
    return slots


def solve_primal(rows, eps_cap=1000.0):
    """Float primal at a feasible leaf: maximize eps subject to
    lt rows <= -eps, le rows <= 0, eq rows == 0 (consts included).
    SEARCH ONLY -- the candidate is diagnostic (support classes);
    no life validity is ever claimed from it. Returns
    (eps, {mono: value}) or None."""
    monos = sorted({m for r in rows for m in r.coeffs},
                   key=lambda mo: str(mo))
    nm = len(monos)
    mix = {mo: j for j, mo in enumerate(monos)}
    ineq = [r for r in rows if r.kind != "eq"]
    eq = [r for r in rows if r.kind == "eq"]
    ncols = 2 * nm + 1 + len(ineq) + 1       # q+, q-, eps, slacks, cap
    A, b = [], []

    def rowvec(r, si):
        v = [0.0] * ncols
        for mo, p in r.coeffs.items():
            f = _pf(p)
            v[mix[mo]] = f
            v[nm + mix[mo]] = -f
        if r.kind == "lt":
            v[2 * nm] = 1.0
        if si is not None:
            v[2 * nm + 1 + si] = 1.0
        return v

    for i, r in enumerate(ineq):
        A.append(rowvec(r, i))
        b.append(-_pf(r.const))
    for r in eq:
        A.append(rowvec(r, None))
        b.append(-_pf(r.const))
    cap = [0.0] * ncols
    cap[2 * nm] = 1.0
    cap[-1] = 1.0
    A.append(cap)
    b.append(eps_cap)
    for i in range(len(A)):                  # standard form: b >= 0
        if b[i] < 0:
            A[i] = [-v for v in A[i]]
            b[i] = -b[i]
    cv = [0.0] * ncols
    cv[2 * nm] = 1.0
    res = _simplex(A, b, cv)
    if res is None:
        return None
    _eps, x = res
    q = {}
    for mo, j in mix.items():
        v = x[j] - x[nm + j]
        if abs(v) > 1e-7:
            q[mo] = v
    return x[2 * nm], q


def run_tree(base, slots, primal_at_leaves=True):
    """DFS of the product tree; DEATH exact, feasible leaves carry a
    float candidate (diagnostic). Returns (tree, stats, feasible)."""
    stats = {"dead": 0, "feasible": 0, "undecided": 0, "lp": 0}
    feas = []

    def dfs(rows, new_rows, depth, path):
        cert = trivial_dead(rows, new_rows)
        if cert is None:
            stats["lp"] += 1
            verdict = probe(rows)
            if verdict[0] == "dead":
                cert = exact_cert(rows, verdict[1], verdict[2],
                                  verdict[3])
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
            node = {"status": "FEASIBLE", "depth": depth,
                    "eps_float": None, "q_float": None}
            if primal_at_leaves:
                pr = solve_primal(rows)
                if pr is not None:
                    node["eps_float"], node["q_float"] = pr
            feas.append((path, node))
            return node
        slot_name, choices = slots[depth]
        kids = {}
        for label, bundle in choices:
            kids[label] = dfs(rows + bundle, bundle, depth + 1,
                              path + [(slot_name, label)])
        return {"status": "SPLIT", "slot": slot_name,
                "children": kids}

    tree = dfs(base, base, 0, [])
    return tree, stats, feas


def signed_decide(K, sign, unguarded=True, guarded=True, gkind="ap"):
    """Build sub-families, tables, slots; run the branch tree."""
    sfams = build_sfams(K, sign)
    pure, ext = signed_monomials(K, unguarded, guarded)
    monos_all = list(pure) + list(ext)
    tables = subfam_tables(sfams, monos_all, gkind)
    slots = subfam_slots(sfams, tables, monos_all, K)
    base = global_rows(monos_all)
    tree, stats, feas = run_tree(base, slots)
    verdict = ("LIFE-CANDIDATE" if stats["feasible"] else
               "UNDECIDED" if stats["undecided"] else "DEATH")
    return {"verdict": verdict, "tree": tree, "stats": stats,
            "feasible": feas, "slots": slots, "base": base,
            "sfams": sfams, "gkind": gkind}


def life_support(state, tol=1e-7):
    """Column support of the best feasible leaf's float candidate,
    split into pure / unguarded-chain / guarded classes."""
    with_q = [(p, n) for p, n in state["feasible"]
              if n["q_float"] is not None]
    if not with_q:
        return None
    path, node = max(with_q, key=lambda pn: pn[1]["eps_float"])
    cls = {"pure": [], "chain": [], "guarded": []}
    for mo, v in node["q_float"].items():
        if abs(v) <= tol:
            continue
        if mo[0] in ("clin", "cquad", "cprod"):
            cls["chain"].append(mo)
        elif mo[0] in ("glin2", "gprod"):
            cls["guarded"].append(mo)
        else:
            cls["pure"].append(mo)
    return {"leaf_path": path, "eps_float": node["eps_float"],
            "classes": cls}


def reverify_signed(tree, slots, base):
    """Independent pass over a signed tree: rebuild each DEAD leaf's
    row set from its path labels alone and re-check the certificate
    exactly; FEASIBLE leaves pass through (they are LP objects, not
    verdicts)."""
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
        elif st != "FEASIBLE":
            raise AssertionError("unexpected leaf in reverify: " + st)

    walk(tree, [])
    return n[0]


# ---------------------------------------------------------------
# leg A: the c = -1 cycles and the ring exhibits
# ---------------------------------------------------------------

CYCLES_N1 = ([1], [5, 7, 10], [17, 25, 37, 55, 82, 41, 61, 91, 136,
                               68, 34])


def verify_cycles():
    """The three c=-1 cycles close under T and carry the tuples
    (r, E, v_0, rho) = (1,1,1,1), (2,3,5,5), (7,11,17,2363) via the
    cycle identity (2^E - 3^r) v_0 = c rho; every non-1 cycle value
    is proven never-INTO-1 by revisit detection."""
    out = []
    for cyc in CYCLES_N1:
        per = len(cyc)
        r = sum(1 for x in cyc if x % 2)
        for i, x in enumerate(cyc):
            require(
                t_step(x, -1) == cyc[(i + 1) % per],
                (
                    'verify_cycles: t_step(x, -1) == cyc[(i + 1) % per] fails',
                    (cyc, i),
                ),
            )
        v0 = min(x for x in cyc if x % 2)
        rho = -((1 << per) - 3 ** r) * v0    # c = -1 cycle identity
        require(rho > 0, ('verify_cycles: rho > 0 fails', (cyc, rho)))
        for x in cyc:
            # first-hit convention: cell_of(1) = (0, 0) (the trivial
            # zero-step chain; atoms 0, guards off); every OTHER
            # cycle value is proven never-INTO-1 by revisit detection
            if x == 1:
                require(
                    cell_of(x, -1) == (0, 0),
                    'verify_cycles: cell_of(x, -1) == (0, 0) fails',
                )
            else:
                require(
                    cell_of(x, -1) is None,
                    (
                        'verify_cycles: cell_of(x, -1) is None fails',
                        (x, "cycle INTO-1?!"),
                    ),
                )
        out.append({"v0": v0, "r": r, "E": per, "rho": rho})
    require(
        [(c["r"], c["E"], c["v0"], c["rho"]) for c in out] == [
            (1, 1, 1, 1), (2, 3, 5, 5), (7, 11, 17, 2363)],
        'verify_cycles: [(c["r"], c["E"], c["v0"], c["rho"]) for c in out] == '
        '[(1, 1, 1, 1), (2, 3, 5, 5), (7, 11, 17, 2363)] fails',
    )
    return out


def cycle_ring_exhibit(K, monos_all, gkind="ap"):
    """The K-window ring around each c=-1 cycle: P rows (one K-window
    per cyclic start), each demanding Delta R <= -delta; their SUM
    telescopes to 0 for EVERY column -- checked SYNTACTICALLY by
    index bookkeeping (each cycle point's monomial value appears
    exactly once with +1 and once with -1) -- so weight-1-each is an
    exact Motzkin refutation (value 0, strict support) of full
    validity at n0 = 1, with every cycle row in the dual support.
    Chain atoms and guards are 0 on cycle values (never-INTO-1);
    the exhibit covers the signed columns too."""
    reports = []
    for cyc in CYCLES_N1:
        per = len(cyc)
        for mo in monos_all:
            acc = [0] * per                  # formal coefficient
            for i in range(per):
                acc[(i + K) % per] += 1      # + M(x_{i+K})
                acc[i] -= 1                  # - M(x_i)
            require(
                all(a == 0 for a in acc),
                (
                    'cycle_ring_exhibit: all(a == 0 for a in acc) fails',
                    (cyc, mo),
                ),
            )
        # concrete zero-check for the integer-valued columns (the
        # value 1 carries the trivial (0, 0) cell: atoms 0, guard off)
        for x in cyc:
            require(
                cell_of(x, -1) in (None, (0, 0)),
                'cycle_ring_exhibit: cell_of(x, -1) in (None, (0, 0)) fails',
            )
            require(
                guard_of(x, -1, gkind) == 0,
                'cycle_ring_exhibit: guard_of(x, -1, gkind) == 0 fails',
            )
        reports.append({
            "cycle_v0": min(x for x in cyc if x % 2), "period": per,
            "verdict": "INFEASIBLE"})
    return reports


# ---------------------------------------------------------------
# leg B: sub-family grid verification (per-member orbit runs)
# ---------------------------------------------------------------


def _window_vals(x0, K, sign):
    xs = [x0]
    for _ in range(K):
        xs.append(t_step(xs[-1], sign))
    return xs


def verify_subfam(sf, cap=10 ** 7):
    """Every committed claim of the sub-family checked per grid
    member by direct computation: the member's window, every window
    atom's endpoint value (exact nu2 / enclosed aL), the chain cell
    data via the actual orbit (cell_of), the generator identities
    (chain_stats), the guard values (BOTH kinds), and every declared
    Aff form evaluated at the exact (t, s): integer-valued forms
    EXACTLY, aL-involving forms by certified interval containment
    with the explicit eta budget. Returns the check count."""
    K, sign = sf.K, sf.sign
    lo3, hi3 = l3_enc(96)
    if sf.kind == "2p":
        grid = [(sf.t_min, 0), (sf.t_min, 1), (sf.t_min, 2),
                (sf.t_min + 1, 0), (sf.t_min + 1, 1),
                (sf.t_min + 2, 0), (sf.t_min + 4, 0)]
    else:
        js = [sf.j_min + k * sf.j_step for k in (0, 1, 2, 5)]
        js.append(sf.j_min + ((87 - sf.j_min) // sf.j_step)
                  * sf.j_step)               # a ~2^180-scale member
        grid = [(None, j) for j in js]
    n = 0
    for t, j in grid:
        x0 = sf.member(t, j)
        s = sf.s_of(t, j)
        tv = t if sf.kind == "2p" else 0
        xs = _window_vals(x0, K, sign)
        require(
            1 not in xs[:-1],
            (
                'verify_subfam: 1 not in xs[:-1] fails',
                (sf.name, "window crosses 1"),
            ),
        )
        for end, x in ((0, xs[0]), (1, xs[-1])):
            # chain data from the actual orbit
            cell = cell_of(x, sign, cap)
            require(
                cell is not None,
                ('verify_subfam: cell is not None fails', (sf.name, t, j, end)),
            )
            r_got, e_got = cell
            ar_p, ae_p = sf.chain_end(end)
            for aff, got in ((ar_p, r_got), (ae_p, e_got)):
                pred = aff.eval_exact(tv, s)
                require(
                    len(pred.c) <= 1,
                    (
                        'verify_subfam: len(pred.c) <= 1 fails',
                        (sf.name, "L3 in chain form"),
                    ),
                )
                require(
                    (pred.c[0] if pred.c else 0) == got,
                    (
                        'verify_subfam: (pred.c[0] if pred.c else 0) == got '
                        'fails',
                        (sf.name, t, j, end, "chain", got),
                    ),
                )
                n += 1
            # generator identities at the odd part of x
            y = x
            while y % 2 == 0:
                y //= 2
            if y > 1:
                chain_stats(y, sign, cap)
                n += 1
            # guards, both kinds
            for gk in ("ap", "apu"):
                got_g = guard_of(x, sign, gk, cap)
                require(
                    got_g == sf.guard_end(gk, end),
                    (
                        'verify_subfam: got_g == sf.guard_end(gk, end) fails',
                        (sf.name, t, j, end, gk, got_g),
                    ),
                )
                n += 1
            # window atoms
            for name, (c, a) in atoms_U(K):
                v = c * x + a
                require(
                    v != 0,
                    (
                        'verify_subfam: v != 0 fails',
                        (sf.name, "vanishing read"),
                    ),
                )
                pred = sf.atom_end(name, end).eval_exact(tv, s)
                require(
                    len(pred.c) <= 1,
                    (
                        'verify_subfam: len(pred.c) <= 1 fails',
                        (sf.name, name, "L3 in nu2"),
                    ),
                )
                require(
                    (pred.c[0] if pred.c else 0) == nu2(v),
                    (
                        'verify_subfam: (pred.c[0] if pred.c else 0) == '
                        'nu2(v) fails',
                        (sf.name, t, j, end, name, nu2(v)),
                    ),
                )
                n += 1
            # aL by certified containment: |realized - predicted|
            # within the eta budget (parent eta + the S-substitution
            # eta' <= 2^(1-s); generous union bound 2^(4-s) + 2^-20)
            llo, lhi = log2_enc(x, 96)
            piv = sf.atom_end("aL", end).eval_exact(tv, s)
            plo, phi = piv.eval_interval(lo3, hi3)
            tol = (Fraction(2) ** (4 - min(s, 200))
                   + Fraction(1, 1 << 20))
            require(
                llo - tol <= phi and plo <= lhi + tol,
                (
                    'verify_subfam: llo - tol <= phi and plo <= lhi + tol '
                    'fails',
                    (sf.name, t, j, end, "aL containment"),
                ),
            )
            n += 1
        # the coboundary lemma, machine-checked on this window:
        # Delta a_r = -(odd steps), Delta a_E = -K exactly
        c0 = cell_of(xs[0], sign, cap)
        cK = cell_of(xs[-1], sign, cap)
        o = sum(x % 2 for x in xs[:-1])
        require(
            cK[0] - c0[0] == -o and cK[1] - c0[1] == -K,
            (
                'verify_subfam: cK[0] - c0[0] == -o and cK[1] - c0[1] == -K '
                'fails',
                (sf.name, t, j, "coboundary"),
            ),
        )
        n += 1
    return n


# ---------------------------------------------------------------
# leg D: the canonical exact exhibit and the violation hunt
# ---------------------------------------------------------------


def hand_exhibit(K, sign):
    """R = a_L + a_E: EXACT responses over every committed sub-family
    are constants; the sup sits on CLIMB_IN1 at K(L3-1) - K, i.e.
    margin eps = K exactly above the Farkas bar -- the coboundary
    pseudo-life. Every entry decided by certified sign enclosures."""
    sfams = build_sfams(K, sign)
    B = bar(K)
    worst = None
    for sf in sfams:
        r_al = response6(sf, ("lin", "aL"))
        r_ae = response6(sf, ("clin", "aE"))
        tot = {k: r_al[k] + r_ae[k] for k in KEYS6}
        for k in KEYS6:
            if k != "one":
                require(
                    tot[k].is_zero(),
                    (
                        'hand_exhibit: tot[k].is_zero() fails',
                        (sf.name, k, "non-constant"),
                    ),
                )
        gap = tot["one"] - B                 # want < 0 (bar-beating)
        require(
            sign_pol(gap) < 0,
            (
                'hand_exhibit: sign_pol(gap) < 0 fails',
                (sf.name, "fails to beat the bar"),
            ),
        )
        if worst is None or sign_pol(tot["one"] - worst) > 0:
            worst = tot["one"]
    eps = B - worst                          # exact margin above bar
    require(sign_pol(eps) > 0, 'hand_exhibit: sign_pol(eps) > 0 fails')
    return {"sup_response": worst, "margin_eps": eps}


def delta_R_certified(x0, K, sign, cap=10 ** 6):
    """Certified interval for Delta(a_L + a_E) on the window from x0;
    chain atoms computed by running the orbit. None = window exempt
    (the window crosses 1, leaves the positive integers, or an
    endpoint is not INTO-1 -- the first-hit inventory of the
    coboundary lemma, enforced by the hunt)."""
    xs = _window_vals(x0, K, sign)
    if xs[-1] <= 0 or 1 in xs[:-1]:
        return None
    ends = []
    for x in (xs[0], xs[-1]):
        cell = cell_of(x, sign, cap)
        if cell is None:
            return None
        ends.append(ival_log2(x) + IVal(cell[1]))
    return ends[1] - ends[0]


def hunt_signed(K, sign, sfams, n_random, seed=20260723):
    """Refutation hunt for the exhibit on concrete windows. A
    refuting window at c=+1 would BE a non-INTO-1 orbit witness --
    hunt-clean is the expected (and Collatz-equivalent) outcome,
    stated loudly. Returns verdict + counts."""
    rng = random.Random(seed)
    B = bar(K)
    lo3, hi3 = l3_enc(96)
    blo, bhi = B.eval_interval(lo3, hi3)
    starts = []
    for sf in sfams:
        if sf.kind == "2p":
            for t in (sf.t_min, sf.t_min + 2):
                for j in (0, 1):
                    starts.append(sf.member(t, j))
        else:
            for j in (sf.j_min, sf.j_min + sf.j_step,
                      sf.j_min + 5 * sf.j_step):
                starts.append(sf.member(None, j))
    for _ in range(n_random):
        starts.append(rng.getrandbits(rng.choice((16, 24, 40, 64))) | 1)
    tested = undecided = 0
    for x0 in starts:
        r = delta_R_certified(x0, K, sign)
        if r is None:
            continue
        tested += 1
        if r.lo >= bhi:
            return {"verdict": "REFUTED", "witness_x0": str(x0),
                    "tested": tested}
        if r.hi >= blo:
            undecided += 1
    return {"verdict": "HUNT-CLEAN" if undecided == 0
            else "HUNT-UNDECIDED", "tested": tested,
            "undecided": undecided}


# ---------------------------------------------------------------
# the legs battery
# ---------------------------------------------------------------

# recorded verdict-table counts of the source decision (provenance
# pins): dead / feasible leaves per (sign, columns), identical at
# K = 2 and K = 4 and invariant under the apu ablation envelope
SIGNED_RECORDED = {(1, "full"): (321, 360),
                   (1, "guarded_only"): (321, 360),
                   (-1, "full"): (141, 180),
                   (-1, "guarded_only"): (121, 120)}

# recorded dead-leaf counts of the source twin plain-catalog
# decisions (c = -1, m = 0)
TWIN_RECORDED = {2: 494, 4: 710}


def leg_A(Ks):
    print("--- leg A: c=-1 cycles + ring exhibits ---")
    try:
        cyc = verify_cycles()
        check("A1 the three c=-1 cycles: tuples "
              "(1,1,1,1)/(2,3,5,5)/(7,11,17,2363)", True,
              f"{len(cyc)} cycles")
    except (AssertionError, ValueError) as exc:
        check("A1 the three c=-1 cycles", False, repr(exc))
        return
    nring = 0
    for K in Ks:
        pure, ext = signed_monomials(K)
        try:
            reps = cycle_ring_exhibit(K, list(pure) + list(ext))
            nring += sum(1 for rep in reps
                         if rep["verdict"] == "INFEASIBLE")
        except (AssertionError, ValueError) as exc:
            check(f"A2 ring exhibits K{K}", False, repr(exc))
            return
    check(f"A2 cycle-ring Motzkin refutation: {nring}/{3 * len(Ks)} "
          "INFEASIBLE", nring == 3 * len(Ks),
          "full-validity at n0=1 refuted with cycle rows in the dual")


def leg_B(Ks, signs):
    print("--- leg B: sub-family grid verification ---")
    for K in Ks:
        for sg in signs:
            import time
            t0 = time.time()
            total = 0
            ok = True
            try:
                for sf in build_sfams(K, sg):
                    total += verify_subfam(sf)
            except (AssertionError, ValueError) as exc:
                ok = False
                print("    FAILED:", repr(exc))
            check(f"B sub-family verification K{K} c{sg:+d}: "
                  f"{total} member checks", ok and total > 0,
                  f"{round(time.time() - t0, 1)}s")


def leg_C(Ks, signs):
    print("--- leg C: signed decisions "
          "(K x sign x columns x guard) ---")
    for K in Ks:
        for sg in signs:
            per_tag = {}
            for (ung, gu, gk, tag) in (
                    (True, True, "ap", "full"),
                    (False, True, "ap", "guarded_only"),
                    (True, True, "apu", "full_ablation"),
                    (False, True, "apu", "guarded_only_ablation")):
                st = signed_decide(K, sg, unguarded=ung, guarded=gu,
                                   gkind=gk)
                ls = life_support(st)
                cols = "full" if ung else "guarded_only"
                rec_dead, rec_feas = SIGNED_RECORDED[(sg, cols)]
                s = st["stats"]
                key = f"K{K}_c{sg:+d}_{tag}"
                check(f"C1 {key}: LIFE-CANDIDATE, counts",
                      st["verdict"] == "LIFE-CANDIDATE"
                      and s["undecided"] == 0
                      and (s["dead"], s["feasible"])
                      == (rec_dead, rec_feas),
                      f"dead={s['dead']} feas={s['feasible']} "
                      f"(recorded {rec_dead}/{rec_feas})")
                cls = ls["classes"] if ls else None
                if ung:
                    ok_supp = cls is not None and cls["chain"]
                    want = "chain columns carry the life"
                else:
                    # 'guard carries nothing' made structural (BOTH
                    # signs): the decision with pure columns ONLY has
                    # the same tree counts -- the guard block is
                    # decision-inert; the life is the pure block's
                    # committed-row artifact (resolved by plain-row
                    # re-adjunction: leg E at c = -1, the plain-
                    # catalog grid verdict at c = +1). The float
                    # vertex's class mix is NOT asserted -- it varies
                    # with the pivot path (the decision of record read
                    # gap x a_L support at c = +1 off its vertex; the
                    # structural test subsumes that reading).
                    stp = signed_decide(K, sg, unguarded=False,
                                        guarded=False, gkind=gk)
                    sp = stp["stats"]
                    lsp = life_support(stp)
                    ok_supp = ((sp["dead"], sp["feasible"])
                               == (s["dead"], s["feasible"])
                               and lsp is not None
                               and lsp["classes"]["pure"])
                    want = ("guard block decision-inert; pure-only "
                            "life (the committed-row artifact "
                            "resolved by plain-row re-adjunction)")
                check(f"C2 {key}: support classes", ok_supp, want)
                nver = reverify_signed(st["tree"], st["slots"],
                                       st["base"])
                check(f"C3 {key}: {nver} exact death certificates "
                      "re-verified independently", nver == s["dead"])
                per_tag[tag] = (st["verdict"], s["dead"],
                                s["feasible"], ls is not None)
            # the ablation gate (b): life must VANISH under the
            # sign-blind envelope apu -- it does NOT (same verdicts,
            # same counts, life still present), so the life is
            # sign-blind and REJECTED as pseudo-life. Vertex support
            # classes are excluded from the invariance tuple: the LP
            # vertex is not unique and its class mix varies with the
            # pivot path.
            check(f"C4 K{K}_c{sg:+d}: ablation invariance "
                  "(sign-blind life, REJECTED per gate (b))",
                  per_tag["full"] == per_tag["full_ablation"]
                  and per_tag["guarded_only"]
                  == per_tag["guarded_only_ablation"])


def leg_D(Ks, quick):
    print("--- leg D: the canonical exhibit + hunts ---")
    for K in Ks:
        for sg in (1, -1):
            try:
                h = hand_exhibit(K, sg)
                eps_ok = h["margin_eps"] == pc(K)
                sup_ok = h["sup_response"] == Pol((-2 * K, K))
                check(f"D1 exhibit K{K} c{sg:+d}: R = aL + aE margin "
                      f"exactly {K} above the bar", eps_ok and sup_ok,
                      f"sup = {K}*L3 - {2 * K}")
            except (AssertionError, ValueError) as exc:
                check(f"D1 exhibit K{K} c{sg:+d}", False, repr(exc))
        # identical exact margins at both signs = the sign-blindness
        # proof for the coboundary class (checked above per sign)
        sfams_p = build_sfams(K, 1)
        sfams_n = build_sfams(K, -1)
        n_rand = (100 if quick else 800) if K == 2 else (
            50 if quick else 400)
        for sg, sfams in ((1, sfams_p), (-1, sfams_n)):
            hr = hunt_signed(K, sg, sfams, n_rand)
            check(f"D2 hunt K{K} c{sg:+d}: {hr['verdict']} "
                  f"({hr['tested']} tested)",
                  hr["verdict"] == "HUNT-CLEAN",
                  "a refuting window would BE a non-INTO-1 orbit")


def leg_E(Ks):
    print("--- leg E: twin plain-catalog decisions (c=-1, m=0) ---")
    for K in Ks:
        fams = catalog(K, 0, -1)
        monos = monomials(K, 0)
        tables = {f.name: family_table(f, monos) for f in fams}
        tree, stats, slots, base = decide(fams, tables, monos, K)
        check(f"E1 twin K{K}_m0 c=-1: DEATH",
              stats["feasible"] == 0 and stats["undecided"] == 0,
              f"dead={stats['dead']}")
        check(f"E2 twin K{K}_m0 c=-1: dead-leaf count pin",
              stats["dead"] == TWIN_RECORDED[K],
              f"{stats['dead']} vs recorded {TWIN_RECORDED[K]}")
        nver = reverify(tree, slots, base)
        check(f"E3 twin K{K}_m0 c=-1: {nver} exact certificates "
              "re-verified independently", nver == stats["dead"])


def main():
    import time
    quick = "--quick" in sys.argv[1:]
    Ks = (2,) if quick else (2, 4)
    t0 = time.time()
    leg_A(Ks)
    leg_B(Ks, (1, -1))
    leg_C(Ks, (1, -1))
    leg_D(Ks, quick=quick)
    leg_E(Ks)
    npass = sum(1 for _, ok in CHECKS if ok)
    print(f"\n{npass}/{len(CHECKS)} checks pass "
          f"({time.time() - t0:.1f} s, "
          f"{'quick' if quick else 'full'} mode)")
    if npass != len(CHECKS):
        sys.exit(1)
    print("exit 0 = green: the signed block is gate-rejected as "
          "recorded" + (" (quick subset, K = 2, reduced coverage)" if quick else
                        " (full battery, K in {2,4})"))


if __name__ == "__main__":
    main()
