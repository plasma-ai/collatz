#!/usr/bin/env python3
"""Evidence for L46 (records are rungs).

What this checks
----------------
1. Continued fraction of theta = log2(3), certified: every term is
   extracted from a 2^-700 enclosure of theta by interval arithmetic
   in exact rationals, with each floor decided by BOTH endpoints
   agreeing (an undecided floor fails, never rounds); the convergent
   recurrence then gives p_j, q_j. Cross-check: the side of each
   convergent (above/below theta) is re-decided by the exact integer
   power comparison 2^{p_j} vs 3^{q_j} (tools sign_log2_form), with
   no interval input, for j <= 9 (--quick) / j <= 15 (full); the
   signed errors e_j = q_j theta - p_j alternate in sign and strictly
   decrease in absolute value, decisively, at every derived level.
2. Ladder structure: the above-side rungs r = q_j + t q_{j+1} (j odd,
   0 <= t <= a_{j+2} - 1) enumerated up to R* = 72,057,431,991 tile
   with consecutive differences exactly q_{j+1} (including across
   level boundaries), and Lemma 3's integer identity
   n_min(r) = p_j + t p_{j+1} holds at every rung (n_min from the
   certified enclosure, decided, never rounded).
3. Records == rungs (T5): exhaustive sweep k <= 10^4 (--quick) /
   k <= 10^6 (full): the record set of delta(k) is exactly the set of
   ladder rungs in range, every comparison decided by disjoint
   enclosure intervals; record values strictly descend along the
   whole ladder to R*.
4. Block additivity (Lemma 4), integer form: for every non-rung
   k <= 3,000 (--quick) / 30,000 (full) with block rung r,
   n_min(k) = n_min(r) + n_min(k - r) exactly. Independent
   implementation cross-check of n_min: incremental 3^k bit-length
   versus the enclosure floor, k <= 2,000 (--quick) / 20,000 (full).
5. The T7 certificate at both floors V in {2^68, 2^71}: a certified
   rational enclosure of eps_V = log2(1 + 1/(3V)) is built from the
   tools log2 enclosures alone; EXACTLY 43 ladder rungs lie below R*,
   and each satisfies margin_lo(r) > r * eps_hi(V) at both floors
   (dead); the frontier rung R* = q_21 + q_22 itself satisfies
   margin_hi(R*) < R* * eps_lo(V) at both floors (certified live:
   the pinch alone cannot kill it); and the exact size consequences
   n_min(R*) = 114,208,327,604 and charter length floor
   R* + n_min(R*) = 186,265,759,595 hold.
6. The silent block beyond R* (SILENT_BLOCK page): a_23 = 2 and
   q_23 = R* + q_22; the below-side minimum over [1, q_22) exceeds
   delta(R*) -- lo(|e_21| + e_22) > hi(delta(R*)) -- with the
   attainment witness b* = q_22 - q_21 = q_20 + (a_22 - 1) q_21
   (floor(b* theta) = p_22 - p_21 decided); additivity over R*,
   n_min(R* + b) = n_min(R*) + n_min(b), on a deterministic sample
   of ~2,000 offsets across the block plus the edge/witness cases;
   the block frontier at V = 2^71 (R* + q_21 and R* + q_19 both
   certified dead while R* stays live per item 5); and the
   floor-raise price: at the HYPOTHETICAL floor V = 2^75 - 1 the
   frontier rung R* itself is certified dead (an inequality about
   margins and thresholds only -- no such verification floor is
   published).

Exact arithmetic only (integers and Fractions; the enclosure is a
pair of integers over 2^700). Deterministic. Built on the shared
``tools`` layer (Checker transcript, standard --quick flag,
log2_enclosure / sign_log2_form).

Runtime: ~0.1 s (--quick), ~6 s (default = full; the 2^p-vs-3^q
cross-check at j = 14, 15 dominates).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser
from tools.core.exactlog import log2_enclosure, sign_log2_form

PREC = 700
R_STAR = 72_057_431_991
N_R_STAR = 114_208_327_604
C_LENGTH_FLOOR = 186_265_759_595
RUNG_COUNT = 43
FLOORS = (68, 71)


def scaled_enclosure(n, prec):
    """(A, B) integers with A/2^prec <= log2(n) <= B/2^prec."""
    lo, hi = log2_enclosure(n, prec)
    a = lo * (1 << prec)
    b = hi * (1 << prec)
    assert a.denominator == 1 and b.denominator == 1
    return a.numerator, b.numerator


def cf_terms(a_int, b_int, prec, want):
    """Continued-fraction terms of theta from the integer enclosure
    [a_int, b_int] / 2^prec, each floor decided by both endpoints
    agreeing; returns fewer than ``want`` terms only if a floor is
    undecided (the caller checks the count)."""
    x_lo = Fraction(a_int, 1 << prec)
    x_hi = Fraction(b_int, 1 << prec)
    terms = []
    while len(terms) < want:
        f_lo = x_lo.numerator // x_lo.denominator
        f_hi = x_hi.numerator // x_hi.denominator
        if f_lo != f_hi:
            break
        terms.append(f_lo)
        r_lo, r_hi = x_lo - f_lo, x_hi - f_hi
        if r_lo == 0:
            break
        x_lo, x_hi = 1 / r_hi, 1 / r_lo
    return terms


def convergents(terms):
    """p_j, q_j lists from the term list (p_0/q_0 = terms[0]/1)."""
    ps, qs = [], []
    p_prev2, q_prev2 = 0, 1
    p_prev, q_prev = 1, 0
    for a in terms:
        p, q = a * p_prev + p_prev2, a * q_prev + q_prev2
        ps.append(p)
        qs.append(q)
        p_prev2, q_prev2, p_prev, q_prev = p_prev, q_prev, p, q
    return ps, qs


def main():
    arguments = evidence_parser(
        'Verify L46: certified CF ladder of log2(3), records == rungs, '
        'exact block additivity, and the 43-rung conditional '
        'cycle-length certificate at both floors.').parse_args()
    quick = arguments.quick
    checker = Checker()

    # -- certified enclosure of theta, as integers over 2^PREC
    theta_a, theta_b = scaled_enclosure(3, PREC)
    two_p = 1 << PREC
    checker.check('theta enclosure is a nontrivial interval of width'
                  f' <= 2^-{PREC - 1}',
                  0 < theta_a <= theta_b <= theta_a + 2)

    def floor_k_theta(k):
        """floor(k*theta), decided by both endpoints (None if not)."""
        f_lo = k * theta_a // two_p
        f_hi = k * theta_b // two_p
        return f_lo if f_lo == f_hi else None

    def n_min(k):
        f = floor_k_theta(k)
        return None if f is None else f + 1

    # -- 1. continued fraction, certified + power cross-check ---------
    terms = cf_terms(theta_a, theta_b, PREC, 30)
    checker.check('>= 26 CF terms of theta decided from the enclosure',
                  len(terms) >= 26)
    ps, qs = convergents(terms)
    checker.check('CF starts 1,1,1,2 (p/q = 1/1, 2/1, 3/2, 8/5)',
                  terms[:4] == [1, 1, 1, 2]
                  and (ps[3], qs[3]) == (8, 5))

    j_pow = 9 if quick else 15
    sides_ok = all(
        sign_log2_form(ps[j], -qs[j]) == (1 if j % 2 == 1 else -1)
        for j in range(j_pow + 1))
    checker.check(f'convergent sides re-decided by exact 2^p vs 3^q '
                  f'power comparison, j <= {j_pow}', sides_ok)

    # e_j = q_j theta - p_j as an integer numerator interval / 2^PREC
    def e_interval(j):
        return (qs[j] * theta_a - ps[j] * two_p,
                qs[j] * theta_b - ps[j] * two_p)

    e_ivs = [e_interval(j) for j in range(len(terms))]
    signs_ok = all((lo > 0 if j % 2 == 0 else hi < 0)
                   for j, (lo, hi) in enumerate(e_ivs))
    checker.check('e_j sign alternation decisive at every derived level',
                  signs_ok)

    def abs_iv(iv):
        lo, hi = iv
        return (lo, hi) if lo > 0 else (-hi, -lo)

    dec_ok = all(abs_iv(e_ivs[j + 1])[1] < abs_iv(e_ivs[j])[0]
                 for j in range(len(e_ivs) - 1))
    checker.check('|e_j| strictly decreasing, decisive at every level',
                  dec_ok)

    # -- 2. ladder enumeration to R* ---------------------------------
    rungs = []  # (r, n_r, level j, t)
    j = 1
    while j + 2 < len(terms) and qs[j] <= R_STAR:
        for t in range(terms[j + 2]):
            r = qs[j] + t * qs[j + 1]
            if r > R_STAR:
                break
            rungs.append((r, ps[j] + t * ps[j + 1], j, t))
        j += 2
    checker.check('ladder reaches R* and R* = q_21 + q_22 is a rung',
                  bool(rungs) and rungs[-1][0] == R_STAR
                  and (rungs[-1][2], rungs[-1][3]) == (21, 1))
    below = rungs[:-1]
    checker.check(f'exactly {RUNG_COUNT} ladder rungs below R*',
                  len(below) == RUNG_COUNT)
    tile_ok = all(
        rungs[i + 1][0] - rungs[i][0] == qs[rungs[i][2] + 1]
        for i in range(len(rungs) - 1))
    checker.check('consecutive rungs differ by exactly q_{j+1}, '
                  'including across level boundaries', tile_ok)
    lemma3_ok = all(n_min(r) == n_r for r, n_r, _, _ in rungs)
    checker.check('Lemma 3 integer identity n_min(r) = p_j + t p_{j+1} '
                  'at every rung to R*', lemma3_ok)

    # margin(r) = n_r - r theta, integer numerator interval / 2^PREC
    def margin_interval(r, n_r):
        return (n_r * two_p - r * theta_b, n_r * two_p - r * theta_a)

    descent_ok = all(
        margin_interval(*rungs[i + 1][:2])[1]
        < margin_interval(*rungs[i][:2])[0]
        for i in range(len(rungs) - 1))
    checker.check('record values strictly descend along the whole '
                  'ladder to R*, decisively', descent_ok)

    # -- 3. records == rungs sweep (T5) -------------------------------
    sweep_n = 10**4 if quick else 10**6
    rung_set = {r for r, _, _, _ in rungs if r <= sweep_n}
    records, decided = [], True
    best_n, best_k = None, None
    for k in range(1, sweep_n + 1):
        nk = n_min(k)
        if nk is None:
            decided = False
            break
        if best_k is None:
            is_record = True
        else:
            # delta(k) - delta(best) = (nk - best_n) - (k - best_k) theta
            d_lo = (nk - best_n) * two_p - (k - best_k) * theta_b
            d_hi = (nk - best_n) * two_p - (k - best_k) * theta_a
            if d_hi < 0:
                is_record = True
            elif d_lo > 0:
                is_record = False
            else:
                decided = False
                break
        if is_record:
            records.append(k)
            best_n, best_k = nk, k
    checker.check('records sweep fully decided (no enclosure overlap)',
                  decided)
    checker.check(f'record set of delta(k) == ladder rungs, k <= {sweep_n}',
                  set(records) == rung_set)

    # -- 4. block additivity (Lemma 4) + n_min cross-check -------------
    add_n = 3_000 if quick else 30_000
    add_ok = True
    for k in range(2, add_n + 1):
        if k in rung_set:
            continue
        r = max(x for x, _, _, _ in rungs if x <= k)
        nm_k, nm_r, nm_b = n_min(k), n_min(r), n_min(k - r)
        if nm_r is None or nm_b is None or nm_k != nm_r + nm_b:
            add_ok = False
            break
    checker.check('block additivity integer identity '
                  f'n_min(r+b) = n_min(r) + n_min(b), k <= {add_n}',
                  add_ok)

    cross_n = 2_000 if quick else 20_000
    pow3, cross_ok = 1, True
    for k in range(1, cross_n + 1):
        pow3 *= 3
        if pow3.bit_length() != n_min(k):
            cross_ok = False
            break
    checker.check('n_min two ways (3^k bit length vs enclosure floor), '
                  f'k <= {cross_n}', cross_ok)

    # -- 5. the T7 certificate at both floors --------------------------
    for v_exp in FLOORS:
        big = 3 * (1 << v_exp) + 1
        eps_a, eps_b = scaled_enclosure(big, PREC)
        # eps_V = log2(3V+1) - theta - v_exp, as numerators / 2^PREC
        eps_lo = eps_a - theta_b - (v_exp << PREC)
        eps_hi = eps_b - theta_a - (v_exp << PREC)
        checker.check(f'eps(2^{v_exp}) enclosure positive and tight',
                      0 < eps_lo <= eps_hi < (1 << PREC) >> 60)
        # dead: margin_lo(r) > r * eps_hi for the 43 rungs below R*
        dead_ok = all(
            n_r * two_p - r * theta_b > r * eps_hi
            for r, n_r, _, _ in below)
        checker.check(f'all {RUNG_COUNT} rungs below R* certified dead '
                      f'at floor 2^{v_exp}', dead_ok)
        # live: margin_hi(R*) < R* * eps_lo
        r, n_r = rungs[-1][:2]
        checker.check(f'frontier rung R* certified live at floor '
                      f'2^{v_exp} (pinch alone cannot kill it)',
                      n_r * two_p - r * theta_a < r * eps_lo)

    checker.check('exact size consequences: R*, n_min(R*), C length',
                  rungs[-1][0] == R_STAR
                  and rungs[-1][1] == N_R_STAR
                  and n_min(R_STAR) == N_R_STAR
                  and R_STAR + N_R_STAR == C_LENGTH_FLOOR)

    # -- 6. the silent block beyond R* (SILENT_BLOCK page) -------------
    checker.check('a_23 = 2, hence q_23 = R* + q_22 and the block '
                  'R* + [1, q_22) is exactly (R*, q_23)',
                  terms[23] == 2 and qs[23] == R_STAR + qs[22])

    # below-side minimum over [1, q_22) vs delta(R*): safe sides
    e21_lo, _ = abs_iv(e_interval(21))
    e22_lo, _ = e_interval(22)
    _, m_hi = margin_interval(R_STAR, N_R_STAR)
    checker.check('below-side minimum |e_21| + e_22 over [1, q_22) '
                  'strictly exceeds delta(R*) (wrap exception empty)',
                  0 < e22_lo and e21_lo + e22_lo > m_hi)
    b_star = qs[22] - qs[21]
    checker.check('attainment witness b* = q_22 - q_21 '
                  '= q_20 + (a_22 - 1) q_21, floor(b* theta) decided '
                  'at p_22 - p_21',
                  b_star == qs[20] + (terms[22] - 1) * qs[21]
                  and floor_k_theta(b_star) == ps[22] - ps[21])

    # additivity over R* across the block: edge cases + strided sample
    stride = qs[22] // (200 if quick else 2_000)
    offsets = {1, qs[19], qs[20], qs[21], b_star, qs[22] - 1}
    offsets.update(range(1 + stride, qs[22], stride))
    def _additive(b):
        nm_b, nm_kb = n_min(b), n_min(R_STAR + b)
        return (nm_b is not None and nm_kb is not None
                and nm_kb == N_R_STAR + nm_b)
    silent_ok = all(_additive(b) for b in offsets)
    checker.check('silent-block additivity n_min(R* + b) = n_min(R*) '
                  f'+ n_min(b) on {len(offsets)} offsets across '
                  '[1, q_22)',
                  silent_ok)

    def eps_enclosure(v_3v1, v_lo, v_hi):
        """eps(V) = log2(3V + 1) - theta - log2(V), scaled by 2^PREC."""
        a, b = scaled_enclosure(v_3v1, PREC)
        return a - theta_b - v_hi, b - theta_a - v_lo

    # block frontier at the published floor 2^71: nearest competitors
    # R* + q_21 and R* + q_19 are dead while R* stays live (item 5)
    eps71_lo, eps71_hi = eps_enclosure(3 * (1 << 71) + 1,
                                       71 << PREC, 71 << PREC)
    def _block_dead(k):
        nm = n_min(k)
        return (nm is not None
                and nm * two_p - k * theta_b > k * eps71_hi)
    checker.check('silent-block frontier at floor 2^71: R* + q_21 and '
                  'R* + q_19 certified dead (only R* is live in '
                  '[R*, q_23))',
                  0 < eps71_lo
                  and all(_block_dead(R_STAR + qs[j])
                          for j in (21, 19)))

    # only-R*-live over the WHOLE block (SILENT_BLOCK page): by
    # additivity, deadness of R* + b <=> g(b) >= s(R*) with
    # g(b) = delta(b) - b eps and s(R*) = R* eps - delta(R*); three
    # safe-side comparisons cover [1, q_22)
    m_rs_lo, _ = margin_interval(R_STAR, N_R_STAR)
    s_hi = R_STAR * eps71_hi - m_rs_lo
    e20_lo, _ = abs_iv(e_interval(20))
    checker.check('only-R*-live range 1 <= b < q_21: '
                  '|e_20| - q_21 eps(2^71) > s(R*)',
                  e20_lo - qs[21] * eps71_hi > s_hi)
    checker.check('only-R*-live b = q_21: '
                  '|e_21| - q_21 eps(2^71) > s(R*)',
                  e21_lo - qs[21] * eps71_hi > s_hi)
    checker.check('only-R*-live range q_21 < b < q_22: '
                  '2|e_21| - q_22 eps(2^71) > s(R*)',
                  2 * e21_lo - qs[22] * eps71_hi > s_hi)

    # floor-raise price: at the hypothetical floor V = 2^75 - 1 the
    # frontier rung R* itself is dead (inequality only; no such
    # verification floor is published)
    v75 = (1 << 75) - 1
    v75_lo, v75_hi = scaled_enclosure(v75, PREC)
    eps75_lo, eps75_hi = eps_enclosure(3 * v75 + 1, v75_lo, v75_hi)
    checker.check('floor-raise price: margin_lo(R*) > R* * eps_hi at '
                  'the hypothetical floor V = 2^75 - 1 (would retire '
                  'the whole silent block)',
                  0 < eps75_lo
                  and N_R_STAR * two_p - R_STAR * theta_b
                  > R_STAR * eps75_hi)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
