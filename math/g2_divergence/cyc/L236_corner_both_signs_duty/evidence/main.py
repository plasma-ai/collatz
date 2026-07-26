#!/usr/bin/env python3
"""Evidence for L236 (corner both-signs duty).

What this checks
----------------
1. Corner constants from a fresh certified continued fraction of
   delta = log2 3 (ln 2 / ln 3 enclosed by the exact atanh series
   with proved tail bounds, quotients read off the enclosure):
   q_42 = 127940101513462006853, q_43 = 205632218873398596256,
   p_43 = 325919355854421968365, and index 43 odd = upper side
   (eps43 > 0).
2. The certified brackets of record: eps43 = p_43 - q_43 delta in
   [1.28410754226e-22, 1.28410754227e-22] and Lambda(q_43) =
   eps43 ln 2 in [8.900755224e-23, 8.900755225e-23].
3. The proof's comparison chain, exact: eps43 < 1/(q_42 + q_43) <
   |q_42 delta - p_42|, with margin ratio (1/(q_42+q_43))/eps43
   inside [23.3, 23.4] and the Lemma CF1 instance
   |q_42 delta - p_42| inside [4.783e-21, 4.784e-21].
4. Semiconvergent naming: 1/eps43 < q_43 + q_44 =
   7941964418702608664581, and that integer is a pair sum, NOT a
   convergent (it appears nowhere in the certified q ladder).
5. Exhaustive toy-cell battery: at the cell (q_3, p_3) = (5, 8) the
   same hypothesis eps3 < 1/(q_2 + q_3) holds, and EVERY cyclic
   composition with m >= 2 blocks (k_b >= 1, l_b >= 0, exact
   enumeration; sign of each block decided by the integer
   comparison 2^(k+l) vs 3^k) contains both signs and no zero --
   the statement's shape verified exhaustively where enumeration is
   feasible. Control: the m = 1 "composition" at both cells is
   single-sign (all-upper) -- the m >= 2 fence is load-bearing.
6. Twin duty: the three realized 3n-1 cycles walked exactly; the
   1-cycle sits at (K, A) = (1, 1) = (q_0, p_0) and the 5-cycle at
   (2, 3) = (q_2, p_2) -- mirror corner cells, single-block
   all-lower (m = 1); the 17-cycle sits at (7, 11), certified NOT a
   convergent pair, with m = 2 mixed-sign blocks (4, 1), (3, 3).

Exact integer/Fraction arithmetic in every decided comparison; floats
never enter any decision. Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.1 s in both modes (--quick uses enclosure width ~1e-60,
full ~1e-150; the toy-cell enumeration is exhaustive in both modes).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

Q42 = 127940101513462006853
Q43 = 205632218873398596256
P43 = 325919355854421968365
SEMICONVERGENT = 7941964418702608664581  # q_43 + q_44, NOT a convergent


# ------------------------------------------------- interval primitives

class Undecided(Exception):
    """An interval comparison that cannot be decided at this width."""


def iv_lt(a, b):
    """Decide a < b for intervals/exact values (exact = (x, x))."""
    alo, ahi = a if isinstance(a, tuple) else (a, a)
    blo, bhi = b if isinstance(b, tuple) else (b, b)
    if ahi < blo:
        return True
    if alo > bhi:
        return False
    raise Undecided(f"iv_lt undecided: {float(ahi)} vs {float(blo)}")


def iv_mul(a, b):
    """Product of positive intervals."""
    return (a[0] * b[0], a[1] * b[1])


def iv_div(a, b):
    """Quotient of positive intervals."""
    return (a[0] / b[1], a[1] / b[0])


def iv_abs(a):
    """Absolute value of an interval with decided sign."""
    if a[0] > 0:
        return a
    if a[1] < 0:
        return (-a[1], -a[0])
    raise Undecided("iv_abs: interval contains 0")


# ------------------------------------------ certified log enclosures

def atanh_enclosure(inv, terms):
    """Certified (lo, hi) for atanh(1/inv), inv >= 2: exact partial
    sum plus the geometric tail bound."""
    z = Fraction(1, inv)
    z2 = z * z
    total, zpow = Fraction(0), z
    for k in range(terms):
        total += zpow / (2 * k + 1)
        zpow *= z2
    tail = zpow / ((2 * terms + 1) * (1 - z2))
    return (total, total + tail)


def log_enclosures(digits):
    """(ln2, delta) interval pair certified to ~1e-digits."""
    ln2 = tuple(2 * x for x in atanh_enclosure(3, digits * 11 // 10))
    ln3 = tuple(2 * x for x in atanh_enclosure(2, digits * 17 // 10))
    return ln2, iv_div(ln3, ln2)


def certified_cf(lo, hi):
    """Partial quotients certified by the enclosure."""
    quotients = []
    while True:
        fl, fh = lo.numerator // lo.denominator, hi.numerator // hi.denominator
        if fl != fh:
            return quotients
        quotients.append(fl)
        lo, hi = 1 / (hi - fh), 1 / (lo - fl)


def convergents(quotients):
    """(p_n, q_n) lists from the quotient list."""
    ps, qs = [], []
    p_prev, q_prev, p_cur, q_cur = 1, 0, quotients[0], 1
    ps.append(p_cur)
    qs.append(q_cur)
    for a in quotients[1:]:
        p_prev, p_cur = p_cur, a * p_cur + p_prev
        q_prev, q_cur = q_cur, a * q_cur + q_prev
        ps.append(p_cur)
        qs.append(q_cur)
    return ps, qs


# ------------------------------------------------- toy-cell battery

def block_sign(k, a):
    """Sign of Lambda = a ln2 - k ln3 by integer power comparison."""
    lhs, rhs = 2 ** a, 3 ** k
    return (lhs > rhs) - (lhs < rhs)


def compositions(total, parts, minimum):
    """All ordered compositions of `total` into `parts` parts, each
    >= minimum."""
    if parts == 1:
        if total >= minimum:
            yield (total,)
        return
    for head in range(minimum, total - minimum * (parts - 1) + 1):
        for rest in compositions(total - head, parts - 1, minimum):
            yield (head,) + rest


def toy_cell_battery(k_total, a_total):
    """Enumerate EVERY m >= 2 composition of the cell (k_total,
    a_total) with k_b >= 1, l_b >= 0 (i.e. a_b >= k_b); return
    (count, both_signs_everywhere, no_zero_anywhere)."""
    count, all_both, none_zero = 0, True, True
    for m in range(2, k_total + 1):
        for ks in compositions(k_total, m, 1):
            for aas in compositions(a_total, m, 1):
                if any(a < k for k, a in zip(ks, aas)):
                    continue
                signs = [block_sign(k, a) for k, a in zip(ks, aas)]
                count += 1
                none_zero &= 0 not in signs
                all_both &= (1 in signs) and (-1 in signs)
    return count, all_both, none_zero


# --------------------------------------------------------- twin walk

def twin_cycle(seed):
    """Walk the (3, -1) Syracuse cycle from an odd seed."""
    odds, vs = [seed], []
    n = seed
    while True:
        m = 3 * n - 1
        v = 0
        while m % 2 == 0:
            m //= 2
            v += 1
        vs.append(v)
        if m == seed:
            return odds, vs
        odds.append(m)
        n = m


def twin_blocks(vs):
    """Min-to-min blocks: boundaries after each valuation >= 2."""
    blocks, k = [], 0
    for v in vs:
        k += 1
        if v >= 2:
            blocks.append((k, v - 1))
            k = 0
    if k or not blocks:
        if blocks:
            k0, l0 = blocks[0]
            blocks[0] = (k + k0, l0)
        else:
            blocks = [(k, vs[-1] - 1)]
    return blocks


# --------------------------------------------------------------- main

def main():
    arguments = evidence_parser(
        "Verify L236: corner constants and eps43 brackets from a fresh "
        "certified CF, the proof's exact comparison chain with its "
        "margin, the semiconvergent naming, an exhaustive toy-cell "
        "both-signs battery, and the twin mirror-cell duty."
    ).parse_args()
    digits = 60 if arguments.quick else 150

    checker = Checker()

    # --- leg 1: corner constants from the fresh certified CF
    ln2, delta = log_enclosures(digits)
    quotients = certified_cf(*delta)
    ps, qs = convergents(quotients)
    checker.check("certified CF reaches past index 44", len(quotients) > 45)
    checker.check("q_42 = 127940101513462006853", qs[42] == Q42)
    checker.check("q_43 = 205632218873398596256", qs[43] == Q43)
    checker.check("p_43 = 325919355854421968365", ps[43] == P43)
    eps43 = (P43 - Q43 * delta[1], P43 - Q43 * delta[0])
    checker.check("index 43 odd = upper side: eps43 > 0", eps43[0] > 0)

    # --- leg 2: the brackets of record
    checker.check(
        "eps43 inside [1.28410754226e-22, 1.28410754227e-22]",
        Fraction(128410754226, 10 ** 33) < eps43[0]
        and eps43[1] < Fraction(128410754227, 10 ** 33))
    lam43 = iv_mul(eps43, ln2)
    checker.check(
        "Lambda(q_43) = eps43 ln2 inside [8.900755224e-23, 8.900755225e-23]",
        Fraction(8900755224, 10 ** 32) < lam43[0]
        and lam43[1] < Fraction(8900755225, 10 ** 32))

    # --- leg 3: the comparison chain and its margin
    pair_sum_bound = Fraction(1, Q42 + Q43)
    checker.check("1/(q_42 + q_43) = 1/333572320386860603109",
                  Q42 + Q43 == 333572320386860603109)
    checker.check("chain: eps43 < 1/(q_42 + q_43)",
                  iv_lt(eps43, pair_sum_bound))
    r42 = iv_abs((qs[42] * delta[0] - ps[42], qs[42] * delta[1] - ps[42]))
    checker.check("chain: 1/(q_42 + q_43) < |q_42 delta - p_42|",
                  iv_lt(pair_sum_bound, r42))
    checker.check(
        "Lemma CF1 instance: |q_42 delta - p_42| inside "
        "[4.783e-21, 4.784e-21]",
        Fraction(4783, 10 ** 24) < r42[0] and r42[1] < Fraction(4784, 10 ** 24))
    margin = iv_div((pair_sum_bound, pair_sum_bound), eps43)
    checker.check("margin ratio inside [23.3, 23.4]",
                  Fraction(233, 10) < margin[0]
                  and margin[1] < Fraction(234, 10))

    # --- leg 4: semiconvergent naming
    checker.check("q_43 + q_44 = 7941964418702608664581",
                  qs[43] + qs[44] == SEMICONVERGENT)
    checker.check("1/eps43 < q_43 + q_44 (supporting display)",
                  iv_lt(iv_div((Fraction(1), Fraction(1)), eps43),
                        Fraction(SEMICONVERGENT)))
    checker.check("the semiconvergent is NOT a convergent denominator",
                  SEMICONVERGENT not in qs)

    # --- leg 5: exhaustive toy-cell battery at (q_3, p_3) = (5, 8)
    checker.check("toy cell is (q_3, p_3) = (5, 8)",
                  qs[3] == 5 and ps[3] == 8)
    eps3 = (ps[3] - qs[3] * delta[1], ps[3] - qs[3] * delta[0])
    checker.check("toy hypothesis: 0 < eps3 < 1/(q_2 + q_3)",
                  eps3[0] > 0 and iv_lt(eps3, Fraction(1, qs[2] + qs[3])))
    count, all_both, none_zero = toy_cell_battery(5, 8)
    checker.check(
        f"toy battery: all {count} m >= 2 compositions carry both signs "
        "(count pinned exactly -- a dropped stratum must convict)",
        count == 191 and all_both)
    checker.check("toy battery: no zero block form anywhere", none_zero)
    checker.check(
        "m = 1 control: the single block is all-upper at both cells "
        "(the fence is load-bearing)",
        block_sign(5, 8) == 1 and block_sign(1, 2) == 1)

    # --- leg 6: twin duty at the mirror cells
    walked = {}
    for seed in (1, 5, 17):
        odds, vs = twin_cycle(seed)
        walked[seed] = (len(vs), sum(vs), twin_blocks(vs), odds)
    checker.check("twin 1-cycle at (K, A) = (1, 1) = (q_0, p_0), m = 1",
                  walked[1][0] == 1 and walked[1][1] == 1
                  and (qs[0], ps[0]) == (1, 1) and len(walked[1][2]) == 1)
    checker.check("twin 5-cycle at (K, A) = (2, 3) = (q_2, p_2), m = 1",
                  walked[5][0] == 2 and walked[5][1] == 3
                  and (qs[2], ps[2]) == (2, 3) and len(walked[5][2]) == 1)
    checker.check(
        "twin mirror-cell words are single-block all-lower",
        all(block_sign(k, k + l) == -1
            for seed in (1, 5) for k, l in walked[seed][2]))
    checker.check("twin 17-cycle at (7, 11), NOT a convergent pair",
                  walked[17][0] == 7 and walked[17][1] == 11
                  and (7, 11) not in zip(qs, ps))
    signs17 = [block_sign(k, k + l) for k, l in walked[17][2]]
    checker.check("twin 17-cycle: m = 2 blocks (4, 1), (3, 3), signs (-, +)",
                  walked[17][2] == [(4, 1), (3, 3)] and signs17 == [-1, 1])

    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
