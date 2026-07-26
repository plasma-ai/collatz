"""Machine evidence for L350 (two-charge census identity).

Verifies, in exact integer arithmetic throughout:

1. Setup at the corner cell (13,21): p = 2^21 - 3^13 = 502829 is
   prime, q = 2^21 + 3^13 = 3691475 = 5^2 * 149 * 991 (12 divisors),
   Delta2 = 2^42 - 3^26 = p*q, gcd(p, q) = 1, gcd(q, 6) = 1.
2. The pair statistic at (13,21): T(c) over the full ensemble of
   C(20,12) = 125970 words, via a residue histogram mod p — all
   seven values of record exactly: T(-1) = 34264, T(1) = 152482,
   T(-3) = 30101, T(3) = 30618, T(-9) = 27900, T(9) = 26952,
   T(-13/3) = 35461.
3. The bijection at (13,21) for charges (1,1), (3,-1), (13,3)
   (34264 + 30618 + 35461 = 100343 pairs): every pair maps to a
   (z1, d') tuple with d' | q and gcd(z1, d') = 1 whose chain
   dynamics regenerate the concatenated word exactly (closure in 26
   steps, total halving 42, balanced cut, all elements odd), fully
   injective, totals = T; the per-d' table of (1,1) at the spot
   values d' = 149 -> 8, d' = 991 -> 32, d' = q -> 27102.
4. Toy cells (5,8) and (5,9), exhaustive: for every charge pair of
   an explicit menu (both signs, riders enforced), SET EQUALITY
   between the independent window-scan census (all d' | q, all odd
   z1 in the certified window) and the bijection image — and the
   balanced-cut condition shown load-bearing (dropping it strictly
   enlarges the scan count). Anchor of record: (5,9) charge (13,3)
   gives T = 23 with per-d' breakdown {5: 1, 151: 5, 755: 17}.
5. Sign structure: same-sign censuses are all-positive (every
   element of every chain), mixed-sign censuses realize elements of
   both signs.

Runtime: ~15 s with --quick, ~30 s full (all three big-cell
bijection legs and the full 44-pair toy menu).
"""

import math
import sys
from collections import Counter, defaultdict
from itertools import combinations

from tools import Checker, evidence_parser

K, A = 13, 21
P = (1 << A) - 3 ** K            # 502829, the cell determinant
Q = (1 << A) + 3 ** K            # 3691475 = 5^2 * 149 * 991
T_RECORD = {-1: 34264, 1: 152482, -3: 30101, 3: 30618,
            -9: 27900, 9: 26952}
T_1313_RECORD = 35461            # T(-13/3 mod p)
PER_D_11_RECORD = {149: 8, 991: 32, Q: 27102}
TOY_ANCHOR = {5: 1, 151: 5, 755: 17}   # (5,9), charge (13,3)


def words_in_cell(kk, aa):
    """The ensemble: compositions of aa into kk parts >= 1."""
    out = []
    for cut in combinations(range(1, aa), kk - 1):
        prev = 0
        w = []
        for c in cut:
            w.append(c - prev)
            prev = c
        w.append(aa - prev)
        out.append(tuple(w))
    return out


def s_val(word):
    """S(w) = sum_j 3^(|w|-1-j) 2^(c_j), c_0 = 0 (carry-sum numerator)."""
    s, e = 0, 0
    for a in word:
        s = 3 * s + (1 << e)
        e += a
    return s


def t_statistic(hist, p, c):
    """T(c) = #{(w1, w2): S(w2) == c S(w1) mod p} from the histogram."""
    return sum(n * hist.get(c * r % p, 0) for r, n in hist.items())


def divisors(n):
    ds = []
    d = 1
    while d * d <= n:
        if n % d == 0:
            ds.append(d)
            if d != n // d:
                ds.append(n // d)
        d += 1
    return sorted(ds)


def run_chain(z1, dp, gammas, budget):
    """Iterate z -> (3z + gamma_i d')/2^(v_2); return (elements, word)
    or None on a halving overrun or a vanishing numerator."""
    z, halv = z1, 0
    elems, word = [z1], []
    for g in gammas:
        t = 3 * z + g * dp
        if t == 0:
            return None
        a = (t & -t).bit_length() - 1
        if a == 0:
            return None
        z = t >> a
        halv += a
        if halv > budget:
            return None
        elems.append(z)
        word.append(a)
    return elems, tuple(word)


def bijection_image(kk, aa, p, q, alpha, beta, checker=None, label=''):
    """Map every T-pair through the bijection; verify chain properties.

    Returns dict d' -> set of z1. With a checker, also verifies that
    the chain dynamics regenerate the concatenated word (closure,
    halving 2*aa, balanced cut, odd elements), injectivity, and
    gcd(z1, d') = 1.
    """
    c = -alpha * pow(beta, -1, p) % p
    buckets = defaultdict(list)
    for w in words_in_cell(kk, aa):
        buckets[s_val(w) % p].append(w)
    gammas = [alpha] * kk + [beta] * kk
    img = defaultdict(set)
    ok_norm, ok_chain, ok_inj = True, True, True
    for r, ws1 in buckets.items():
        ws2 = buckets.get(c * r % p)
        if not ws2:
            continue
        for w1 in ws1:
            sw1 = s_val(w1)
            for w2 in ws2:
                cc = alpha * 3 ** kk * sw1 + (1 << aa) * beta * s_val(w2)
                gq = math.gcd(q, abs(cc))
                dp = q // gq
                z1, rem = divmod(cc, p * gq)
                ok_norm = ok_norm and rem == 0 \
                    and math.gcd(abs(z1), dp) == 1
                run = run_chain(z1, dp, gammas, 2 * aa)
                ok_chain = ok_chain and run is not None \
                    and run[0][-1] == z1 and run[1] == w1 + w2 \
                    and all(z % 2 for z in run[0])
                ok_inj = ok_inj and z1 not in img[dp]
                img[dp].add(z1)
    if checker is not None:
        checker.check(f'{label}: normalization exact, d\' | q, '
                      'gcd(z1, d\') = 1 at every pair', ok_norm)
        checker.check(f'{label}: chain dynamics regenerate the '
                      'concatenated word (closure, halving, balanced '
                      'cut, odd elements) at every pair', ok_chain)
        checker.check(f'{label}: fully injective', ok_inj)
    return img


def s_max(kk, aa):
    """Max of S over cell (kk, aa): the front-loaded word (termwise)."""
    return s_val((aa - kk + 1,) + (1,) * (kk - 1))


def census_scan(kk, aa, q, alpha, beta, require_cut=True):
    """Independent window-scan census at the doubled cell (2kk, 2aa).

    Counts (z1, d') phase-0 tuples: d' | q, z1 odd, gcd(z1, d') = 1,
    chain closes in 2kk steps with total halving 2aa and (with
    require_cut) the balanced cut c_kk = aa. The window bound comes
    from z1 Delta2 = d' C(u) and |C| <= max charge * max S.
    """
    delta2 = (1 << (2 * aa)) - 3 ** (2 * kk)
    gammas = [alpha] * kk + [beta] * kk
    sm = s_max(2 * kk, 2 * aa)
    out = defaultdict(set)
    for dp in divisors(q):
        bound = max(abs(alpha), abs(beta)) * sm * dp // delta2 + 1
        for z1 in range(-(bound | 1), bound + 1, 2):
            if z1 == 0 or math.gcd(abs(z1), dp) != 1:
                continue
            run = run_chain(z1, dp, gammas, 2 * aa)
            if run is None or run[0][-1] != z1 or sum(run[1]) != 2 * aa:
                continue
            if require_cut and sum(run[1][:kk]) != aa:
                continue
            out[dp].add(z1)
    return out


def main():
    parser = evidence_parser(__doc__.splitlines()[0])
    args = parser.parse_args()
    checker = Checker()

    # part 1: setup at the corner cell
    checker.check('p = 2^21 - 3^13 = 502829 and is prime',
                  P == 502829 and all(P % f for f in
                                      range(2, math.isqrt(P) + 1)))
    checker.check('q = 2^21 + 3^13 = 3691475 = 5^2 * 149 * 991 '
                  '(12 divisors)',
                  Q == 3691475 and Q == 5 ** 2 * 149 * 991
                  and len(divisors(Q)) == 12)
    checker.check('Delta2 = 2^42 - 3^26 = p q; gcd(p, q) = 1; '
                  'gcd(q, 6) = 1',
                  (1 << 42) - 3 ** 26 == P * Q
                  and math.gcd(P, Q) == 1 and math.gcd(Q, 6) == 1)

    # part 2: the pair statistic at (13,21)
    words = words_in_cell(K, A)
    checker.check('ensemble size C(20,12) = 125970',
                  len(words) == math.comb(20, 12) == 125970)
    hist = Counter(s_val(w) % P for w in words)
    checker.check('all seven statistic values of record: T(-1) = 34264, '
                  'T(1) = 152482, T(-3) = 30101, T(3) = 30618, '
                  'T(-9) = 27900, T(9) = 26952',
                  all(t_statistic(hist, P, c % P) == v
                      for c, v in T_RECORD.items()))
    c1313 = -13 * pow(3, -1, P) % P
    checker.check('T(-13/3) = 35461',
                  t_statistic(hist, P, c1313) == T_1313_RECORD)

    # part 3: the bijection at (13,21)
    legs = [(1, 1)] if args.quick else [(1, 1), (3, -1), (13, 3)]
    leg_t = {(1, 1): T_RECORD[-1], (3, -1): T_RECORD[3],
             (13, 3): T_1313_RECORD}
    for al, be in legs:
        img = bijection_image(K, A, P, Q, al, be, checker,
                              f'(13,21) charge ({al},{be})')
        checker.check(f'(13,21) charge ({al},{be}): census total = '
                      f'T = {leg_t[(al, be)]}',
                      sum(len(s) for s in img.values())
                      == leg_t[(al, be)])
        if (al, be) == (1, 1):
            checker.check('(1,1) per-d\' spot values: 149 -> 8, '
                          '991 -> 32, q -> 27102',
                          all(len(img[d]) == n
                              for d, n in PER_D_11_RECORD.items()))
            checker.check('(1,1) same-sign census all-positive',
                          all(z > 0 for s in img.values() for z in s))
        if (al, be) == (13, 3):
            checker.check('(13,3) same-sign census all-positive',
                          all(z > 0 for s in img.values() for z in s))
        if (al, be) == (3, -1):
            checker.check('(3,-1) mixed-sign census realizes both '
                          'signs',
                          any(z > 0 for s in img.values() for z in s)
                          and any(z < 0 for s in img.values()
                                  for z in s))

    # part 4: toy cells, exhaustive set equality scan vs bijection
    alphas = (1, 3, 5) if args.quick else (1, 3, 5, 7, 9, 11, 13)
    betas = (1, -1) if args.quick else (1, 3, -1, -3)
    n_menu, ok_eq, ok_cut, ok_sign = 0, True, True, True
    anchor_seen = False
    for kk, aa in ((5, 8), (5, 9)):
        p = (1 << aa) - 3 ** kk
        q = (1 << aa) + 3 ** kk
        toy_words = words_in_cell(kk, aa)
        toy_hist = Counter(s_val(w) % p for w in toy_words)
        for al in alphas:
            for be in betas:
                if math.gcd(al, abs(be)) != 1 or al * abs(be) % p == 0:
                    continue
                n_menu += 1
                img = bijection_image(kk, aa, p, q, al, be)
                cen = census_scan(kk, aa, q, al, be)
                ok_eq = ok_eq and set(img) == set(cen) and \
                    all(img[d] == cen[d] for d in img)
                t = t_statistic(toy_hist, p,
                                -al * pow(be, -1, p) % p)
                ok_eq = ok_eq and sum(len(s) for s in img.values()) == t
                if be > 0:
                    ok_sign = ok_sign and all(
                        z > 0 for s in cen.values() for z in s)
                if not args.quick and (kk, aa, al, be) == (5, 9, 13, 3):
                    anchor_seen = True
                    checker.check('(5,9) charge (13,3) anchor: T = 23 '
                                  'with per-d\' {5: 1, 151: 5, '
                                  '755: 17}',
                                  t == 23 and {d: len(s) for d, s
                                               in cen.items()}
                                  == TOY_ANCHOR)
                    loose = census_scan(kk, aa, q, al, be,
                                        require_cut=False)
                    ok_cut = sum(len(s) for s in loose.values()) > t
    checker.check(f'toy cells (5,8) + (5,9), {n_menu} charge pairs: '
                  'SET EQUALITY between the window-scan census and '
                  'the bijection image, and census total = T, at '
                  'every pair', ok_eq and n_menu >= (6 if args.quick
                                                     else 30))
    checker.check('same-sign toy censuses all-positive', ok_sign)
    if not args.quick:
        checker.check('anchor charge pair present in the menu',
                      anchor_seen)
        checker.check('balanced-cut condition load-bearing: dropping '
                      'c_K = A strictly enlarges the (5,9)/(13,3) '
                      'scan count', ok_cut)

    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
