#!/usr/bin/env python3
"""Independent reviewer leg for L115 (bounded-excess fragments).

Routes chosen to differ structurally from the author's evidence:
  * block family by factor scan of a long prefix of the actual driving
    word (the evidence sorts circle points);
  * column sums by forward propagation of each unit vector for the
    load-bearing heights (certified set, E = 7, E = 12, every m = 5
    height); an own backward row pass for the remaining m = 3 heights,
    cross-checked against the forward route where both run;
  * S_E(k) recomputed by a dict-based word-count recursion and the
    theorem (ii) conclusions checked DIRECTLY against S_E(k) for every
    k <= KMAX (the evidence checks only the certificate hypotheses);
  * the num/den > 2 boundary probe of the (ii) upper clause;
  * raw-orbit recounts at the statement's own horizons (k <= 16 for
    (3,+1), (3,-1), (5,+1); k <= 12 for (5,-1)).
Exact integer / Fraction arithmetic only.
"""
import sys
import time
from fractions import Fraction
from pathlib import Path

FAILS = []
T0 = time.time()


def check(name, ok):
    print(('  [ok] ' if ok else '  [FAIL] ') + name + f'   (t={time.time() - T0:.0f}s)')
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------- word
def floor_log_direct(m, j):
    """floor(j log_m 2) = #{a >= 1 : m^a <= 2^j}, direct count."""
    t, a, p = 1 << j, 0, m
    while p <= t:
        a += 1
        p *= m
    return a


def nu_all(m, kmax):
    """nu[j] = floor(j log_m 2) + 1 for j = 0..kmax, one incremental pass."""
    out = [1]  # nu(0) = 1
    a, p = 0, m  # p = m^(a+1)
    for j in range(1, kmax + 1):
        t = 1 << j
        while p <= t:
            a += 1
            p *= m
        out.append(a + 1)
    return out


def driving(nu):
    """s[j] = nu[j] - nu[j-1] for j >= 1; s[0] = None."""
    return [None] + [nu[j] - nu[j - 1] for j in range(1, len(nu))]


# ------------------------------------------------------------ fragments
def frag_counts(kmax, E, s):
    """S_E(k), Shed_E(k), Esc_E(k) for k <= kmax via a dict of excess
    -> word count, extended letter by letter."""
    d = {0: 1}  # level 1: word "1" at excess 0
    S, shed, esc = {1: 1}, {1: 0}, {1: 0}
    for j in range(2, kmax + 1):
        nd = {}
        sh = es = 0
        sj = s[j]
        for e, c in d.items():
            for w in (0, 1):
                e2 = e + w - sj
                if e2 < 0:
                    sh += c
                elif e2 > E:
                    es += c
                else:
                    nd[e2] = nd.get(e2, 0) + c
        d = nd
        S[j], shed[j], esc[j] = sum(d.values()), sh, es
    return S, shed, esc


def full_g0(kmax, s):
    """Untruncated cocycle: N(k) and g_k(0) for k <= kmax."""
    d = {0: 1}
    N, g0 = {1: 1}, {1: 1}
    for j in range(2, kmax + 1):
        nd = {}
        sj = s[j]
        for e, c in d.items():
            for w in (0, 1):
                e2 = e + w - sj
                if e2 >= 0:
                    nd[e2] = nd.get(e2, 0) + c
        d = nd
        N[j], g0[j] = sum(d.values()), d.get(0, 0)
    return N, g0


# --------------------------------------------------------------- blocks
def blocks_by_scan(s, L, prefix_len):
    seen = set()
    for j in range(1, prefix_len - L + 1):
        seen.add(tuple(s[j + 1:j + L + 1]))
    return seen


def colsum_forward(block, E, e0):
    g = [0] * (E + 1)
    g[e0] = 1
    for ch in block:
        if ch == 0:
            g = [g[0]] + [g[e] + g[e - 1] for e in range(1, E + 1)]
        else:
            g = [g[e] + (g[e + 1] if e + 1 <= E else 0)
                 for e in range(E + 1)]
    return sum(g)


def colsums_backward(block, E):
    """Own backward pass: r <- r M for letters in reverse order."""
    r = [1] * (E + 1)
    for ch in reversed(block):
        if ch == 0:
            r = [r[e] + (r[e + 1] if e + 1 <= E else 0) for e in range(E + 1)]
        else:
            r = [r[e] + (r[e - 1] if e >= 1 else 0) for e in range(E + 1)]
    return r


THRESH = ((2, 1), (511, 256), (255, 128), (127, 64), (63, 32), (39, 20),
          (19, 10), (243, 128), (17, 9), (15, 8), (28, 15), (9, 5),
          (7, 4), (5, 3), (8, 5), (3, 2), (1, 1))


def certs(mincol, maxcol, L):
    lower = next(((n, d) for n, d in THRESH if mincol * d ** L > n ** L),
                 None)
    upper = next(((n, d) for n, d in reversed(THRESH)
                  if maxcol * d ** L < n ** L), None)
    return lower, upper


RECORDED = {(3, 2): ((5, 3), (7, 4)), (3, 4): ((9, 5), (28, 15)),
            (3, 5): ((28, 15), (17, 9)), (3, 6): ((15, 8), (243, 128)),
            (3, 7): ((15, 8), (39, 20)), (3, 8): ((17, 9), (39, 20)),
            (3, 12): ((19, 10), (39, 20)), (3, 16): ((19, 10), (39, 20)),
            (3, 24): ((19, 10), (63, 32)), (3, 32): ((19, 10), (63, 32)),
            (3, 48): ((19, 10), (255, 128)),
            (5, 2): ((7, 4), (9, 5)), (5, 4): ((15, 8), (39, 20)),
            (5, 8): ((19, 10), (63, 32)), (5, 16): ((19, 10), (255, 128)),
            (5, 32): ((19, 10), (2, 1))}
FORWARD_HEIGHTS = {3: (2, 4, 5, 6, 7, 12), 5: (2, 4, 8, 16, 32)}


def main():
    NU = {m: nu_all(m, 70000) for m in (3, 5)}
    S_WORD = {m: driving(NU[m]) for m in (3, 5)}

    # --- driving word: incremental nu agrees with the direct floor form
    for m in (3, 5):
        nu, s = NU[m], S_WORD[m]
        ok = all(nu[j] == floor_log_direct(m, j) + 1 for j in range(0, 2001))
        ok &= all(s[j] in (0, 1) for j in range(1, 70001))
        ok &= nu[1] == 1 and s[1] == 0
        check(f'm = {m}: nu = floor(j log_m 2) + 1 (j <= 2000), s_j in {{0,1}} '
              f'(j <= 70000), nu(1) = 1', ok)

    # --- (i) small-k brute force vs fresh DP, E <= 8, k <= 12
    for m in (3, 5):
        nu, s = NU[m], S_WORD[m]
        ok = True
        paths = {}
        for k in range(1, 13):
            for bits in range(1 << k):
                a, path = 0, []
                for j in range(1, k + 1):
                    a += (bits >> (j - 1)) & 1
                    path.append(a - nu[j])
                paths[(k, bits)] = path
        for E in range(0, 9):
            S, shed, esc = frag_counts(12, E, s)
            for k in range(1, 13):
                cnt = sh = es = 0
                for bits in range(1 << k):
                    path = paths[(k, bits)]
                    if min(path) >= 0 and max(path) <= E:
                        cnt += 1
                    if k >= 2 and min(path[:-1]) >= 0 and max(path[:-1]) <= E:
                        if path[-1] == -1:
                            sh += 1
                        elif path[-1] == E + 1:
                            es += 1
                ok &= cnt == S[k] and es == esc[k]
                ok &= (k == 1) or sh == shed[k]
        check(f'm = {m}: fresh DP = brute-force word counts, k <= 12, E <= 8', ok)

    # --- (i) ledger / nesting / gate-iff to k = 400, E < 60
    for m in (3, 5):
        KM = 400
        nu, s = NU[m], S_WORD[m]
        N, g0 = full_g0(KM, s)
        prev = None
        ok = True
        for E in range(0, 60):
            S, shed, esc = frag_counts(KM, E, s)
            for k in range(1, KM + 1):
                ok &= S[k] <= N[k]
                ok &= (S[k] == N[k]) == (E >= k - nu[k])
                if k >= 2:
                    ok &= S[k] == 2 * S[k - 1] - shed[k] - esc[k]
                    ok &= S[k] >= S[k - 1]
                    ok &= (shed[k] == 0) if s[k] == 0 else (esc[k] == 0)
                if prev is not None:
                    ok &= prev[k] <= S[k]
            prev = S
        check(f'm = {m}: ledger, nesting in k and E, gate iff, to k = {KM}, '
              f'E < 60', ok)

    # --- blocks by factor scan vs the evidence's circle construction
    sys.path.insert(0, str(Path(__file__).resolve().parents[7] /
                    'collatz/theory/models_computation/'
                    'L115_bounded_excess_fragments/evidence'))
    from util.fragments import interval_blocks  # comparison only
    results = {}
    for m, L in ((3, 512), (5, 256)):
        s = S_WORD[m]
        plen = 60000
        scan = blocks_by_scan(s, L, plen)
        ev = set(interval_blocks(m, L))
        check(f'm = {m}, L = {L}: factor scan of a {plen}-letter prefix '
              f'finds exactly {L + 1} windows and they equal the '
              f'evidence block family', len(scan) == L + 1 and scan == ev)
        # the real windows starting after level 1 .. are all in the set
        blocks = sorted(scan)
        heights = tuple(E for (mm, E) in RECORDED if mm == m)
        for E in sorted(heights):
            mn = mx = None
            agree = True
            for w in blocks:
                cs_b = colsums_backward(w, E)
                if E in FORWARD_HEIGHTS[m]:
                    cs_f = [colsum_forward(w, E, e0) for e0 in range(E + 1)]
                    agree &= cs_f == cs_b
                    cs = cs_f
                else:
                    cs = cs_b
                lo, hi = min(cs), max(cs)
                mn = lo if mn is None else min(mn, lo)
                mx = hi if mx is None else max(mx, hi)
            route = 'forward (=backward)' if E in FORWARD_HEIGHTS[m] else 'backward'
            results[(m, E)] = (mn, mx, certs(mn, mx, L))
            rt = lambda x: float(Fraction(x) ** Fraction(1, L))
            print(f'      (m,E)=({m},{E}) via {route}: mincol^(1/L)~{rt(mn):.6f} '
                  f'maxcol^(1/L)~{rt(mx):.6f} certs={results[(m, E)][2]} '
                  f'agree={agree}   (t={time.time() - T0:.0f}s)')
            if E in FORWARD_HEIGHTS[m]:
                check(f'(m,E)=({m},{E}): forward and backward column sums agree '
                      f'on every block', agree)
    ok = all(results[key][2] == RECORDED[key] for key in RECORDED)
    check('all sixteen recorded certificate cells re-derived (largest '
          'passing lower, smallest passing upper in the ladder)', ok)
    mn12 = results[(3, 12)][0]
    check('E0 = 12: mincol_12 * 10^512 > 19^512 (lower certificate 19/10)',
          mn12 * 10 ** 512 > 19 ** 512)
    mn8 = results[(3, 8)][0]
    check('E = 8 at L = 512: mincol_8 * 10^512 <= 19^512 (lower does not '
          'reach 19/10, consistent with recorded 17/9)', mn8 * 10 ** 512 <= 19 ** 512)
    mn7, mx7 = results[(3, 7)][0], results[(3, 7)][1]
    check('E = 7 straddles 19/10 at L = 512: mincol_7 10^512 <= 19^512 '
          '<= maxcol_7 10^512', mn7 * 10 ** 512 <= 19 ** 512 <= mx7 * 10 ** 512)
    check('E = 6 upper 243/128 < 19/10 and E = 7 upper 39/20 >= 19/10',
          243 * 10 < 19 * 128 and 39 * 10 >= 19 * 20)
    # certified set / crossing from scratch
    cert_set = sorted(E for (m, E), (_, _, (lo, up)) in results.items()
                      if m == 3 and up is not None and 10 * up[0] < 19 * up[1])
    cross = min(E for (m, E), (_, _, (lo, up)) in results.items()
                if m == 3 and lo is not None and 10 * lo[0] >= 19 * lo[1])
    check(f'certified set {cert_set} == [2,4,5,6] and crossing {cross} == 12',
          cert_set == [2, 4, 5, 6] and cross == 12)

    # --- theorem (ii) conclusions checked directly against S_E(k)
    for m, L in ((3, 512), (5, 256)):
        KM = 3000
        s = S_WORD[m]
        ok_lo = ok_up = True
        for (mm, E), (mn, mx, (lo, up)) in results.items():
            if mm != m:
                continue
            S, _, _ = frag_counts(KM, E, s)
            n, d = lo
            for k in range(1, KM + 1):
                if k >= L:
                    ok_lo &= S[k] * d ** (k - L) >= n ** (k - L)
                else:
                    ok_lo &= S[k] * n ** (L - k) >= d ** (L - k)
            n, d = up
            for k in range(1, KM + 1):
                ok_up &= S[k] * n ** L * d ** k <= 2 ** L * d ** L * n ** k
        check(f'm = {m}: (ii) lower and upper conclusions hold at every '
              f'k <= {KM} for every recorded cell', ok_lo and ok_up)

    # --- boundary probe: (ii) upper clause with num/den = 3 > 2
    mx2 = results[(3, 2)][1]
    hyp = mx2 * 1 ** 512 < 3 ** 512
    S2, _, _ = frag_counts(600, 2, S_WORD[3])
    viol = [k for k in range(1, 601) if not (S2[k] * 3 ** 512 <= 2 ** 512 * 3 ** k)]
    print(f'      num/den = 3, E = 2, L = 512: hypothesis maxcol_2 < 3^512 is '
          f'{hyp}; conclusion violated at {len(viol)} values of k in [1..600], '
          f'first = {viol[:3]}, last = {viol[-3:] if viol else None}; S_2(1) = {S2[1]}')
    check('(ii) upper clause FAILS for num/den = 3 at k = 1: hypothesis holds, '
          'S_2(1) = 1 > 3 (2/3)^512', hyp and 1 in viol)
    # the repaired clause (num/den <= 2) holds for every ladder entry that passes
    ok = True
    for (n, d) in THRESH:
        if n < d or n * 1 > 2 * d:
            continue
        if mx2 * d ** 512 < n ** 512:
            ok &= all(S2[k] * n ** 512 * d ** k <= 2 ** 512 * d ** 512 * n ** k
                      for k in range(1, 601))
    check('with 1 < num/den <= 2 the (ii) upper conclusion holds for every '
          'passing ladder entry at E = 2, k <= 600', ok)

    # --- (iii) crossing
    c = Fraction(10, 19) ** 512
    u = Fraction(19, 20)
    v = Fraction(483, 500)

    def P(J):
        return c * u ** J >= 2 * v ** (2 * J)
    lo, hi = 1, 40000
    assert not P(lo) and P(hi)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if P(mid):
            hi = mid
        else:
            lo = mid
    check(f'J1 by fresh Fraction binary search = 18409 (found {hi}); '
          f'P(18408) false, P(18409) true', hi == 18409 and not P(18408) and P(18409))
    check('ratio step (19/20)(500/483)^2 > 1 (monotone predicate)',
          Fraction(19, 20) * Fraction(500, 483) ** 2 > 1)
    check('vhat input: (1932/1000)/2 <= 483/500 exactly', Fraction(1932, 2000) <= v)
    check('L498 constant as quoted: 65^65 1000^65 < 1932^65 24^24 41^41',
          65 ** 65 * 1000 ** 65 < 1932 ** 65 * 24 ** 24 * 41 ** 41)
    # telescoped ledger identity at J = 30 (k <= 60), m = 3
    s = S_WORD[3]
    N, g0 = full_g0(60, s)
    J = 30
    lhs = Fraction(N[J], 2 ** J) - Fraction(N[2 * J], 2 ** (2 * J))
    rhs = sum(Fraction(g0[j - 1], 2 ** j) for j in range(J + 1, 2 * J + 1) if s[j] == 1)
    check('telescoped death ledger over (30, 60] exact (m = 3)', lhs == rhs)
    tot = Fraction(1, 2) + Fraction(N[60], 2 ** 60) + sum(
        Fraction(g0[j - 1], 2 ** j) for j in range(2, 61) if s[j] == 1)
    check('full death ledger to k = 60 sums to 1 (m = 3)', tot == 1)
    # first-dip count at a jump level j equals g_(j-1)(0): brute force k <= 14
    nu = NU[3]
    ok = True
    for k in range(2, 15):
        if s[k] != 1:
            continue
        cnt = 0
        for bits in range(1 << k):
            a, good = 0, True
            for j in range(1, k):
                a += (bits >> (j - 1)) & 1
                if a - nu[j] < 0:
                    good = False
                    break
            if good and ((bits >> (k - 1)) & 1) == 0 and a - nu[k - 1] == 0:
                cnt += 1
            # first dip at k requires e_k = -1: a_k - nu(k) = -1 with a_k = a
        ok &= cnt == g0[k - 1]
    check('first-dip words at jump level k (k <= 14) number exactly g_(k-1)(0)', ok)
    # share bound algebra: numeric instance J = J1, j = J + 1 and j = 2J
    E, (n, d) = 6, (243, 128)
    for j in (18410, 36818):
        lhs = Fraction(2 * d, n) ** 512 * Fraction(n, d) ** (j - 1) * 18409 / (
            2 ** j * (c / 2) * u ** 18409)
        rhs = Fraction(2 * d, n) ** 512 * Fraction(19, 10) ** 512 * 18409 * Fraction(10 * n, 19 * d) ** 18409
        check(f'share algebra at j = {j}, E = 6: raw quotient <= stated bound', lhs <= rhs)

    # --- (iv) witnesses
    for m in (3, 5):
        nu, s = NU[m], S_WORD[m]
        a = 1
        ok = nu[1] == 1
        for j in range(2, 70001):
            a += s[j]
            ok &= a == nu[j]
        check(f'm = {m}: balanced ray excess 0 to j = 70000', ok)
        ok = all(j - nu[j] >= 0 for j in range(1, 70001))
        check(f'm = {m}: all-ones never dips to j = 70000', ok)
        esc_levels = []
        for E in (0, 1, 2, 4, 6, 8, 12, 16, 24, 32, 48):
            j = 1
            while j - nu[j] <= E:
                j += 1
            esc_levels.append(j)
        print(f'      m = {m}: all-ones escape levels for E in (0,1,2,4,6,8,12,16,24,32,48): {esc_levels}')
    check('3^12 > 2^19 and 5^7 > 2^16', 3 ** 12 > 2 ** 19 and 5 ** 7 > 2 ** 16)

    # --- (v) semantic recounts at the statement's horizons + bijection
    ladder = (0, 1, 2, 3, 4, 6, 8, 12)
    tables = {}
    for m, b, kmax in ((3, 1, 16), (3, -1, 16), (5, 1, 16), (5, -1, 12)):
        nu, s = NU[m], S_WORD[m]
        dp = {E: frag_counts(kmax, E, s)[0] for E in ladder}
        ok = True
        for k in range(1, kmax + 1):
            per = dict.fromkeys(ladder, 0)
            words = set()
            for r in range(1 << k):
                n, a, lo, hi, wbits = r, 0, 0, 0, 0
                for j in range(1, k + 1):
                    bit = n & 1
                    wbits |= bit << (j - 1)
                    a += bit
                    n = (m * n + b) // 2 if bit else n // 2
                    e = a - nu[j]
                    if e < lo:
                        lo = e
                    if e > hi:
                        hi = e
                words.add(wbits)
                if lo >= 0:
                    for E in ladder:
                        if hi <= E:
                            per[E] += 1
            ok &= len(words) == (1 << k)  # Terras bijection instance
            for E in ladder:
                ok &= per[E] == dp[E][k]
            tables[(m, b, k)] = tuple(per[E] for E in ladder)
        check(f'({m}, {b:+d}): raw-orbit class recounts = DP and parity '
              f'vectors bijective, k <= {kmax}', ok)
    check('b-blindness: (3,+1) = (3,-1) at k <= 16; (5,+1) = (5,-1) at k <= 12',
          all(tables[(3, 1, k)] == tables[(3, -1, k)] for k in range(1, 17))
          and all(tables[(5, 1, k)] == tables[(5, -1, k)] for k in range(1, 13)))

    print()
    print('FAILS:', FAILS if FAILS else 'none')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
