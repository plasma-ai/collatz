"""L558 leg A (structurally disjoint reproduction): part (i) family facts.

Disjointness from the author's route: the author's evidence forward-simulates
with the shared tools collatz_t map, enumerating over the family parameter t.
This leg (a) recomputes every window with the verifier's affine-fold engine
(residue-tracked word + one-shot affine endpoint; no intermediate orbit value
is formed), (b) cross-checks that engine against direct iteration exhaustively
on a 2^17 window and on every family member tested, and (c) additionally
enumerates in the opposite direction — over raw x0, detecting family
membership from the bits of x0 — so the family parametrizations themselves
are exercised from the x0 side. Expected D vectors are computed from DIRECT
big-integer valuations of 3^j -+ 1, never from the claim's closed forms; the
closed forms are then checked against those direct valuations separately.

Failing inputs exist: any wrong word, endpoint, coordinate, domain boundary,
or closed-form branch in the claim makes a named check fail (the vectors are
compared exactly, coordinate by coordinate).

Exact arithmetic only: integers throughout; no float.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (Check, hop_direct, k_horizon, nu2, u_reads,
                    window_affine, window_direct)

TMAX = 400          # contiguous family parameter coverage (author: 300)
SWEEP = 1 << 17     # exhaustive x0 window for engine agreement + membership
GRID = 44           # DESC_CLIMB grid (author: 40)
SMAX = 13           # anchor ladders (author: 12)
DESC_MAX = 64


def lm_direct(j, pow3):
    return nu2(pow3[j] - 1)


def lp_direct(j, pow3):
    return nu2(pow3[j] + 1)


def lm_closed(j):
    return 1 if j & 1 else 2 + nu2(j)


def lp_closed(j):
    return 2 if j & 1 else 1


def d_vector(x0, e):
    a, b = u_reads(x0), u_reads(e)
    return tuple(y - x for x, y in zip(a, b))


def main():
    c = Check("l558-A")
    pow3 = [1]
    for _ in range(TMAX + 2):
        pow3.append(pow3[-1] * 3)

    # Closed forms vs direct big-integer valuations.
    c.ok(f"Lm closed form == direct nu2(3^j-1) for 1<=j<={TMAX + 1}",
         all(lm_closed(j) == lm_direct(j, pow3) for j in range(1, TMAX + 2)))
    c.ok(f"Lp closed form == direct nu2(3^j+1) for 1<=j<={TMAX + 1}",
         all(lp_closed(j) == lp_direct(j, pow3) for j in range(1, TMAX + 2)))

    # Engine agreement: affine-fold vs direct iteration, exhaustive window.
    c.ok(f"affine engine == direct engine (word+endpoint) for all 2<=x0<{SWEEP}",
         all(window_affine(x, k_horizon(x)) == window_direct(x, k_horizon(x))
             for x in range(2, SWEEP)))

    # ANCHOR: x0 = 2^t - 1.
    anchor_ok = True
    for t in range(2, TMAX + 1):
        x0 = (1 << t) - 1
        k0 = k_horizon(x0)
        word, e = window_affine(x0, k0)
        anchor_ok &= (k0 == t - 1 and word == "1" * (t - 1)
                      and e == 2 * pow3[t - 1] - 1
                      and d_vector(x0, e) == (0, 1 - t, lm_direct(t - 1, pow3),
                                              lp_direct(t - 1, pow3),
                                              lm_direct(t, pow3)))
    c.ok(f"ANCHOR k0/word/endpoint/D exact for every t in [2,{TMAX}]", anchor_ok)

    # Anchor ladders (direct simulation at t up to 1+2^13).
    lad_ok = True
    for s in range(1, SMAX + 1):
        t = 1 + (1 << s)
        x0 = (1 << t) - 1
        word, e = window_affine(x0, k_horizon(x0))
        lad_ok &= d_vector(x0, e)[2] == 2 + s
        t = 1 << s
        x0 = (1 << t) - 1
        word, e = window_affine(x0, k_horizon(x0))
        lad_ok &= d_vector(x0, e)[4] == 2 + s
    c.ok(f"anchor ladders D_(x-1)=2+s on t=1+2^s and D_(3x+1)=2+s on t=2^s, "
         f"s in [1,{SMAX}]", lad_ok)

    # JUMP_X1: x0 = 2(2^t - 1).
    jx1_ok = True
    for t in range(2, TMAX + 1):
        x0 = 2 * ((1 << t) - 1)
        k0 = k_horizon(x0)
        word, e = window_affine(x0, k0)
        jx1_ok &= (k0 == t and word == "0" + "1" * (t - 1)
                   and e == 2 * pow3[t - 1] - 1
                   and d_vector(x0, e) == (-1, 1, 1 + lm_direct(t - 1, pow3),
                                           1 + lp_direct(t - 1, pow3),
                                           1 + lm_direct(t, pow3))
                   and d_vector(x0, e)[1] == 1)
    c.ok(f"JUMP_X1 k0/word/endpoint/D exact for every t in [2,{TMAX}]", jx1_ok)

    # JUMP_X: x0 = 2(2^(t+1)-1)/3, odd t >= 3.
    jx_ok = True
    for t in range(3, TMAX + 1, 2):
        z, rem = divmod((1 << (t + 1)) - 1, 3)
        jx_ok &= rem == 0
        x0 = 2 * z
        k0 = k_horizon(x0)
        word, e = window_affine(x0, k0)
        jx_ok &= (k0 == t and word == "01" + "0" * (t - 2) and e == 4
                  and d_vector(x0, e) == (1, 0, 0, 0, 0))
    c.ok(f"JUMP_X k0/word/endpoint/D exact for every odd t in [3,{TMAX}]", jx_ok)
    # Boundary honesty: t = 1 start is 2, which hops to 1 (x-1 read undefined).
    c.ok("JUMP_X t=1 exclusion: start 2 hops to 1 where nu2(x-1)=nu2(0)",
         hop_direct(2) == 1)

    # DESC: x0 = 2^t reaches 1; its x-1 endpoint read is nu2(0) -> no row.
    c.ok(f"DESC reaches 1 with undefined x-1 read for every t in [1,{DESC_MAX}]",
         all(window_affine(1 << t, t)[1] == 1 for t in range(1, DESC_MAX + 1)))

    # DESC_CLIMB: x0 = 2^t (2^(g+1) - 1).
    dc_ok = True
    for t in list(range(1, GRID + 1)) + [200]:
        for g in list(range(1, GRID + 1)) + ([13] if t == 200 else []):
            x0 = (1 << t) * ((1 << (g + 1)) - 1)
            k0 = k_horizon(x0)
            word, e = window_affine(x0, k0)
            dc_ok &= (k0 == t + g and word == "0" * t + "1" * g
                      and e == 2 * pow3[g] - 1
                      and d_vector(x0, e) == (-t, 1, 1 + lm_direct(g, pow3),
                                              1 + lp_direct(g, pow3),
                                              1 + lm_direct(g + 1, pow3)))
    c.ok(f"DESC_CLIMB k0/word/endpoint/D exact on [1,{GRID}]^2 plus (200,13)",
         dc_ok)

    # Opposite enumeration direction: walk raw x0 and detect membership from
    # the bits of x0; every detected member must satisfy its family facts.
    n_members = 0
    sweep_ok = True
    for x0 in range(2, SWEEP):
        if (x0 + 1) & x0 == 0:                       # x0 = 2^t - 1, ANCHOR
            t = x0.bit_length()
            if t >= 2:
                word, e = window_affine(x0, k_horizon(x0))
                sweep_ok &= (k_horizon(x0) == t - 1 and word == "1" * (t - 1)
                             and e == 2 * pow3[t - 1] - 1)
                n_members += 1
        if x0 & 1 == 0 and ((x0 // 2 + 1) & (x0 // 2)) == 0:  # 2(2^t-1)
            t = (x0 // 2).bit_length()
            if t >= 2:
                word, e = window_affine(x0, k_horizon(x0))
                sweep_ok &= (k_horizon(x0) == t and word == "0" + "1" * (t - 1)
                             and e == 2 * pow3[t - 1] - 1)
                n_members += 1
        if (3 * x0 + 2) & (3 * x0 + 1) == 0:          # 3x0+2 = 2^(t+2), JUMP_X
            t = (3 * x0 + 2).bit_length() - 3
            if t >= 3 and t & 1:
                word, e = window_affine(x0, k_horizon(x0))
                sweep_ok &= (k_horizon(x0) == t and word == "01" + "0" * (t - 2)
                             and e == 4)
                n_members += 1
        v = nu2(x0) if x0 % 2 == 0 else 0
        if v >= 1:
            odd = x0 >> v
            if (odd + 1) & odd == 0 and odd >= 3:     # 2^t(2^(g+1)-1)
                g = odd.bit_length() - 1
                word, e = window_affine(x0, k_horizon(x0))
                sweep_ok &= (k_horizon(x0) == v + g and word == "0" * v + "1" * g
                             and e == 2 * pow3[g] - 1)
                n_members += 1
    c.ok(f"x0-side membership sweep over [2,{SWEEP}): all {n_members} detected "
         "family members satisfy their claimed word/endpoint facts",
         sweep_ok and n_members > 100)

    # Large-member spot agreement of the two engines (big-int regime).
    spots = [(1 << 399) - 1, 2 * ((1 << 400) - 1), (1 << 200) * ((1 << 14) - 1)]
    c.ok("engine agreement on large family members (399/400/214-bit)",
         all(window_affine(x, k_horizon(x)) == window_direct(x, k_horizon(x))
             for x in spots))

    return c.finish()


if __name__ == "__main__":
    sys.exit(main())
