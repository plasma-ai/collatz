#!/usr/bin/env python3
"""V4 independent attack harness for L49 (two-track witness).

Fully independent implementation from _proof.md's text (no imports
from the claim's evidence/). Legs:

A. Exhaustive all-N extremal sweep of D(w, N) = 2^k count(w, N) - N
   over ALL N <= N_MAX, k <= K_MAX, for S_W (bound 2), S_W' (bound 8),
   S_W(m) for m in M_LIST (bound 2). Exceeds the old horizon.
B. Registry-scope probe: S_W(m) at m = 1, 2 (filed page says m >= 3;
   row of record says 'every m') -- full structural battery.
C. Analytic recomputation: count(w, N) via Lemma-T residue classes +
   exact interval counts (no orbit simulation), vs direct counts.
D. Small-N boundary: all N in [1, 64], k <= 8, uniform bound check.
E. Ax2 integer-form sweep at 10^6 for S_W, S_W', S_W(3).

Exit 0 iff no violation found (i.e., the attack FAILS to kill).
"""

import sys
from fractions import Fraction

N_MAX = 30000
K_MAX = 13
M_LIST = (3, 4, 13)


def t0(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


# --- my own constructions, written from the PROOF prose ---

def build_g():
    """g(n) = n-th non-multiple of 5 via the block formula 5q + r."""
    def g(n):
        q, r = divmod(n - 1, 4)
        return 5 * q + (r + 1)
    return g


def build_h():
    """Parity-preserving block matching [16Q+1,16Q+16] -> J_Q."""
    odd_targets = [1, 3, 7, 9, 11, 13, 17, 19]
    even_targets = [2, 4, 6, 8, 12, 14, 16, 18]

    def h(n):
        q, t = divmod(n - 1, 16)
        j, par = divmod(t, 2)
        return 20 * q + (odd_targets[j] if par == 0 else even_targets[j])
    return h


def sw_system(relabel):
    """S_W-shaped system: F-track = 5Z+, G-track = relabel image.

    Returns step(x) -> (Tx, pi(x)). Inverts the relabeling by a
    growable table (independent of the evidence's closed forms).
    """
    inv = {}
    state = [0]  # last n tabulated

    def ensure(x):
        # relabel is within 2 of 5n/4, so n > (4/5)(x + 2) implies
        # relabel(n) > x; over-tabulate to that horizon plus slack.
        horizon = (4 * (x + 2)) // 5 + 8
        while state[0] < horizon:
            state[0] += 1
            inv[relabel(state[0])] = state[0]

    def step(x):
        if x % 5 == 0:
            n = x // 5
            return 5 * t0(n), n % 2
        ensure(x)
        n = inv[x]
        return relabel(t0(n)), n % 2
    return step


def swm_system(m):
    """S_W(m) from the PROOF: U_G = {1,2 mod 4m}, phi_G, phi_F."""
    def phi_g(n):
        if n % 2 == 1:
            j = (n + 1) // 2
            return 4 * m * (j - 1) + 1
        j = n // 2
        return 4 * m * (j - 1) + 2

    def phi_f(n):
        q, i = divmod(n - 1, 4 * m - 2)
        return 4 * m * q + (i + 1) + 2

    inv_g, inv_f = {}, {}
    state = [0, 0]  # last n tabulated per track

    def ensure(x):
        while state[0] == 0 or phi_g(state[0]) < x:
            state[0] += 1
            inv_g[phi_g(state[0])] = state[0]
        while state[1] == 0 or phi_f(state[1]) < x:
            state[1] += 1
            inv_f[phi_f(state[1])] = state[1]

    def step(x):
        ensure(x)
        if x in inv_g:
            n = inv_g[x]
            return phi_g(t0(n)), n % 2
        n = inv_f[x]
        return phi_f(t0(n)), n % 2
    return step, phi_g, phi_f


def words_all(step, n_max, k_max):
    """k_max-itinerary for every x in [1, n_max]."""
    out = []
    for x in range(1, n_max + 1):
        word = 0
        y = x
        for i in range(k_max):
            y_next, bit = step(y)
            word |= bit << i
            y = y_next
        out.append(word)
    return out


def extremal_sweep(step, n_max, k_max, bound, label):
    """Exact extremes of D(w,N) = 2^k count(w,N) - N over ALL N <= n_max.

    D decreases by 1 as N increments without a hit and jumps by 2^k - 1
    at hits, so extremes occur at hits / just before hits / at ends.
    Walking occurrence lists per word covers every N exactly.
    """
    words = words_all(step, n_max, k_max)
    worst = Fraction(0)
    worst_at = None
    for k in range(1, k_max + 1):
        mask = (1 << k) - 1
        occurrences = {}
        for x, word in enumerate(words, start=1):
            occurrences.setdefault(word & mask, []).append(x)
        two_k = 1 << k
        for w in range(two_k):
            occ = occurrences.get(w, [])
            # D(w, N) = two_k * count - N; count steps at each occ.
            # candidates: N = occ_i (max after hit), N = occ_{i+1} - 1
            # (min before next hit), N = n_max, N = occ_0 - 1.
            candidates = []
            for i, position in enumerate(occ):
                candidates.append((position, i + 1))
                nxt = occ[i + 1] - 1 if i + 1 < len(occ) else n_max
                candidates.append((nxt, i + 1))
            if occ:
                candidates.append((occ[0] - 1, 0))
            else:
                candidates.append((n_max, 0))
            for n_val, count in candidates:
                if n_val < 1:
                    continue
                deviation = Fraction(abs(two_k * count - n_val), two_k)
                if deviation > worst:
                    worst = deviation
                    worst_at = (k, w, n_val)
                if deviation > bound:
                    print(f'[KILL] {label}: |count - N/2^k| = {deviation} '
                          f'> {bound} at k={k} w={w:0{k}b} N={n_val}')
                    return False, worst, worst_at
    print(f'[ok] {label}: all-N sweep N<={n_max} k<={k_max}: '
          f'supremum {worst} (= {float(worst):.6f}) at {worst_at}, '
          f'bound {bound} holds')
    return True, worst, worst_at


def structural_battery(m, n_sweep=20000):
    """Full structural check of S_W(m) -- used for m in {1, 2} too."""
    step, phi_g, phi_f = swm_system(m)
    issues = []
    img_g = [phi_g(n) for n in range(1, n_sweep + 1)]
    img_f = [phi_f(n) for n in range(1, n_sweep + 1)]
    if not all(a < b for a, b in zip(img_g, img_g[1:])):
        issues.append('phi_G not strictly increasing')
    if not all(a < b for a, b in zip(img_f, img_f[1:])):
        issues.append('phi_F not strictly increasing')
    if not all(phi_g(n) % 2 == n % 2 for n in range(1, n_sweep + 1)):
        issues.append('phi_G not parity-preserving')
    if not all(phi_f(n) % 2 == n % 2 for n in range(1, n_sweep + 1)):
        issues.append('phi_F not parity-preserving')
    if sorted(img_g + img_f)[:n_sweep] != list(range(1, n_sweep + 1)):
        issues.append('images do not partition an initial segment')
    if not (step(1)[0] == 2 and step(2)[0] == 1):
        issues.append('true cycle {1,2} broken')
    if not (step(3)[0] == 4 and step(4)[0] == 3):
        issues.append('planted cycle {3,4} broken')
    if not all(step(x)[1] == x % 2 for x in range(1, n_sweep + 1)):
        issues.append('Ax-P fails')
    # Ax2 integer form, C1 = 11m
    for x in range(1, n_sweep + 1):
        t_x, bit = step(x)
        err = abs(2 * t_x - x) if bit == 0 else abs(2 * t_x - 3 * x)
        if err > 22 * m:
            issues.append(f'Ax2 breach at x={x}: {err} > {22 * m}')
            break
    # bad-set density floor: #(U_F cap [1,N]) >= (1 - 1/2m) N - 4m
    for big_n in (10 ** 3, 10 ** 4):
        u_f = sum(1 for x in range(1, big_n + 1)
                  if (x - 1) % (4 * m) + 1 > 2)
        if 2 * m * u_f < (2 * m - 1) * big_n - 8 * m * m:
            issues.append(f'bad-set floor fails at N={big_n}')
    return issues


def analytic_recount(n_max=10 ** 4, k_max=10):
    """Leg C: count(w,N) for S_W via Lemma-T residues + intervals,
    no orbit simulation; compare against direct simulation."""
    # residue r_w mod 2^k for each word by the Terras bijection,
    # computed by the inverse construction (walk backwards):
    # r for word w: solve iteratively -- build map residue -> word.
    g = build_g()
    step = sw_system(g)
    for k in range(1, k_max + 1):
        two_k = 1 << k
        word_of_residue = {}
        for r in range(1, two_k + 1):
            word = 0
            y = r
            for i in range(k):
                word |= (y % 2) << i
                y = t0(y)
            word_of_residue[r % two_k] = word
        if len(set(word_of_residue.values())) != two_k:
            print(f'[KILL] Lemma T fails at k={k}')
            return False
        residue_of_word = {w: r for r, w in word_of_residue.items()}
        # analytic counts at a few N values incl. awkward ones
        for big_n in (1, 2, 3, 7, 63, 64, 65, 1000, 9999, n_max):
            l_f = big_n // 5
            l_g = big_n - big_n // 5
            direct = {}
            for x in range(1, big_n + 1):
                word = 0
                y = x
                for i in range(k):
                    y_next, bit = step(y)
                    word |= bit << i
                    y = y_next
                direct[word] = direct.get(word, 0) + 1
            for w in range(two_k):
                r = residue_of_word[w]
                rr = r if r != 0 else two_k
                analytic = (max(0, (l_f - rr) // two_k + 1)
                            + max(0, (l_g - rr) // two_k + 1))
                if analytic != direct.get(w, 0):
                    print(f'[KILL] analytic != direct at k={k} '
                          f'w={w:0{k}b} N={big_n}: '
                          f'{analytic} vs {direct.get(w, 0)}')
                    return False
    print(f'[ok] analytic residue-formula recount matches direct '
          f'simulation for all k <= {k_max}, probe N values')
    return True


def main():
    ok = True

    print('== leg A: all-N extremal sweeps ==')
    g = build_g()
    h = build_h()
    result, _, _ = extremal_sweep(sw_system(g), N_MAX, K_MAX, 2, 'S_W')
    ok &= result
    result, _, _ = extremal_sweep(sw_system(h), N_MAX, K_MAX, 8, "S_W'")
    ok &= result
    for m in M_LIST:
        step, _, _ = swm_system(m)
        result, _, _ = extremal_sweep(step, N_MAX, K_MAX, 2, f'S_W({m})')
        ok &= result

    print('== leg B: registry-scope probe m = 1, 2 ==')
    for m in (1, 2):
        issues = structural_battery(m)
        if issues:
            print(f'[note] S_W({m}) structural issues: {issues}')
        else:
            step, _, _ = swm_system(m)
            result, _, _ = extremal_sweep(step, 10 ** 4, 10, 2,
                                          f'S_W({m})')
            if result:
                print(f'[note] S_W({m}): construction works below the '
                      f'filed m >= 3 fence (full battery + C2 = 2)')
            ok &= result

    print('== leg C: analytic recount ==')
    ok &= analytic_recount()

    print('== leg D: small-N boundary, S_W ==')
    result, _, _ = extremal_sweep(sw_system(g), 64, 8, 2, 'S_W small-N')
    ok &= result

    print('== leg E: Ax2 at 10^6 ==')
    for label, system, c1 in (('S_W', sw_system(g), 4),
                              ("S_W'", sw_system(h), 6)):
        breach = None
        for x in range(1, 10 ** 6 + 1):
            t_x, bit = system(x)
            err = abs(2 * t_x - x) if bit == 0 else abs(2 * t_x - 3 * x)
            if err > 2 * c1:
                breach = (x, err)
                break
        if breach:
            print(f'[KILL] {label}: Ax2 breach at {breach}')
            ok = False
        else:
            print(f'[ok] {label}: Ax2 integer form clean to horizon')

    print('ATTACK FAILED TO KILL' if ok else 'ATTACK SUCCEEDED (KILL)')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
