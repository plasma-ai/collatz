#!/usr/bin/env python3
"""Evidence for L216 (Direction-B confinement).

What this checks
----------------
1. Lemma O + Lemma P on all 422 primary chains (r <= 4, E <= 20,
   both signs): rho is odd, and the last letter is even exactly at
   c = +1, odd exactly at c = -1.
2. Lemma U on all primary chains: rho <= 2^{E-r} bar_3(r).
3. Theorem D46/D48 window arithmetic (exact, cap-free given the
   minima): -2^6 == 17 and -2^8 == 68 (mod 81); the residue-17
   lattice misses [128, 179) (nearest members 98, 179), and the
   only residue-68 member of [512, 635) is 554, which is even.
4. (full mode) The extended sweep (caps r = 2: E <= 40, r = 3:
   E <= 40, r = 4: E <= 45; 319310 words): the parity-sharpened
   blocked floor rho* >= 2^{E+1} on all 2370 blocked +1 chains at
   partner classes; mu_-(4, 6) = 179 and mu_-(4, 8) = 635; the
   Dbar identity mu_+(r, E + delta_3(r)) = mu_-(r, E) = bar_3(r)
   on all 11 in-cap bar-attaining -1 classes; the census -- every
   one of the 113 in-cap realized -1 classes closed by exactly one
   mechanism, split 37 (r <= 2) + 4 (bar-attaining, r >= 3) + 70
   (non-very-high, r >= 3 non-bar) + 2 (window-lattice); and the
   consistency sweep: 0 blocked mu-undercuts anywhere in caps.

FENCES: primary r <= 4, E <= 20; extended caps in full mode;
r = 5 (delta = 81) checked NOWHERE; residual membership beyond
caps unexplored. The uncapped closures are theorems; enumeration
instantiates them.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.8 s (default = full; the extra cost
is the 319310-word extended tower sweep).
"""

import sys
from itertools import combinations

from tools import Checker, evidence_parser

RMAX, EMAX = 4, 20
ECAP = {2: 40, 3: 40, 4: 45}  # extended caps (full mode)

# ------------------------------------------------------- primitives


def v2(n):
    """2-adic valuation of a nonzero integer."""
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def rho_of(word):
    """rho(V) = sum_i 3^{r-1-i} 2^{E_{i-1}} in ORBIT order."""
    r = len(word)
    total, prefix = 0, 0
    for i, e in enumerate(word):
        total += 3 ** (r - 1 - i) * 2 ** prefix
        prefix += e
    return total


def tower_ok(word, c):
    """The L212 suffix congruence tower on a positive-letter word."""
    r = len(word)
    for i in range(r):
        suffix = word[i:]
        mod = 3 ** (r - i)
        if pow(2, sum(suffix), mod) != (c * rho_of(suffix)) % mod:
            return False
    return True


def backward_words(c, rmax, emax):
    """All realized INTO-1 words at sign c, r <= rmax, E <= emax."""
    found = set()
    stack = [((), 1, 0)]
    while stack:
        word_rev, w, e_tot = stack.pop()
        if len(word_rev) >= rmax:
            continue
        for e in range(1, emax - e_tot + 1):
            num = 2 ** e * w - c
            if num % 3:
                continue
            v = num // 3
            if v < 1 or v % 2 == 0:
                continue
            new = (word_rev + (e,), v, e_tot + e)
            found.add(tuple(reversed(new[0])))
            stack.append(new)
    return found


def compositions(E, r):
    """All words of r positive letters summing to E."""
    for cuts in combinations(range(1, E), r - 1):
        prev, word = 0, []
        for cut in cuts:
            word.append(cut - prev)
            prev = cut
        word.append(E - prev)
        yield tuple(word)


# ------------------------------------------------------------- main

def main():
    arguments = evidence_parser(
        'Verify L216: Lemmas O/P/U on the primary enumeration, the '
        'window-lattice closures of (4, 6) and (4, 8), and in full '
        'mode the sharpened blocked floor, the Dbar identity, the '
        '113-class census, and the 0-undercut sweep.').parse_args()
    checker = Checker()

    words = {c: backward_words(c, RMAX, EMAX) for c in (+1, -1)}
    n_chains = sum(len(words[c]) for c in (+1, -1))

    # 1 -- Lemmas O and P
    ok = n_chains == 422
    for c in (+1, -1):
        for word in words[c]:
            ok = ok and rho_of(word) % 2 == 1
            ok = ok and word[-1] % 2 == (0 if c == +1 else 1)
    checker.check(
        f'Lemmas O + P on all {n_chains} primary chains (must be '
        '422): rho odd; last letter even at c = +1, odd at c = -1',
        ok)

    # 2 -- Lemma U
    ok = True
    for c in (+1, -1):
        for word in words[c]:
            r, E = len(word), sum(word)
            ok = ok and rho_of(word) * 2 ** r <= \
                2 ** E * (3 ** r - 2 ** r)
    checker.check(
        'Lemma U on all primary chains: rho <= 2^(E-r) bar_3(r)',
        ok)

    # 3 -- D46/D48 window arithmetic
    ok = (-2 ** 6) % 81 == 17 and (-2 ** 8) % 81 == 68
    win46 = [x for x in range(128, 179) if x % 81 == 17]
    near46 = [x for x in range(0, 300) if x % 81 == 17]
    ok = ok and win46 == [] and 98 in near46 and 179 in near46
    win48 = [x for x in range(512, 635) if x % 81 == 68]
    ok = ok and win48 == [554] and 554 % 2 == 0
    checker.check(
        'D46/D48 windows: -2^6 == 17, -2^8 == 68 (mod 81); residue '
        '17 misses [128, 179) (nearest members 98, 179); the only '
        'residue-68 member of [512, 635) is 554, even -- both '
        'candidate sets empty given Lemma O', ok)

    # 4 -- extended sweep (full mode)
    if not arguments.quick:
        ext = {c: {} for c in (+1, -1)}
        n_words = 0
        for c in (+1, -1):
            for r, ecap in ECAP.items():
                for E in range(r, ecap + 1):
                    for word in compositions(E, r):
                        n_words += 1
                        if tower_ok(word, c):
                            ext[c].setdefault((r, E), []).append(word)
        mu = {c: {key: min(rho_of(w) for w in rows)
                  for key, rows in ext[c].items()} for c in (+1, -1)}
        ok = n_words == 319310
        ok = ok and mu[-1][(4, 6)] == 179 and mu[-1][(4, 8)] == 635
        # sharpened floor on every blocked +1 partner chain
        n_blocked = undercuts = 0
        for (r, E), m_minus in mu[-1].items():
            delta = 3 ** (r - 1)
            partner = (r, E + delta)
            if partner[1] > ECAP[r] or partner not in ext[+1]:
                continue
            for word in ext[+1][partner]:
                if word[-1] <= delta:
                    n_blocked += 1
                    rho = rho_of(word)
                    ok = ok and rho >= 2 ** (E + 1)
                    undercuts += rho < m_minus
        # Dbar identity on bar-attaining -1 classes
        n_bar = 0
        for (r, E), m_minus in mu[-1].items():
            bar = 3 ** r - 2 ** r
            if m_minus != bar:
                continue
            n_bar += 1
            partner = (r, E + 3 ** (r - 1))
            if partner[1] <= ECAP[r] and partner in mu[+1]:
                ok = ok and mu[+1][partner] == bar
        # census: each -1 class closed by exactly one mechanism
        census = {'r<=2': 0, 'bar': 0, 'nvh': 0, 'window': 0}
        for (r, E), m_minus in mu[-1].items():
            bar = 3 ** r - 2 ** r
            if r <= 2:
                census['r<=2'] += 1
            elif m_minus == bar:
                census['bar'] += 1
            elif m_minus <= 2 ** (E + 1):
                census['nvh'] += 1
            else:
                census['window'] += 1
                ok = ok and (r, E) in ((4, 6), (4, 8))
        counts = (census['r<=2'], census['bar'], census['nvh'],
                  census['window'])
        checker.check(
            f'extended sweep: {n_words} words (must be 319310); '
            f'sharpened floor rho* >= 2^(E+1) on all {n_blocked} '
            'blocked +1 partner chains (must be 2370); '
            'mu_-(4, 6) = 179, mu_-(4, 8) = 635; Dbar identity on '
            f'all {n_bar} bar-attaining -1 classes (must be 11); '
            f'census {counts} = (37, 4, 70, 2), total 113, the only '
            f'window classes (4, 6) and (4, 8); {undercuts} blocked '
            'mu-undercuts (must be 0)',
            ok and n_blocked == 2370 and n_bar == 11
            and counts == (37, 4, 70, 2) and sum(counts) == 113
            and undercuts == 0)

    print('FENCES: primary r <= 4, E <= 20; extended caps '
          f'{ECAP} in full mode; r = 5 (delta = 81) checked '
          'NOWHERE; residual membership beyond caps unexplored '
          '(L216).')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
