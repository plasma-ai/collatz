"""Machine evidence for L337 ((2,3)-continuant necklace-gcd package).

Verifies, in exact integer arithmetic throughout:

1. The standard-word ladder of log2 3: certified partial quotients
   from an exact rational enclosure; s_0 = (1), s_1 = (2),
   s_j = s_{j-1}^{a_j} s_{j-2}; |s_j| = q_j and E(s_j) = p_j at every
   built level; the level-43 denominator is the corner cell integer.
2. N1: the bilinear concatenation laws for rho AND D on random word
   pairs, and the three-term (2,3)-deformed continuant recursion
   G_j = c_j G_{j-1} + d_j G_{j-2} against direct word evaluation.
3. N2 (ladder closed form): rho_j D_{j-1} - rho_{j-1} D_j =
   (-1)^j 2^{p_j + p_{j-1} - 2}, exact through j = 13 and mod random
   primes through j = 43 (the corner level); the standard-word
   convention shown load-bearing (the lower Christoffel word at the
   same slope gives a different, still 2-3-smooth Wronskian).
4. N5: consecutive ladder determinants exactly coprime and
   rho_j == (-1)^j 2^{p_j+p_{j-1}-2} D_{j-1}^{-1} (mod D_j), exact
   through j = 13.
5. N5-general: the tail recursion t_{i,j} = t_{i,j-1} s_{j-1}^{a_j-1}
   s_{j-2} and the renormalization rho_j == 3^{q_j-q_i} rho_i +
   3^{q_i} rho(t_{i,j}) (mod D_i), exact at every pair
   1 <= i < j <= 13 (78 pairs).
6. N6 instances: gcd(D_i, D_j) | gcd(2^d - 1, 3^d - 1) at
   d = |p_i q_j - p_j q_i| for all pairs i < j <= 13; consecutive
   levels coprime; the first nontrivial ladder instance
   gcd(D_4, D_11) = 23; 929 | D_7 and a non-Christoffel word at the
   (306, 485) cell realizing gcd(rho, D_7) = 929 (the coprimality
   law's Christoffel hypothesis is load-bearing).
7. The conductor reading: gcd(rho(sigma^i s_j), D_j) = 1 at every
   rotation for j <= 8 exhaustively (the ladder instantiation of the
   coprimality law, whose general form and kernel warrant live on
   L375).

Runtime: ~30 s in either mode (--quick trims the rotation sweep,
the mod-p ladder primes, and the random pairs).
"""

import math
import random
import sys

from tools import Checker, evidence_parser, log2_enclosure

Q43 = 205632218873398596256
P43 = 325919355854421968365

ENCLOSURE_BITS = 400
J_EXACT = 13   # exact big-integer checks through this ladder level
J_MODP = 43    # mod-p recursion checks through the corner level


def cf_interval(lo, hi, max_terms=60):
    """Certified partial quotients shared by every x in [lo, hi]."""
    terms = []
    for _ in range(max_terms):
        alo, ahi = int(lo), int(hi)
        if alo != ahi:
            break
        terms.append(alo)
        flo, fhi = lo - alo, hi - ahi
        if flo == 0 or fhi == 0:
            break
        lo, hi = 1 / fhi, 1 / flo
    return terms


def convergents(terms):
    h = [terms[0], terms[0] * terms[1] + 1]
    k = [1, terms[1]]
    for n in range(2, len(terms)):
        h.append(terms[n] * h[-1] + h[-2])
        k.append(terms[n] * k[-1] + k[-2])
    return h, k


def rho(word):
    """Bohm-Sontacchi numerator: sum_i 3^{|w|-1-i} 2^{E_i}."""
    s, e = 0, 0
    for a in word:
        s = 3 * s + (1 << e)
        e += a
    return s


def dd(word):
    """Cycle denominator D(w) = 2^{E(w)} - 3^{|w|}."""
    return 2 ** sum(word) - 3 ** len(word)


def standard_words(terms, j_max):
    """s_0 = (1), s_1 = (2), s_j = s_{j-1}^{a_j} s_{j-2}."""
    words = [(1,), (2,)]
    for j in range(2, j_max + 1):
        words.append(words[j - 1] * terms[j] + words[j - 2])
    return words


def ladder_pair_recursion(terms, h, k, j_max, mod=None):
    """(rho_j, D_j) by the three-term continuant recursion.

    With mod = p, everything is computed mod p with exponents reduced
    mod p - 1 (valid: gcd(6, p) = 1 for the primes used).
    """
    def two(e):
        return pow(2, e % (mod - 1), mod) if mod else 2 ** e

    def three(e):
        return pow(3, e % (mod - 1), mod) if mod else 3 ** e

    rhos = [1, 1]
    dds = [two(1) - three(1), two(2) - three(1)]
    if mod:
        rhos = [r % mod for r in rhos]
        dds = [d % mod for d in dds]
    for j in range(2, j_max + 1):
        a = terms[j]
        c = sum(three((a - 1 - t) * k[j - 1] + k[j - 2]) * two(t * h[j - 1])
                for t in range(a))
        d = two(a * h[j - 1])
        rhos.append(c * rhos[j - 1] + d * rhos[j - 2])
        dds.append(c * dds[j - 1] + d * dds[j - 2])
        if mod:
            rhos[j] %= mod
            dds[j] %= mod
    return rhos, dds


def mech(p, q):
    """Lower Christoffel word of reduced slope p/q in [1, 2]."""
    return tuple((i + 1) * p // q - i * p // q for i in range(q))


def main():
    parser = evidence_parser(__doc__.splitlines()[0])
    args = parser.parse_args()
    checker = Checker()
    rng = random.Random(337)

    # part 1: the ladder
    lo, hi = log2_enclosure(3, ENCLOSURE_BITS)
    terms = cf_interval(lo, hi)
    checker.check('enclosure certifies >= 45 CF terms', len(terms) >= 45)
    h, k = convergents(terms)
    checker.check('level-43 ladder cell is the corner cell',
                  (k[43], h[43]) == (Q43, P43))
    words = standard_words(terms, J_EXACT)
    checker.check(f'|s_j| = q_j and E(s_j) = p_j through j = {J_EXACT}',
                  all(len(words[j]) == k[j] and sum(words[j]) == h[j]
                      for j in range(J_EXACT + 1)))

    # part 2: N1 bilinear laws + the continuant recursion
    n_pairs = 200 if args.quick else 600
    ok = True
    for _ in range(n_pairs):
        u = tuple(rng.randint(1, 4) for _ in range(rng.randint(1, 8)))
        v = tuple(rng.randint(1, 4) for _ in range(rng.randint(1, 8)))
        eu, lv = sum(u), len(v)
        ok = ok and rho(u + v) == 3 ** lv * rho(u) + 2 ** eu * rho(v)
        ok = ok and dd(u + v) == 3 ** lv * dd(u) + 2 ** eu * dd(v)
    checker.check(f'N1: rho and D obey the same bilinear law ({n_pairs} '
                  'random pairs)', ok)
    rhos, dds = ladder_pair_recursion(terms, h, k, J_EXACT)
    checker.check('continuant recursion == direct word evaluation for rho, '
                  f'j <= {J_EXACT}',
                  all(rhos[j] == rho(words[j]) for j in range(J_EXACT + 1)))
    checker.check('continuant recursion == direct word evaluation for D, '
                  f'j <= {J_EXACT}',
                  all(dds[j] == dd(words[j]) for j in range(J_EXACT + 1)))

    # part 3: N2 ladder closed form
    checker.check('N2: rho_j D_{j-1} - rho_{j-1} D_j = (-1)^j '
                  f'2^(p_j + p_(j-1) - 2), exact, j <= {J_EXACT}',
                  all(rhos[j] * dds[j - 1] - rhos[j - 1] * dds[j]
                      == (-1) ** j * 2 ** (h[j] + h[j - 1] - 2)
                      for j in range(1, J_EXACT + 1)))
    n_primes = 6 if args.quick else 20
    primes = []
    cand = 10 ** 6 + 3
    while len(primes) < n_primes:
        if all(cand % f for f in range(2, int(cand ** 0.5) + 1)):
            primes.append(cand)
        cand += 2
    ok = True
    for p in primes:
        rp, dp = ladder_pair_recursion(terms, h, k, J_MODP, mod=p)
        ok = ok and all(
            (rp[j] * dp[j - 1] - rp[j - 1] * dp[j]) % p
            == (-1) ** j * pow(2, (h[j] + h[j - 1] - 2) % (p - 1), p) % p
            for j in range(1, J_MODP + 1))
    checker.check(f'N2 closed form mod {n_primes} primes through the corner '
                  f'level j = {J_MODP}', ok)
    def smooth23(n):
        n = abs(n)
        for f in (2, 3):
            while n % f == 0:
                n //= f
        return n == 1

    ok = True
    for j in range(2, 8):
        w_mech, w_prev = mech(h[j], k[j]), mech(h[j - 1], k[j - 1])
        x_mech = rho(w_mech) * dd(w_prev) - rho(w_prev) * dd(w_mech)
        ok = ok and w_mech != words[j] and smooth23(x_mech) \
            and x_mech != (-1) ** j * 2 ** (h[j] + h[j - 1] - 2)
    checker.check('standard-word convention load-bearing: lower Christoffel '
                  'words at consecutive slopes give a different, still '
                  '2-3-smooth Wronskian (j = 2..7)', ok)

    # part 4: N5 residue closed form
    checker.check(f'consecutive ladder determinants coprime, j <= {J_EXACT}',
                  all(math.gcd(dds[j], dds[j - 1]) == 1
                      for j in range(1, J_EXACT + 1)))
    ok = True
    for j in range(2, J_EXACT + 1):
        m = abs(dds[j])
        inv = pow(dds[j - 1] % m, -1, m)
        ok = ok and rhos[j] % m == (-1) ** j * 2 ** (h[j] + h[j - 1] - 2) \
            * inv % m
    checker.check('N5: rho_j == (-1)^j 2^(p_j+p_(j-1)-2) D_(j-1)^(-1) '
                  f'(mod D_j), j <= {J_EXACT}', ok)

    # part 5: N5-general - tails and renormalization
    ok_prefix, ok_tail, ok_renorm = True, True, True
    tails = {}
    for j in range(2, J_EXACT + 1):
        for i in range(1, j):
            ok_prefix = ok_prefix and words[j][:k[i]] == words[i]
            tails[(i, j)] = words[j][k[i]:]
    for j in range(3, J_EXACT + 1):
        for i in range(1, j - 1):
            expect = (tails[(i, j - 1)]
                      + words[j - 1] * (terms[j] - 1) + words[j - 2])
            ok_tail = ok_tail and tails[(i, j)] == expect
    for (i, j), t in tails.items():
        m = abs(dds[i])
        ok_renorm = ok_renorm and rhos[j] % m == \
            (3 ** (k[j] - k[i]) * rhos[i] + 3 ** k[i] * rho(t)) % m
    checker.check('N5-general: s_i is a prefix of s_j at every pair '
                  f'1 <= i < j <= {J_EXACT}', ok_prefix)
    checker.check('N5-general: tail recursion t_(i,j) = t_(i,j-1) '
                  's_(j-1)^(a_j - 1) s_(j-2)', ok_tail)
    checker.check('N5-general: rho_j == 3^(q_j - q_i) rho_i + 3^(q_i) '
                  f'rho(t_(i,j)) (mod D_i), all {len(tails)} pairs',
                  ok_renorm)

    # part 6: N6 instances
    ok = True
    for j in range(1, J_EXACT + 1):
        for i in range(1, j):
            g = math.gcd(dds[i], dds[j])
            d = abs(h[i] * k[j] - h[j] * k[i])
            ok = ok and (2 ** d - 1) % g == 0 and (3 ** d - 1) % g == 0
            if j == i + 1:
                ok = ok and g == 1
    checker.check('N6: gcd(D_i, D_j) | gcd(2^d - 1, 3^d - 1) at the slope '
                  f'determinant, all pairs i < j <= {J_EXACT}; consecutive '
                  'coprime', ok)
    checker.check('first nontrivial ladder instance gcd(D_4, D_11) = 23',
                  math.gcd(dds[4], dds[11]) == 23)
    checker.check('929 | D_7',
                  (pow(2, h[7], 929) - pow(3, k[7], 929)) % 929 == 0)
    hit = None
    w = list(words[7])
    for _ in range(200000):
        rng.shuffle(w)
        r = 0
        e = 0
        for a in w:
            r = (3 * r + pow(2, e, 929)) % 929
            e += a
        if r == 0:
            hit = tuple(w)
            break
    checker.check('a non-Christoffel word at the (306, 485) cell with '
                  '929 | rho exists (Christoffel hypothesis load-bearing)',
                  hit is not None and hit != words[7]
                  and math.gcd(rho(hit), dds[7]) % 929 == 0)

    # part 7: the conductor reading at the ladder (rotations exhaustive)
    j_rot = 7 if args.quick else 8
    ok = True
    for j in range(1, j_rot + 1):
        w = words[j]
        m = abs(dds[j])
        if m == 1:
            continue
        for r in range(len(w)):
            ok = ok and math.gcd(rho(w[r:] + w[:r]), m) == 1
    checker.check('conductor maximality on the ladder: gcd(rho, D_j) = 1 at '
                  f'every rotation, j <= {j_rot} exhaustive', ok)

    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
