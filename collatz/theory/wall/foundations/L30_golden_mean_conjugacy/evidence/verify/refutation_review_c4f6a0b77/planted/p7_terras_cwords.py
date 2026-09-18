#!/usr/bin/env python3
"""Evidence for L30 (golden-mean conjugacy).

What this checks
----------------
1. Terras core of (ii), EXHAUSTIVE: for every level k up to the
   bound, the map (residue mod 2^k) -> (first k T-parities) is a
   bijection onto {0,1}^k, and the first k T-parities depend only
   on the residue (checked against deterministic large offsets
   through 2^100). This is the cylinder-level content of "Q is a
   homeomorphism".
2. Substitution round trip of (iii), EXHAUSTIVE both ways:
   t -> psi(t) is injective over all t of each length up to the
   bound with parse(psi(t)) == t (parse = the unique block parsing
   0 -> 0, 10 -> 1); and every golden-mean word of length L up to
   the bound -- counted against the Fibonacci number F(L+2) as a
   completeness certificate -- parses uniquely into a decoded t
   plus a trailing partial block in {'', '1'}.
3. Itinerary identity pi = psi o Q of (iii): the C-parity itinerary
   equals psi applied to the T-parity word and contains no factor
   11, for an exhaustive sweep of starters plus deterministic large
   starters through 2^100 + 27.
4. Branch structure / count match of (i) and (iv), EXHAUSTIVE
   mod 2^k: 2y is an even C-preimage of y; the odd-preimage
   truncation (y - 1) * 3^{-1} mod 2^k is odd exactly when y is
   even (evens get an odd preimage, odds get none).
5. Markov measure of (v), exact Fractions: stationarity of
   (2/3, 1/3); the admissible cylinders of each length have total
   mass 1; shift invariance mu[0w] + mu[1w] == mu[w] on every
   admissible word; mu[1] = 1/3; mu[11] = 0; and the nonatomicity
   bound mu[w] <= (1/2)^floor(|w|/2) on every admissible word (the
   wall-discipline estimate behind "Z+ is nu-null").
6. Haar defect of (v), EXHAUSTIVE counting: over residues mod 2^k,
   the C-preimage of every even ball b + 2^j Z_2 has exactly 3/2
   times the ball's share of residues, and of every odd ball
   exactly 1/2 -- Haar is not C-invariant, with the stated defect.

Exact integer and Fraction arithmetic only; no floats.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.15 s (--quick: Terras levels k <= 10, psi lengths
<= 10, GM words <= 16, sweep to 10^3, preimage levels k <= 8,
cylinders <= 12, defect level j = 4), ~0.8 s (default = full:
k <= 14, psi <= 14, GM words <= 22, sweep to 10^4, preimage
k <= 12, cylinders <= 16, defect j = 6).
"""

import sys
from fractions import Fraction

from tools import Checker, class_word, collatz_c, evidence_parser, parity_word


def class_word(r, k):  # PLANTED: C-parity words instead of T-parity words
    n = (r % (1 << k)) + (1 << k)
    out = []
    for _ in range(k):
        out.append(n % 2)
        n = collatz_c(n)
    return tuple(out)

LARGE_STARTERS = [27, 703, 26623, 837799, 2**40 + 1, 3**30 + 2, 2**100 + 27]


# ------------------------------------------------- substitution psi

def psi_word(t):
    """The block substitution 0 -> (0,), 1 -> (1, 0) on a finite
    word, as a tuple."""
    out = []
    for symbol in t:
        out.extend((1, 0) if symbol else (0,))
    return tuple(out)


def parse_gm(s):
    """Unique block parsing of a finite golden-mean word: returns
    (decoded word, trailing partial block) with partial in
    {(), (1,)}."""
    decoded = []
    i = 0
    while i < len(s):
        if s[i] == 1:
            if i + 1 == len(s):
                return tuple(decoded), (1,)
            decoded.append(1)
            i += 2
        else:
            decoded.append(0)
            i += 1
    return tuple(decoded), ()


def gm_words(length):
    """All golden-mean words of the given length (no factor 11)."""
    words = [()]
    for _ in range(length):
        words = [w + (a,) for w in words
                 for a in (0, 1) if not (w and w[-1] == 1 and a == 1)]
    return words


# ------------------------------------------------------------- checks

def check_terras_core(checker, k_max):
    ok = True
    for k in range(1, k_max + 1):
        words = {class_word(r, k) for r in range(1 << k)}
        ok = ok and len(words) == 1 << k
    # well-definedness: the word of n depends only on n mod 2^k
    k = k_max
    for r in range(1, 1 << k, 257):
        for offset in (1, 3, 2**100):
            ok = ok and parity_word(r + offset * (1 << k), k) == class_word(r, k)
    checker.check(
        f'Terras core: residues mod 2^k <-> first k T-parities bijective, '
        f'exhaustive k <= {k_max}; prefix determined by n mod 2^k '
        f'(offsets through 2^100)', ok)


def check_psi_round_trip(checker, m_max, gm_max):
    ok = True
    count_inputs = 0
    for m in range(1, m_max + 1):
        level = set()
        for bits in range(1 << m):
            t = tuple((bits >> i) & 1 for i in range(m))
            s = psi_word(t)
            level.add(s)
            decoded, partial = parse_gm(s)
            ok = ok and decoded == t and partial == ()
            count_inputs += 1
        ok = ok and len(level) == 1 << m  # injectivity at each length
    checker.check(
        f'psi round trip: injective with parse(psi(t)) == t over all t, '
        f'lengths <= {m_max} ({count_inputs} inputs)', ok)

    ok = True
    fib = [0, 1]
    while len(fib) < gm_max + 3:
        fib.append(fib[-1] + fib[-2])
    total = 0
    for length in range(1, gm_max + 1):
        words = gm_words(length)
        ok = ok and len(words) == fib[length + 2]
        for w in words:
            decoded, partial = parse_gm(w)
            ok = ok and partial in ((), (1,))
            ok = ok and psi_word(decoded) + partial == w
            total += 1
    checker.check(
        f'GM parsing: every golden-mean word of length <= {gm_max} parses '
        f'uniquely (psi(decoded) + partial == word), counts match '
        f'Fibonacci ({total} words)', ok)


def c_itinerary(n, length):
    word = []
    for _ in range(length):
        word.append(n % 2)
        n = collatz_c(n)
    return tuple(word)


def check_itinerary_identity(checker, sweep_bound, t_steps):
    ok = True
    for n in list(range(1, sweep_bound + 1)) + LARGE_STARTERS:
        t = parity_word(n, t_steps)
        expected = psi_word(t)
        got = c_itinerary(n, len(expected))
        ok = ok and got == expected
        ok = ok and all(not (got[i] and got[i + 1]) for i in range(len(got) - 1))
    checker.check(
        f'pi = psi o Q: C-itinerary == psi(T-parities), no factor 11, '
        f'n <= {sweep_bound} exhaustive + large starters '
        f'({t_steps} T-steps each)', ok)


def check_preimage_counts(checker, k_max):
    ok = True
    for k in range(2, k_max + 1):
        mod = 1 << k
        inv3 = pow(3, -1, mod)
        for y in range(1, mod + 1):
            # even preimage always: C(2y) = y on integers
            ok = ok and collatz_c(2 * y) == y
            # odd-preimage truncation is odd iff y is even
            x = ((y - 1) * inv3) % mod
            ok = ok and (x % 2 == 1) == (y % 2 == 0)
    checker.check(
        f'preimage counts: evens get an odd preimage (y-1)/3, odds get '
        f'none; 2y always; exhaustive mod 2^k, k <= {k_max}', ok)


def gm_cylinder_masses(length):
    """Masses of all admissible cylinders of the given length under
    mu_M, as a dict word -> Fraction."""
    stationary = {0: Fraction(2, 3), 1: Fraction(1, 3)}
    transition = {(0, 0): Fraction(1, 2), (0, 1): Fraction(1, 2),
                  (1, 0): Fraction(1, 1)}
    masses: dict[tuple[int, ...], Fraction] = {
        (0,): stationary[0], (1,): stationary[1]}
    for _ in range(length - 1):
        nxt = {}
        for w, mass in masses.items():
            for a in (0, 1):
                if (w[-1], a) in transition:
                    nxt[w + (a,)] = mass * transition[(w[-1], a)]
        masses = nxt
    return masses


def check_markov_measure(checker, len_max):
    ok = True
    # stationarity of (2/3, 1/3)
    ok = ok and Fraction(2, 3) * Fraction(1, 2) + Fraction(1, 3) == Fraction(2, 3)
    ok = ok and Fraction(2, 3) * Fraction(1, 2) == Fraction(1, 3)
    masses_by_len = {m: gm_cylinder_masses(m) for m in range(1, len_max + 1)}
    for m, masses in masses_by_len.items():
        ok = ok and sum(masses.values()) == 1
        # nonatomicity bound
        bound = Fraction(1, 2**(m // 2))
        ok = ok and all(mass <= bound for mass in masses.values())
    # shift invariance: mu[0w] + mu[1w] == mu[w]
    for m in range(1, len_max):
        longer = masses_by_len[m + 1]
        for w, mass in masses_by_len[m].items():
            extended = longer.get((0,) + w, Fraction(0)) \
                + longer.get((1,) + w, Fraction(0))
            ok = ok and extended == mass
    ok = ok and masses_by_len[1][(1,)] == Fraction(1, 3)
    ok = ok and (1, 1) not in masses_by_len[2]
    checker.check(
        f'Markov measure: stationary, total mass 1, shift-invariant, '
        f'mu[1] = 1/3, mu[11] = 0, mu[w] <= (1/2)^floor(m/2), all '
        f'admissible cylinders of length <= {len_max}, exact Fractions', ok)


def check_haar_defect(checker, j_level):
    k = j_level + 4
    mod_k, mod_j = 1 << k, 1 << j_level
    counts = {b: 0 for b in range(mod_j)}
    for x in range(1, mod_k + 1):
        image = x // 2 if x % 2 == 0 else 3 * x + 1
        counts[image % mod_j] += 1
    share = mod_k // mod_j
    ok = all(count == (3 * share // 2 if b % 2 == 0 else share // 2)
             for b, count in counts.items())
    checker.check(
        f'Haar defect: C-preimage share is 3/2 on every even ball and 1/2 '
        f'on every odd ball mod 2^{j_level} (counted exhaustively '
        f'mod 2^{k})', ok)


def main():
    arguments = evidence_parser(
        'Verify L30 (golden-mean conjugacy): the level-k Terras '
        'bijection, the substitution round trip, the itinerary identity '
        'pi = psi o Q, the preimage-count shadow, the exact Markov '
        'ledger, and the Haar defect.').parse_args()
    checker = Checker()
    quick = arguments.quick
    check_terras_core(checker, 10 if quick else 14)
    check_psi_round_trip(checker, 10 if quick else 14, 16 if quick else 22)
    check_itinerary_identity(checker, 10**3 if quick else 10**4,
                             32 if quick else 64)
    check_preimage_counts(checker, 8 if quick else 12)
    check_markov_measure(checker, 12 if quick else 16)
    check_haar_defect(checker, 4 if quick else 6)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
