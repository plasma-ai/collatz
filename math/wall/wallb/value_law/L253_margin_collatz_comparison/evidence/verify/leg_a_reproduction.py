#!/usr/bin/env python3
"""L253 attack leg A: independent reproduction on wider fences.

Own machinery (backward chain walker + enumerator for the
full-extraction maps M_{q,c}); nothing from the evidence estate.

What this checks (exit 0 iff all pass):
  1. Loop-iff on a WIDER census (odd q in 3..201, both signs, letters
     e <= 40): a trailing anchor self-loop at 1 exists iff q + c is a
     2-power, with letter exactly v_2(q + c); the in-fence admitting
     sets at q <= 33 match the statement ({3,5,9,17,33} at c = -1,
     {3,7,15,31} at c = +1, composite 15 included).
  2. Append law, WALKED (the evidence leg only recomputes the margin
     identity; here the appended word is walked letter for letter):
     at every walked admitting pair (q in {3,5,7,9,15,17}), for every
     realized INTO-1 chain in my enumeration fence, the word with the
     loop letter appended walks to the SAME v_0, stays INTO-1, and
     has rho' = q rho + 2^E exactly.
  3. Repair witness: (5, -1) word (6) walks to (v_0, rho) = (13, 1);
     the appended word (6, 2) walks INTO-1 with rho' = 69 =
     5 * 1 + 2^6 (and 69 != 67, the killed multiplier-3 form).
  4. Margin fixed point s = c at every walked admitting pair, and
     the multiplier-q shape: the Collatz-step form is q = 3 only
     ((3s+1)/2 at c = -1, (3s+1)/4 at c = +1).
  5. Corner family at t = 1..16 (WIDER than full mode's 12 and the
     statement's stale 1..8): (2t, 1, 8, 26) at (3, +1) walks to
     rho = 527 2^{2t} + 27 with 81 v_0 = 2^{2t+35} - 527 2^{2t} - 27;
     the minus source word (2t+5, 1, 1, 1) walks to 81 v =
     2^{2t+8} + 608 2^{2t} + 27; pairing identities
     v_2(v + v_0) = 2t, v_2(v_0 - v) = 1; gap 608 - 527 = 3^4.
  6. Ladder census re-derived (own enumerator; q = 3, r <= 5,
     E <= 16, letters <= 16): the append injection
     mu_c(r+1, E+s) <= 3 mu_c(r, E) + 2^E holds on every in-table
     pair; equality on exactly 21/41 pairs at c = -1 and 9/34 at
     c = +1.

Runtime ~2 s. Deterministic, stdlib only.
"""

import sys


def v2(n):
    return (n & -n).bit_length() - 1


def walk(word, q, c):
    """Walk an ORBIT-ordered word backward from the anchor 1: returns
    (v_0, E, rho) if every letter is exact (realized) and the chain
    is INTO-1, else None. rho from q^r v_0 = 2^E - c rho."""
    v = 1
    for e in reversed(word):
        num = v * (1 << e) - c
        if num % q:
            return None
        v = num // q
        if v % 2 == 0 or v <= 0:
            return None
        if v2(q * v + c) != e:
            return None
    E, r = sum(word), len(word)
    rho = c * ((1 << E) - q ** r * v)
    return v, E, rho


def enumerate_chains(q, c, r_max, e_cap, letter_max):
    """{(r, E): min rho} plus the chain list, backward from 1."""
    table = {}
    frontier = [(1, 0, ())]
    for _ in range(r_max):
        nxt = []
        for v, E, w in frontier:
            for e in range(1, letter_max + 1):
                if E + e > e_cap:
                    break
                num = v * (1 << e) - c
                if num % q:
                    continue
                u = num // q
                if u <= 0 or u % 2 == 0 or v2(q * u + c) != e:
                    continue
                w2 = (e,) + w
                E2 = E + e
                r2 = len(w2)
                rho = c * ((1 << E2) - q ** r2 * u)
                table.setdefault((r2, E2), []).append((rho, u, w2))
                nxt.append((u, E2, w2))
        frontier = nxt
    return table


def main():
    failures = 0

    def check(label, ok):
        nonlocal failures
        print(('PASS' if ok else 'FAIL'), label)
        if not ok:
            failures += 1

    # 1. loop-iff, wide census
    ok, sets = True, {1: [], -1: []}
    for q in range(3, 202, 2):
        for c in (1, -1):
            loops = [e for e in range(1, 41)
                     if (res := walk((e,), q, c)) is not None
                     and res[0] == 1]
            admits = (q + c) & (q + c - 1) == 0
            if admits:
                ok &= loops == [v2(q + c)]
                if q <= 33:
                    sets[c].append(q)
            else:
                ok &= loops == []
    check('loop iff q + c a 2-power with letter v_2(q+c), odd q in '
          '3..201 both signs (wider than the filed q <= 33 fence)', ok)
    check('in-fence admitting sets: {3,5,9,17,33} at c = -1 and '
          '{3,7,15,31} at c = +1 (composite 15 in)',
          sets[-1] == [3, 5, 9, 17, 33] and sets[1] == [3, 7, 15, 31])

    # 2. append law, WALKED
    ok, n_app = True, 0
    for q, c in ((3, 1), (3, -1), (5, -1), (7, 1), (9, -1), (15, 1),
                 (17, -1)):
        s = v2(q + c)
        table = enumerate_chains(q, c, r_max=3, e_cap=12, letter_max=12)
        for (r, E), chains in table.items():
            for rho, u, w in chains:
                res = walk(w + (s,), q, c)
                ok &= res is not None
                if res:
                    v0p, Ep, rhop = res
                    ok &= v0p == u and Ep == E + s \
                        and rhop == q * rho + (1 << E)
                n_app += 1
    check('append law WALKED on %d realized chains at the admitting '
          'pairs: appended word stays INTO-1 with the same v_0 and '
          'rho\' = q rho + 2^E exactly' % n_app, ok and n_app >= 100)

    # 3. repair witness
    w6 = walk((6,), 5, -1)
    w62 = walk((6, 2), 5, -1)
    check('repair witness (5, -1): word (6) -> (v_0, rho) = (13, 1); '
          'appended (6, 2) INTO-1 with rho\' = 69 = 5 rho + 2^6 != 67',
          w6 is not None and (w6[0], w6[2]) == (13, 1)
          and w62 is not None and w62[0] == 13 and w62[2] == 69 != 67)

    # 4. margin fixed point + q = 3-only shape
    ok = True
    for q, c in ((3, 1), (3, -1), (5, -1), (7, 1), (9, -1), (15, 1),
                 (17, -1)):
        s = v2(q + c)
        ok &= (1 << s) == q + c
        ok &= (q * c + 1) % (1 << s) == 0 and (q * c + 1) // (1 << s) == c
    check('margin fixed point s = c at every admitting pair '
          '(2^v_2(q+c) = q + c); the Collatz-step multiplier is q, '
          'hence the Collatz step only at q = 3 (E-shifts 1 and 2: '
          'v_2(2) = 1, v_2(4) = 2)',
          ok and v2(3 - 1) == 1 and v2(3 + 1) == 2)

    # 5. corner family, t = 1..16
    ok = True
    for t in range(1, 17):
        plus = walk((2 * t, 1, 8, 26), 3, 1)
        minus = walk((2 * t + 5, 1, 1, 1), 3, -1)
        ok &= plus is not None and minus is not None
        if not ok or plus is None or minus is None:
            break
        v0, _, rho_p = plus
        v, _, _ = minus
        ok &= rho_p == 527 * (1 << (2 * t)) + 27
        ok &= 81 * v0 == (1 << (2 * t + 35)) - 527 * (1 << (2 * t)) - 27
        ok &= 81 * v == (1 << (2 * t + 8)) + 608 * (1 << (2 * t)) + 27
        ok &= v2(v + v0) == 2 * t and v2(v0 - v) == 1
    check('corner family t = 1..16 (wider than full mode\'s 12 and '
          'the stale statement note 1..8): all walk identities and '
          'pairing depths exact; gap 608 - 527 = 81 = 3^4',
          ok and 608 - 527 == 81 == 3 ** 4)

    # 6. ladder census
    ok_dir = True
    counts = {}
    for c in (1, -1):
        table = enumerate_chains(3, c, r_max=5, e_cap=16, letter_max=16)
        mu = {cell: min(rho for rho, _, _ in chains)
              for cell, chains in table.items()}
        s = v2(3 + c)
        tot = eq = 0
        for (r, E), m in mu.items():
            img = mu.get((r + 1, E + s))
            if img is None:
                continue
            tot += 1
            ok_dir &= img <= 3 * m + (1 << E)
            eq += img == 3 * m + (1 << E)
        counts[c] = (tot, eq)
    check('ladder census (own enumerator): injection direction holds '
          'on every in-table pair', ok_dir)
    check('equality census exactly 21/41 at c = -1 and 9/34 at '
          'c = +1', counts[-1] == (41, 21) and counts[1] == (34, 9))

    print('leg A verdict:',
          'ALL REPRODUCED (wider fences)' if failures == 0
          else '%d failed' % failures)
    return 0 if failures == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
