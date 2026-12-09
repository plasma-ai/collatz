"""Machine evidence for L368 (locked-block cycle exclusion).

Verifies, in exact integer and rational arithmetic throughout (no
floats anywhere):

1. Letter forcing (S1) and the integer image sandwich (S2), exhaustive
   over all in-block Syracuse transitions at j = 2..12, both signs.
2. The mechanical-word combinatorics behind the rank-rotation coding
   (S3/S4): the intercept family of a slope is exactly the rotation
   class of its lower Christoffel word, and an intercept shift is one
   adjacent 12 -> 21 swap at the predicted position (q <= 60).
3. The rotation-transport identity, the smooth-difference formula, and
   all-rotation coprimality gcd(rho, |D|) = 1 for every slope and
   rotation, q <= 60, both signs of D -- the |D| = 1 loopholes in
   range are exactly {(t, q, D) = (1, 2, -1)} (the twin word).
4. The Catalan endgame: 2^{q+t} = 3^q + 1 has no solution q >= 2
   (mod-8 kill, corroborated q <= 600); 2^a = 3^q - 1 exactly at
   (q, a) = (1, 1) and (2, 3).
5. Direct exhaustive corroboration: in-block cycles at j = 0..12 --
   only {1} in B_0 for 3n+1; only {1} in B_0 and {5, 7} in B_2 for
   the 3n-1 twin.
6. The block circle map facts (F1-F4), the lift H's gluing identities
   (H1), h o f = id and f o h = id off the gap (H2), the 2/3-adic
   denominator separation (H3), Theorem S's denominator-growth
   mechanism (300 steps past g_R), and the twin autopsy (overlap of
   width exactly 1/4 in place of the gap; the {5, 7} product identity
   witness) -- exact rationals, j = 2..24.
7. Lock census at the certified death blocks (quick: j = 2..7; full
   adds j = 8..12 and the j = 13 death re-derivation): the
   gamma-backchain run to death in exact rationals (death index and
   period match the recorded lock table), death interior to the gap,
   no boundary hits; the cut/arc structure (partition, arc map a
   single q-cycle); the genuine cycle rebuilt independently from the
   lower Christoffel word of the derived slope (in-block, closes in
   exactly q steps, letters match, rank rotation = +p, product
   identity prod(3 + 1/x_i) = 2^E exact, gcd(rho_r, D) = 1 at every
   rotation); and the strict up/down alternation of gap-cycle and
   genuine-cycle points around the circle.
8. (full) Frontier corroboration at the recorded exact-grade lock
   parameters j = 17, 18, 19, 20, 23 (q up to 3,894,297): gcd(p, q) = 1
   (the slope in lowest terms) and D > 0 exactly, rho built by
   divide-and-conquer with letter sum q + p, x_0 = rho/D in-block, and
   sixteen seeded random rotations in-block with the correct region
   letter. gcd(rho, D) = 1 at these scales is theorem content (S7, all
   slopes and rotations) and is not re-run here. The per-step
   exact orbit certificates at these scales are the record's
   compiled-arithmetic runs; a step-by-step pure-Python re-run is
   infeasible (~30 ms per step at j = 18) and is not attempted. The
   j = 24 interval record and the j = 25 honest negative are frontier
   bookkeeping on the claim page and are not re-run.

Runtime: --quick ~ 5 s; full ~ 2-6 min (dominated by the j = 13 death
re-derivation and the j = 20 divide-and-conquer rho).
"""

from __future__ import annotations

import bisect
import math
import random
import sys
from fractions import Fraction
from typing import Any

from tools import Checker, evidence_parser, v2

# recorded lock table: block j -> period q of the locked cycle
# (death index kd = q - 2, round-1 k* = q - 1)
LOCK_Q = {
    2: 3,
    3: 51,
    4: 94,
    5: 47,
    6: 83,
    7: 730,
    8: 5978,
    9: 2493,
    10: 4912,
    11: 417,
    12: 4133,
    13: 41280,
}

# recorded exact-grade frontier certificates: block j -> (k*, p),
# q = k* + 1 (j = 21/22 parameters exist but are NOT credited)
FRONTIER = {
    17: (314322, 183868),
    18: (1568443, 917483),
    19: (739596, 432637),
    20: (3894296, 2278019),
    23: (1867828, 1092610),
}


def christoffel(p: Any, q: Any) -> Any:
    """Lower Christoffel word of slope p/q: letter 2 iff (kp) mod q >= q - p."""
    return [2 if (k * p) % q >= q - p else 1 for k in range(q)]


def intercept_word(r: Any, t: Any, q: Any) -> Any:
    """Intercept-r mechanical word of slope t/q."""
    return [2 if (r + k * t) % q >= q - t else 1 for k in range(q)]


def rho(word: Any) -> Any:
    """Carry sum rho(w) by Horner: NB <- 3 NB + 2^{E_k}."""
    r, e = 0, 0
    for letter in word:
        r = 3 * r + (1 << e)
        e += letter
    return r


def rho_dc(word: Any, a: Any, b: Any) -> Any:
    """(rho, 3^len, E) of word[a:b] by divide-and-conquer concatenation."""
    if b - a <= 1024:
        r, e = 0, 0
        for k in range(a, b):
            r = 3 * r + (1 << e)
            e += word[k]
        return r, 3 ** (b - a), e
    m = (a + b) // 2
    ru, p3u, eu = rho_dc(word, a, m)
    rv, p3v, ev = rho_dc(word, m, b)
    return ru * p3v + (rv << eu), p3u * p3v, eu + ev


def syr(x: Any, c: Any = 1) -> Any:
    """One Syracuse step (3x + c)/2^{v2(3x + c)} with its exponent."""
    y = 3 * x + c
    e = v2(y)
    return y >> e, e


def block_f(x: Any, j: Any) -> Any:
    """The block circle map f_j on rationals (right-continuous branches)."""
    y = 3 * x + 1
    return y / 2 if y < (1 << (j + 2)) else y / 4


def in_block_cycles(j: Any, c: Any) -> Any:
    """All cycles of the sign-c Syracuse map with every odd point in B_j."""
    lo, hi = 1 << j, 1 << (j + 1)
    found = set()
    for x in range(lo | 1, hi, 2):
        orbit, y = {x}, x
        while True:
            y, _ = syr(y, c)
            if not lo <= y < hi:
                break
            if y == x:
                found.add(tuple(sorted(orbit)))
                break
            if y in orbit:
                break
            orbit.add(y)
    return sorted(found)


def leg_s1_s2(checker: Checker, jmax: Any) -> None:
    """S1 letter forcing and S2 integer sandwich, exhaustive, both signs."""
    for c, tag in ((1, 'Syr'), (-1, 'twin')):
        forcing = sandwich = True
        transitions = 0
        for j in range(2, jmax + 1):
            lo, hi, cut, mid = 1 << j, 1 << (j + 1), 1 << (j + 2), 3 << (j - 1)
            img1, img2 = [], []
            for x in range(lo | 1, hi, 2):
                y, e = syr(x, c)
                if not lo <= y < hi:
                    continue
                transitions += 1
                # S1: e in {1, 2}; letter 1 below the cut, letter 2 above
                forcing &= e in (1, 2)
                forcing &= (3 * x + c < cut) if e == 1 else (3 * x + c > cut)
                (img1 if e == 1 else img2).append(y)
            # S2: every letter-2 image below every letter-1 image, gap >= 2
            if img1 and img2:
                sandwich &= max(img2) + 2 <= min(img1)
                sandwich &= max(img2) < mid < min(img1)
        checker.check(
            f'S1 letter forcing ({tag}), j = 2..{jmax} ({transitions} transitions)',
            forcing,
        )
        checker.check(f'S2 integer sandwich sep >= 2 ({tag}), j = 2..{jmax}', sandwich)


def leg_words(checker: Checker, qmax: Any) -> None:
    """S3/S4 combinatorics, transport, smooth difference, coprimality."""
    rot_class = swap_ok = transport = smooth = True
    coprime_loopholes = []
    pairs = 0
    for q in range(2, qmax + 1):
        for t in range(1, q):
            if math.gcd(t, q) != 1:
                continue
            pairs += 1
            base = christoffel(t, q)
            rotations = {tuple(base[m:] + base[:m]) for m in range(q)}
            intercepts = [intercept_word(r, t, q) for r in range(q)]
            # S4: the intercept family is exactly the rotation class
            rot_class &= {tuple(w) for w in intercepts} == rotations
            # S7(b): intercept shift = one adjacent 12 -> 21 swap at the
            # predicted position t^{-1}(q - t - 1 - r) mod q
            tinv = pow(t, -1, q)
            for r in range(q):
                w0, w1 = intercepts[r], intercepts[(r + 1) % q]
                diffs = [k for k in range(q) if w0[k] != w1[k]]
                k1 = tinv * (q - t - 1 - r) % q
                k2 = (k1 + 1) % q
                swap_ok &= diffs == sorted((k1, k2))
                swap_ok &= (w0[k1], w0[k2]) == (1, 2)
                swap_ok &= (w1[k1], w1[k2]) == (2, 1)
                # (c) smooth difference at a non-wrapping swap
                if k2 == k1 + 1:
                    ek = sum(w0[:k1])
                    smooth &= rho(w0) - rho(w1) == -(3 ** (q - k1 - 2)) * (
                        1 << (ek + 1)
                    )
            # S7(a): transport identity at every split
            d = (1 << (q + t)) - 3**q
            r_base = rho(base)
            for cut_at in range(1, q):
                u, v = base[:cut_at], base[cut_at:]
                transport &= (1 << sum(u)) * rho(v + u) == 3**cut_at * r_base + d * rho(
                    u
                )
            # S7: all-rotation coprimality (D carries its sign; the gcd
            # sees |D|, so this covers both maps at once)
            if abs(d) == 1:
                coprime_loopholes.append((t, q, d))
            elif any(math.gcd(rho(base[m:] + base[:m]), abs(d)) != 1 for m in range(q)):
                coprime_loopholes.append(('GCD-FAIL', t, q))
    checker.check(
        f'S4 intercept family = rotation class, q <= {qmax} ({pairs} slopes)', rot_class
    )
    checker.check(
        'S7(b) intercept shift = adjacent 12->21 swap at t^-1(q-t-1-r)', swap_ok
    )
    checker.check('S7(c) smooth-difference formula at non-wrapping swaps', smooth)
    checker.check('S7(a) transport identity at every (word, split)', transport)
    checker.check(
        'S7 all-rotation coprimality; |D| = 1 loopholes exactly {(1, 2, -1)}',
        coprime_loopholes == [(1, 2, -1)],
        str(coprime_loopholes[:5]),
    )


def leg_catalan(checker: Checker, qmax: Any) -> None:
    """S8: the Catalan-type endpoint, both branches."""
    plus = [
        (q, a)
        for q in range(2, qmax + 1)
        for a in ((3**q + 1).bit_length() - 1,)
        if 1 << a == 3**q + 1
    ]
    minus = [
        (q, a)
        for q in range(1, qmax + 1)
        for a in ((3**q - 1).bit_length() - 1,)
        if 1 << a == 3**q - 1
    ]
    checker.check(
        f'S8 2^a = 3^q + 1 empty for q = 2..{qmax} (mod-8 kill)',
        plus == [] and all(pow(3, q, 8) in (1, 3) for q in range(2, 50)),
    )
    checker.check(
        'S8 twin branch 2^a = 3^q - 1 exactly (1, 1), (2, 3)', minus == [(1, 1), (2, 3)]
    )


def leg_exhaustive(checker: Checker, jmax: Any) -> None:
    """Direct in-block cycle inventory, both signs."""
    fwd = {(j, cyc) for j in range(jmax + 1) for cyc in in_block_cycles(j, 1)}
    twin = {(j, cyc) for j in range(jmax + 1) for cyc in in_block_cycles(j, -1)}
    checker.check(
        f'exhaustive j = 0..{jmax}: Syr in-block cycles = {{1}} in B_0 only',
        fwd == {(0, (1,))},
    )
    checker.check(
        f'exhaustive j = 0..{jmax}: twin in-block cycles = '
        '{1} in B_0 and {5, 7} in B_2',
        twin == {(0, (1,)), (2, (5, 7))},
    )


def leg_map_facts(checker: Checker, jmax: Any) -> None:
    """F1-F4, H1, H2, H3, Theorem S growth, twin autopsy -- exact."""
    facts = h2 = h3 = growth = twin = True
    for j in range(2, jmax + 1):
        s = Fraction(1 << j)
        top = Fraction(1 << (j + 1))
        gamma = Fraction((1 << (j + 2)) - 1, 3)
        g_l = 3 * Fraction(1 << (j - 1)) + Fraction(1, 4)
        g_r = 3 * Fraction(1 << (j - 1)) + Fraction(1, 2)
        # F2/F4: seam gluing and ordering
        facts &= (3 * gamma + 1) / 2 == top and (3 * gamma + 1) / 4 == s
        facts &= block_f(s, j) == g_r and s < gamma < g_l < g_r < top
        # F1 branch images: letter 1 fills [g_R, top), letter 2 [s, g_L)
        facts &= block_f(gamma, j) == s
        facts &= (3 * top + 1) / 4 == g_l
        # H1 gluing: (4 g_L - 1)/3 = top, (2 g_R - 1)/3 + s = top,
        # H(top-) = gamma + s
        facts &= (4 * g_l - 1) / 3 == top
        facts &= (2 * g_r - 1) / 3 + s == top
        facts &= (2 * top - 1) / 3 + s == gamma + (1 << j)
        # H2: h(f(x)) = x on a grid crossing both branches + specials;
        # f(h(y)) = y off the gap
        for x in [
            s,
            gamma,
            gamma - Fraction(1, 8),
            top - Fraction(1, 8),
            s + Fraction(3, 8),
        ]:
            y = block_f(x, j)
            hy = (
                (4 * y - 1) / 3
                if s <= y < g_l
                else s
                if g_l <= y <= g_r
                else (2 * y - 1) / 3
            )
            h2 &= hy == x
        for y in [s, g_r, top - Fraction(1, 8), s + Fraction(1, 8)]:
            hy = (
                (4 * y - 1) / 3
                if s <= y < g_l
                else s
                if g_l <= y <= g_r
                else (2 * y - 1) / 3
            )
            h2 &= block_f(hy, j) == (y if not g_l <= y < g_r else g_r)
        # H3: gap endpoints have denominators 4 and 2; gamma's is 1 or 3
        h3 &= g_l.denominator == 4 and g_r.denominator == 2
        h3 &= gamma.denominator in (1, 3)
        # Theorem S: from g_R the reduced denominator is an exact power
        # of 2 with strictly increasing exponent, numerator always odd
        x, m = g_r, 1
        for _ in range(300):
            x = block_f(x, j)
            m_new = x.denominator.bit_length() - 1
            growth &= (1 << m_new) == x.denominator
            growth &= x.numerator % 2 == 1 and m_new > m
            m = m_new
        # twin autopsy: the branch images [(3s-1)/2, top) and
        # [s, (3 top - 1)/4) overlap in a window of width exactly 1/4
        # that contains no integer at all
        o_lo = (3 * s - 1) / 2
        o_hi = (3 * top - 1) / 4
        twin &= o_hi - o_lo == Fraction(1, 4)
        twin &= math.floor(o_hi) < o_lo
    checker.check(f'F1-F4 + H1 gluing identities exact, j = 2..{jmax}', facts)
    checker.check('H2: h o f = id everywhere; f o h = id off the gap', h2)
    checker.check('H3 denominator separation (gap endpoints 4, 2; gamma odd)', h3)
    checker.check(
        'Theorem S: denominator 2^m strictly grows past g_R (300 steps)', growth
    )
    checker.check(
        'twin autopsy: overlap window width exactly 1/4, no odd integer', twin
    )
    # the {5, 7} witness: product identity flips on the twin
    five, seven = Fraction(5), Fraction(7)
    checker.check(
        'twin {5, 7} witness: prod(3 - 1/x) = 8 = 2^3 < 9 exact',
        (3 - 1 / five) * (3 - 1 / seven) == 8,
    )


def backchain(j: Any, cap: Any) -> Any:
    """Run the gamma-backchain of f_j to death, in integer pairs.

    Points are reduced pairs (a, m) meaning a/3^m. Returns (chain, kd)
    with chain the list gamma_0..gamma_{-kd} and kd the death index
    (interior to the open gap), or (chain, None) if no death within
    cap steps. Asserts no boundary or seam hits along the way (the
    machine face of Lemma H3 and Theorem S).
    """
    gl4 = 3 * (1 << (j + 1)) + 1  # 4 g_L
    gr2 = 3 * (1 << j) + 1  # 2 g_R
    a, m, pw3 = (1 << (j + 2)) - 1, 1, 3
    while m > 0 and a % 3 == 0:
        a, m, pw3 = a // 3, m - 1, pw3 // 3
    chain = [(a, m)]
    for _ in range(cap):
        if not (4 * a != gl4 * pw3 and 2 * a != gr2 * pw3):
            raise AssertionError(
                'check failed: 4 * a != gl4 * pw3 and 2 * a != gr2 * pw3'
            )
        if not (a != (1 << j) * pw3):
            raise AssertionError('check failed: a != (1 << j) * pw3')
        left = 4 * a < gl4 * pw3
        if not left and 2 * a < gr2 * pw3:
            return chain, len(chain) - 1
        a = (4 * a - pw3) if left else (2 * a - pw3)
        m, pw3 = m + 1, pw3 * 3
        while m > 0 and a % 3 == 0:
            a, m, pw3 = a // 3, m - 1, pw3 // 3
        chain.append((a, m))
    return chain, None


def genuine_cycle(j: Any, q: Any, p: Any) -> Any:
    """Rebuild the locked cycle from the Christoffel word of slope p/q.

    Returns (word, D, orbit) with the rational orbit verified in-block,
    letter-faithful against the word, and closed in exactly q steps.
    """
    lo, hi = Fraction(1 << j), Fraction(1 << (j + 1))
    if not (math.gcd(p, q) == 1):
        raise AssertionError('check failed: math.gcd(p, q) == 1')
    d = (1 << (q + p)) - 3**q
    if not (d > 0):
        raise AssertionError('check failed: d > 0')
    word = christoffel(p, q)
    x = Fraction(rho(word), d)
    orbit = []
    for letter in word:
        if not (lo <= x < hi):
            raise AssertionError(f'j={j}: orbit left the block')
        y = 3 * x + 1
        if not ((letter == 1) == (y < (1 << (j + 2)))):
            raise AssertionError(f'j={j}: letter')
        orbit.append(x)
        x = y / (1 << letter)
    if not (x == orbit[0]):
        raise AssertionError(f'j={j}: orbit did not close')
    return word, d, orbit


def leg_census(checker: Checker, blocks: Any) -> None:
    """The lock census at certified death blocks."""
    for j in blocks:
        q = LOCK_Q[j]
        chain, kd = backchain(j, q + 10)
        checker.check(
            f'census j = {j}: backchain dies at kd = q - 2 (q = {q})', kd == q - 2
        )
        if not (kd is not None):
            raise AssertionError('check failed: kd is not None')
        s = Fraction(1 << j)
        g_l = 3 * Fraction(1 << (j - 1)) + Fraction(1, 4)
        g_r = 3 * Fraction(1 << (j - 1)) + Fraction(1, 2)
        dead = Fraction(chain[kd][0], 3 ** chain[kd][1])
        checker.check(f'census j = {j}: death interior to the gap', g_l < dead < g_r)
        if j == 13:
            continue  # death re-derivation only at j = 13 (census sizes)
        # the q cuts partition the circle; the slope p is the number of
        # arcs inside the letter-2 cell [gamma, top)
        cuts = sorted([s] + [Fraction(a, 3**m) for a, m in chain])
        top = Fraction(1 << (j + 1))
        gamma = Fraction((1 << (j + 2)) - 1, 3)
        ok_cuts = len(set(cuts)) == q and cuts[0] == s
        p = sum(1 for c in cuts if c >= gamma)
        word, d, orbit = genuine_cycle(j, q, p)
        checker.check(
            f'census j = {j}: genuine cycle from Christoffel '
            f'slope {p}/{q} closes in-block, {q} distinct points',
            len(set(orbit)) == q,
        )
        succ = []
        for i in range(q):
            left = cuts[i]
            right = cuts[i + 1] if i + 1 < q else top
            e = 1 if 3 * left + 1 < (1 << (j + 2)) else 2
            img_lo = (3 * left + 1) / (1 << e)
            img_hi = (3 * right + 1) / (1 << e)
            ok_cuts &= img_lo < img_hi
            # no cut strictly inside the open image interval
            ok_cuts &= (
                bisect.bisect_left(cuts, img_hi) - bisect.bisect_right(cuts, img_lo)
                <= 0
            )
            succ.append(bisect.bisect_right(cuts, img_lo) - 1)
        visited, at = set(), 0
        for _ in range(q):
            visited.add(at)
            at = succ[at]
        checker.check(
            f'census j = {j}: arc map is a single {q}-cycle',
            ok_cuts and len(visited) == q and at == 0,
        )
        # rank rotation: T acts on orbit ranks as + p mod q
        ranks = {x: r for r, x in enumerate(sorted(orbit))}
        rot = all(
            ranks[orbit[(k + 1) % q]] == (ranks[orbit[k]] + p) % q for k in range(q)
        )
        checker.check(f'census j = {j}: rank rotation = +{p} (mod {q})', rot)
        # product identity, exact
        prod = Fraction(1)
        for x in orbit:
            prod *= 3 + 1 / x
        checker.check(
            f'census j = {j}: prod(3 + 1/x_i) = 2^{q + p} exact', prod == 1 << (q + p)
        )
        # all-rotation coprimality by incremental transport
        r, ok_gcd = rho(word), True
        for letter in word:
            ok_gcd &= math.gcd(r, d) == 1
            r = (3 * r + d) >> letter
        checker.check(
            f'census j = {j}: gcd(rho_r, D) = 1 at every rotation',
            ok_gcd and r == rho(word),
        )
        # zero census: gap-cycle and genuine-cycle points strictly
        # alternate around the circle
        tagged = sorted([(x, 'down') for x in cuts] + [(x, 'up') for x in orbit])
        alt = len(tagged) == 2 * q and all(
            tagged[i][1] != tagged[i + 1][1] for i in range(2 * q - 1)
        )
        checker.check(f'census j = {j}: 2q zeros strictly alternate up/down', alt)


def leg_frontier(checker: Checker) -> None:
    """Frontier corroboration at the recorded exact-grade parameters."""
    rng = random.Random(368)
    for j, (kstar, p) in sorted(FRONTIER.items()):
        q = kstar + 1
        e = q + p
        d = (1 << e) - 3**q
        checker.check(
            f'frontier j = {j}: gcd(p, q) = 1 and D > 0', math.gcd(p, q) == 1 and d > 0
        )
        word = christoffel(p, q)
        r, _, e_chk = rho_dc(word, 0, q)
        checker.check(f'frontier j = {j}: letter sum = q + p (q = {q:,})', e_chk == e)
        # coprimality gcd(rho_r, D) = 1 at scale is theorem content
        # (S7 holds for every slope and rotation); it is not re-run here
        lo, hi = d << j, d << (j + 1)
        checker.check(f'frontier j = {j}: x_0 = rho/D in-block', lo <= r < hi)
        ok = True
        for _ in range(16):
            m = rng.randrange(q)
            rr, _, _ = rho_dc(word[m:] + word[:m], 0, q)
            ok &= lo <= rr < hi
            ok &= (word[m] == 1) == (3 * rr + d < (d << (j + 2)))
        checker.check(
            f'frontier j = {j}: 16 sampled rotations in-block, letters match', ok
        )


def main() -> None:
    """Run the evidence verification suite."""
    args = evidence_parser(__doc__).parse_args()
    quick = args.quick
    checker = Checker()
    print('== L368 locked-block exclusion: S1/S2 forcing and sandwich ==')
    leg_s1_s2(checker, 10 if quick else 12)
    print('== word combinatorics, transport, coprimality ==')
    leg_words(checker, 40 if quick else 60)
    print('== Catalan endgame ==')
    leg_catalan(checker, 300 if quick else 600)
    print('== direct in-block inventories ==')
    leg_exhaustive(checker, 10 if quick else 12)
    print('== block circle map: F1-F4, H1-H3, Theorem S, twin autopsy ==')
    leg_map_facts(checker, 24)
    print('== lock census ==')
    leg_census(checker, range(2, 8) if quick else range(2, 14))
    if not quick:
        print('== frontier corroboration (recorded exact-grade locks) ==')
        leg_frontier(checker)
    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
