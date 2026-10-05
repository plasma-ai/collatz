#!/usr/bin/env python3
"""Evidence for L215 (VR2 rotation kill).

What this checks
----------------
1. Lemma R(i) instances (r <= 8): v_3(2^{3^{r-1}} + 1) = r and
   v_3(4^{3^{r-1}} - 1) = r exactly (both rotation units; the page
   carries the general LTE proof), and the order of
   g_r = 2^{2 delta_3(r)} mod 3^{r+j} equals 3^j for r <= 4,
   j <= 3.
2. Lemma R(ii) + Theorem K core (r = 1 rotation kill): both sign
   families (c = +1: v_0 = (4^m - 1)/3 at E = 2m; c = -1:
   v_0 = (2^E + 1)/3 at E = 2m + 1; word (E), rho = 1 = bar_3(1))
   forward-replay, and for j <= 3 the first 3^j members realize
   EVERY residue mod 3^j exactly once; the j = 1 refutation table
   is pinned (c = +1: y = 0, 1, 2 witnessed at E = 6, 2, 4;
   c = -1 at E = 3, 7, 5).
3. Lemma R(iii) (every-r robustness): for r <= 4, j <= 3, both
   signs, the bar witness v_0bar = (2^E - c bar_3(r))/3^r over the
   attainment AP is tower-certified and fully replayed at every
   step and covers EVERY residue mod 3^j within the first 3^j AP
   steps -- 312 (r, c, j, t) single-word certificates, no
   enumeration cap; the largest certified exponent is
   E = 1435 = 4 + 27 + 2 * 27 * 26 (r = 4, c = +1, j = 3, t = 26).
4. (full mode) Lemma M transport, mod-3^j face: on all 422 primary
   chains (r <= 4, E <= 20, both signs),
   v_0' == u_r 2^E - v_0 mod 3^j for j <= 2.
5. (full mode) Excess-attainment transport: on all 60 in-range
   (class, sign) pairs and j <= 2, the affine image
   u_r 2^E - {v_0 mod 3^j} of the source residue set equals the
   partner's UNBLOCKED residue set exactly, and is contained in
   the partner's full residue set (the blocked corner may extend
   it).

FENCES: rotation instances r <= 4, j <= 3 (single-word
certificates, no enumeration cap); LTE instances r <= 8;
enumeration faces (full mode) r <= 4, E <= 20, j <= 2. The kill is
Lemma R + Theorem K, cap-free; instances only instantiate it.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.2 s (default = full; the extra cost
is the primary enumeration for the transport faces).
"""

import sys

from tools import Checker, evidence_parser

RMAX, EMAX = 4, 20
JMAX = 3   # rotation depth (checks 1-3)
JENUM = 2  # enumeration-face depth (checks 4-5)
REFUTATION_J1 = {+1: {0: 6, 1: 2, 2: 4},   # residue y -> witness E
                 -1: {0: 3, 1: 7, 2: 5}}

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


# ------------------------------------------------------------- main

def main():
    arguments = evidence_parser(
        'Verify L215: the LTE rotation units and orders, the r = 1 '
        'rotation kill with pinned refutation tables, every-r '
        'coverage over the attainment APs (max certified E = 1435), '
        'and in full mode the mod-3^j transport faces.').parse_args()
    checker = Checker()

    # 1 -- Lemma R(i): LTE units and rotation orders
    ok = True
    for r in range(1, 9):
        delta = 3 ** (r - 1)
        ok = ok and v3(2 ** delta + 1) == r
        ok = ok and v3(4 ** delta - 1) == r
    for r in range(1, RMAX + 1):
        delta = 3 ** (r - 1)
        for j in range(1, JMAX + 1):
            mod = 3 ** (r + j)
            g = pow(2, 2 * delta, mod)
            order, x = 1, g
            while x != 1:
                x = x * g % mod
                order += 1
            ok = ok and order == 3 ** j
    checker.check(
        'Lemma R(i): v_3(2^(3^(r-1)) + 1) = r and '
        'v_3(4^(3^(r-1)) - 1) = r exactly (r <= 8); '
        'ord(2^(2 delta_3(r)) mod 3^(r+j)) = 3^j (r <= 4, j <= 3)',
        ok)

    # 2 -- r = 1 rotation kill + pinned j = 1 refutation tables
    ok = True
    tables = {+1: {}, -1: {}}
    for j in range(1, JMAX + 1):
        mod = 3 ** j
        for c in (+1, -1):
            seen = {}
            for m in range(1, mod + 1):
                E = 2 * m if c == +1 else 2 * m + 1
                v0 = (2 ** E - c) // 3
                ok = ok and replay_ok((E,), c, v0)
                ok = ok and rho_of((E,)) == 1
                y = v0 % mod
                ok = ok and y not in seen
                seen[y] = E
            ok = ok and len(seen) == mod
            if j == 1:
                tables[c] = seen
    ok = ok and tables == REFUTATION_J1
    checker.check(
        'r = 1 rotation kill: both sign families (word (E), '
        'rho = 1 = bar_3(1)) replay and realize every residue mod '
        '3^j exactly once in the first 3^j members (j <= 3); j = 1 '
        'refutation table pinned (+1: y = 0, 1, 2 at E = 6, 2, 4; '
        '-1: at E = 3, 7, 5) -- any g with g(y) > 0 dies at that '
        'witness', ok)

    # 3 -- every-r robustness over the attainment APs
    ok, n_steps, max_e = True, 0, 0
    for r in range(1, RMAX + 1):
        delta = 3 ** (r - 1)
        bar = 3 ** r - 2 ** r
        for c in (+1, -1):
            e0 = r + (delta if c == +1 else 0)
            if (r, c) == (1, -1):
                e0 = 1  # E == 1 mod 2: the AP starts at the 1-loop
            for j in range(1, JMAX + 1):
                mod = 3 ** j
                seen = set()
                for t in range(mod):
                    E = e0 + 2 * delta * t
                    word = (1,) * (r - 1) + (E - r + 1,)
                    n_steps += 1
                    max_e = max(max_e, E)
                    ok = ok and tower_ok(word, c)
                    num = 2 ** E - c * bar
                    ok = ok and num % 3 ** r == 0
                    v0 = num // 3 ** r
                    ok = ok and replay_ok(word, c, v0)
                    ok = ok and rho_of(word) == bar
                    seen.add(v0 % mod)
                ok = ok and len(seen) == mod
    checker.check(
        f'Lemma R(iii): bar witnesses over both attainment APs, '
        f'{n_steps} (r, c, j, t) single-word certificates (must be '
        f'312; tower + full replay, no enumeration cap), full '
        f'coverage of Z/3^j in the first 3^j steps (r <= 4, '
        f'j <= 3); largest certified exponent E = {max_e} (must be '
        '1435 = 4 + 27 + 2 * 27 * 26, at r = 4, c = +1, j = 3, '
        't = 26)', ok and n_steps == 312 and max_e == 1435)

    # 4 + 5 -- transport faces on the primary enumeration (full mode)
    if not arguments.quick:
        chains = {c: backward_chains(c, RMAX, EMAX) for c in (+1, -1)}
        classes = {c: {} for c in (+1, -1)}
        for c in (+1, -1):
            for word, val in chains[c].items():
                classes[c].setdefault(
                    (len(word), sum(word)), []).append((val, word))
        n_chains = sum(len(chains[c]) for c in (+1, -1))

        ok = True
        for c in (+1, -1):
            for word, v0 in chains[c].items():
                r, E = len(word), sum(word)
                delta = 3 ** (r - 1)
                u = (2 ** delta + 1) // 3 ** r
                vp = (2 ** (E + delta) + c *
                      rho_of(word)) // 3 ** r
                for j in range(1, JENUM + 1):
                    mod = 3 ** j
                    ok = ok and vp % mod == (u * 2 ** E - v0) % mod
        checker.check(
            f'Lemma M transport mod 3^j: v_0\' == u_r 2^E - v_0 mod '
            f'3^j on all {n_chains} primary chains (must be 422), '
            'j <= 2', ok and n_chains == 422)

        ok, n_pairs = True, 0
        for c in (+1, -1):
            for (r, E), rows in classes[c].items():
                delta = 3 ** (r - 1)
                u = (2 ** delta + 1) // 3 ** r
                partner = (r, E + delta)
                if partner[1] > EMAX or partner not in classes[-c]:
                    continue
                n_pairs += 1
                for j in range(1, JENUM + 1):
                    mod = 3 ** j
                    src = {v0 % mod for v0, _w in rows}
                    img = {(u * 2 ** E - x) % mod for x in src}
                    unb = {v0 % mod for v0, w in classes[-c][partner]
                           if w[-1] > delta}
                    full = {v0 % mod for v0, _w in classes[-c][partner]}
                    ok = ok and img == unb and unb <= full
        checker.check(
            f'excess-attainment transport: on all {n_pairs} in-range '
            '(class, sign) pairs (must be 60) and j <= 2, the affine '
            'image of the source residue set == the partner\'s '
            'UNBLOCKED residue set exactly, contained in the full '
            'set (blocked corner may extend it)',
            ok and n_pairs == 60)

    print('FENCES: rotation r <= 4, j <= 3 (single-word '
          'certificates, max certified E = 1435); LTE r <= 8; '
          'enumeration faces r <= 4, E <= 20, j <= 2 in full mode. '
          'The kill is Lemma R + Theorem K, cap-free (L215).')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
