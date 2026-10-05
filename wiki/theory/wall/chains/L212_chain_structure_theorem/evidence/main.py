#!/usr/bin/env python3
"""Evidence for L212 (chain-structure theorem).

What this checks
----------------
1. Soundness: every INTO-1 chain found by the backward walk at
   r <= 4, E <= 20 (both signs; 205 at c = +1, 217 at c = -1,
   422 total) forward-replays exactly under the charter map with
   full extraction, satisfies the margin identity
   2^E - 3^r v_0 = c rho, and carries the word-formula rho.
2. Determination (Theorem D): the 2-adic peel reconstructs every
   chain's word from (r, E, rho), and no (r, E, c) class contains
   two chains with equal rho.
3. Realization tower (Theorem T): over ALL 6195 composition words
   per sign (12390 both signs summed; r <= 4, E <= 20), the words
   accepted by the suffix congruence tower are EXACTLY the words of
   backward-walk chains -- set equality, and the tower's explicit
   v_i formula matches the walk's values.
4. Uniformity strip (full mode): the same set equality on a fresh
   r = 4 strip out to E <= 24 (10626 words per sign, 21252 both) --
   a belt for the extended sweeps in the L213/L214 evidence.
5. Residue collapse (Theorem V): on every chain, v_0 mod 2^k for
   k <= 6 is recovered by the unconditional formula, by the
   simplified formula exactly when k <= E, and v_0 mod 3^j (j <= 2)
   by the excess-congruence formula; v_0 = (2^E - c rho)/3^r
   exactly. Only-there probe: the simplified form FAILS at every
   k in (E, E + 6] on every chain -- the (V.1) fence is two-sided.
6. Anchor identity (Corollary A): v_0 == -1 mod 2^k iff
   rho == c 3^r mod 2^k on every chain (k <= min(E, 6)); the 14
   in-cap bar-attaining +1 chains all sit on the anchor at
   k = min(r, 6) and OFF it at k = r + 1 -- the cap is sharp.
7. Class census of the r <= 4, E <= 20 table: 55 realized classes
   at c = +1, 58 at c = -1; 43 classes realized at both signs, all
   43 with mu_+ != mu_-, 27 one-sign-only; the r <= 3, E <= 14
   minima re-derived and compared against the 55 pinned literal
   rows below, with two headline witnesses replayed.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.15 s (--quick), ~0.6 s (default = full; the extra cost
is the r = 4, E <= 24 uniformity strip).
"""

import sys
from itertools import combinations

from tools import Checker, evidence_parser

RMAX, EMAX = 4, 20
STRIP_E = 24  # full-mode r = 4 uniformity strip cap

# ------------------------------------------------------- primitives


def v2(n):
    """2-adic valuation of a nonzero integer."""
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def charter_step(v, c):
    """One charter block at q = 3, sign c, on odd v: (next odd, e)."""
    m = 3 * v + c
    e = v2(m)
    return m >> e, e


def rho_of(word):
    """rho(V) = sum_i 3^{r-1-i} 2^{E_{i-1}} in ORBIT order."""
    r = len(word)
    total, prefix = 0, 0
    for i, e in enumerate(word):
        total += 3 ** (r - 1 - i) * 2 ** prefix
        prefix += e
    return total


def backward_chains(c, rmax, emax):
    """All realized INTO-1 chains at sign c with r <= rmax, E <= emax:
    map word -> value list [v_0, ..., v_r = 1], by the backward walk
    (predecessor of odd w along letter e is (2^e w - c)/3 when odd
    positive integral; full extraction is then automatic)."""
    found = {}
    stack = [((), [1], 0)]  # (word-so-far reversed, values, E-so-far)
    while stack:
        word_rev, vals, e_tot = stack.pop()
        if len(word_rev) >= rmax:
            continue
        w = vals[0]
        for e in range(1, emax - e_tot + 1):
            num = 2 ** e * w - c
            if num % 3:
                continue
            v = num // 3
            if v < 1 or v % 2 == 0:
                continue
            new = (word_rev + (e,), [v] + vals, e_tot + e)
            found[tuple(reversed(new[0]))] = new[1]
            stack.append(new)
    return found


def peel(r, E, rho):
    """Theorem D's 2-adic peel: (r, E, rho) -> word, or None."""
    if r == 1:
        return (E,) if rho == 1 else None
    prefix_sums = []
    R = rho - 3 ** (r - 1)
    for i in range(1, r):
        if R <= 0:
            return None
        Eprev = v2(R)
        prefix_sums.append(Eprev)
        R -= 3 ** (r - 1 - i) * 2 ** Eprev
    if R != 0:
        return None
    word = [prefix_sums[0]]
    for i in range(1, r - 1):
        word.append(prefix_sums[i] - prefix_sums[i - 1])
    word.append(E - prefix_sums[-1])
    return tuple(word) if all(e >= 1 for e in word) else None


def tower_ok(word, c):
    """Theorem T's suffix congruence tower on a positive-letter word."""
    r = len(word)
    for i in range(r):
        suffix = word[i:]
        s_i = sum(suffix)
        mod = 3 ** (r - i)
        if pow(2, s_i, mod) != (c * rho_of(suffix)) % mod:
            return False
    return True


def tower_values(word, c):
    """Theorem T's explicit v_i = (2^{S_i} - c rho_i)/3^{r-i}, plus
    the closing 1."""
    r = len(word)
    vals = []
    for i in range(r):
        suffix = word[i:]
        vals.append((2 ** sum(suffix) - c * rho_of(suffix)) // 3 ** (r - i))
    return vals + [1]


def compositions(E, r):
    """All words of r positive letters summing to E, via cut points."""
    for cuts in combinations(range(1, E), r - 1):
        prev, word = 0, []
        for cut in cuts:
            word.append(cut - prev)
            prev = cut
        word.append(E - prev)
        yield tuple(word)


# ------------------------------------------- pinned literal tables

BAR = {r: 3 ** r - 2 ** r for r in range(1, 9)}

# The r <= 3, E <= 14 class minima (55 rows), re-derived in check 7.
AUDIT_MIN = {
    +1: {(1, 2): 1, (1, 4): 1, (1, 6): 1, (1, 8): 1, (1, 10): 1,
         (1, 12): 1, (1, 14): 1,
         (2, 4): 7, (2, 5): 5, (2, 6): 19, (2, 7): 11, (2, 8): 67,
         (2, 9): 35, (2, 10): 7, (2, 11): 5, (2, 12): 19, (2, 13): 11,
         (2, 14): 67,
         (3, 6): 37, (3, 7): 47, (3, 8): 121, (3, 9): 53, (3, 10): 79,
         (3, 11): 23, (3, 12): 19, (3, 13): 65, (3, 14): 49},
    -1: {(1, 1): 1, (1, 3): 1, (1, 5): 1, (1, 7): 1, (1, 9): 1,
         (1, 11): 1, (1, 13): 1,
         (2, 2): 5, (2, 4): 11, (2, 6): 35, (2, 7): 7, (2, 8): 5,
         (2, 9): 19, (2, 10): 11, (2, 11): 67, (2, 12): 35,
         (2, 13): 7, (2, 14): 5,
         (3, 3): 19, (3, 5): 49, (3, 7): 169, (3, 8): 149, (3, 9): 271,
         (3, 10): 29, (3, 11): 31, (3, 12): 89, (3, 13): 97,
         (3, 14): 329},
}
WITNESS_SPOTS = {  # headline minima witnesses (c, r, E): (v_0, word)
    (+1, 2, 10): (113, (2, 8)),
    (+1, 3, 12): (151, (1, 1, 10)),
    (-1, 3, 3): (1, (1, 1, 1)),
    (-1, 3, 10): (39, (2, 1, 7)),
}


# ------------------------------------------------------------- main

def main():
    arguments = evidence_parser(
        'Verify L212: soundness, determination, realization tower, '
        'residue collapse, anchor identity, and the class census on '
        'the r <= 4, E <= 20 INTO-1 chain table.').parse_args()
    checker = Checker()

    chains = {c: backward_chains(c, RMAX, EMAX) for c in (+1, -1)}

    # 1 -- soundness: replay, margin identity, word-formula rho
    ok = len(chains[+1]) == 205 and len(chains[-1]) == 217
    for c in (+1, -1):
        for word, vals in chains[c].items():
            r, E, rho = len(word), sum(word), rho_of(word)
            v = vals[0]
            for i, e in enumerate(word):  # forward replay
                nxt, ee = charter_step(v, c)
                ok = ok and ee == e and nxt == vals[i + 1]
                v = nxt
            ok = ok and vals[-1] == 1
            ok = ok and 2 ** E - 3 ** r * vals[0] == c * rho
    checker.check(
        'soundness: 205 + 217 = 422 backward-walk chains (r <= 4, '
        'E <= 20, both signs) forward-replay exactly, margin identity '
        'and word-formula rho on each', ok)

    # 2 -- determination: peel + no duplicate rho per class
    ok = True
    classes = {c: {} for c in (+1, -1)}
    for c in (+1, -1):
        for word, vals in chains[c].items():
            r, E, rho = len(word), sum(word), rho_of(word)
            ok = ok and peel(r, E, rho) == word
            classes[c].setdefault((r, E), []).append((rho, vals[0], word))
        for rows in classes[c].values():
            rhos = [row[0] for row in rows]
            ok = ok and len(rhos) == len(set(rhos))
    checker.check(
        'determination: the 2-adic peel reconstructs all 422 words '
        'from (r, E, rho); zero duplicate rho within any class', ok)

    # 3 -- tower <=> realization, exact set equality
    ok, n_words = True, 0
    for c in (+1, -1):
        accepted = set()
        for r in range(1, RMAX + 1):
            for E in range(r, EMAX + 1):
                for word in compositions(E, r):
                    n_words += 1
                    if tower_ok(word, c):
                        accepted.add(word)
                        ok = (ok and word in chains[c]
                              and tower_values(word, c) == chains[c][word])
        ok = ok and accepted == set(chains[c])
    checker.check(
        f'realization tower: {n_words} composition words swept (must '
        'be 12390); tower-accepted = backward-walk set exactly, both '
        'signs; explicit v_i formula matches on every accepted word',
        ok and n_words == 12390)

    # 4 -- r = 4 uniformity strip to E <= 24 (full mode only)
    if not arguments.quick:
        ok, n_words = True, 0
        for c in (+1, -1):
            strip = backward_chains(c, RMAX, STRIP_E)
            strip4 = {w for w in strip if len(w) == 4}
            accepted = set()
            for E in range(4, STRIP_E + 1):
                for word in compositions(E, 4):
                    n_words += 1
                    if tower_ok(word, c):
                        accepted.add(word)
            ok = ok and accepted == strip4
        checker.check(
            f'uniformity strip r = 4, E <= {STRIP_E}: {n_words} words '
            '(must be 21252); tower == fresh backward enumeration, '
            'both signs', ok and n_words == 21252)

    # 5 -- residue collapse (Theorem V), k <= 6, j <= 2
    ok = True
    for c in (+1, -1):
        for word, vals in chains[c].items():
            r, E, rho = len(word), sum(word), rho_of(word)
            v0 = vals[0]
            ok = ok and v0 == (2 ** E - c * rho) // 3 ** r
            for k in range(1, 7):
                m = 2 ** k
                inv3r = pow(3 ** r, -1, m)
                ok = ok and v0 % m == (inv3r * (2 ** E - c * rho)) % m
                if k <= E:  # simplified form, exactly its range
                    ok = ok and v0 % m == (-c * inv3r * rho) % m
            for k in range(E + 1, E + 7):  # (V.1) only-there: the
                m = 2 ** k                 # simplified form FAILS past
                inv3r = pow(3 ** r, -1, m)  # the k <= E fence
                ok = ok and v0 % m != (-c * inv3r * rho) % m
            for j in (1, 2):
                m = 3 ** (r + j)
                ok = ok and v0 % 3 ** j == ((2 ** E - c * rho) % m) // 3 ** r
    checker.check(
        'residue collapse: v_0 mod 2^k (k <= 6; unconditional + '
        'simplified-for-k<=E forms, simplified FAILING at every '
        'E < k <= E + 6), v_0 mod 3^j (j <= 2), and exact v_0 '
        'recovered from (r, E, rho, c) on every chain', ok)

    # 6 -- anchor identity + bar-attainers on the anchor
    ok, n_bar = True, 0
    for c in (+1, -1):
        for word, vals in chains[c].items():
            r, E, rho = len(word), sum(word), rho_of(word)
            v0 = vals[0]
            for k in range(1, min(E, 6) + 1):
                m = 2 ** k
                ok = ok and ((v0 % m == m - 1)
                             == (rho % m == (c * 3 ** r) % m))
            if c == +1 and rho == BAR[r]:
                n_bar += 1
                k = min(r, 6)
                ok = ok and v0 % 2 ** k == 2 ** k - 1
                m = 2 ** (r + 1)  # the k <= r cap is sharp
                ok = ok and v0 % m != m - 1
    checker.check(
        'anchor identity on every chain (k <= min(E, 6)); '
        f'{n_bar} bar-attaining +1 chains (must be 14), each with '
        'v_0 == -1 mod 2^min(r, 6) and v_0 != -1 mod 2^(r+1)',
        ok and n_bar == 14)

    # 7 -- class census + pinned minima table + witness replays
    mu = {c: {key: min(row[0] for row in rows)
              for key, rows in classes[c].items()} for c in (+1, -1)}
    both = set(mu[+1]) & set(mu[-1])
    diff = {key for key in both if mu[+1][key] != mu[-1][key]}
    only = set(mu[+1]) ^ set(mu[-1])
    ok = (len(mu[+1]), len(mu[-1])) == (55, 58)
    ok = ok and (len(both), len(diff), len(only)) == (43, 43, 27)
    for c in (+1, -1):  # the pinned r <= 3, E <= 14 minima
        derived = {key: m for key, m in mu[c].items()
                   if key[0] <= 3 and key[1] <= 14}
        ok = ok and derived == AUDIT_MIN[c]
    for (c, r, E), (v0, word) in WITNESS_SPOTS.items():
        rows = classes[c][(r, E)]
        best = min(rows)
        ok = ok and best == (mu[c][(r, E)], v0, word)
    checker.check(
        'census: 55 / 58 realized classes; (both, differing-minima, '
        'one-sign-only) = (43, 43, 27); the 55 pinned r <= 3, E <= 14 '
        'minima re-derived exactly; witness spots replayed', ok)

    print(f'FENCES: r <= {RMAX}, E <= {EMAX} primary; k <= 6; j <= 2; '
          f'r = 4 strip to E <= {STRIP_E} in full mode. Enumeration '
          'checks the proofs; the theorems carry the load (L212).')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
