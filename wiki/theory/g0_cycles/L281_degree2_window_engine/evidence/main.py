"""Machine evidence for L281 (degree-2 window engine).

Two independent implementations are run against each other:

- the SYMBOLIC engine (Lemma T): the family stepper state chain
  (o, sh, B, D), pinned/deep nu2 reads, gamma pins, a_L value forms,
  and degree <= 2 monomial responses as polynomials in
  span{t^2, tS, t, S, 1} with coefficients in Q[L3], L3 = log2 3;
- a DIRECT checker: raw big-int windows (the map, nu2, mod, and
  certified dyadic log2 enclosures re-implemented without the
  stepper's state algebra).

Checks (see _proof.md, "Machine check"):
  C1  Lemma T on grids: exact closed-form equality at every window
      state, parity word, every pinned read (value + validity
      margin), every deep read, gamma pins, eta ratio <= 1/2 --
      both signs, w up to ~2^180 (full).
  C2  Quotient battery: the four excluded products vanish on
      realized members and their symbolic responses are
      syntactically zero over every family (56 checks per template
      at K = 2, 72 at K in {4, 8}).
  C3  Lemma R: S^2 cancellation (asserted inside the engine);
      realized vs symbolic responses -- exact integer equality for
      log-free monomials, certified-enclosure containment with the
      propagated eta bound for a_L-involving monomials; hand-derived
      degree-1 expectations for CLIMB / DESC / JUMP_X1.
  C4  Lemma G at (K, m) = (2, 2): partition-of-unity / absorption
      identities on realized members; the gameability witness
      q0 = a_L + sum_h (-2/5) gamma_h a_L (literal alpha = 1,
      response exactly 3/5 of the a_L response per family, spurious
      bar-beat on CLIMB decided in Q[L3]); the gauge projection
      (idempotent, response-preserving, gauged alpha = 3/5 < 1
      rejected); m = 0 basis carries no gamma monomials.
  C5  Lemma D2-2: nine deep members (t in {10, 20, 40} x three),
      first t iterates odd (covariance), full orbits to 1, r >= t,
      residual identity rho = 2^(r+E) - 3^r x > 0, guarded-column
      vanishing at r_cap in {5, t-1}.

Deterministic; exact arithmetic throughout (ints, Fractions,
polynomials in L3; sign decisions on certified dyadic enclosures).
Runtime: default (full grid) ~7 s -- templates {2,4,8} x {0,2},
both signs, deep grids with w ~ 2^180; --quick ~1 s -- templates
(2,0), (2,2), reduced grid. Exit 0 iff every check passes.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from typing import Any

from tools import Checker, evidence_parser

# ---------------------------------------------------------------
# polynomials in L3 over Q
# ---------------------------------------------------------------


def _norm(cs: Any) -> Any:
    cs = [Fraction(c) for c in cs]
    while cs and cs[-1] == 0:
        cs.pop()
    return tuple(cs)


class Pol:
    """Polynomial in L3 with Fraction coefficients, low degree first."""

    __slots__ = ('c',)

    def __init__(self, cs: Any = ()) -> None:
        """Initialize the instance."""
        self.c = _norm(cs if isinstance(cs, (list, tuple)) else (cs,))

    def is_zero(self) -> Any:
        """Return whether is zero holds."""
        return not self.c

    def __eq__(self, o: object) -> bool:
        """Implement __eq__."""
        return self.c == o.c

    def __hash__(self) -> Any:
        """Implement __hash__."""
        return hash(self.c)

    def __add__(self, o: Any) -> Any:
        """Implement __add__."""
        a, b = self.c, o.c
        n = max(len(a), len(b))
        return Pol(
            [
                (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
                for i in range(n)
            ]
        )

    def __neg__(self) -> Any:
        """Implement __neg__."""
        return Pol([-x for x in self.c])

    def __sub__(self, o: Any) -> Any:
        """Implement __sub__."""
        return self + (-o)

    def __mul__(self, o: Any) -> Any:
        """Implement __mul__."""
        if not self.c or not o.c:
            return Pol()
        out = [Fraction(0)] * (len(self.c) + len(o.c) - 1)
        for i, x in enumerate(self.c):
            for j, y in enumerate(o.c):
                out[i + j] += x * y
        return Pol(out)

    def scale(self, q: Any) -> Any:
        """Compute scale."""
        return Pol([x * Fraction(q) for x in self.c])

    def const(self) -> Any:
        """Compute const."""
        return self.c[0] if self.c else Fraction(0)

    def eval_interval(self, lo: Any, hi: Any) -> Any:
        """Exact interval Horner bounds of self on [lo, hi], lo >= 0."""
        vlo = vhi = Fraction(0)
        for coef in reversed(self.c):
            cands = (vlo * lo, vlo * hi, vhi * lo, vhi * hi)
            vlo, vhi = min(cands) + coef, max(cands) + coef
        return vlo, vhi


PZERO = Pol()
L3 = Pol((0, 1))


def pc(q: Any) -> Any:
    """Compute pc."""
    return Pol((Fraction(q),))


# ---------------------------------------------------------------
# certified dyadic log2 enclosures (integer-only), sign decisions
# ---------------------------------------------------------------


def log2_enc(n: int, p: int) -> Any:
    """(lo, hi) with lo <= log2 n <= hi, by directed-rounding repeated squaring in fixed point; proved by integer comparisons only."""
    if not (n >= 1):
        raise AssertionError('check failed: n >= 1')
    if n == 1:
        return Fraction(0), Fraction(0)
    e = n.bit_length() - 1
    F = p + 16
    two = 2 << F

    def run(up: bool) -> Any:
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
    if not (lo <= hi):
        raise AssertionError('check failed: lo <= hi')
    return lo, hi


_L3E = {}


def l3_enc(p: int) -> Any:
    """Compute l3 enc."""
    if p not in _L3E:
        _L3E[p] = log2_enc(3, p)
    return _L3E[p]


def sign_pol(poly: Pol) -> int:
    """Sign of poly(L3): 0 for syntactic zero, else decided on an escalating enclosure ladder."""
    if poly.is_zero():
        return 0
    for p in (64, 128, 256, 512):
        lo, hi = l3_enc(p)
        vlo, vhi = poly.eval_interval(lo, hi)
        if vlo > 0:
            return 1
        if vhi < 0:
            return -1
    raise ArithmeticError(f'enclosure ladder exhausted: {poly.c}')


# ---------------------------------------------------------------
# atoms and the symbolic family stepper (Lemma T)
# ---------------------------------------------------------------


def nu2(n: int) -> int:
    """Compute nu2."""
    if not (n != 0):
        raise AssertionError('check failed: n != 0')
    return (n & -n).bit_length() - 1


def atoms_U(K: int) -> Any:
    """Compute atoms U."""
    return (
        ('x', (1, 0)),
        ('x1', (1, 1)),
        ('xm1', (1, -1)),
        ('xp3', (1, 3)),
        ('t3x1', (3, 1)),
        ('x2K', (1, 1 << K)),
    )


class St:
    """Define St."""

    __slots__ = ('B', 'D', 'o', 'sh')

    def __init__(self, o: Any, sh: Any, B: Any, D: Any) -> None:
        """Initialize the instance."""
        self.o, self.sh, self.B, self.D = o, sh, B, D


class Val:
    """Endpoint atom value cG*G + cS*S + c0, c0 in Q[L3]."""

    __slots__ = ('c0', 'cG', 'cS')

    def __init__(self, cG: Any, cS: Any, c0: Any) -> None:
        """Initialize the instance."""
        self.cG, self.cS, self.c0 = Fraction(cG), Fraction(cS), c0


class Fam:
    """A committed window family, symbolically stepped (Lemma T).

    x_0 = (2^(t+g_off) u + B0)/D0.  u_mode 'odd': u odd free
    (S = log2 u recessive, t recessive; deep reads legal).
    u_mode ('class', M, u*): pinned-class family, u = the progression
    variable v (floored at 8*3^K), t frozen at t_fixed; every read
    must be pinned.
    """

    def __init__(
        self,
        name: Any,
        K: Any,
        m: Any,
        g_off: Any,
        B0: Any,
        D0: Any,
        u_mode: Any,
        sign: Any = 1,
        t_fixed: Any = None,
    ) -> None:
        """Initialize the instance."""
        self.name, self.K, self.m, self.sign = name, K, m, sign
        self.g_off, self.B0, self.D0 = g_off, B0, D0
        self.u_mode, self.t_fixed = u_mode, t_fixed
        sts = [St(0, 0, B0, D0)]
        for _ in range(K):
            s = sts[-1]
            if s.B % 2:
                B2 = 3 * s.B + sign * s.D
                if not (B2 % 2 == 0):
                    raise AssertionError('check failed: B2 % 2 == 0')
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

    def d3(self, s: Any) -> Any:
        """Compute d3."""
        return {1: 0, 3: 1}[s.D]

    def atom_val(self, s: Any, c: Any, a: Any) -> Any:
        """Compute atom val."""
        v = c * s.B + a * s.D
        if v == 0:
            if not (self.u_mode == 'odd'):
                raise AssertionError((self.name, 'deep read in class'))
            return Val(1, 0, pc(-s.sh))
        return Val(0, 0, pc(nu2(v)))

    def aL_val(self, s: Any) -> Any:
        """Compute aL val."""
        return Val(1, 1, pc(-s.sh) + Pol((0, s.o - self.d3(s))))

    def gamma_class(self, s: Any) -> Any:
        """Compute gamma class."""
        if self.m == 0:
            return 0
        mod = 1 << self.m
        return (s.B * pow(s.D, -1, mod)) % mod

    def u_of(self, t: Any, w: Any) -> Any:
        """Compute u of."""
        if self.u_mode == 'odd':
            if self.D0 == 3:
                r = (-self.B0 * pow(1 << (t + self.g_off), -1, 3)) % 3
                return 6 * w + {0: 3, 1: 1, 2: 5}[r]
            return 2 * w + 1
        return w + (3**self.K << 3)

    def member(self, t: Any, w: Any) -> Any:
        """Compute member."""
        tt = t if self.u_mode == 'odd' else self.t_fixed
        num = (1 << (tt + self.g_off)) * self.u_of(t, w) + self.B0
        if not (num % self.D0 == 0 and num > 0):
            raise AssertionError('check failed: num % self.D0 == 0 and num > 0')
        return num // self.D0


def catalog(K: Any, m: Any, sign: Any = 1) -> Any:
    """The pre-registered family basis (_proof.md)."""
    s = sign
    fams = [
        Fam('CLIMB', K, m, 0, -s, 1, 'odd', s),
        Fam('DESC', K, m, 0, 0, 1, 'odd', s),
        Fam('JUMP_X1', K, m, K, -s * (1 << K), 1, 'odd', s),
        Fam('JUMP_X', K, m, K, -s * (1 << (K - 1)), 3, 'odd', s),
        Fam('EVEN3X1K', K, m, K + 1, -s * (1 << K), 3, 'odd', s),
        Fam('JUMP_2K', K, m, 2 * K, -(1 << (2 * K)), 1, 'odd', s),
        Fam('DEEP_XM1', K, m, 0, s, 1, 'odd', s),
        Fam('DEEP_XP3', K, m, 0, -3 * s, 1, 'odd', s),
        Fam('DEEP_3X1', K, m, 0, -s, 3, 'odd', s),
        Fam('CRASH_2K', K, m, 0, -(1 << K), 1, 'odd', s),
    ]
    M = 2 * K + m + 12
    for t0 in sorted({1, 2, 3, K} & set(range(1, K + 1))):
        picked = 0
        for ustar in (1, 3, 5, 7, 9, 11, 13, 15):
            B = (1 << t0) * ustar - s
            fam = Fam(
                f'CRASH_X1_t{t0}_u{ustar}',
                K,
                m,
                0,
                B,
                1,
                ('class', M, ustar),
                s,
                t_fixed=M + t0,
            )
            if all(
                c * st.B + a * st.D != 0
                for st in fam.states
                for _n, (c, a) in atoms_U(K)
            ):
                fams.append(fam)
                picked += 1
                if picked == 2:
                    break
        if not (picked == 2):
            raise AssertionError((K, m, t0))
    return fams


# ---------------------------------------------------------------
# monomial basis and symbolic responses (Lemma R)
# ---------------------------------------------------------------


def monomials(K: Any, m: Any) -> Any:
    """Compute monomials."""
    names = ['aL'] + [n for n, _ in atoms_U(K)]
    zero_pairs = {('x', 'x1'), ('x', 'xm1'), ('x', 'xp3'), ('x', 't3x1')}
    mono = [('lin', n) for n in names]
    for i, a in enumerate(names):
        for b in names[i:]:
            if (a, b) in zero_pairs or (b, a) in zero_pairs:
                continue
            mono.append(('quad', a, b))
    if m > 0:
        for h in range(1 << m):
            mono.append(('glin', h))
            for n in names:
                mono.append(('gcross', h, n))
    return mono


def zero_monomials() -> Any:
    """Compute zero monomials."""
    return [('quad', 'x', u) for u in ('x1', 'xm1', 'xp3', 't3x1')]


GSKEYS = ('GG', 'GS', 'SS', 'G', 'S', 'one')


def _val_of(fam: Any, s: Any, name: Any) -> Any:
    if name == 'aL':
        return fam.aL_val(s)
    for n, (c, a) in atoms_U(fam.K):
        if n == name:
            return fam.atom_val(s, c, a)
    raise KeyError(name)


def _lin_gs(v: Any) -> Any:
    return {
        'GG': PZERO,
        'GS': PZERO,
        'SS': PZERO,
        'G': pc(v.cG),
        'S': pc(v.cS),
        'one': v.c0,
    }


def _prod_gs(v1: Any, v2: Any) -> Any:
    return {
        'GG': pc(v1.cG * v2.cG),
        'GS': pc(v1.cG * v2.cS + v1.cS * v2.cG),
        'SS': pc(v1.cS * v2.cS),
        'G': v2.c0.scale(v1.cG) + v1.c0.scale(v2.cG),
        'S': v2.c0.scale(v1.cS) + v1.c0.scale(v2.cS),
        'one': v1.c0 * v2.c0,
    }


def _endpoint(fam: Any, s: Any, mono: Any) -> Any:
    kind = mono[0]
    if kind == 'lin':
        return _lin_gs(_val_of(fam, s, mono[1]))
    if kind == 'quad':
        return _prod_gs(_val_of(fam, s, mono[1]), _val_of(fam, s, mono[2]))
    if kind == 'glin':
        e = dict.fromkeys(GSKEYS, PZERO)
        e['one'] = pc(1 if fam.gamma_class(s) == mono[1] else 0)
        return e
    if kind == 'gcross':
        if fam.gamma_class(s) == mono[1]:
            return _lin_gs(_val_of(fam, s, mono[2]))
        return dict.fromkeys(GSKEYS, PZERO)
    raise KeyError(kind)


def response(fam: Any, mono: Any) -> Any:
    """Delta(mono) over the window as {tt,tS,t,S,one} -> Pol, after G = t + g_off (odd mode) or G = t_fixed + g_off (class mode).

    S^2 must cancel exactly.
    """
    e0 = _endpoint(fam, fam.states[0], mono)
    eK = _endpoint(fam, fam.states[-1], mono)
    d = {k: eK[k] - e0[k] for k in GSKEYS}
    if not (d['SS'].is_zero()):
        raise AssertionError((fam.name, mono, 'S^2 fails to cancel'))
    if fam.u_mode == 'odd':
        g = fam.g_off
        return {
            'tt': d['GG'],
            'tS': d['GS'],
            't': d['G'] + d['GG'].scale(2 * g),
            'S': d['S'] + d['GS'].scale(g),
            'one': d['one'] + d['G'].scale(g) + d['GG'].scale(g * g),
        }
    gf = fam.t_fixed + fam.g_off
    return {
        'tt': PZERO,
        'tS': PZERO,
        't': PZERO,
        'S': d['S'] + d['GS'].scale(gf),
        'one': d['one'] + d['G'].scale(gf) + d['GG'].scale(gf * gf),
    }


RKEYS = ('tt', 'tS', 't', 'S', 'one')


def resp_eq(r1: Any, r2: Any) -> Any:
    """Compute resp eq."""
    return all(r1[k] == r2[k] for k in RKEYS)


def resp_zero(r: Any) -> Any:
    """Compute resp zero."""
    return all(r[k].is_zero() for k in RKEYS)


# ---------------------------------------------------------------
# the independent direct checker
# ---------------------------------------------------------------


def t_step(x: Any, sign: Any) -> Any:
    """Compute t step."""
    return (3 * x + sign) // 2 if x % 2 else x // 2


def window(x0: Any, K: Any, sign: Any) -> Any:
    """Compute window."""
    xs = [x0]
    for _ in range(K):
        xs.append(t_step(xs[-1], sign))
    return xs


class IVal:
    """Exact interval [lo, hi] over Fractions."""

    __slots__ = ('hi', 'lo')

    def __init__(self, lo: Any, hi: Any = None) -> None:
        """Initialize the instance."""
        self.lo = Fraction(lo)
        self.hi = Fraction(lo if hi is None else hi)
        if not (self.lo <= self.hi):
            raise AssertionError('check failed: self.lo <= self.hi')

    def __add__(self, o: Any) -> Any:
        """Implement __add__."""
        return IVal(self.lo + o.lo, self.hi + o.hi)

    def __sub__(self, o: Any) -> Any:
        """Implement __sub__."""
        return IVal(self.lo - o.hi, self.hi - o.lo)

    def __mul__(self, o: Any) -> Any:
        """Implement __mul__."""
        c = (self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi)
        return IVal(min(c), max(c))

    def width(self) -> Any:
        """Compute width."""
        return self.hi - self.lo


LOGP = 96


def ival_log2(n: Any) -> Any:
    """Compute ival log2."""
    lo, hi = log2_enc(n, LOGP)
    return IVal(lo, hi)


def direct_atoms(x: Any, K: Any, m: Any) -> Any:
    """Compute direct atoms."""
    out = {}
    for name, (c, a) in atoms_U(K):
        v = c * x + a
        if not (v != 0):
            raise AssertionError('check failed: v != 0')
        out[name] = IVal(nu2(v))
    out['aL'] = ival_log2(x)
    out['_h'] = x % (1 << m) if m > 0 else 0
    return out


def mono_ival(vals: Any, mono: Any) -> Any:
    """Compute mono ival."""
    kind = mono[0]
    if kind == 'lin':
        return vals[mono[1]]
    if kind == 'quad':
        return vals[mono[1]] * vals[mono[2]]
    if kind == 'glin':
        return IVal(1 if vals['_h'] == mono[1] else 0)
    if kind == 'gcross':
        return vals[mono[2]] if vals['_h'] == mono[1] else IVal(0)
    raise KeyError(kind)


def eval_resp_ival(resp: Any, t: Any, S: Any) -> Any:
    """Compute eval resp ival."""
    llo, lhi = l3_enc(LOGP)
    out = IVal(0)
    tv = IVal(t)
    for key, mult in (
        ('tt', tv * tv),
        ('tS', tv * S),
        ('t', tv),
        ('S', S),
        ('one', IVal(1)),
    ):
        vlo, vhi = resp[key].eval_interval(llo, lhi)
        out = out + IVal(vlo, vhi) * mult
    return out


def corr_bound(fam: Any, t: Any, u: Any) -> Any:
    """Bound on |realized - symbolic| for any degree <= 2 monomial: per-endpoint a_L model error |eta| <= 2|B|/(3^o 2^g u) (ratio <= 1/2 asserted); a product of two values bounded by VB has error <= 2*VB*etamax + etamax^2; the response subtracts two."""
    etamax = Fraction(0)
    VB = Fraction(0)
    G = (fam.t_fixed if fam.u_mode != 'odd' else t) + fam.g_off
    for s in fam.states:
        g = G - s.sh
        den = 3**s.o * (1 << g) * u
        ratio = Fraction(abs(s.B), den)
        if not (ratio <= Fraction(1, 2)):
            raise AssertionError((fam.name, 'eta ratio'))
        etamax = max(etamax, 2 * ratio)
        VB = max(VB, Fraction(g + 2 * s.o + u.bit_length() + 4))
    return 2 * (2 * VB * etamax + etamax * etamax)


# ---------------------------------------------------------------
# C1 + C2 + C3 grids
# ---------------------------------------------------------------

W64 = 0xDEADBEEFCAFEBABF  # odd, deterministic
W180 = 3**113  # odd, ~2^179


def check_c1_family(fam: Any, dts: Any, ws: Any) -> Any:
    """Lemma T on the grid: closed form, word, reads, gamma, eta."""
    n = 0
    for dt in dts:
        t = (fam.t_min if fam.u_mode == 'odd' else 0) + dt
        G = (t if fam.u_mode == 'odd' else fam.t_fixed) + fam.g_off
        for w in ws:
            x0 = fam.member(t, w)
            u = fam.u_of(t, w)
            xs = window(x0, fam.K, fam.sign)
            if not (tuple(x % 2 for x in xs[:-1]) == fam.word):
                raise AssertionError(fam.name)
            for i, s in enumerate(fam.states):
                x = xs[i]
                g = G - s.sh
                if not (x * s.D == 3**s.o * (1 << g) * u + s.B):
                    raise AssertionError((fam.name, t, w, i, 'closed form'))
                if not (2 * abs(s.B) <= 3**s.o * (1 << g) * u):
                    raise AssertionError((fam.name, i, 'eta ratio'))
                for _nm, (c, a) in atoms_U(fam.K):
                    v = c * s.B + a * s.D
                    got = nu2(c * x + a)
                    if v == 0:
                        if not (fam.u_mode == 'odd' and got == g):
                            raise AssertionError((fam.name, i, _nm, 'deep read'))
                    else:
                        if not (nu2(v) < g and got == nu2(v)):
                            raise AssertionError((fam.name, i, _nm, 'pinned read'))
                    n += 1
                if fam.m > 0:
                    if not (x % (1 << fam.m) == fam.gamma_class(s)):
                        raise AssertionError((fam.name, i, 'gamma pin'))
                n += 3
    return n


def check_c2_template(fams: Any, K: Any) -> Any:
    """Quotient battery: symbolic responses of the excluded products vanish over every family; realized products vanish on members."""
    n = 0
    for fam in fams:
        for zm in zero_monomials():
            if not (resp_zero(response(fam, zm))):
                raise AssertionError((fam.name, zm))
            n += 1
        x0 = fam.member(fam.t_min if fam.u_mode == 'odd' else 0, 1)
        for x in window(x0, fam.K, fam.sign):
            for u in ('x1', 'xm1', 'xp3', 't3x1'):
                c, a = dict(atoms_U(fam.K))[u]
                if not (nu2(x) * nu2(c * x + a) == 0):
                    raise AssertionError((fam.name, u))
    expected = 4 * len(fams)
    if not (expected == (56 if K == 2 else 72)):
        raise AssertionError((K, expected))
    return n, expected


def check_c3_family(fam: Any, monos: Any, dts: Any, ws: Any) -> Any:
    """Lemma R: realized vs symbolic responses on the grid."""
    n = 0
    resps = {mo: response(fam, mo) for mo in monos}
    for dt in dts:
        t = (fam.t_min if fam.u_mode == 'odd' else 0) + dt
        for w in ws:
            x0 = fam.member(t, w)
            u = fam.u_of(t, w)
            xs = window(x0, fam.K, fam.sign)
            v0 = direct_atoms(xs[0], fam.K, fam.m)
            vK = direct_atoms(xs[-1], fam.K, fam.m)
            S = ival_log2(u)
            cb = corr_bound(fam, t, u)
            teval = t if fam.u_mode == 'odd' else 0
            for mo in monos:
                sym = resps[mo]
                realized = mono_ival(vK, mo) - mono_ival(v0, mo)
                has_aL = ('aL' in mo) or (mo[0] == 'gcross' and mo[2] == 'aL')
                if not has_aL:
                    if not (sym['tS'].is_zero() and sym['S'].is_zero()):
                        raise AssertionError((fam.name, mo))
                    for k in ('tt', 't', 'one'):
                        if not (len(sym[k].c) <= 1):
                            raise AssertionError((fam.name, mo, k))
                    pred = (
                        sym['tt'].const() * teval * teval
                        + sym['t'].const() * teval
                        + sym['one'].const()
                    )
                    if not (realized.width() == 0 and realized.lo == pred):
                        raise AssertionError((fam.name, mo, t, w))
                else:
                    sv = eval_resp_ival(sym, teval, S)
                    gap = max(abs(realized.lo - sv.hi), abs(realized.hi - sv.lo))
                    tol = cb + realized.width() + sv.width()
                    if not (gap <= tol):
                        raise AssertionError(
                            (fam.name, mo, t, w, float(gap), float(tol))
                        )
                n += 1
    return n


def check_c3_hand(K: Any, m: Any) -> Any:
    """Hand-derived degree-1 expectations (sign +1): the engine must reproduce these coordinate-for-coordinate."""
    fams = {f.name: f for f in catalog(K, m, 1)}
    Kf = Fraction(K)
    Z = dict.fromkeys(RKEYS, PZERO)

    def R(**kw: Any) -> Any:
        r = dict(Z)
        for k, v in kw.items():
            r['one' if k == 'one' else k] = v
        return r

    expect = {
        'CLIMB': {
            'aL': R(one=Pol((-Kf, Kf))),
            'x': Z,
            'x1': R(one=pc(-K)),
            'xm1': Z,
            'xp3': Z,
            't3x1': Z,
            'x2K': Z,
        },
        'DESC': {
            'aL': R(one=pc(-K)),
            'x': R(one=pc(-K)),
            'x1': Z,
            'xm1': Z,
            'xp3': Z,
            't3x1': Z,
            'x2K': Z,
        },
        'JUMP_X1': {
            'aL': R(one=pc(-K)),
            'x': R(one=pc(-K)),
            'x1': R(t=pc(1)),
            'xm1': R(one=pc(1)),
            'xp3': R(one=pc(1)),
            't3x1': R(one=pc(1)),
            'x2K': R(t=pc(-1), one=pc(-K)),
        },
    }
    n = 0
    for fname, tbl in expect.items():
        fam = fams[fname]
        for aname, want in tbl.items():
            got = response(fam, ('lin', aname))
            if not (resp_eq(got, want)):
                raise AssertionError((fname, aname))
            n += 1
    return n


# ---------------------------------------------------------------
# C4: Lemma G at (K, m) = (2, 2)
# ---------------------------------------------------------------


def cert_response(fam: Any, q: Any) -> Any:
    """Response of a certificate {mono: Fraction} over a family."""
    out = dict.fromkeys(RKEYS, PZERO)
    for mo, coef in q.items():
        r = response(fam, mo)
        for k in RKEYS:
            out[k] = out[k] + r[k].scale(coef)
    return out


def gauge_fix(q: Any, m: Any, names: Any) -> Any:
    """Shift gamma-cross class means into the linear block; class means of the plain indicators drop into an (response-invisible) additive constant.

    Returns the gauge representative.
    """
    H = 1 << m
    out = dict(q)
    for nm in names:
        mean = sum(out.get(('gcross', h, nm), Fraction(0)) for h in range(H)) / H
        out[('lin', nm)] = out.get(('lin', nm), Fraction(0)) + mean
        for h in range(H):
            key = ('gcross', h, nm)
            out[key] = out.get(key, Fraction(0)) - mean
    gm = sum(out.get(('glin', h), Fraction(0)) for h in range(H)) / H
    for h in range(H):
        key = ('glin', h)
        out[key] = out.get(key, Fraction(0)) - gm
    return {k: v for k, v in out.items() if v != 0}


def check_c4() -> Any:
    """Check c4."""
    K, m = 2, 2
    fams = catalog(K, m, 1)
    n = 0
    # partition of unity / absorption on realized members
    for fam in fams:
        x0 = fam.member(fam.t_min if fam.u_mode == 'odd' else 0, 3)
        for x in window(x0, K, fam.sign):
            hs = [1 if x % (1 << m) == h else 0 for h in range(1 << m)]
            if not (sum(hs) == 1):
                raise AssertionError('check failed: sum(hs) == 1')
            for _nm, (c, a) in atoms_U(K):
                val = nu2(c * x + a)
                if not (sum(h * val for h in hs) == val):
                    raise AssertionError(
                        'check failed: sum(h * val for h in hs) == val'
                    )
            n += 1
    # the gameability witness q0 = aL + sum_h (-2/5) gamma_h aL
    q0 = {('lin', 'aL'): Fraction(1)}
    for h in range(1 << m):
        q0[('gcross', h, 'aL')] = Fraction(-2, 5)
    if not (q0[('lin', 'aL')] >= 1):  # literal normalization passes
        raise AssertionError('check failed: q0[("lin", "aL")] >= 1')
    scale = Fraction(3, 5)
    for fam in fams:
        got = cert_response(fam, q0)
        aL = response(fam, ('lin', 'aL'))
        if not (all(got[k] == aL[k].scale(scale) for k in RKEYS)):
            raise AssertionError(fam.name)
        n += 1
    # spurious bar-beat on CLIMB: (3/5) K (L3-1) < K (L3-1) = B
    climb = next(f for f in fams if f.name == 'CLIMB')
    r = cert_response(climb, q0)
    bar = Pol((-Fraction(K), Fraction(K)))  # K*(L3-1)
    if not (resp_eq(r, {**dict.fromkeys(RKEYS, PZERO), 'one': bar.scale(scale)})):
        raise AssertionError(
            'check failed: resp_eq(r, {**{k: PZERO for k in RKEYS}, "one": bar.scale(scale)})'
        )
    if not (sign_pol(r['one'] - bar) == -1):  # beats the bar
        raise AssertionError('check failed: sign_pol(r["one"] - bar) == -1')
    if not (sign_pol(bar) == 1):  # bar positive (L3>1)
        raise AssertionError('check failed: sign_pol(bar) == 1')
    n += 3
    # gauge projection: idempotent, response-preserving, verdict flip
    names = ['aL'] + [nm for nm, _ in atoms_U(K)]
    g = gauge_fix(q0, m, names)
    if not (gauge_fix(g, m, names) == g):  # idempotent
        raise AssertionError('check failed: gauge_fix(g, m, names) == g')
    for h in range(1 << m):
        if not (g.get(('gcross', h, 'aL'), Fraction(0)) == 0):
            raise AssertionError(
                'check failed: g.get(("gcross", h, "aL"), Fraction(0)) == 0'
            )
    if not (g[('lin', 'aL')] == scale):  # mean log-slope 3/5
        raise AssertionError('check failed: g[("lin", "aL")] == scale')
    if not (g[('lin', 'aL')] < 1):  # rejected when gauged
        raise AssertionError('check failed: g[("lin", "aL")] < 1')
    for fam in fams:
        if not (
            all(cert_response(fam, g)[k] == cert_response(fam, q0)[k] for k in RKEYS)
        ):  # same function
            raise AssertionError(fam.name)
        n += 1
    n += 4
    # m = 0: the gauge is empty
    if any(mo[0] in ('glin', 'gcross') for mo in monomials(K, 0)):
        raise AssertionError(
            'check failed: not any(mo[0] in ("glin", "gcross") for mo in monomials(K, 0))'
        )
    n += 1
    return n


# ---------------------------------------------------------------
# C5: Lemma D2-2 (guard inertness)
# ---------------------------------------------------------------


def orbit_to_1(x: Any) -> Any:
    """Compute orbit to 1."""
    r = E = 0
    steps = 0
    while x != 1:
        if x & 1:
            x = (3 * x + 1) >> 1
            r += 1
        else:
            x >>= 1
            E += 1
        steps += 1
        if not (steps <= 10**6):
            raise AssertionError('orbit cap')
    return r, E


def check_c5() -> Any:
    """Check c5."""
    n = 0
    for t in (10, 20, 40):
        for uu in (1, 3, 5):
            x = (uu << t) - 1
            if not (x & 1 and nu2(x + 1) == t):
                raise AssertionError('check failed: x & 1 and nu2(x + 1) == t')
            # covariance realized: the first t iterates are odd
            y = x
            for _ in range(t):
                if not (y & 1):
                    raise AssertionError((t, uu, 'covariance'))
                y = (3 * y + 1) >> 1
            r, E = orbit_to_1(x)
            if not (r >= t):
                raise AssertionError((t, uu, r))
            rho = (1 << (r + E)) - 3**r * x
            if not (rho > 0):
                raise AssertionError((t, uu, 'residual sign'))
            for r_cap in (5, t - 1):
                if not (r > r_cap):  # guarded column = 0
                    raise AssertionError('check failed: r > r_cap')
            n += 1
    return n


# ---------------------------------------------------------------
# driver
# ---------------------------------------------------------------


def main() -> Any:
    """Run the evidence verification suite."""
    parser = evidence_parser(__doc__.splitlines()[0])
    arguments = parser.parse_args()
    full = not arguments.quick
    checker = Checker()
    templates = (
        [(2, 0), (2, 2), (4, 0), (4, 2), (8, 0), (8, 2)] if full else [(2, 0), (2, 2)]
    )
    signs = (1, -1)
    dts = (0, 1, 7, 29) if full else (0, 7)
    ws = (0, 1, 5, W64, W180) if full else (0, 1, W64)
    total = 0

    for K, m in templates:
        for sign in signs:
            fams = catalog(K, m, sign)
            monos = monomials(K, m)
            c1 = sum(check_c1_family(f, dts, ws) for f in fams)
            c3 = sum(check_c3_family(f, monos, dts, ws) for f in fams)
            tag = f'K{K}_m{m}_c{"p" if sign > 0 else "n"}1'
            checker.check(
                f'C1/C3 {tag}: {len(fams)} families, '
                f'{c1} Lemma-T + {c3} response checks',
                c1 > 0 and c3 > 0,
            )
            total += c1 + c3
        fams1 = catalog(K, m, 1)
        c2, expected = check_c2_template(fams1, K)
        checker.check(
            f'C2 K{K}_m{m}: quotient battery, {c2} '
            f'zero-response checks (= {expected} per template)',
            c2 == expected,
        )
        c3h = check_c3_hand(K, m)
        checker.check(
            f'C3h K{K}_m{m}: hand-derived degree-1 rows, {c3h} response tables match',
            c3h > 0,
        )
        total += c2 + c3h

    c4 = check_c4()
    checker.check(
        f'C4 gauge lemma at (2,2): {c4} checks '
        f'(witness alpha_literal=1 beats bar; gauged '
        f'alpha=3/5 rejected)',
        c4 > 0,
    )
    c5 = check_c5()
    checker.check(
        f'C5 D2-2 guard inertness: {c5}/9 deep members '
        f'(r >= t, residual identity, guarded columns '
        f'vanish)',
        c5 == 9,
    )
    total += c4 + c5

    mode = 'full' if full else 'quick'
    pinned = 400293 if full else 25105
    checker.check(
        f'{mode}-mode engine check total matches pin ({pinned})', total == pinned
    )
    print(
        f'[L281] mode={mode}: {total} engine checks, '
        f'templates {templates}, w up to 2^{max(ws).bit_length()}'
    )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
