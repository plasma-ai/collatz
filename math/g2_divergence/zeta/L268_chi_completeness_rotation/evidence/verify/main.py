#!/usr/bin/env python3
"""V10 attack harness for L268 (chi-completeness with rotation identity).

Leg (e) original attack: FRESH-c chi-completeness self-consistency.
The filed statement quantifies over ALL odd c != 0; the filed evidence
exercises only c in {-1, +1, +5}. This harness re-derives everything
independently (no import of the claim's evidence code) and attacks the
untested region:

  c in {-3, +3, -5, -7, +7, -11, +11, +9, +15, -15, +27}

including composite c, c divisible by 3, and cells where
gcd(|c|, |d|) > 1 (divisibility satisfied through c rather than R --
arithmetic the |c| = 1 twins never exercise).

Per c, depth r <= DEPTH:
  A1. Enumerate criterion hits {W : sign(d) = sign(c), d | c R(W)}
      by direct composition enumeration (provably complete windows:
      c < 0 => r <= E and 2^E < 3^r; c > 0 => 2^E > 3^r and
      2^E <= (3 + c)^r).
  A2. FORWARD: every hit must realize -- exact orbit simulation of
      x(W) = c R(W)/d(W): positive odd start, per-step valuation ==
      letter, closure at r. Any failure kills part (a) forward.
  A3. NECKLACE: the hit set must be rotation-closed, and every
      rotation value c R(sigma^j W)/d must be a positive odd integer.
  A4. CONVERSE: independent orbit sweep (odd x <= X_MAX, no criterion
      reference) -- every found cycle's word must satisfy the
      criterion; every found cycle with r <= DEPTH must be in the hit
      set; every hit's cycle must be FOUND by the sweep (its realizer
      is an odd start <= X_MAX when small enough).
  A5. Rotation identity re-check on every hit (independent formula).

Also: gcd coverage assertion -- the sample must include cells with
gcd(|c|, |d|) > 1, else the fresh region wasn't actually reached.

Exit 0 = L268 survives this attack. Any nonzero = witness printed.
Runtime ~15 s.
"""

import sys
from math import gcd

X_MAX = 4001
ESCAPE = 10 ** 9
# Depth per modulus, sized so each enumeration stays ~10^6 words:
# the E-window widens like r log2(3 + |c|), so large c gets less depth.
FRESH_C = {-3: 9, 3: 9, -5: 9, -7: 8, 7: 8, -11: 6, 11: 6,
           9: 7, 15: 6, -15: 8, 27: 5}


def v2(n):
    return (n & -n).bit_length() - 1


def R_of(word):
    r = len(word)
    total, A = 0, 0
    for i in range(r):
        total += 3 ** (r - 1 - i) * (1 << A)
        A += word[i]
    return total


def d_of(word):
    return (1 << sum(word)) - 3 ** len(word)


def compositions(E, r):
    """All words of r positive parts summing to E."""
    if r == 1:
        yield (E,)
        return
    for first in range(1, E - r + 2):
        for rest in compositions(E - first, r - 1):
            yield (first,) + rest


def windows(c, r):
    """Provably complete E-window for realized words at (c, r)."""
    if c < 0:
        top = r
        while (1 << (top + 1)) < 3 ** r:
            top += 1
        return range(r, top + 1)
    lo = 1
    while (1 << lo) <= 3 ** r:
        lo += 1
    hi = lo
    while (1 << (hi + 1)) <= (3 + c) ** r:
        hi += 1
    return range(lo, hi + 1)


def hits_for(c, depth):
    out = set()
    for r in range(1, depth + 1):
        for E in windows(c, r):
            d = (1 << E) - 3 ** r
            for w in compositions(E, r):
                if (c * R_of(w)) % d == 0 and ((d > 0) == (c > 0)):
                    out.add(w)
    return out


def simulate(word, c):
    """Exact orbit check of x(W); returns None on success, msg on fail."""
    d, R = d_of(word), R_of(word)
    if (c * R) % d:
        return 'x(W) not an integer'
    x0 = (c * R) // d
    if x0 <= 0 or x0 % 2 == 0:
        return f'x(W) = {x0} not positive odd'
    x = x0
    for a in word:
        m = 3 * x + c
        if m <= 0:
            return f'trajectory left positives at x = {x}'
        if v2(m) != a:
            return f'valuation {v2(m)} != letter {a} at x = {x}'
        x = m >> a
        if x % 2 == 0:
            return f'even iterate {x}'
    return None if x == x0 else f'no closure: {x} != {x0}'


def sweep(c, x_max):
    """Find cycles by orbit iteration, no criterion involved.
    Visited-set detection; orbits escaping past ESCAPE or leaving the
    positive odds contribute no cycle (fine: the SWEEP-MISS check only
    demands cycles through realizers <= x_max, whose orbits ARE their
    cycles and stay small)."""
    cycles = set()
    for x in range(1, x_max + 1, 2):
        y, seen = x, {}
        for step in range(1200):
            if y in seen or y > ESCAPE:
                break
            seen[y] = step
            m = 3 * y + c
            if m <= 0:
                y = -1  # left the positive odds; sentinel never in seen
                break
            y = m >> v2(m)
        else:
            continue
        if y in seen:  # cycle found: values from first visit of y on
            k = seen[y]
            cyc = [u for u, s in seen.items() if s >= k]
            cycles.add(frozenset(cyc))
    return cycles


def word_of(cyc_set, c):
    x0 = min(cyc_set)
    w, x = [], x0
    while True:
        m = 3 * x + c
        a = v2(m)
        w.append(a)
        x = m >> a
        if x == x0:
            return tuple(w)


def main():
    failures = []
    gcd_cells = 0
    for c, DEPTH in FRESH_C.items():
        hits = hits_for(c, DEPTH)
        # A2 forward
        for w in sorted(hits):
            msg = simulate(w, c)
            if msg:
                failures.append(f'FORWARD c={c} W={w}: {msg}')
        # A3 necklace closure + rotation values
        for w in sorted(hits):
            d = d_of(w)
            if gcd(abs(c), abs(d)) > 1:
                gcd_cells += 1
            for j in range(len(w)):
                rot = w[j:] + w[:j]
                if rot not in hits:
                    failures.append(
                        f'NECKLACE c={c} W={w}: rotation {rot} missing')
                xr = c * R_of(rot)
                if xr % d or (xr // d) <= 0 or (xr // d) % 2 == 0:
                    failures.append(
                        f'ROTVAL c={c} W={w} j={j}: value not pos odd int')
        # A5 rotation identity on every hit
        for w in sorted(hits):
            sig = w[1:] + w[:1]
            if (1 << w[0]) * R_of(sig) != 3 * R_of(w) + d_of(w):
                failures.append(f'ROTID c={c} W={w}')
        # A4 converse via sweep
        found = sweep(c, X_MAX)
        for cyc in found:
            w = word_of(cyc, c)
            d = d_of(w)
            crit = ((d > 0) == (c > 0)) and (c * R_of(w)) % d == 0
            if not crit:
                failures.append(
                    f'CONVERSE c={c} cycle={sorted(cyc)}: word {w} '
                    f'fails criterion')
            if len(w) <= DEPTH and w not in hits:
                failures.append(
                    f'CONVERSE c={c} cycle={sorted(cyc)}: word {w} '
                    f'not in hit set')
        found_sets = found
        for w in sorted(hits):
            x0 = c * R_of(w) // d_of(w)
            cyc = frozenset(
                {x0} | {c * R_of(w[j:] + w[:j]) // d_of(w)
                        for j in range(len(w))})
            if x0 <= X_MAX and cyc not in found_sets:
                failures.append(
                    f'SWEEP-MISS c={c} W={w}: cycle {sorted(cyc)} '
                    f'not found by sweep')
        n_cyc_small = sum(1 for cyc in found
                          if len(word_of(cyc, c)) <= DEPTH)
        print(f'c={c:+3d}: {len(hits):3d} hits r<={DEPTH}, '
              f'{len(found)} sweep cycles ({n_cyc_small} within depth), '
              f'all cross-checked')
    if gcd_cells == 0:
        failures.append('COVERAGE: no gcd(|c|, |d|) > 1 cell reached')
    else:
        print(f'coverage: {gcd_cells} hit-rotations on '
              f'gcd(|c|, |d|) > 1 cells')
    if failures:
        print('\n=== FAILURES ===')
        for f in failures[:40]:
            print(' ', f)
        return 1
    print('L268 SURVIVES the fresh-c attack (11 moduli, both signs, '
          'composite and 3-divisible c, gcd>1 cells).')
    return 0


if __name__ == '__main__':
    sys.exit(main())
