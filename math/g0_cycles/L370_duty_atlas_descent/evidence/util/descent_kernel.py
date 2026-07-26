"""Exact-integer machinery for the descent-decoupling claim.

Everything on a claim-bearing path is integer or exact-rational
arithmetic -- no floats, no remembered digits beyond the stated
external constants.  The module provides the word calculus (weights,
rotations, rung counts, realized orbits), the certified
continued-fraction layer of log2 3 (directed-rounding integer series,
common-prefix certification), the corner floor sandwich, and the
descent-rung arithmetic.

Layout: word calculus -> certified logarithm bounds -> CF layer ->
the T sandwich -> rung arithmetic.
"""

from fractions import Fraction

# ------ the corner cell (the only external inputs of the CF layer)

#: odd steps of the corner cell: K = q_43, the m = 92 ladder stall
K_CORNER = 205632218873398596256
#: total halvings of the corner cell: A = p_43 = ceil(K log2 3)
A_CORNER = 325919355854421968365

#: working precision of the log series (fractional bits)
B = 520
#: scale of the T sandwich (fractional bits)
SB = 400


# ------ word calculus (exact integers)


def s_weight(word):
    """S(w) = sum_{i=0}^{K-1} 3^{K-1-i} 2^{c_i}, c_0 = 0 partial sums."""
    k = len(word)
    total, c = 0, 0
    for i in range(k):
        total += 3 ** (k - 1 - i) * (1 << c)
        c += word[i]
    return total


def delta(word):
    """Delta(w) = 2^A - 3^K for the word's cell."""
    return (1 << sum(word)) - 3 ** len(word)


def rotate(word, r):
    """Left rotation by r letters."""
    r %= len(word)
    return word[r:] + word[:r]


def rung(word):
    """m(w) = number of cyclic maximal blocks of letters >= 2."""
    k = len(word)
    return sum(1 for i in range(k)
               if word[i] >= 2 and word[i - 1] == 1)


def orbit_from_word(word, sigma):
    """The rational orbit x_{r+1} = sigma S(rot_r w)/Delta (Lemma D1')."""
    d = delta(word)
    return [Fraction(sigma * s_weight(rotate(word, r)), d)
            for r in range(len(word))]


def realize(word, sigma):
    """Realized integer cycle of w on side sigma, or None.

    Checks x_1 = sigma S(w)/Delta is an odd positive integer and that
    the map x -> (3x + sigma)/2^a with a = v_2(3x + sigma) forced
    reproduces exactly the letters of w and closes (T-map
    determinism); returns the orbit list on success.
    """
    d = delta(word)
    s = s_weight(word)
    if d == 0 or (sigma * s) % d:
        return None
    x = (sigma * s) // d
    if x <= 0 or x % 2 == 0:
        return None
    orbit = [x]
    for a in word:
        y = 3 * x + sigma
        if y <= 0 or y % (1 << a) or (y >> a) % 2 == 0:
            return None
        x = y >> a
        orbit.append(x)
    return orbit[:-1] if orbit[-1] == orbit[0] else None


def compositions(k, a, low=1):
    """All compositions of a into k parts, each >= low (generator)."""
    if k == 1:
        if a >= low:
            yield (a,)
        return
    for first in range(low, a - low * (k - 1) + 1):
        for rest in compositions(k - 1, a - first, low):
            yield (first,) + rest


def min_period(word):
    """Smallest j >= 1 with rot_j w = w."""
    k = len(word)
    for j in range(1, k + 1):
        if k % j == 0 and word == word[j:] + word[:j]:
            return j
    raise AssertionError('unreachable')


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


# ------ certified continued-fraction layer of log2 3


def cf_terms(num, den, limit):
    """Continued-fraction terms of num/den (at most limit of them)."""
    terms = []
    while den and len(terms) < limit:
        terms.append(num // den)
        num, den = den, num % den
    return terms


def certified_cf(limit=60):
    """CF terms of log2 3 certified by bracket common-prefix.

    log2 3 = ln 3 / ln 2 lies in [ln3_lo/ln2_hi, ln3_hi/ln2_lo]; the
    CF terms shared by both rational endpoints are the CF terms of
    every number in the bracket, hence of log2 3.  The final shared
    term is truncated away (it can be a partial quotient).
    """
    (ln2_lo, ln2_hi), (ln3_lo, ln3_hi) = log_bounds(B)
    lo = cf_terms(ln3_lo, ln2_hi, limit)
    hi = cf_terms(ln3_hi, ln2_lo, limit)
    common = []
    for a, b in zip(lo, hi):
        if a != b:
            break
        common.append(a)
    if len(common) < 3:
        raise ArithmeticError('CF bracket too loose')
    return common[:-1]


def convergents(terms):
    """Convergent list [(p_i, q_i)] of a CF term list."""
    out = []
    p0, q0, p1, q1 = 1, 0, terms[0], 1
    out.append((p1, q1))
    for a in terms[1:]:
        p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0
        out.append((p1, q1))
    return out


# ------ the corner floor sandwich (T = 3^K/Delta, the window bottom)


def t_sandwich():
    """Certified dyadic sandwich T_LO/2^SB <= T' <= T <= T_HI/2^SB.

    T = 1/(e^Lambda - 1) = 3^K/Delta with Lambda = A ln 2 - K ln 3 > 0
    (the analytic window bottom), and T' = (3^K - 2^K)/Delta =
    T (1 - (2/3)^K) its rational twin.  Returns (T_LO, T_HI, lam_lo,
    lam_hi) with the Lambda bounds at scale 2^B.  The (2/3)^K
    correction is absorbed on the low side by a 2^-999 haircut,
    certified by (2/3)^3 < 1/2 and K // 3 > 999.
    """
    K, A = K_CORNER, A_CORNER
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


# ------ descent-rung arithmetic


def lpf(n):
    """Least prime factor of n >= 2."""
    f = 2
    while f * f <= n:
        if n % f == 0:
            return f
        f += 1
    return n


def descent_possible(m):
    """True iff some L >= 2 divides m with m/L >= 92."""
    return m >= 2 and m // lpf(m) >= 92
