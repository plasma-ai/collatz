"""Local Gaussian-window positivity certificates.

Word = blocks (d_j, g_j): 1^{d_j} 0^{g_j}.  Bank series (L601 coordinates)
    f(x) = 1 + sum_{j>=1} 2^{G_{j-1}} (2^{g_{j-1}}-1) x^{S_j},
S_j = sum_{i<j} d_i, G_j = sum_{i<j} g_i.  For a realizer x0 of the
shortcut map T(x)=(px+1)/2 | x/2 (p=3), f(2/p) = -x0 in Z_2.

Local certificate at block r with half-width m, AP step c, gap g:
    a_k(x) = (-1)^k 2^{gk} x^{d_r k} [m;k]_{x^c},  A = sum a_k,
    B = sum_{n<=r} sum_k a_k c_{n-k} x^{S_{n-k}}.
Claimed: groups n in (r, r+m] vanish identically when runs
d_{r+u}=d_r+cu (1-m<=u<=m) and gaps g_i=g (r-m<=i<=r+m-1);
residual 2-adic order T = S_r + G_r + (m+1) d_r + g m exactly.
Then C = -p^L (x0 A(2/p) + B(2/p)) is an integer with v2(C) >= T,
and A(2/p), B(2/p) > 0 when delta = (1+2^g (2/p)^{d_r})^m - 1 < 1.
"""

from __future__ import annotations

import math

import mpmath as mp

mp.mp.dps = 60


# ---------------- polynomials as dict exp->int ----------------
def padd(a, b, s=1):
    r = dict(a)
    for e, c in b.items():
        v = r.get(e, 0) + s * c
        if v:
            r[e] = v
        else:
            r.pop(e, None)
    return r


def pmul(a, b):
    r = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            e = e1 + e2
            v = r.get(e, 0) + c1 * c2
            if v:
                r[e] = v
            else:
                r.pop(e, None)
    return r


_GB_CACHE = {}


def gauss_binom(m, k, c):
    """[m;k]_{q} with q = x^c as dict (cached rows)."""
    key = (m, c)
    if key not in _GB_CACHE:
        row = [{0: 1}]  # [0;0]
        for mm in range(1, m + 1):
            new = []
            for kk in range(mm + 1):
                left = row[kk - 1] if kk >= 1 else {}
                right = row[kk] if kk <= mm - 1 else {}
                right = {e + c * kk: v for e, v in right.items()}
                new.append(padd(left, right))
            row = new
        _GB_CACHE[key] = row
    return _GB_CACHE[key][k]


def _gauss_binom_slow(m, k, c):
    """[m;k]_{q} with q = x^c as dict."""
    # recurrence [m;k] = [m-1;k-1] + q^k [m-1;k]
    tab = {(0, 0): {0: 1}}
    for mm in range(1, m + 1):
        for kk in range(0, min(mm, k) + 1):
            left = tab.get((mm - 1, kk - 1), {}) if kk >= 1 else {}
            right = tab.get((mm - 1, kk), {}) if kk <= mm - 1 else {}
            right = {e + c * kk: v for e, v in right.items()}
            tab[(mm, kk)] = padd(left, right)
    return tab[(m, k)]


# ---------------- words ----------------
def word_blocks_from_orbit(x0, steps, p=3, sign=1):
    """Parity word of the shortcut map as blocks (d_j, g_j)."""
    bits = []
    x = x0
    for _ in range(steps):
        if x % 2:
            bits.append(1)
            x = (p * x + sign) // 2
        else:
            bits.append(0)
            x //= 2
    blocks = []
    i = 0
    n = len(bits)
    while i < n:
        d = 0
        while i < n and bits[i] == 1:
            d += 1
            i += 1
        g = 0
        while i < n and bits[i] == 0:
            g += 1
            i += 1
        if g == 0:  # truncated final run
            break
        blocks.append((d, g))
    return blocks


def series_terms(blocks):
    """Return list of (coeff, S_j, G_{j}) for j = 0..len(blocks)."""
    S = 0
    G = 0
    terms = [(1, 0)]
    Gs = [0]
    for j, (d, g) in enumerate(blocks):
        S += d
        coeff = (2**G) * (2**g - 1)
        G += g
        terms.append((coeff, S))
        Gs.append(G)
    return terms, Gs


def two_adic_value_mod(poly, P, p=3):
    """Value of poly at x=2/p in Z_2, modulo 2^P."""
    mod = 1 << P
    inv_p = pow(p, -1, mod)
    tot = 0
    for e, c in poly.items():
        if e >= P:
            continue
        tot = (tot + c * pow(2, e, mod) * pow(inv_p, e, mod)) % mod
    return tot


def v2(n):
    if n == 0:
        return math.inf
    return (n & -n).bit_length() - 1


def real_value(poly, p=3):
    x = mp.mpf(2) / p
    return mp.fsum(mp.mpf(c) * x**e for e, c in poly.items())


# ---------------- certificate ----------------
def window_ok(blocks, r, m, c):
    """Exact AP runs on u in [1-m, m] (c>=1) and constant gap on [r-m, r+m-1]."""
    if c < 1 or r - m < 0 or r + m >= len(blocks):
        return None
    dr = blocks[r][0]
    g = blocks[r][1]
    for u in range(1 - m, m + 1):
        if blocks[r + u][0] != dr + c * u:
            return None
    for i in range(r - m, r + m):
        if blocks[i][1] != g:
            return None
    return (dr, g)


def certificate(blocks, r, m, c, p=3, verify_identity=True, tail_blocks=None):
    """Build the local certificate; return dict of exact data."""
    wk = window_ok(blocks, r, m, c)
    if wk is None:
        return None
    dr, g = wk
    terms, Gs = series_terms(blocks)
    S = [s for (_, s) in terms]
    coef = [cf for (cf, _) in terms]
    a = []
    for k in range(m + 1):
        gb = gauss_binom(m, k, c)
        a.append({e + dr * k: ((-1) ** k) * (2 ** (g * k)) * v for e, v in gb.items()})
    A = {}
    for ak in a:
        A = padd(A, ak)
    # B = groups n <= r
    B = {}
    for n in range(0, r + 1):
        for k in range(0, min(m, n) + 1):
            j = n - k
            mono = {S[j]: coef[j]}
            B = padd(B, pmul(a[k], mono))
    L = max(max(A), max(B))
    T_claim = S[r] + Gs[r] + (m + 1) * dr + g * m
    out = dict(r=r, m=m, c=c, d_r=dr, g=g, S_r=S[r], G_r=Gs[r], L=L, T_claim=T_claim)
    # verify window groups vanish and residual order
    if verify_identity:
        J = len(terms)  # use all known terms
        # residual groups n > r up to J-1 (terms beyond known word omitted:
        # their orders exceed S_J + G_{J-1} which we require > T_claim)
        tail_floor = S[J - 1] + Gs[J - 1]
        res = {}
        zero_groups = True
        for n in range(r + 1, J + m):
            grp = {}
            for k in range(0, m + 1):
                j = n - k
                if 0 <= j < J:
                    grp = padd(grp, pmul(a[k], {S[j]: coef[j]}))
            if r < n <= r + m and grp:
                zero_groups = False
            res = padd(res, grp)
        # 2-adic order of residual value: min over monomials (exact via mod)
        P = T_claim + 200
        val = two_adic_value_mod(res, P, p)
        T_meas = v2(val) if val else math.inf
        out.update(
            zero_groups=zero_groups,
            T_measured=T_meas,
            tail_floor=tail_floor,
            T_reliable=(tail_floor > T_claim),
        )
    Ar = real_value(A, p)
    Br = real_value(B, p)
    delta = (1 + (2**g) * (mp.mpf(2) / p) ** dr) ** m - 1
    gain_bits = out['T_claim'] - L * math.log2(p)
    out.update(
        A_real=float(Ar), B_real=float(Br), delta=float(delta), gain_bits=gain_bits
    )
    # lower bound on any realizer x0: x0 >= (2^T/p^L - B)/A when A,B>0
    if Ar > 0 and Br > 0:
        lb = (mp.mpf(2) ** out['T_claim'] / mp.mpf(p) ** L - Br) / Ar
        out['x0_lower_bound_log2'] = float(mp.log(lb, 2)) if lb > 0 else None
    else:
        out['x0_lower_bound_log2'] = None
    return out, A, B


def C_value(A, B, x0, L, p=3):
    """C = -p^L (x0 A(2/p) + B(2/p)) as exact integer."""
    tot = 0
    for e, cf in A.items():
        tot += cf * x0 * (2**e) * (p ** (L - e))
    for e, cf in B.items():
        tot += cf * (2**e) * (p ** (L - e))
    return -tot
