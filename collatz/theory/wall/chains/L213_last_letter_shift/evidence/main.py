#!/usr/bin/env python3
"""Evidence for L213 (last-letter shift).

What this checks
----------------
1. Lemma L (r <= 6): the solution set of 2^x == -1 mod 3^r within
   one full period is exactly the AP x == 3^{r-1} mod 2 * 3^{r-1}
   (minimal element delta_3(r)), and the level transfer
   2^{delta_3(r)} == -1 mod 3^s holds for every s <= r.
2. Theorem S chain-by-chain (r <= 4, E <= 20, both signs, 422
   chains): the shifted word passes the L212 tower at the flipped
   sign with EVERY level's congruence transferring, rho is
   preserved, and the shifted chain forward-replays; the
   inverse/blocked split -- 89 chains with last letter
   > delta_3(r) down-shift to realized chains of the partner class
   (rho preserved), and the 333 blocked chains (last letter
   <= delta_3(r)) all satisfy rho >= 2^{E - delta_3(r)}
   (Theorem S.3 read at the partner class).
3. Theorem S+ in-table: mu_-(r, E + delta_3(r)) = mu_+(r, E) on
   all 29 in-range +1-source pairs; evidence for the open
   Direction B: equality on all 31 in-range -1-source pairs
   (29 + 31 = 60 pairs).
4. r = 1 exact case: S_c(1, E) = {1} iff 2^E == c mod 3 (E <= 20,
   both signs); delta_3(1) = 1 flips the parity to match the
   flipped sign.
5. (full mode) Extended sweep via the proved tower predicate, caps
   r = 2: E <= 40, r = 3: E <= 40, r = 4: E <= 45 -- 319310 words,
   7187 realized, 74 evenly-sampled forward replays as belt;
   +1-side positivity rho <= 2^E - 3^r on every +1 chain;
   Direction A equal on all 71 in-cap +1-source pairs (11 at
   r = 4) and equal on all 74 in-cap -1-source pairs (13 at
   r = 4); the blocked-undercut hunt -- exactly 9 high classes
   (mu_- > 2^E) in caps, 555 blocked +1 chains examined at their
   partners, 0 undercuts (a hit would be a certified C2'b
   counterexample).

FENCE: r = 5 (delta = 81) is checked NOWHERE here -- source classes
would need E-caps past 86. Direction B remains enumeration-open at
r >= 5 and beyond the stated caps; Direction A is Theorem S+ and
needs no enumeration anywhere.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.15 s (--quick), ~0.7 s (default = full; the extra cost
is the 319310-word extended tower sweep).
"""

import sys
from itertools import combinations

from tools import Checker, evidence_parser

RMAX, EMAX = 4, 20
ECAP = {2: 40, 3: 40, 4: 45}  # extended caps (full mode)
HIGH_CLASSES = [(2, 2), (3, 3), (3, 5), (3, 7), (4, 4),
                (4, 6), (4, 8), (4, 9), (4, 10)]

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


def tower_ok(word, c):
    """The L212 suffix congruence tower on a positive-letter word."""
    r = len(word)
    for i in range(r):
        suffix = word[i:]
        mod = 3 ** (r - i)
        if pow(2, sum(suffix), mod) != (c * rho_of(suffix)) % mod:
            return False
    return True


def replay_ok(word, c):
    """Forward-replay the tower's v_0 through the word to 1."""
    r = len(word)
    v = (2 ** sum(word) - c * rho_of(word)) // 3 ** r
    if v < 1 or v % 2 == 0:
        return False
    for e in word:
        v, ee = charter_step(v, c)
        if ee != e:
            return False
    return v == 1


def backward_chains(c, rmax, emax):
    """All realized INTO-1 chains at sign c, r <= rmax, E <= emax:
    word -> [v_0, ..., 1], by the backward walk."""
    found = {}
    stack = [((), [1], 0)]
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


def compositions(E, r):
    """All words of r positive letters summing to E."""
    for cuts in combinations(range(1, E), r - 1):
        prev, word = 0, []
        for cut in cuts:
            word.append(cut - prev)
            prev = cut
        word.append(E - prev)
        yield tuple(word)


def shift(word, delta):
    """Phi on words: last letter += delta."""
    return word[:-1] + (word[-1] + delta,)


# ------------------------------------------------------------- main

def main():
    arguments = evidence_parser(
        'Verify L213: Lemma L, the shift isomorphism Theorem S, '
        'Direction A equality (Theorem S+), the r = 1 case, and in '
        'full mode the extended sweep with the blocked-undercut '
        'hunt.').parse_args()
    checker = Checker()

    # 1 -- Lemma L, r <= 6
    ok = True
    for r in range(1, 7):
        delta, period = 3 ** (r - 1), 2 * 3 ** (r - 1)
        mod = 3 ** r
        sols = {x for x in range(1, 2 * period + 1)
                if pow(2, x, mod) == mod - 1}
        want = {delta, delta + period}  # the AP within two periods
        ok = ok and sols == want
        for s in range(1, r + 1):
            ok = ok and pow(2, delta, 3 ** s) == 3 ** s - 1
    checker.check(
        'Lemma L (r <= 6): solution set of 2^x == -1 mod 3^r is the '
        'AP x == 3^{r-1} mod 2 3^{r-1}; level transfer '
        '2^{delta_3(r)} == -1 mod 3^s for all s <= r', ok)

    chains = {c: backward_chains(c, RMAX, EMAX) for c in (+1, -1)}
    classes = {c: {} for c in (+1, -1)}
    for c in (+1, -1):
        for word, vals in chains[c].items():
            classes[c].setdefault((len(word), sum(word)), []).append(
                (rho_of(word), vals[0], word))
    mu = {c: {key: min(row[0] for row in rows)
              for key, rows in classes[c].items()} for c in (+1, -1)}

    # 2 -- Theorem S chain-by-chain + inverse/blocked split
    ok, n_unblocked, n_blocked = True, 0, 0
    for c in (+1, -1):
        for word, _vals in chains[c].items():
            r, E, rho = len(word), sum(word), rho_of(word)
            delta = 3 ** (r - 1)
            up = shift(word, delta)
            ok = ok and tower_ok(up, -c) and rho_of(up) == rho
            ok = ok and replay_ok(up, -c)
            for i in range(r):  # per-level transfer
                mod = 3 ** (r - i)
                lhs = pow(2, sum(word[i:]) + delta, mod)
                rhs = (-c * rho_of(word[i:])) % mod
                ok = ok and lhs == rhs
            if word[-1] > delta:  # unblocked as a partner chain
                n_unblocked += 1
                down = shift(word, -delta)
                ok = ok and tower_ok(down, -c) and rho_of(down) == rho
            else:  # blocked as a partner chain of (r, E - delta)
                n_blocked += 1
                ok = ok and rho >= 2 ** (E - delta)
    checker.check(
        'Theorem S on all 422 chains: shifted word passes the tower '
        'at the flipped sign (every level transfers), rho preserved, '
        f'shifted chain replays; split {n_unblocked} unblocked (down-'
        f'shift realizes) + {n_blocked} blocked (rho >= 2^(E - delta))'
        ' (must be 89 + 333)',
        ok and (n_unblocked, n_blocked) == (89, 333))

    # 3 -- Theorem S+ in-table + Direction B evidence
    ok, n_a, n_b = True, 0, 0
    for (r, E), m_plus in mu[+1].items():
        partner = (r, E + 3 ** (r - 1))
        if partner in mu[-1]:
            n_a += 1
            ok = ok and mu[-1][partner] == m_plus
    for (r, E), m_minus in mu[-1].items():
        partner = (r, E + 3 ** (r - 1))
        if partner in mu[+1]:
            n_b += 1
            ok = ok and mu[+1][partner] == m_minus
    checker.check(
        f'Theorem S+ in-table: {n_a} +1-source pairs equal (must be '
        f'29); Direction B evidence: {n_b} -1-source pairs equal '
        '(must be 31); 29 + 31 = 60',
        ok and (n_a, n_b) == (29, 31))

    # 4 -- r = 1 exact case
    ok = True
    for E in range(1, EMAX + 1):
        for c in (+1, -1):
            realized = (1, E) in classes[c] and \
                [row[0] for row in classes[c][(1, E)]] == [1]
            ok = ok and realized == (pow(2, E, 3) == c % 3)
    checker.check(
        'r = 1 exact: S_c(1, E) = {1} iff 2^E == c mod 3 (E <= 20, '
        'both signs); delta_3(1) = 1 flips the parity', ok)

    # 5 -- extended sweep (full mode)
    if not arguments.quick:
        ext = {c: {} for c in (+1, -1)}
        n_words = n_realized = 0
        for c in (+1, -1):
            for r, ecap in ECAP.items():
                for E in range(r, ecap + 1):
                    for word in compositions(E, r):
                        n_words += 1
                        if tower_ok(word, c):
                            n_realized += 1
                            ext[c].setdefault((r, E), []).append(word)
        realized_words = sorted(
            (c, w) for c in (+1, -1) for rows in ext[c].values()
            for w in rows)
        step = max(1, len(realized_words) // 74)
        belt = realized_words[::step][:74]
        ok = all(replay_ok(w, c) for c, w in belt)
        ext_mu = {c: {key: min(rho_of(w) for w in rows)
                      for key, rows in ext[c].items()} for c in (+1, -1)}
        for rows in ext[+1].values():  # +1 positivity bound
            for w in rows:
                ok = ok and rho_of(w) <= 2 ** sum(w) - 3 ** len(w)
        n_a = n_a4 = 0
        for (r, E), m_plus in ext_mu[+1].items():
            partner = (r, E + 3 ** (r - 1))
            if partner in ext_mu[-1]:
                n_a += 1
                n_a4 += r == 4
                ok = ok and ext_mu[-1][partner] == m_plus
        n_b = n_b4 = 0
        for (r, E), m_minus in ext_mu[-1].items():
            partner = (r, E + 3 ** (r - 1))
            if partner in ext_mu[+1]:
                n_b += 1
                n_b4 += r == 4
                ok = ok and ext_mu[+1][partner] == m_minus
        high = sorted(key for key, m in ext_mu[-1].items()
                      if m > 2 ** key[1])
        ok = ok and high == HIGH_CLASSES
        n_examined = undercuts = 0
        for (r, E) in high:
            partner = (r, E + 3 ** (r - 1))
            delta = 3 ** (r - 1)
            for word in ext[+1].get(partner, []):
                if word[-1] <= delta:  # blocked
                    n_examined += 1
                    undercuts += rho_of(word) < ext_mu[-1][(r, E)]
        checker.check(
            f'extended sweep: {n_words} words (must be 319310), '
            f'{n_realized} realized (must be 7187), {len(belt)} belt '
            f'replays; +1 positivity everywhere; Direction A {n_a} '
            f'pairs equal ({n_a4} at r = 4; must be 71/11); '
            f'Direction B {n_b} pairs equal ({n_b4} at r = 4; must '
            f'be 74/13); high classes = the 9 pinned; undercut hunt '
            f'{n_examined} blocked +1 chains (must be 555), '
            f'{undercuts} undercuts (must be 0)',
            ok and n_words == 319310 and n_realized == 7187
            and (n_a, n_a4, n_b, n_b4) == (71, 11, 74, 13)
            and (n_examined, undercuts) == (555, 0))

    print('FENCES: primary r <= 4, E <= 20; extended caps '
          f'{ECAP} in full mode; r = 5 (delta = 81) checked NOWHERE '
          '-- Direction B stays enumeration-open there; Direction A '
          'is Theorem S+, no enumeration needed (L213).')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
