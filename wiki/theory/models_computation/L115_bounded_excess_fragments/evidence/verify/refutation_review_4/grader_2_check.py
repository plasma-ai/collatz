#!/usr/bin/env python3
"""Second grader's re-derivation for the cycle-4 L115 grade (exact
integers and Fractions only).

Route: nu_m(j) by exact powering; the length-L windows collected by
sliding over the ACTUAL driving word for j < 20000 (the run requires
exactly L + 1 of them); each column-sum vector by one backward pass of
"paths that survive from excess e to the end of the block" (memo-free
recursion over the block's letters from the right). Checks:
  1. F2, the m = 5, E = 32, L = 256 parenthetical in the claim's own
     units: 2/1 passes, 511/256 fails, 1999/1000 passes, and the all-k
     bound that 1999/1000 gives by part (ii),
     S_32(k) <= (2000/1999)^256 (1999/1000)^k, holds against the true
     S_32(k) at every k <= 4000 and is below the trivial 2^(k-1) at
     k = 4000 (so it separates the fragment from rate 2).
  2. F1, the literal uniform-in-E reading: at every jump level j <= 400,
     for both multipliers, the height E = (j-1) - nu(j-1) has
     Shed_E(j) = g_(j-1)(0), share exactly 1.
  3. Part (ii) at m = 3, L = 512: the certified-set uppers 7/4, 28/15,
     17/9, 243/128 pass at E = 2, 4, 5, 6; 19/10 fails as an upper at
     E = 7 (so the set stops at 6 at this L); 19/10 passes as a lower
     at E = 12 and fails as a lower at E = 8.
  4. Part (iii) integer chain: L498 constant 65^65 1000^65 <
     1932^65 24^24 41^41, 1932/2000 = 483/500, step factor
     19 * 500^2 > 20 * 483^2, P(18409) true and P(18408) false.
  5. Part (iii) share algebra at small J (the algebra does not use J1):
     for J = 30, every j in (J, 2J] and every certified upper num/den,
     (2/q)^512 q^(j-1) / (2^j (c/2) u^J / J) <= the stated closed form,
     q = num/den, c = (10/19)^512, u = 19/20.
  6. Part (iv): the balanced ray rides at excess 0 through k = 5000 for
     both multipliers; 3^12 > 2^19 and 5^7 > 2^16.
Rerun from the repository root:
    uv run --no-sync python \
      wiki/theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_4/grader_2_check.py
Exit 0 iff every check passes. Runtime about half a minute.
"""
import sys
from fractions import Fraction

FAIL = []


def check(label, ok):
    print(('  [ok] ' if ok else '  [FAIL] ') + label)
    if not ok:
        FAIL.append(label)


def nu_table(m, K):
    """t[j] = nu_m(j) for j = 0..K (t[0] = 0 is unused)."""
    t, a, p = [0], 0, 1
    for j in range(1, K + 1):
        while p <= (1 << j):
            a, p = a + 1, p * m
        t.append(a)
    return t


def letters(m, K):
    """s[j] for j = 2..K (s[0], s[1] unused)."""
    t = nu_table(m, K)
    return [0, 0] + [t[j] - t[j - 1] for j in range(2, K + 1)]


def window_set(m, L, N):
    s = letters(m, N + L + 1)
    return {tuple(s[j + 1:j + L + 1]) for j in range(1, N)}


def colsums(block, E):
    """c[e] = number of letter-by-letter paths from excess e that stay
    in [0, E] through the block (non-jump: e -> e or e + 1; jump:
    e -> e or e - 1)."""
    c = [1] * (E + 1)
    for ch in reversed(block):
        if ch == 0:
            c = [c[e] + (c[e + 1] if e < E else 0) for e in range(E + 1)]
        else:
            c = [c[e] + (c[e - 1] if e > 0 else 0) for e in range(E + 1)]
    return c


def extremes(m, L, E, blocks):
    lo = hi = None
    for w in blocks:
        cs = colsums(w, E)
        lo = min(cs) if lo is None else min(lo, min(cs))
        hi = max(cs) if hi is None else max(hi, max(cs))
    return lo, hi


def s_series(m, K, E):
    """[S_E(1), ..., S_E(K)] and the per-level (shed, g0_trunc)."""
    s = letters(m, K)
    g = [1] + [0] * E
    out, sheds = [1], {}
    for j in range(2, K + 1):
        if s[j] == 0:
            g = [g[0]] + [g[e] + g[e - 1] for e in range(1, E + 1)]
        else:
            sheds[j] = g[0]
            g = [g[e] + (g[e + 1] if e < E else 0) for e in range(E + 1)]
        out.append(sum(g))
    return out, sheds


def full_g0(m, K):
    s = letters(m, K)
    g, g0 = [1], {1: 1}
    for j in range(2, K + 1):
        if s[j] == 0:
            g = [g[0]] + [g[e] + g[e - 1] for e in range(1, len(g))] + [g[-1]]
        else:
            g = [g[e] + (g[e + 1] if e + 1 < len(g) else 0)
                 for e in range(len(g))]
            if g[-1] == 0:
                g.pop()
        g0[j] = g[0]
    return g0


def main():
    blocks = {}
    for m, L in ((3, 512), (5, 256)):
        ws = window_set(m, L, 20000)
        check(f'm = {m}, L = {L}: the actual word shows exactly {L + 1} '
              f'windows over j < 20000', len(ws) == L + 1)
        blocks[m] = sorted(ws)

    # 1. F2
    L, E = 256, 32
    _, mx = extremes(5, L, E, blocks[5])
    a = mx < 2 ** L
    b = not (mx * 256 ** L < 511 ** L)
    c = mx * 1000 ** L < 1999 ** L
    check('F2: m = 5, E = 32, L = 256: 2/1 passes, 511/256 fails, '
          '1999/1000 passes (exact)', a and b and c)
    S, _ = s_series(5, 4000, E)
    ok = all(S[k - 1] * 1999 ** L * 1000 ** k <= 2000 ** L * 1999 ** k
             for k in range(1, 4001))
    check('F2: S_32(k) <= (2000/1999)^256 (1999/1000)^k at every '
          'k <= 4000 (m = 5)', ok)
    k = 4000
    check('F2: that bound is below the trivial 2^(k-1) at k = 4000',
          2000 ** L * 1999 ** k < 2 ** (k - 1) * 1999 ** L * 1000 ** k)

    # 2. F1
    for m in (3, 5):
        t = nu_table(m, 400)
        g0 = full_g0(m, 400)
        s = letters(m, 400)
        ok = True
        for j in range(2, 401):
            if s[j] == 1:
                Ej = (j - 1) - t[j - 1]
                _, sh = s_series(m, j, Ej)
                ok &= sh[j] == g0[j - 1]
        check(f'F1: m = {m}: at every jump j <= 400 the height '
              f'E = (j-1) - nu(j-1) sheds every first dip (share 1)', ok)

    # 3. part (ii), m = 3, L = 512
    L = 512
    ups = {2: (7, 4), 4: (28, 15), 5: (17, 9), 6: (243, 128)}
    ext = {E: extremes(3, L, E, blocks[3]) for E in (2, 4, 5, 6, 7, 8, 12)}
    check('m = 3: uppers 7/4, 28/15, 17/9, 243/128 pass at E = 2, 4, 5, 6',
          all(ext[E][1] * d ** L < n ** L for E, (n, d) in ups.items()))
    check('m = 3: 19/10 fails as an upper at E = 7',
          not (ext[7][1] * 10 ** L < 19 ** L))
    check('m = 3: 19/10 passes as a lower at E = 12 and fails at E = 8',
          ext[12][0] * 10 ** L > 19 ** L
          and not (ext[8][0] * 10 ** L > 19 ** L))

    # 4. part (iii) integer chain
    check('L498 constant and 1932/2000 = 483/500',
          65 ** 65 * 1000 ** 65 < 1932 ** 65 * 24 ** 24 * 41 ** 41
          and Fraction(1932, 2000) == Fraction(483, 500))
    check('step factor 19 * 500^2 > 20 * 483^2',
          19 * 500 ** 2 > 20 * 483 ** 2)

    def P(J):
        return (19 ** J * 10 ** 512 * 500 ** (2 * J)
                >= 2 * 20 ** J * 19 ** 512 * 483 ** (2 * J))
    check('P(18409) true, P(18408) false', P(18409) and not P(18408))

    # 5. share algebra
    cc, u, J = Fraction(10, 19) ** 512, Fraction(19, 20), 30
    ok = True
    for n, d in ups.values():
        q = Fraction(n, d)
        closed = (2 / q) ** 512 * Fraction(19, 10) ** 512 * J * (10 * q / 19) ** J
        for j in range(J + 1, 2 * J + 1):
            lhs = (2 / q) ** 512 * q ** (j - 1) / (2 ** j * (cc / 2) * u ** J / J)
            ok &= lhs <= closed
    check('share algebra: (ii)-upper over (*) <= closed form, J = 30, '
          'every j in (J, 2J], every certified upper', ok)

    # 6. part (iv)
    for m in (3, 5):
        t, s = nu_table(m, 5000), letters(m, 5000)
        a, ok = 1, t[1] == 1
        for j in range(2, 5001):
            a += s[j]
            ok &= a == t[j]
        check(f'm = {m}: balanced ray at excess 0 through k = 5000', ok)
    check('3^12 > 2^19 and 5^7 > 2^16', 3 ** 12 > 2 ** 19 and 5 ** 7 > 2 ** 16)

    print('ALL PASS' if not FAIL else f'{len(FAIL)} FAILED')
    return 1 if FAIL else 0


if __name__ == '__main__':
    sys.exit(main())
