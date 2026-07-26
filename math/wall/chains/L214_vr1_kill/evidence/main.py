#!/usr/bin/env python3
"""Evidence for L214 (VR1 kill).

What this checks
----------------
1. Lemma M (r <= 8 units; all 422 primary chains): u_r =
   (2^{3^{r-1}} + 1)/3^r is an integer with 3 nmid u_r and
   v_3(2^{3^{r-1}} + 1) = r exactly (LTE instances); on every
   primary chain (r <= 4, E <= 20, both signs) the Phi-partner's
   start value equals u_r 2^E - v_0 exactly.
2. Corollary M2: v_0' == -v_0 mod 2^k for all k <= min(E, 6) on
   every primary chain.
3. Lemma A in-cap: every bar-attaining chain (rho = bar_3(r)) is
   UNIQUE in its class, sits at the fixed residue
   -c 3^{-r} bar_3(r) mod 2^k for all k <= min(E, 6) (= -c for
   k <= r), and the two signs' anchor residues are exact negatives;
   counts 14 (+1) / 16 (-1).
4. The -1 bar-attainer family v_0 = 2^r (2^s - 1)/3^r + 1, word
   (1, ..., 1, s + 1), s = 2 3^{r-1} t: all 12 members (r <= 4,
   t <= 3) replay with rho = bar_3(r), margin identity, and
   v_0 == 1 mod 2^r; instance (r = 2, s = 6) -> v_0 = 29, word
   (1, 7), rho = 5.
5. Theorem K1.3 in-cap (+1 source): on all 29 in-range pairs and
   every k <= min(E, 6) -- 205 (pair, k, residue) cells -- the
   unblocked partner per-residue minima equal the negated source
   minima exactly, and every blocked partner chain sits at
   rho >= 2^E > max source rho.
6. Theorem K2 family, t = 1..10 (tower + replay, NO enumeration
   cap): both words realized, W_t blocked (last letter 26 <= 27),
   rho*_t = 27 + 527 2^{2t}, rho(S_t) = 27 + 608 2^{2t}, gap
   exactly 3^4 2^{2t}, v_0(S_t) = (2^{2t+5} + 1)/3, match depth
   exactly 2t (negation match mod 2^{2t}, failure at 2^{2t+1}).
7. Theorem K1.4 fringe: realized chains with E < k number
   1, 3, 5, 9, 12 at k = 2..6 (E < k forces r <= E <= k - 1).
8. (full mode) The per-residue blocked hunt over the extended caps
   r = 2: E <= 40, r = 3: E <= 40, r = 4: E <= 45 (319310 words,
   74 source classes, 14054 (blocked chain, k) cells): the
   per-residue identity FAILS at exactly 3 certified undercuts --
   the K2 hits at (r, E, k) = (4, 10, 2), (4, 12, 4), (4, 14, 6)
   with nu = 2459, 9755, 38939 undercut by rho* = 2135, 8459,
   33755 -- each re-verified from scratch (fresh enumeration +
   replays), class minima unaffected (mu_- = 1325, 197, 221).
9. (full mode) Lemma Q census: on all 503 doubly-realized cells the
   offset (blocked cell-min) - nu is an exact multiple of 3^r 2^k;
   exactly 3 cells are negative (the K2 hits), all at -1 step.

FENCES: primary r <= 4, E <= 20, k <= 6; extended caps in full mode
only; per-residue minimality of the K2 family verified at t <= 3
only (t >= 4 members are tower-certified candidates, nu
unverified); r = 5 (delta = 81) checked NOWHERE.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick), ~1.5 s (default = full; the extra cost
is the 319310-word extended tower sweep and the cell censuses).
"""

import sys
from itertools import combinations

from tools import Checker, evidence_parser

RMAX, EMAX, KMAX = 4, 20, 6
ECAP = {2: 40, 3: 40, 4: 45}  # extended caps (full mode)
K2_HITS = {(4, 10, 2): (2459, 2135),
           (4, 12, 4): (9755, 8459),
           (4, 14, 6): (38939, 33755)}  # (r, E, k) -> (nu, rho*)
K2_MU = {(4, 10): 1325, (4, 12): 197, (4, 14): 221}

# ------------------------------------------------------- primitives


def v2(n):
    """2-adic valuation of a nonzero integer."""
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def v3(n):
    """3-adic valuation of a nonzero integer."""
    k = 0
    while n % 3 == 0:
        n //= 3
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


def replay_ok(word, c, v0):
    """Forward-replay v0 through the word to 1."""
    v = v0
    if v < 1 or v % 2 == 0:
        return False
    for e in word:
        v, ee = charter_step(v, c)
        if ee != e:
            return False
    return v == 1


def start_value(word, c):
    """v_0 = (2^E - c rho)/3^r from the margin identity."""
    r, E = len(word), sum(word)
    return (2 ** E - c * rho_of(word)) // 3 ** r


def backward_chains(c, rmax, emax):
    """All realized INTO-1 chains at sign c, r <= rmax, E <= emax:
    word -> v_0, by the backward walk."""
    found = {}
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
            found[tuple(reversed(new[0]))] = v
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


def residue_minima(rows, k):
    """x mod 2^k -> min rho over (rho, v0) rows."""
    m, out = 2 ** k, {}
    for rho, v0 in rows:
        x = v0 % m
        out[x] = min(out.get(x, rho), rho)
    return out


# ------------------------------------------------------------- main

def main():
    arguments = evidence_parser(
        'Verify L214: Lemma M transport, anchor rigidity, per-residue '
        'Direction A, the K2 undercut family, fringe finiteness, and '
        'in full mode the extended per-residue hunt and the Lemma Q '
        'lattice census.').parse_args()
    checker = Checker()

    chains = {c: backward_chains(c, RMAX, EMAX) for c in (+1, -1)}
    classes = {c: {} for c in (+1, -1)}
    for c in (+1, -1):
        for word, val in chains[c].items():
            classes[c].setdefault((len(word), sum(word)), []).append(
                (rho_of(word), val, word))
    n_chains = sum(len(chains[c]) for c in (+1, -1))

    # 1 -- Lemma M: LTE units + exact transport on every chain
    ok = all((2 ** 3 ** (r - 1) + 1) % 3 ** r == 0
             and v3(2 ** 3 ** (r - 1) + 1) == r for r in range(1, 9))
    for c in (+1, -1):
        for word, v0 in chains[c].items():
            r, E = len(word), sum(word)
            delta = 3 ** (r - 1)
            u = (2 ** delta + 1) // 3 ** r
            up = word[:-1] + (word[-1] + delta,)
            ok = ok and start_value(up, -c) == u * 2 ** E - v0
    checker.check(
        f'Lemma M: u_r integral with v_3(2^(3^(r-1)) + 1) = r exactly '
        f'(r <= 8); partner start value = u_r 2^E - v_0 exact on all '
        f'{n_chains} primary chains (must be 422)',
        ok and n_chains == 422)

    # 2 -- Corollary M2: negation pairing mod 2^k
    ok = True
    for c in (+1, -1):
        for word, v0 in chains[c].items():
            r, E = len(word), sum(word)
            delta = 3 ** (r - 1)
            up = word[:-1] + (word[-1] + delta,)
            vp = start_value(up, -c)
            for k in range(1, min(E, KMAX) + 1):
                ok = ok and (vp + v0) % 2 ** k == 0
    checker.check(
        'Corollary M2: v_0\' == -v_0 mod 2^k for all k <= min(E, 6) '
        'on every primary chain', ok)

    # 3 -- Lemma A: anchor rigidity in-cap
    ok, n_bar = True, {+1: 0, -1: 0}
    for c in (+1, -1):
        for (r, E), rows in classes[c].items():
            bar = 3 ** r - 2 ** r
            attainers = [row for row in rows if row[0] == bar]
            ok = ok and len(attainers) <= 1
            for _rho, v0, word in attainers:
                n_bar[c] += 1
                ok = ok and word == (1,) * (r - 1) + (E - r + 1,)
                for k in range(1, min(E, KMAX) + 1):
                    m = 2 ** k
                    xstar = (-c * pow(3 ** r, -1, m) * bar) % m
                    ok = ok and v0 % m == xstar
                    if k <= r:
                        ok = ok and xstar == (-c) % m
    for r in range(1, RMAX + 1):
        bar = 3 ** r - 2 ** r
        for k in range(1, KMAX + 1):
            m = 2 ** k
            xp = (-pow(3 ** r, -1, m) * bar) % m
            xm = (+pow(3 ** r, -1, m) * bar) % m
            ok = ok and (xp + xm) % m == 0
    checker.check(
        f'Lemma A: bar-attainers unique per class, all-ones-prefix '
        f'word, fixed residue -c 3^(-r) bar_3(r) mod 2^k (= -c for '
        f'k <= r), signs exact negatives; counts +1: {n_bar[+1]} / '
        f'-1: {n_bar[-1]} (must be 14 / 16)',
        ok and (n_bar[+1], n_bar[-1]) == (14, 16))

    # 4 -- the -1 bar-attainer family (Lemma A attainment face)
    ok, n_fam, instance = True, 0, False
    for r in range(1, RMAX + 1):
        for t in range(1, 4):
            s = 2 * 3 ** (r - 1) * t
            n_fam += 1
            quot, rem = divmod(2 ** s - 1, 3 ** r)
            ok = ok and rem == 0
            v0 = 2 ** r * quot + 1
            word = (1,) * (r - 1) + (s + 1,)
            bar = 3 ** r - 2 ** r
            ok = ok and replay_ok(word, -1, v0)
            ok = ok and rho_of(word) == bar
            ok = ok and 2 ** (s + r) - 3 ** r * v0 == -bar
            ok = ok and v0 % 2 ** r == 1
            if (r, s) == (2, 6):
                instance = v0 == 29 and word == (1, 7) \
                    and rho_of(word) == 5
    checker.check(
        f'-1 bar-attainer family: all {n_fam} members (r <= 4, '
        't <= 3) replay with rho = bar_3(r), margin identity, '
        'v_0 == 1 mod 2^r (must be 12); instance (r = 2, s = 6) -> '
        'v_0 = 29, word (1, 7), rho = 5 reproduced',
        ok and n_fam == 12 and instance)

    # 5 -- Theorem K1.3 in-cap: per-residue Direction A
    ok, n_pairs, n_cells = True, 0, 0
    for (r, E), rows in classes[+1].items():
        delta = 3 ** (r - 1)
        partner = (r, E + delta)
        if partner[1] > EMAX or partner not in classes[-1]:
            continue
        n_pairs += 1
        max_src = max(row[0] for row in rows)
        src = [(rho, v0) for rho, v0, _w in rows]
        unblocked = [(rho, v0) for rho, v0, w in classes[-1][partner]
                     if w[-1] > delta]
        blocked = [rho for rho, _v0, w in classes[-1][partner]
                   if w[-1] <= delta]
        ok = ok and all(rho >= 2 ** E for rho in blocked)
        ok = ok and 2 ** E > max_src
        for k in range(1, min(E, KMAX) + 1):
            m = 2 ** k
            nu_src = residue_minima(src, k)
            n_cells += len(nu_src)
            nu_unb = residue_minima(unblocked, k)
            ok = ok and nu_unb == {(-x) % m: nu
                                   for x, nu in nu_src.items()}
    checker.check(
        f'Theorem K1.3 in-cap: {n_pairs} +1-source pairs, {n_cells} '
        '(pair, k, residue) cells (must be 29 / 205) -- unblocked '
        'partner minima = negated source minima exactly; blocked '
        'partner chains all >= 2^E > max source rho',
        ok and (n_pairs, n_cells) == (29, 205))

    # 6 -- Theorem K2 family, t = 1..10 (uncapped certificates)
    ok = True
    for t in range(1, 11):
        e0 = 2 * t
        w_blk = (e0, 1, 8, 26)
        w_src = (e0 + 5, 1, 1, 1)
        rho_blk, rho_src = rho_of(w_blk), rho_of(w_src)
        ok = ok and tower_ok(w_blk, +1) and tower_ok(w_src, -1)
        ok = ok and w_blk[-1] <= 27
        ok = ok and rho_blk == 27 + 527 * 2 ** e0
        ok = ok and rho_src == 27 + 608 * 2 ** e0
        ok = ok and rho_src - rho_blk == 3 ** 4 * 2 ** e0
        v_blk, v_src = start_value(w_blk, +1), start_value(w_src, -1)
        ok = ok and 3 * v_src == 2 ** (e0 + 5) + 1
        ok = ok and replay_ok(w_blk, +1, v_blk)
        ok = ok and replay_ok(w_src, -1, v_src)
        ok = ok and (v_blk + v_src) % 2 ** e0 == 0
        ok = ok and (v_blk + v_src) % 2 ** (e0 + 1) == 2 ** e0
    checker.check(
        'Theorem K2 family t = 1..10 (tower + replay, no cap): both '
        'words realized, W_t blocked, rho* = 27 + 527 2^(2t), '
        'rho(S_t) = 27 + 608 2^(2t), gap exactly 3^4 2^(2t), '
        'v_0(S_t) = (2^(2t+5) + 1)/3, match depth exactly 2t '
        '(nu at t <= 3 verified in full mode; t >= 4 candidates)',
        ok)

    # 7 -- Theorem K1.4 fringe counts
    counts = {}
    for c in (+1, -1):
        for (r, E), rows in classes[c].items():
            for k in range(2, KMAX + 1):
                if E < k:
                    counts[k] = counts.get(k, 0) + len(rows)
    checker.check(
        f'Theorem K1.4 fringe: chains with E < k number '
        f'{[counts.get(k, 0) for k in range(2, 7)]} at k = 2..6 '
        '(must be [1, 3, 5, 9, 12]); E < k forces r <= E <= k - 1',
        [counts.get(k, 0) for k in range(2, 7)] == [1, 3, 5, 9, 12])

    # 8 + 9 -- extended hunt and Lemma Q census (full mode)
    if not arguments.quick:
        ext = {c: {} for c in (+1, -1)}
        n_words = 0
        for c in (+1, -1):
            for r, ecap in ECAP.items():
                for E in range(r, ecap + 1):
                    for word in compositions(E, r):
                        n_words += 1
                        if tower_ok(word, c):
                            ext[c].setdefault((r, E), []).append(
                                (rho_of(word), start_value(word, c),
                                 word))
        ok, n_src, n_hunt, hits = True, 0, 0, {}
        cells_q, neg_q = 0, 0
        for (r, E), rows in ext[-1].items():
            delta = 3 ** (r - 1)
            partner = (r, E + delta)
            if partner[1] > ECAP[r] or partner not in ext[+1]:
                continue
            n_src += 1
            src = [(rho, v0) for rho, v0, _w in rows]
            blocked = [(rho, v0) for rho, v0, w in ext[+1][partner]
                       if w[-1] <= delta]
            n_hunt += len(blocked) * min(E, KMAX)
            for k in range(1, min(E, KMAX) + 1):
                m = 2 ** k
                nu_src = residue_minima(src, k)
                blk_min = residue_minima(
                    [(rho, -v0) for rho, v0 in blocked], k)
                for x in set(nu_src) & set(blk_min):
                    cells_q += 1
                    offset = blk_min[x] - nu_src[x]
                    ok = ok and offset % (3 ** r * m) == 0
                    if offset < 0:
                        neg_q += 1
                        ok = ok and offset == -(3 ** r * m)
                        hits[(r, E, k)] = (nu_src[x], blk_min[x], x)
        ok = ok and set(hits) == set(K2_HITS)
        for (r, E, k), (nu, rho_blk, x) in hits.items():
            ok = ok and (nu, rho_blk) == K2_HITS[(r, E, k)]
            # re-verify from scratch: fresh enumeration + replays
            m = 2 ** k
            fresh = backward_chains(-1, r, E)
            rows = [(rho_of(w), v0) for w, v0 in fresh.items()
                    if len(w) == r and sum(w) == E and v0 % m == x]
            ok = ok and bool(rows) and min(rho for rho, _ in rows) == nu
            ok = ok and all(replay_ok(w, -1, v0) for w, v0
                            in fresh.items()
                            if len(w) == r and sum(w) == E)
            mu = min(rho_of(w) for w, _v0 in fresh.items()
                     if len(w) == r and sum(w) == E)
            ok = ok and mu == K2_MU[(r, E)] and rho_blk > mu
        checker.check(
            f'extended per-residue hunt: {n_words} words (must be '
            f'319310), {n_src} source classes (must be 74), {n_hunt} '
            '(blocked chain, k) cells (must be 14054); exactly the 3 '
            'K2 undercuts, each re-verified from scratch, class '
            'minima 1325/197/221 unaffected; Lemma Q census: '
            f'{cells_q} doubly-realized cells (must be 503), every '
            f'offset an exact multiple of 3^r 2^k, {neg_q} negative '
            '(must be 3, each at -1 step)',
            ok and n_words == 319310 and (n_src, n_hunt) == (74, 14054)
            and (cells_q, neg_q) == (503, 3))

    print('FENCES: primary r <= 4, E <= 20, k <= 6; extended caps '
          f'{ECAP} in full mode; K2 per-residue minimality verified '
          'at t <= 3 only; r = 5 (delta = 81) checked NOWHERE '
          '(L214).')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
