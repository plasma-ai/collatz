"""Certified integer machinery for the corner-cell bottom slice.

Everything on a claim-bearing path is integer arithmetic with directed
rounding -- no floats, no remembered digits.  The module
builds a dyadic sandwich for the cell floor from scratch (integer
atanh series with explicit tail brackets), derives the band edges and
the two candidate censuses from it, and provides the DIP/BUDGET kill
engine whose per-candidate scans are self-contained certificates.

Layout: certified logarithm bounds -> the T sandwich -> band edges ->
censuses (per-band and per-zero-run, independently) -> kill engine ->
small-cell positive control.
"""

# ------ the corner cell (the only external inputs)

#: odd steps of the corner cell: K = q_43, the m = 92 ladder stall
K = 205632218873398596256
#: total halvings of the corner cell: A = p_43 = ceil(K log2 3)
A = 325919355854421968365

#: working precision of the log series (fractional bits)
B = 520
#: scale of the T sandwich (fractional bits)
SB = 400
#: slack exponent of the keep test (absorbs the (2/3)^K correction)
Q_SLACK = 90
#: scaled-inequality guard bits of the BUDGET certificate
Q_BITS = 100
#: depth cap of the kill engine (<< K - 172, where the tail bound holds)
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


# ------ the T sandwich


def t_sandwich():
    """Certified dyadic sandwich T_LO/2^SB <= T' <= T <= T_HI/2^SB.

    T = 1/(e^Lambda - 1) with Lambda = A ln 2 - K ln 3 > 0, and the
    exclusion floor T' = (3^K - 2^K)/(2^A - 3^K) = T (1 - (2/3)^K).
    Returns (T_LO, T_HI, lam_lo, lam_hi) with the Lambda bounds at
    scale 2^B.  The (2/3)^K correction is absorbed on the low side by
    a 2^-999 haircut, certified by (2/3)^3 < 1/2 and K // 3 > 999.
    """
    (ln2_lo, ln2_hi), (ln3_lo, ln3_hi) = log_bounds(B)
    lam_lo = A * ln2_lo - K * ln3_hi
    lam_hi = A * ln2_hi - K * ln3_lo
    if not 0 < lam_lo <= lam_hi < 1 << (B - 1):
        raise ArithmeticError('Lambda not certified in (0, 1/2)')
    # e^Lambda - 1 = sum_{k=1..5} Lambda^k/k! + R with 0 < R < Lambda^6
    # for 0 < Lambda < 1/2 (R < Lambda^6/720 (1-Lambda)^-1 < Lambda^6)
    el_lo = sum(lam_lo ** k // (fact << ((k - 1) * B))
                for k, fact in ((1, 1), (2, 2), (3, 6), (4, 24), (5, 120)))
    el_hi = sum(lam_hi ** k // (fact << ((k - 1) * B)) + 1
                for k, fact in ((1, 1), (2, 2), (3, 6), (4, 24), (5, 120)))
    el_hi += lam_hi ** 6 // (1 << (5 * B)) + 1
    # T = 1/(e^Lambda - 1), outward-rounded to the SB grid
    t_hi = (1 << (SB + B)) // el_lo + 1
    t_an_lo = (1 << (SB + B)) // el_hi  # analytic T, low side
    # step down to T' = T (1 - (2/3)^K): (2/3)^K < 2^-999 certified
    if not ((2 ** 3) * 2 < 3 ** 3 and K // 3 > 999):
        raise ArithmeticError('(2/3)^K < 2^-999 not certified')
    t_lo = t_an_lo - (t_hi >> 999) - 1
    return t_lo, t_hi, lam_lo, lam_hi


# ------ band edges from the sandwich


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


def band_census(edges, floor_t, top, r_max):
    """Per-band first-order census and whole-slice odd accounting.

    Band r is (E_{r+1}, E_r], truncated to the slice (floor_t, top];
    its candidates are the integers == -1 mod 2^(r+1).  Returns
    (total candidates, total odd integers over all truncated bands)
    -- the second must equal the odd count of the whole slice, which
    is the accounting identity: every odd integer of the slice lands
    in exactly one band, as a candidate or as a congruence-excluded
    non-candidate.
    """
    candidates = odd_total = 0
    for r in range(1, r_max):
        hi = min(edges[r], top)
        lo = max(edges[r + 1], floor_t)
        candidates += count_congruent(lo, hi, 1 << (r + 1))
        odd_total += count_congruent(lo, hi, 2)
    # top band above edge(1) is empty for every slice height in play
    if top > edges[1]:
        raise ArithmeticError('slice exceeds band 1; extend r range')
    return candidates, odd_total


def zrun_census(t_lo, floor_t, top, z_max=200):
    """Per-zero-run census: the independent second path to the count.

    For exact zero-run length z = v2(x + 1), a slice integer x can be
    a cycle minimum only if (2/3)^z <= eta (1 + 2^-Q_SLACK) with
    eta = (x - T')/T' -- the safe inequality form of the floor-adic
    pinch (the 2^-Q_SLACK slack dominates the true (2/3)^K
    correction).  The keep region per z is the upper interval
    x >= ceil(T_LO (3^z (2^Q + 1) + 2^(z+Q)) / (3^z (2^Q + 1) 2^SB)),
    Q = Q_SLACK.  Returns (total, minimum candidate or None).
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

    Q = Q_BITS, T_LO220 = floor(T' 2^220): the truncated crossing-time
    budget already exceeds a certified upper bound on eta, valid for
    n <= K - 172 since the tail factor 1 - (2/3)^(K-1-n) >= 1 - 2^-100
    there.  Either certificate excludes x as the minimum of a cycle
    with K odd steps and A halvings.  Returns None if neither fires.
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
