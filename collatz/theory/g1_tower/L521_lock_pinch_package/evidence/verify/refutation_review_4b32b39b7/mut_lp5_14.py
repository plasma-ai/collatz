#!/usr/bin/env python3
"""Evidence for L521 (the lock-pinch package).

What this checks
----------------
The package composes two exact primitives -- the germ(-1) depth-value
LOCK 2^{v(x)} <= x + 1 and the window IDENTITY
x_{s+N} 2^N prod_{odd j}(3 x_j) = x_s 3^O prod_{odd j}(3 x_j + 1) --
into the claim's four priced legs.  Exact integer arithmetic in every
verdict path; floats nowhere; display decimals never participate.

1.  LP0  named integer certificates the displays cite:
    3^3 < 2^5 (L3 - 1 < 2/3), 10^4 < 3^4 2^7 (delta*_3 > 4/7),
    372^24 < 2^39 123^24 (delta*_41 < 1/L3), 5 > 4 (the 5x+1
    control's critical-density context).
2.  LP1  LOCK exactness (2^v || x + 1, 2^v <= x + 1, equality iff
    x = 2^v - 1) + the germ descent law v(Tx) = v(x) - 1 on odd x:
    sweep odd x < 200002 plus engineered members 2^t - 1 and
    2^t (2w + 1) - 1 for t in {20, 60, 181}.
3.  LP2  IDENTITY replay, exact, on the whole battery.
4.  LP3  clause (a) anchored density floor
    B^O 2^N <= x_s (3B + 1)^O -- own-B full windows + fixed B = 3
    anchored prefixes (frozen count 20,325).
5.  LP4  clause (b) data: eps-dip certificates exact
    (O/N <= 1/L3 - p/q decided by 3^{Np+Oq} <= 2^{Nq}); max
    anchored dip lengths printed as DATA on 5 members x 3 eps;
    the NECESSITY WITNESS (2^20 - 1: full 250-step prefix is an
    eps = 1/10 dip with min odd point 1 -- trivial-cycle drag);
    the >= 41-prefix dip fence on 2^181 - 1 (max dip < 1200,
    consistent with the clause-(a) bound).
6.  LP5  clause (d) funded-window value floor (the 39-pinch):
    Phi-funded pd pair ==> x_k^24 (x_k + 1)^15 >= x_s^24 2^{15 v_s},
    on consecutive/strided pd pairs (frozen counts 17,362 funded of
    45,514) + the anchored variant (6,458 anchored pd times);
    windows capped at N <= 1200, fence loud.
7.  LP6  clause (e) depth-rate ceiling
    2^{v_end + N} prod(3 x_j) <= 2 x_s 3^O prod(3 x_j + 1) on every
    prefix of every battery window (frozen count 30,000).
8.  LP7  5x+1 control: the identity/floor/ceiling legs transport
    with 5-constants (420 prefixes) -- map-generic; the funded/Phi
    leg consumes the q = 3 potential and does NOT transport.
9.  LP9  committed witnesses: ladder 121 -> 182 -> 91 funded with
    the floor holding; saturated 61 -> 92 -> 46 -> 23 has
    3 dv = 2N exactly and is NOT funded; the 27-orbit depth-5
    episode descends the germ ladder 5, 4, 3, 2, 1.

The frozen record also ran a verdict-for-verdict cross-check against
a separately-custodied window checker (its LP8); that estate is not
part of this corpus, so the leg is not carried -- the floor/ceiling
verdicts here are checked directly against their integer displays
instead.

Failing inputs (one per leg family): dropping the +1 from the
IDENTITY's odd factor breaks LP2 on every window; testing the floor
with B = the window minimum + 2 breaks LP3; asserting the 2^20 - 1
witness at eps = 1/2 breaks LP4's dip certificate; swapping the
39-pinch exponents (24, 15) -> (15, 24) breaks LP5; dropping the
factor 2 in LP6 breaks the first saturated prefix; running LP7 with
3-constants breaks the 5x+1 identity leg.

Conventions: T(x) = (3x+1)/2 for odd x, x/2 for even;
v(x) = v_2(x+1); D3(x) = max_k (3 v(T^k x) - 2k); pd iff D3 = 3v;
Phi_pd(x) = x^24 * 2^(15 v(x)) (compare only, never a log).
Batteries are convergent-orbit prefixes and engineered members,
horizon-capped (caps printed in check lines): no divergent orbit
exists to sample, and every "not found" is fence-bounded.

Runtime: ~5 s in both modes (the certified pd stack dominates;
--quick trims LP1's sweep and LP5's strided legs but keeps every
clause at least one leg, so it saves little).  Exit 0 = all checks
pass.
"""

import sys

from tools import Checker, evidence_parser

PINS = {
    "LP3_windows": 20325,
    "LP5_funded": 17362,
    "LP5_pairs": 45514,
    "LP5_anchored": 6458,
    "LP6_prefixes": 30000,
    "LP7_prefixes": 420,
}


# -- primitives ---------------------------------------------------------

def v2(n):
    return (n & -n).bit_length() - 1


def v(x):
    return v2(x + 1)


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def T5(x):
    return (5 * x + 1) // 2 if x & 1 else x // 2


def orbit(x, H):
    xs = [x]
    for _ in range(H):
        x = T(x)
        xs.append(x)
    return xs


def window_stats(xs):
    """(O, prod 3x_j, prod (3x_j + 1), min odd point) over the odd
    steps of xs[0..N-1] -> xs[N]; exact integers."""
    O, p3, p31, minodd = 0, 1, 1, None
    for x in xs[:-1]:
        if x & 1:
            O += 1
            p3 *= 3 * x
            p31 *= 3 * x + 1
            minodd = x if minodd is None else min(minodd, x)
    return O, p3, p31, minodd


def d3_profile(xs):
    """Certified backward-pass D3 (same certification as the sibling
    tower claims): run D3(x_j) = max(3 v(x_j), D3(x_{j+1}) - 2) from
    an upper tail seed (3 * bit_length(x_L + 1)) and a lower tail
    seed (3 v(x_L)); indices where the runs agree are exact, and
    agreement propagates backward so the certified set is a prefix.
    Returns (profile, last certified index)."""
    L = len(xs) - 1
    hi = [0] * (L + 1)
    lo = [0] * (L + 1)
    hi[L] = 3 * (xs[L] + 1).bit_length()
    lo[L] = 3 * v(xs[L])
    for j in range(L - 1, -1, -1):
        pj = 3 * v(xs[j])
        hi[j] = pj if pj > hi[j + 1] - 2 else hi[j + 1] - 2
        lo[j] = pj if pj > lo[j + 1] - 2 else lo[j + 1] - 2
    J = -1
    for j in range(L + 1):
        if hi[j] == lo[j]:
            J = j
        else:
            break
    return lo, J


def pd_times(xs, L):
    """Indices j <= L that are pd (D3 = 3v), with D3 certified by the
    backward profile over an adaptively extended tail."""
    ext = list(xs)
    while True:
        prof, J = d3_profile(ext)
        if J >= L:
            return [j for j in range(L + 1) if prof[j] == 3 * v(xs[j])]
        ext = ext + orbit(T(ext[-1]), 399)


def phi_pd_ge(xk, xs_):
    """Phi_pd(x_k) >= Phi_pd(x_s), exact integer compare."""
    vk, vs = v(xk), v(xs_)
    lhs, rhs = xk ** 24, xs_ ** 24
    if vk >= vs:
        lhs <<= 15 * (vk - vs)
    else:
        rhs <<= 15 * (vs - vk)
    return lhs >= rhs


def battery():
    """(label, xs) windows: convergent prefixes + engineered members,
    horizon-capped (caps in the labels)."""
    bats = []
    for x0 in range(3, 1000, 2):
        bats.append((f"odd {x0} N=50", orbit(x0, 50)))
    for x0, h in ((27, 300), (703, 300), (26623, 400)):
        bats.append((f"odd {x0} N={h}", orbit(x0, h)))
    bats.append(("climber 2^20-1 N=250", orbit((1 << 20) - 1, 250)))
    bats.append(("climber 2^60-1 N=800", orbit((1 << 60) - 1, 800)))
    bats.append(("member 2^181-1 N=3000", orbit((1 << 181) - 1, 3000)))
    return bats


# -- checks -------------------------------------------------------------

def lp0(checker):
    checker.check(
        "LP0 certificates: 3^3 < 2^5 (L3 - 1 < 2/3), 10^4 < 3^4 2^7 "
        "(delta*_3 > 4/7), 372^24 < 2^39 123^24 (delta*_41 < 1/L3), "
        "5 > 4 (5x+1 critical-density context)",
        3 ** 3 < 2 ** 5 and 10 ** 4 < 3 ** 4 * 2 ** 7
        and 372 ** 24 < 2 ** 39 * 123 ** 24 and 5 > 4)


def lp1(checker, quick):
    hi = 20002 if quick else 200002
    ok = True
    for x in range(1, hi, 2):
        w = v(x)
        ok = ok and (x + 1) % (1 << w) == 0 and (1 << w) <= x + 1
        ok = ok and (((1 << w) == x + 1)
                     == (x + 1 == 1 << ((x + 1).bit_length() - 1)))
        if w >= 1:
            ok = ok and v(T(x)) == w - 1
    for t in (20, 60, 181):
        x = (1 << t) - 1
        ok = ok and v(x) == t and (1 << v(x)) == x + 1
        for w_ in (3, 11):
            y = (1 << t) * (2 * w_ + 1) - 1
            ok = ok and v(y) == t and (1 << t) <= y + 1
    checker.check(
        f"LP1 LOCK exact (2^v || x+1, 2^v <= x+1, equality iff "
        f"x = 2^v - 1) + germ descent v(Tx) = v(x) - 1 on odd x: "
        f"sweep odd x < {hi} + engineered t in {{20, 60, 181}}", ok)


def lp2(checker, bats):
    ok = True
    for _label, xs in bats:
        O, p3, p31, _ = window_stats(xs)
        N = len(xs) - 1
        ok = ok and xs[-1] * (1 << N) * p3 == xs[0] * 3 ** O * p31
    checker.check(
        f"LP2 IDENTITY exact on {len(bats)} battery windows (odd "
        "starts 3..999 N=50; 27/703/26623 N=300/300/400; climbers "
        "2^20-1 N=250, 2^60-1 N=800; member 2^181-1 N=3000)", ok)


def lp3(checker, bats):
    ok, n = True, 0
    for _label, xs in bats:
        O, _p3, _p31, B = window_stats(xs)
        N = len(xs) - 1
        if B is not None:
            ok = ok and B ** O * (1 << N) <= xs[0] * (3 * B + 1) ** O
            n += 1
        O, minodd = 0, None
        for N_, x in enumerate(xs[:-1]):
            if x & 1:
                O += 1
                minodd = x if minodd is None else min(minodd, x)
            if minodd is not None and minodd >= 3:
                ok = ok and 3 ** O * (1 << (N_ + 1)) <= xs[0] * 10 ** O
                n += 1
    checker.check(
        f"LP3 clause (a) floor B^O 2^N <= x_s (3B+1)^O on {n} "
        f"windows/prefixes (own-B + fixed B=3 legs; frozen count "
        f"{PINS['LP3_windows']})", ok and n == PINS["LP3_windows"])


def is_dip(O, N, p, q):
    """Exact certificate for O/N <= 1/L3 - p/q (0 < p/q < 1/L3):
    equivalent to L3 (Np + Oq) <= Nq, decided by 3^{Np+Oq} <= 2^{Nq}."""
    return 3 ** (N * p + O * q) <= 1 << (N * q)


def lp4(checker, bats):
    ok = is_dip(0, 10, 1, 10) and not is_dip(10, 10, 1, 10)
    for label, xs in (bats[-3], bats[-2], bats[-1], bats[12], bats[0]):
        for (p, q) in ((1, 10), (1, 16), (1, 100)):
            O, maxN = 0, 0
            for N_, x in enumerate(xs[:-1]):
                if x & 1:
                    O += 1
                if is_dip(O, N_ + 1, p, q):
                    maxN = N_ + 1
            print(f"  data LP4 [{label}] eps={p}/{q}: max anchored "
                  f"dip prefix = {maxN} (horizon {len(xs) - 1}; DATA, "
                  "fence loud)")
    # necessity witness: trivial-cycle drag realizes a permanent dip
    xs = orbit((1 << 20) - 1, 250)
    O, _p3, _p31, B = window_stats(xs)
    ok = ok and is_dip(O, 250, 1, 10) and B == 1
    # >= 41-prefix dip fence on the 2^181 - 1 member
    xs = orbit((1 << 181) - 1, 3000)
    cut = 0
    for x in xs:
        if x & 1 and x < 41:
            break
        cut += 1
    O, max41 = 0, 0
    for N_, x in enumerate(xs[:cut][:-1]):
        if x & 1:
            O += 1
        if is_dip(O, N_ + 1, 1, 10):
            max41 = N_ + 1
    print(f"  data LP4 [2^181-1 >=41-prefix, length {cut}]: max "
          f"eps=1/10 dip = {max41} (clause-(a) bound: < 1200)")
    checker.check(
        "LP4 clause (b) data: dip certificates exact "
        "(3^{Np+Oq} vs 2^{Nq}); NECESSITY WITNESS 2^20-1 (250-step "
        "prefix is an eps=1/10 dip, min odd point 1); >= 41-prefix "
        "fence on 2^181-1 within the clause-(a) bound "
        "(convergent/engineered prefixes only -- fence loud)",
        ok and max41 < 1200)


def lp5(checker, bats, quick):
    ok = True
    n_funded, n_pairs, n_anch = 0, 0, 0
    strides = (1,) if quick else (1, 2, 5)
    for _label, xs in bats:
        if len(xs) > 1201:              # cap the pd cost, fence loud
            xs = xs[:1201]
        pds = pd_times(xs, len(xs) - 1)
        for stride in strides:
            for a, b in zip(pds, pds[stride:]):
                s_, k_ = xs[a], xs[b]
                n_pairs += 1
                if phi_pd_ge(k_, s_):
                    n_funded += 1
                    ok = ok and (k_ ** 24 * (k_ + 1) ** 14
                                 >= s_ ** 24 * (1 << (15 * v(s_))))
        if pds:
            s_star = min(pds, key=lambda i: (xs[i] ** 24) << (15 * v(xs[i])))
            s_val = xs[s_star]
            for i in pds:
                if i > s_star:
                    k_ = xs[i]
                    n_anch += 1
                    ok = ok and phi_pd_ge(k_, s_val)
                    ok = ok and (k_ ** 24 * (k_ + 1) ** 14
                                 >= s_val ** 24 * (1 << (15 * v(s_val))))
    counts = (quick
              or (n_funded == PINS["LP5_funded"]
                  and n_pairs == PINS["LP5_pairs"]
                  and n_anch == PINS["LP5_anchored"]))
    checker.check(
        f"LP5 clause (d) floor x_k^24 (x_k+1)^15 >= x_s^24 2^(15 v_s) "
        f"on {n_funded} funded of {n_pairs} pd pairs (strides "
        f"{strides}) + {n_anch} anchored pd times (windows capped "
        f"N <= 1200, fence loud; full-mode frozen counts "
        f"{PINS['LP5_funded']}/{PINS['LP5_pairs']}/"
        f"{PINS['LP5_anchored']})", ok and counts)


def lp6(checker, bats):
    ok, n = True, 0
    for _label, xs in bats:
        O, p3, p31 = 0, 1, 1
        for N_, x in enumerate(xs[:-1]):
            if x & 1:
                O += 1
                p3 *= 3 * x
                p31 *= 3 * x + 1
            vend = v(xs[N_ + 1])
            ok = ok and ((1 << (vend + N_ + 1)) * p3
                         <= 2 * xs[0] * 3 ** O * p31)
            n += 1
    checker.check(
        f"LP6 clause (e) ceiling 2^(v_end + N) prod(3x_j) <= "
        f"2 x_s 3^O prod(3x_j + 1) on {n} anchored prefixes (every "
        f"prefix of every battery window; frozen count "
        f"{PINS['LP6_prefixes']})", ok and n == PINS["LP6_prefixes"])


def lp7(checker):
    ok, n = True, 0
    for x0 in (7, 13, 17, 25, 33, 201, 1023):
        xs = [x0]
        for _ in range(60):
            xs.append(T5(xs[-1]))
        O, p5, p51, B = 0, 1, 1, None
        for N_, x in enumerate(xs[:-1]):
            if x & 1:
                O += 1
                p5 *= 5 * x
                p51 *= 5 * x + 1
                B = x if B is None else min(B, x)
            vend = v(xs[N_ + 1])
            okk = xs[N_ + 1] * (1 << (N_ + 1)) * p5 == xs[0] * 5 ** O * p51
            if B is not None:
                okk = okk and B ** O * (1 << (N_ + 1)) <= xs[0] * (5 * B + 1) ** O
            okk = okk and (1 << (vend + N_ + 1)) * p5 <= 2 * xs[0] * 5 ** O * p51
            ok = ok and okk
            n += 1
    checker.check(
        f"LP7 5x+1 control: identity/floor/ceiling transport with "
        f"5-constants on {n} prefixes (7 starts, H=60; frozen count "
        f"{PINS['LP7_prefixes']}) -- map-generic legs; the funded/Phi "
        "leg is q = 3-specific and does not transport",
        ok and n == PINS["LP7_prefixes"])


def lp9(checker):
    ok = T(121) == 182 and T(182) == 91
    ok = ok and v(121) == 1 and v(91) == 2
    ok = ok and phi_pd_ge(91, 121)
    ok = ok and 91 ** 24 * 92 ** 15 >= 121 ** 24 * (1 << 15)
    xs = orbit(61, 3)
    ok = ok and xs == [61, 92, 46, 23]
    ok = ok and 3 * (v(23) - v(61)) == 2 * 3
    ok = ok and not phi_pd_ge(23, 61)
    ok = ok and v(31) == 5
    x, depths = 31, []
    for _ in range(5):
        depths.append(v(x))
        ok = ok and (x & 1)
        x = T(x)
    ok = ok and depths == [5, 4, 3, 2, 1]
    checker.check(
        "LP9 witnesses: ladder 121->182->91 funded with floor; "
        "saturated 61->..->23 has 3 dv = 2N and is NOT funded; "
        "27-orbit depth-5 episode descends 5, 4, 3, 2, 1", ok)


def main():
    args = evidence_parser(
        "L521 lock pinch: floor/dips/39-pinch/ceiling batteries "
        "(~5 s in both modes)").parse_args()
    quick = args.quick
    checker = Checker()
    bats = battery()
    lp0(checker)
    lp1(checker, quick)
    lp2(checker, bats)
    lp3(checker, bats)
    lp4(checker, bats)
    lp5(checker, bats, quick)
    lp6(checker, bats)
    lp7(checker)
    lp9(checker)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
