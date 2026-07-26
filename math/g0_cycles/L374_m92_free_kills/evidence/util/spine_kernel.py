"""Certified integer machinery for the spine-cell kills and ladders.

Everything on a claim-bearing path is integer arithmetic with directed
rounding -- no floats, no remembered digits.  The module builds dyadic
sandwiches for the whole tower 1/(e^(m Lambda) - 1), m = 1..4 (the
hover thresholds T_j at m = j - 1 and the spine-cell Lemma-F floors at
m = j share one function), derives band edges and zero-run censuses
per cell, and provides the DIP/BUDGET kill engine whose per-candidate
scans are self-contained certificates.  The sandwich and engine
discipline is the corner-cell kernel of L369 with the cell
parameterized: the cell (j q', j p') enters only through
Lambda_j = j Lambda and its own floor.

Layout: certified logarithm bounds -> the T tower -> band edges ->
censuses -> kill engine -> small-cell positive control.
"""

# ------ the corner pair (the only external inputs)

#: odd steps of the corner cell: q', the m = 92 ladder stall
QP = 205632218873398596256
#: total halvings of the corner cell: p' = ceil(q' log2 3)
PP = 325919355854421968365

#: working precision of the log series (fractional bits)
B = 520
#: scale of the T sandwiches (fractional bits)
SB = 400
#: slack exponent of the zero-run keep test (absorbs (2/3)^K)
Q_SLACK = 90
#: scaled-inequality guard bits of the BUDGET certificate
Q_BITS = 100
#: depth cap of the kill engine (<< K - 172 at every spine cell)
CAP = 3000


# ------ certified logarithm bounds (integer atanh series)


def atanh_bounds(inv_q, bits):
    """Integer bounds L, H with L <= 2^bits atanh(1/inv_q) < H.

    Series atanh(z) = sum_{k>=0} z^(2k+1)/(2k+1) at z = 1/inv_q, each
    term floored (one-sided, < 1 ulp low per term), with the explicit
    geometric tail bracket tail < z^(2N+1) q^2 / ((2N+1)(q^2 - 1)).
    """
    q2 = inv_q * inv_q
    scaled = (1 << bits) // inv_q  # 2^bits z^(2k+1), floored per step
    total, terms, k = 0, 0, 0
    while scaled:
        total += scaled // (2 * k + 1)
        terms += 1
        k += 1
        scaled //= q2
    # one-sided error: each floored term is < 1 low, plus the tail
    tail = ((1 << bits) * q2) // (inv_q ** (2 * terms + 1)
                                  * (2 * terms + 1) * (q2 - 1)) + 1
    return total, total + terms + tail


def log_bounds(bits):
    """Certified integer bounds for ln 2 and ln 3 at scale 2^bits.

    ln 2 = 2 atanh(1/3) and ln 3 = ln 2 + 2 atanh(1/5) (both exact:
    (1 + z)/(1 - z) = 2 at z = 1/3 and 3/2 at z = 1/5).
    """
    a3_lo, a3_hi = atanh_bounds(3, bits)
    a5_lo, a5_hi = atanh_bounds(5, bits)
    ln2 = (2 * a3_lo, 2 * a3_hi)
    ln3 = (ln2[0] + 2 * a5_lo, ln2[1] + 2 * a5_hi)
    return ln2, ln3


def lambda_bounds():
    """Certified Lambda = p' ln 2 - q' ln 3 > 0 at scale 2^B.

    Lambda = eps ln 2 with eps = p' - q' log2 3; positivity is the
    corner near-miss 2^(p') > 3^(q').
    """
    (ln2_lo, ln2_hi), (ln3_lo, ln3_hi) = log_bounds(B)
    lam_lo = PP * ln2_lo - QP * ln3_hi
    lam_hi = PP * ln2_hi - QP * ln3_lo
    if not 0 < lam_lo <= lam_hi < 1 << (B - 1):
        raise ArithmeticError('Lambda not certified in (0, 1/2)')
    return lam_lo, lam_hi


# ------ the T tower


def t_tower(lam_lo, lam_hi, mult, haircut=False):
    """Certified dyadic sandwich for 1/(e^(mult Lambda) - 1) at scale 2^SB.

    With haircut=True the low side steps down to the Lemma-F floor
    T' = T (1 - (2/3)^K) of the cell (mult q', mult p') -- the
    (2/3)^K correction is absorbed by a 2^-999 haircut, certified by
    (2/3)^3 < 1/2 and (mult * QP) // 3 > 999.  Returns (lo, hi).
    """
    w_lo, w_hi = mult * lam_lo, mult * lam_hi
    if not 0 < w_lo <= w_hi < 1 << (B - 1):
        raise ArithmeticError('mult Lambda not certified in (0, 1/2)')
    # e^w - 1 = sum_{k=1..5} w^k/k! + R with 0 < R < w^6 for 0 < w < 1/2
    el_lo = sum(w_lo ** k // (fact << ((k - 1) * B))
                for k, fact in ((1, 1), (2, 2), (3, 6), (4, 24), (5, 120)))
    el_hi = sum(w_hi ** k // (fact << ((k - 1) * B)) + 1
                for k, fact in ((1, 1), (2, 2), (3, 6), (4, 24), (5, 120)))
    el_hi += w_hi ** 6 // (1 << (5 * B)) + 1
    t_hi = (1 << (SB + B)) // el_lo + 1
    t_lo = (1 << (SB + B)) // el_hi
    if haircut:
        if not ((2 ** 3) * 2 < 3 ** 3 and (mult * QP) // 3 > 999):
            raise ArithmeticError('(2/3)^K < 2^-999 not certified')
        t_lo = t_lo - (t_hi >> 999) - 1
    return t_lo, t_hi


# ------ band edges from a cell sandwich


def edge_bounds(t_lo, t_hi, r):
    """Dyadic bounds (lo, hi) at scale 2^SB for edge(r) = T (1 + (2/3)^r)."""
    lo = t_lo + (t_lo << r) // 3 ** r
    hi = t_hi + (t_hi << r) // 3 ** r + 1
    return lo, hi


def certified_edges(t_lo, t_hi, r_max, margin_bits):
    """Integer edges E_r = floor(edge(r)), r = 1..r_max, tie-audited.

    Certifies for every r that the edge's fractional part lies in
    (2^-margin_bits, 1 - 2^-margin_bits) -- no edge is within
    2^-margin_bits of an integer, so floor(edge(r)) is unambiguous
    and the band congruence never faces a tie.
    """
    edges = {}
    for r in range(1, r_max + 1):
        lo, hi = edge_bounds(t_lo, t_hi, r)
        if lo >> SB != hi >> SB:
            raise ArithmeticError(f'edge {r}: floor not separated')
        frac_lo, frac_hi = lo % (1 << SB), hi % (1 << SB)
        gap = 1 << (SB - margin_bits)
        if not (frac_lo > gap and frac_hi < (1 << SB) - gap):
            raise ArithmeticError(f'edge {r}: tie audit failed')
        edges[r] = lo >> SB
    return edges


# ------ censuses


def count_congruent(a, b, modulus, residue=-1):
    """#{x in (a, b] : x == residue (mod modulus)}."""
    if b <= a:
        return 0
    return (b - residue) // modulus - (a - residue) // modulus


def zrun_census(t_lo, floor_t, top, z_max=200):
    """Per-zero-run census of a cell's bottom slice (floor_t, top].

    For exact zero-run length z = v2(x + 1), a slice integer x can be
    a cycle minimum only if (2/3)^z <= eta (1 + 2^-Q_SLACK) with
    eta = (x - T')/T' -- the safe inequality form of the floor-adic
    pinch (the 2^-Q_SLACK slack dominates the true (2/3)^K
    correction).  Returns (total, minimum candidate or None).
    """
    q = 1 << Q_SLACK
    total, x_min = 0, None
    for z in range(1, z_max + 1):
        modulus, residue = 1 << (z + 1), (1 << z) - 1
        den = 3 ** z * (q + 1)
        num = t_lo * (den + (q << z))
        lo_x = -((-num) // (den << SB))  # ceil
        lo = max(lo_x - 1, floor_t)  # count over (lo, top]
        n = count_congruent(lo, top, modulus, residue)
        total += n
        if n:
            first = (lo - residue) // modulus * modulus + modulus + residue
            if x_min is None or first < x_min:
                x_min = first
    return total, x_min


def slice_candidates(t_lo, floor_t, top, z_max=200):
    """Yield the per-zero-run candidates of the slice, ascending per z."""
    q = 1 << Q_SLACK
    for z in range(1, z_max + 1):
        modulus, residue = 1 << (z + 1), (1 << z) - 1
        den = 3 ** z * (q + 1)
        num = t_lo * (den + (q << z))
        lo_x = -((-num) // (den << SB))
        lo = max(lo_x - 1, floor_t)
        x = (lo - residue) // modulus * modulus + modulus + residue
        while x <= top:
            yield x
            x += modulus


# ------ the kill engine


def kill(x, t_lo220, cap=CAP):
    """Certificate scan for candidate x: ('DIP'|'BUDGET', depth) or None.

    Walks the exact forward orbit of the odd map x -> (3x+1)/2^v2(3x+1)
    to depth cap, testing at each step n:

    DIP: x_n < x -- the orbit falls below x, so x is not the minimum
    of any cycle through x (n <= cap << K).

    BUDGET: with c_n the letter prefix sum, d_n = c_n - n, and
    P_n = sum_{j=1}^n 3^(n-j) (2^(c_j) - 2^j),

      (P_n 2^Q + (2^(d_n) - 1)(2^Q - 1) 2^(n+1)) T_LO220
          > 3^(n+1) 2^Q (x 2^220 - T_LO220),

    Q = Q_BITS, T_LO220 = floor(T' 2^220) at the candidate's cell:
    the truncated crossing-time budget already exceeds a certified
    upper bound on 3 eta, valid for n <= K - 172 since the tail
    factor 1 - (2/3)^(K-1-n) >= 1 - 2^-100 there.  Either certificate
    excludes x as the minimum of a cycle with the cell's K odd steps
    and A halvings.  Returns None if neither fires.
    """
    rhs_base = (x << 220) - t_lo220
    xi, c, p, pow3 = x, 0, 0, 3
    for n in range(1, cap + 1):
        v = (3 * xi + 1) & -(3 * xi + 1)  # 2^v2(3 xi + 1)
        xi = (3 * xi + 1) // v
        c += v.bit_length() - 1
        p = 3 * p + (1 << c) - (1 << n)
        pow3 *= 3  # 3^(n+1) at test time
        if xi < x:
            return 'DIP', n
        d = c - n
        lhs = ((p << Q_BITS)
               + (((1 << d) - 1) * ((1 << Q_BITS) - 1) << (n + 1)))
        if lhs * t_lo220 > pow3 * (rhs_base << Q_BITS):
            return 'BUDGET', n
    return None


# ------ small-cell positive control


def kill_small_cell(x, k_cell, t_num, t_den, cap):
    """The kill scan at a small cell with exact rational floor t_num/t_den.

    Same certificates as ``kill`` but with the floor exact (no
    sandwich) and the BUDGET tail factor omitted -- at a small cell
    the (2/3)^K term is not negligible, so the sound depth range is
    n <= k_cell - 1 and the certificate keeps the exact tail bound
    (2/3)^(K-1-n) via rationals.  Used for the positive control: the
    genuine cycle minimum must survive every legal depth.
    """
    from fractions import Fraction
    t_floor = Fraction(t_num, t_den)
    eta = (Fraction(x) - t_floor) / t_floor
    xi, c, p, pow3 = x, 0, 0, 3
    for n in range(1, cap + 1):
        v = (3 * xi + 1) & -(3 * xi + 1)
        xi = (3 * xi + 1) // v
        c += v.bit_length() - 1
        p = 3 * p + (1 << c) - (1 << n)
        pow3 *= 3  # 3^(n+1) at test time
        if xi < x:
            return 'DIP', n
        d = c - n
        tail = 1 - Fraction(2, 3) ** (k_cell - 1 - n) if n < k_cell else 0
        lower = (p + ((1 << d) - 1) * (1 << (n + 1)) * tail) / Fraction(pow3)
        if lower > eta:
            return 'BUDGET', n
    return None


# ------ the odd-map orbit (kill algebra and point kills)


def odd_step(x):
    """One odd step of the shortcut map: (x', v) with x' = (3x+1)/2^v."""
    t = 3 * x + 1
    v = (t & -t).bit_length() - 1
    return t >> v, v
