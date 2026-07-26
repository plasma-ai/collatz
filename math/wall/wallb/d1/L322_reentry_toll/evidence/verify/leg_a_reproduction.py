#!/usr/bin/env python3
"""L322 attack leg A: independent reproduction of the load-bearing
numerics (TL0 / TL1 sign law / TL2 ladder / TL3 brackets / SG reads).

All machinery here is written fresh from the statement's definitions
(affine action, word builders, orbit rider) -- nothing consumed from
the claim's evidence estate. Every verdict is an exact integer or
rational compare.

What this checks (exit 0 iff all pass):
  1. TL0: c_u(O) = 28 * 3^O - 10 * 2^N for every odd O in 3..45
     (WIDER than the evidence's 3..29 -- the claim says every odd O);
     the anchor replay -28 -> ... -> -10 rides the actual T-orbit and
     the parity letters equal u(O) on the way; c_u(17) = 2273747284.
  2. TL1 sign law re-derived: the six tight cells are supercritical
     with negative NON-integral cores ((19, 30) reduced denominator
     88519643 = 3^19 - 2^30); the composite-constant law
     c_{U||V} = 3^{O_V} c_U + 2^{N_U} c_V (verified against direct
     composition); rotations preserve letter totals and keep the
     constant positive on random concatenations of tight words, so
     every rotated composite core is negative; positivity lemma
     (c_w > 0 for any word with >= 1 odd letter) on random words;
     subcritical control: core(u(17)) in (447, 448).
  3. TL2 (19, 30) ladder: a = 21805902836, b = 88519643 coprime;
     rungs r_1..r_4 computed from the congruence and pinned against
     the page values (r_1 = 2^31 - 28, r_2 = 1352969444040638436,
     r_3 ~ 2^91, r_4 ~ 2^121, exact); floor identity
     b r_m + a == k 2^(mN+1), k >= 1; no-self-funding
     b A^m(r_m) < 2^((m+1)N+1) - a at m = 1..3 where the rider ALSO
     verifies the orbit letters equal (u(19))^m en route (stronger
     than the evidence leg, which rides without re-reading letters);
     budget form mN + 1 <= bitlen(b r_m + a) - 1 at each rung.
  4. TL3: 3^O < 2^(N+1) at the six cells; 3^152 < 2^241;
     3^171 > 2^271; 28 * 2^25 < 2^31 - 28; in-vivo bracket
     0 < 2^30 x_30 - 3^19 x_0 = c_u on the minimal member.
  5. SG: min(v_2(x+1), v_2(x+7)) <= 1 exhaustive to 3 * 10^5; at all
     six cells the minimal entry x_0 = 2^(N+1) - 28 has x_2 = x_0/4
     odd with v_2(x_2+7) = N - 1 and v_2(x_2+1) = 1 exactly, and a
     second (non-minimal) class member gives v_2(x_2+7) >= N - 1.

Runtime ~1 s. Deterministic, stdlib only.
"""

import random
import sys
from fractions import Fraction
from math import gcd

# ------------------------------------------------------------ machinery

def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def letters(x, n):
    out = []
    for _ in range(n):
        out.append(x & 1)
        x = T(x)
    return out


def compose(word):
    """(k, b, c): following word maps x -> (3^k x + c) / 2^b."""
    k, b, c = 0, 0, 0
    for w in word:
        if w:
            k, b, c = k + 1, b + 1, 3 * c + (1 << b)
        else:
            b += 1
    return k, b, c


def u_word(o):
    """u(O) = 0 || W*(O), W*(O) = 0 1 (011)^((O-1)/2)."""
    return [0, 0, 1] + [0, 1, 1] * ((o - 1) // 2)


def core(word):
    k, b, c = compose(word)
    return Fraction(c, (1 << b) - 3 ** k)


TIGHT = [(o, (3 * o + 3) // 2) for o in range(19, 30, 2)]


def main():
    failures = 0

    def check(label, ok):
        nonlocal failures
        print(('PASS' if ok else 'FAIL'), label)
        if not ok:
            failures += 1

    # 1. TL0 -- closed form on 3..45, anchor replay with letter audit
    ok_cf = ok_anchor = True
    for o in range(3, 46, 2):
        n = (3 * o + 3) // 2
        k, b, c = compose(u_word(o))
        ok_cf &= (k, b) == (o, n) and c == 28 * 3 ** o - 10 * (1 << n)
        x, read = -28, []
        for _ in range(n):
            read.append(x & 1)
            x = T(x)
        ok_anchor &= read == u_word(o) and x == -10
    check('TL0 closed form c_u = 28*3^O - 10*2^N at every odd O in '
          '3..45 (wider than the evidence range)', ok_cf)
    check('TL0 anchor replay: the T-orbit from -28 reads u(O) letter '
          'for letter and lands at -10, every odd O in 3..45', ok_anchor)
    check('TL0 instance: c_u(17) = 2273747284 (BR-K)',
          compose(u_word(17))[2] == 2273747284)

    # 2. TL1 -- sign law
    ok = True
    for o, n in TIGHT:
        cr = core(u_word(o))
        ok &= 3 ** o > (1 << n) and cr < 0 and cr.denominator > 1
    check('TL1 six tight cells: supercritical, cores negative and '
          'non-integral', ok)
    c19 = core(u_word(19))
    check('TL1 (19, 30) core denominator = 88519643 = 3^19 - 2^30 '
          '(reduced)', c19.denominator == 88519643 == 3 ** 19 - (1 << 30))
    rng = random.Random(322)
    ok_law = ok_rot = ok_pos = True
    tights = [u_word(o) for o, _ in TIGHT]
    for _ in range(40):
        parts = [rng.choice(tights) for _ in range(rng.randint(1, 4))]
        u = [l for p in parts for l in p]
        # composite-constant law against direct composition
        kl, bl, cl = 0, 0, 0
        for p in parts:
            k2, b2, c2 = compose(p)
            kl, cl, bl = kl + k2, 3 ** k2 * cl + (1 << bl) * c2, bl + b2
        ok_law &= (kl, bl, cl) == compose(u)
        r = rng.randrange(len(u))
        rot = u[r:] + u[:r]
        krot, brot, crot = compose(rot)
        ok_rot &= (krot, brot) == (kl, bl) and crot > 0 \
            and core(rot) < 0 and 3 ** krot > (1 << brot)
    for _ in range(60):
        w = [rng.randint(0, 1) for _ in range(rng.randint(1, 40))]
        if any(w):
            ok_pos &= compose(w)[2] > 0
        else:
            ok_pos &= compose(w)[2] == 0
    check('TL1 composite-constant law c_{U||V} = 3^(O_V) c_U + '
          '2^(N_U) c_V on random tight concatenations', ok_law)
    check('TL1 rotations: totals preserved, constant positive, core '
          'negative, totals supercritical (40 random rotated '
          'composites)', ok_rot)
    check('TL1 positivity lemma: c_w > 0 iff the word has an odd '
          'letter (60 random words)', ok_pos)
    c17 = core(u_word(17))
    check('TL1 subcritical control: core(u(17)) in (447, 448), '
          'POSITIVE', 447 < c17 < 448)

    # 3. TL2 -- the (19, 30) ladder
    o, n = 19, 30
    a, b = -c19.numerator, c19.denominator
    check('TL2 core data a = 21805902836, b = 88519643, coprime',
          (a, b) == (21805902836, 88519643) and gcd(a, b) == 1)
    page_rungs = [2147483620, 1352969444040638436,
                  2288172341768721888184369124,
                  2609089237756255878737628047870001124]
    ok_r = ok_floor = ok_budget = True
    rungs = []
    for m in range(1, 5):
        depth = m * n + 1
        mod = 1 << depth
        rm = (-a * pow(b, -1, mod)) % mod
        rungs.append(rm)
        q, rem = divmod(b * rm + a, mod)
        ok_floor &= rem == 0 and q >= 1
        ok_budget &= depth <= (b * rm + a).bit_length() - 1
    ok_r = rungs == page_rungs and rungs[0] == (1 << 31) - 28 \
        and rungs[2].bit_length() == 91 and rungs[3].bit_length() == 121
    check('TL2 rungs r_1..r_4 from the congruence == the page pins '
          '(r_1 = 2^31 - 28; r_3, r_4 bit-lengths 91, 121)', ok_r)
    check('TL2 floor identity b r_m + a = k 2^(mN+1), k >= 1, at '
          'every rung', ok_floor)
    check('TL2 budget form mN + 1 <= log2(b r_m + a) at every rung',
          ok_budget)
    ok_fund = True
    tgt19 = u_word(19)
    for m in range(1, 4):
        x = rungs[m - 1]
        for _ in range(m):
            for j in range(n):
                ok_fund &= (x & 1) == tgt19[j]
                x = T(x)
        ok_fund &= b * x < (1 << ((m + 1) * n + 1)) - a
    check('TL2 no self-funding: riding m segments from r_m (letters '
          'audited = (u(19))^m en route), b A^m(r_m) < '
          '2^((m+1)N+1) - a for m = 1..3', ok_fund)

    # 4. TL3 -- brackets and certificates
    check('TL3 gain < 1 bit at the six cells: 3^O < 2^(N+1)',
          all(3 ** o_ < (1 << (n_ + 1)) for o_, n_ in TIGHT))
    check('TL3 floor-cell brackets: 3^152 < 2^241 and 3^171 > 2^271',
          3 ** 152 < (1 << 241) and 3 ** 171 > (1 << 271))
    check('TL3 excess certificate 28 * 2^25 < 2^31 - 28',
          28 * (1 << 25) < (1 << 31) - 28)
    x0 = (1 << 31) - 28
    xn = x0
    for _ in range(30):
        xn = T(xn)
    cu = 28 * 3 ** 19 - 10 * (1 << 30)
    check('TL3 in vivo at (19, 30): 2^30 x_30 - 3^19 x_0 == c_u > 0 '
          'on the minimal member', (1 << 30) * xn - 3 ** 19 * x0 == cu > 0)

    # 5. SG -- exclusion + entry reads
    def v2(m):
        return (m & -m).bit_length() - 1

    check('SG exclusion min(v_2(x+1), v_2(x+7)) <= 1 exhaustive to '
          '3e5', all(min(v2(x + 1), v2(x + 7)) <= 1
                     for x in range(1, 300001)))
    ok = True
    for _o, n_ in TIGHT:
        for member in ((1 << (n_ + 1)) - 28,
                       (1 << (n_ + 1)) - 28 + 3 * (1 << (n_ + 1))):
            x2 = member // 4
            ok &= member % 4 == 0 and x2 & 1
            ok &= v2(x2 + 7) >= n_ - 1 and v2(x2 + 1) == 1
            ok &= v2(member + 1) == 0 and v2(member // 2 + 1) == 0
        ok &= v2(((1 << (n_ + 1)) - 28) // 4 + 7) == n_ - 1
    check('SG tight entries at all six cells: x_2 odd, v_2(x_2+7) '
          '= N - 1 exact on the minimal member (>= N - 1 on a second '
          'member), v_2(x_2+1) = 1 exactly, offsets 0/1 read 0', ok)

    print('leg A verdict:',
          'ALL REPRODUCED' if failures == 0 else '%d failed' % failures)
    return 0 if failures == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
