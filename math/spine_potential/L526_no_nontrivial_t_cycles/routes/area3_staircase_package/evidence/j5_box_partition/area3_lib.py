#!/usr/bin/env python3
"""Angle 02: area-3 staircase library. Exact integer arithmetic only.

Partitions of metric area 3 against the necklace of s_j (absolute seam
coordinates s in {1..q}, seam q = wrap; V(s,c,g) = E_s - [c<0]*g, E_q := p):
  P1: three distinct seams, unit defects (g=1), signs in {+-1}^3
  P2: one unit seam + one magnitude-2 seam (g=2), distinct, signs +-1 each
  P3: one magnitude-3 seam (g=3), sign +-1
Collapse (D'-system), derived from L372 (4) + L576 Lemma C1 mechanics:
  D | rho(w')  <=>  D | C,
  C = (-1)^j * 3 * 2^{P-2} + D' * SUM_r c_r (2^{g_r}-1) 2^{V_r} 3^{q-s_r}
D''-system (W2S): base monomial (-1)^{j-1} * S_{a_j} * 2^{p'+p''-2} * 3^{q''+1}.
"""

# ---- continued fraction / standard words for log2 3 ----
CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55]  # a_0..a_14

def build_levels(maxj):
    """standard words s_j, cells (q_j, p_j), conductors D_j."""
    s = {0: [1], 1: [2]}
    for j in range(2, maxj + 1):
        s[j] = s[j - 1] * CF[j] + s[j - 2]
    lv = {}
    for j in range(0, maxj + 1):
        w = s[j]
        q, p = len(w), sum(w)
        lv[j] = dict(j=j, w=w, q=q, p=p, D=2 ** p - 3 ** q)
    return lv

def heights(w):
    E = [0]
    for e in w:
        E.append(E[-1] + e)
    return E

def rho_int(w):
    E = heights(w)
    k = len(w)
    return sum(3 ** (k - 1 - m) * 2 ** E[m] for m in range(k))

# ---- direct ground truth: defects on a rotation, rho in Z[1/2] ----
def direct_verdict(base, j_levels, jj, rot_i, defects):
    """defects: list of (m, d) with 1 <= m <= q-1 interior position of the
    rotation r_i(s_j), d = signed height change (+-1, +-2, +-3).
    Returns True iff D | rho(w') in Z[1/2]."""
    lv = j_levels[jj]
    w = lv["w"]
    q, p, D = lv["q"], lv["p"], lv["D"]
    r = w[rot_i:] + w[:rot_i]
    E = heights(r)
    for (m, d) in defects:
        E[m] += d
    shift = max(0, -min(E))
    num = sum(3 ** (q - 1 - t) * 2 ** (E[t] + shift) for t in range(q))
    return num % abs(D) == 0

# ---- absolute-coordinate collapse ----
class Collapse:
    def __init__(self, levels, j, system="Dp"):
        lv = levels[j]
        self.j, self.q, self.p, self.D = j, lv["q"], lv["p"], lv["D"]
        self.Dabs = abs(self.D)
        self.E = heights(lv["w"])          # E[0..q], E[q] = p
        lvm1, lvm2 = levels[j - 1], levels[j - 2]
        self.Dp, self.Dpp = lvm1["D"], lvm2["D"]
        self.pp, self.qq = lvm1["p"], lvm1["q"]
        self.ppp, self.qqq = lvm2["p"], lvm2["q"]
        self.system = system
        a = CF[j]
        if system == "Dp":
            self.base_coef = (-1) ** j          # * 2^{P-2} * 3^1
            self.base_alpha = self.p + self.pp - 2
            self.base_beta = 1
            self.mult = self.Dp                 # defect multiplier (signed)
        else:  # D'' system via W2S
            S_a = sum(3 ** ((a - 1 - t) * self.qq) * 2 ** (t * self.pp)
                      for t in range(a))
            self.base_coef = (-1) ** (j - 1) * S_a
            self.base_alpha = self.pp + self.ppp - 2
            self.base_beta = self.qqq + 1
            self.mult = self.Dpp
        # modular tables
        self.inv2 = pow(2, -1, self.Dabs)
        self.pow2 = [pow(2, x, self.Dabs) for x in range(2 * self.p + 4)]
        self.pow3 = [pow(3, y, self.Dabs) for y in range(2 * self.q + 4)]
        self.base_res = (self.base_coef % self.Dabs) * \
            self.pow2[self.base_alpha] % self.Dabs * \
            self.pow3[self.base_beta] % self.Dabs

    def V(self, s, c, g):
        Es = self.E[s] if s < self.q else self.p
        return Es if c > 0 else Es - g

    def mono_res(self, s, c, g):
        """residue of D'(or D'') * c * (2^g - 1) * 2^{V} * 3^{q-s} mod |D|."""
        V = self.V(s, c, g)
        t = (c * (2 ** g - 1) * self.mult) % self.Dabs
        t = t * (self.pow2[V] if V >= 0 else pow(self.inv2, -V, self.Dabs)) \
            % self.Dabs
        t = t * self.pow3[self.q - s] % self.Dabs
        return t

    def verdict(self, defects):
        """defects: list of (s, c, g) absolute; True iff D | rho(w')."""
        t = self.base_res
        for (s, c, g) in defects:
            t += self.mono_res(s, c, g)
        return t % self.Dabs == 0

    # ---- exact staircase certificate machinery ----
    def monomials(self, defects):
        """[(coef_signed, alpha, beta)] base first, defects sorted by V asc."""
        out = [(self.base_coef, self.base_alpha, self.base_beta)]
        ds = sorted(defects, key=lambda t: (self.V(*t), t[0]))
        for (s, c, g) in ds:
            out.append((c * (2 ** g - 1) * self.mult,
                        self.V(s, c, g), self.q - s))
        return out

    def shift_certificate(self, defects, factor=None):
        """Try the n+1 monotone staircase shifts; return
        (fired_shift_index or None, details_of_first_fired)."""
        mono = self.monomials(defects)
        n = len(mono) - 1
        if factor is None:
            factor = 2 * (n + 1)
        results = []
        for nshift in range(n + 1):        # shift the nshift lowest-V defects
            u = [0] + [1] * nshift + [0] * (n - nshift)
            alphas = [a + uk * self.p for ((_, a, _), uk) in zip(mono, u)]
            betas = [b - uk * self.q for ((_, _, b), uk) in zip(mono, u)]
            lam, mu = min(alphas), min(betas)
            es = [a - lam for a in alphas]
            fs = [b - mu for b in betas]
            sizes = [abs(cf) * 2 ** e * 3 ** f
                     for ((cf, _, _), e, f) in zip(mono, es, fs)]
            fire = all(factor * sz <= self.Dabs for sz in sizes)
            results.append((fire, u, es, fs, sizes))
        return mono, results

def witness_class(Cp):
    """least small modulus certifying C' != 0; 'ZERO' if C' == 0;
    'SIZE' if nonzero but no small modulus certifies."""
    if Cp == 0:
        return "ZERO"
    for m in (2, 3, 4, 8, 9, 16, 27, 32, 81, 5, 7, 13):
        if Cp % m != 0:
            return f"mod{m}"
    return "SIZE"

def exact_Cprime(mono, u, p, q):
    alphas = [a + uk * p for ((_, a, _), uk) in zip(mono, u)]
    betas = [b - uk * q for ((_, _, b), uk) in zip(mono, u)]
    lam, mu = min(alphas), min(betas)
    return sum(cf * 2 ** (a - lam) * 3 ** (b - mu)
               for ((cf, _, _), a, b) in zip(mono, alphas, betas))

# ---- partition config generators (absolute coordinates) ----
def gen_P1(q):
    for s1 in range(1, q - 1):
        for s2 in range(s1 + 1, q):
            for s3 in range(s2 + 1, q + 1):
                for c1 in (1, -1):
                    for c2 in (1, -1):
                        for c3 in (1, -1):
                            yield ((s1, c1, 1), (s2, c2, 1), (s3, c3, 1))

def gen_P2(q):
    for su in range(1, q + 1):
        for sm in range(1, q + 1):
            if sm == su:
                continue
            for cu in (1, -1):
                for cm in (1, -1):
                    yield ((su, cu, 1), (sm, cm, 2))

def gen_P3(q):
    for s in range(1, q + 1):
        for c in (1, -1):
            yield ((s, c, 3),)
