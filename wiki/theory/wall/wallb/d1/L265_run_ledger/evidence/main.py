#!/usr/bin/env python3
"""Evidence for L265 (the run ledger, F1 round-1).

What this checks (exact integer / Fraction arithmetic in every verdict
path; q = 3, T(x) = (3x+1)/2 for odd x, x/2 for even x; v(x) = v_2(x+1);
D3 by the certified-stopping forward evaluator, fail-loud at its cap):

1. RL1 kernel and identity: v(Tx) = v(x) - 1 at odd x; a point of
   depth d runs exactly d odd steps with depth decrementing by 1, the
   exact value form x_{s+j} + 1 = 3^j (x_s + 1) / 2^j, and an even
   landing — on searched odds and engineered members 2^t (2w+1) - 1
   with values ~ 2^180; the maximal-1-run profile equals the
   entry-depth profile on orbit prefixes (truncated runs are lower
   bounds).
2. RL2 run cap: side certificates for the calibration slopes
   (3^5 < 2^8, 3^41 < 2^65, 3^306 < 2^485 subcritical;
   3^665 > 2^1054 supercritical); the mechanical words at 5/8, 41/65,
   306/485, 665/1054 are (alpha, 1)-upper-capped with max 1-run
   exactly 2 (full factor scan at q <= 100; all factors of length
   <= 400 plus all runs at q in {485, 1054}); a defect-injected word
   is capped at its own honest discrepancy D.
3. RL-defer: attainment points are pd with
   3 v = D3 + 2 gap >= 2 gap; the first pd time after every maximal
   pd-free stretch of length g carries depth >= (2/3) g; the
   engineered fd-deferral witness x_0 = 2^100 (3 * 2^300 - 1): the
   0^100 window is capped and pd-free with its depth-300 payment at
   k* = 100, out of window (the uniform-window impossibility).
4. Certified constants: 2^84 < 3^53 (N1), 3^306 < 2^485 (N2),
   124^256 < 2^3 123^256 (N3, c41 < 3/256) with 124/123 = 1 + 1/(3*41)
   exactly; the >= 41 floor is load-bearing (the analogous certificate
   FAILS at 39: 118^256 > 2^3 117^256); K_up = 62539/39168 and the
   wall 1/K_up = 39168/62539; collar 306/485 - wall =
   140454/30331415 > 0; the vanishing-collar instance
   (3*2^20 + 1)^8192 < 2 (3*2^20)^8192 (c(2^20) < 1/8192) and
   collar(2^20) < (1/8192)(53/84)^2 < 1/12000 < collar/25.
5. RL3a assembly: N*(alpha, D) = (15 CAP + 24 D K_up) /
   (24 (1 - alpha K_up)) and N** = N* + (5/2) CAP + 2 as exact
   rationals — headlines N*(62/100, 1) = 120612050/374129 (~322),
   N*(53/100, 1) = 538733300/28304951 (~19), N**(62/100, 1) =
   123821683/374129 (~331), N**(53/100, 1) = 745901452/28304951
   (~26); monotonicity in alpha and D; the demand coefficient
   24 (1 - alpha K_up) is positive exactly when alpha < wall (grid
   spanning the wall, including 663/1000 above it).
6. Demand line in vivo: the exact product identity
   x_{s+N} 2^N prod(3 x_j) = x_s 3^O prod(3 x_j + 1) over windows;
   anchor semantics (the min-Phi pd time is Phi-dominated by every
   later pd time, exact integer compares); the chain's algebraic
   assembly and its firing at n > N* on a Fraction grid, each
   certified bound used in its sound direction.
7. CL2 coupling replay: 3^3 < 2^5 and 3^13 > 2^20; alpha*(1/10) =
   (L3 - 1)/(L3 - 1 + L3/10) is increasing in L3, so the rung
   certificates alone bracket it in (155/197, 358/455), inside
   (7/9, 4/5).

Runtime: --quick and full (default) both well under 1 s — every
verdict is a one-shot integer certificate or a short orbit scan; the
full battery only widens the scan fences.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from typing import Any

from tools import Checker, evidence_parser, v2

arguments = evidence_parser(
    'Verify L265 (the run ledger): RL1, RL2, RL-defer, the certified '
    'constants, the RL3a demand assembly, and the in-vivo chain.'
).parse_args()
checker = Checker()

# Scan fences (quick / full).
ODD_SCAN = 4000 if arguments.quick else 20000
RL1_ODDS = 1002 if arguments.quick else 4002
ENGINEERED = (
    [(8, 0), (8, 3), (40, 1)]
    if arguments.quick
    else [(8, 0), (8, 3), (40, 1), (40, 123), (179, 0), (179, 1), (179, 5)]
)
PREFIX_ORBITS = (
    [(27, 300), (703, 300), (26623, 300)]
    if arguments.quick
    else [(27, 500), (703, 500), (26623, 500)]
)
STRETCH_ORBITS = [27, 97, 703, 26623]
STRETCH_H = 150 if arguments.quick else 200


def t_map(x: Any) -> Any:
    """Compute t map."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def v(x: Any) -> Any:
    """Germ(-1) depth v(x) = v_2(x + 1)."""
    return v2(x + 1) if (x + 1) % 2 == 0 else 0


def d3_attain(x: Any, cap: Any = 100000) -> Any:
    """(D3(x), first attainment index), certified stopping.

    Every term past k is at most 3 log2(x_k + 1) - 2k (the odd-branch
    majorant 2^m (x_m + 1) <= 3^m (x + 1) decays at rate 5 - 3 L3 > 0,
    certificate 3^3 < 2^5), so once 2^(best + 2k) >= (x_k + 1)^3 the
    running max is final. Fails loud at the cap, never returns a
    capped value.
    """
    best, arg = 3 * v(x), 0
    y, k = x, 0
    while True:
        if (1 << (best + 2 * k)) >= (y + 1) ** 3:
            return best, arg
        y = t_map(y)
        k += 1
        if k > cap:
            raise RuntimeError('d3_attain cap exhausted')
        term = 3 * v(y) - 2 * k
        if term > best:
            best, arg = term, k


def d3(x: Any) -> Any:
    """Compute d3."""
    return d3_attain(x)[0]


def is_pd(x: Any) -> Any:
    """Return whether is pd holds."""
    return d3(x) == 3 * v(x)


def phi(x: Any) -> Any:
    """Phi(x) = x^24 2^(5 D3(x)) as an exact integer."""
    return x**24 * (1 << (5 * d3(x)))


def orbit(x: Any, n: Any) -> Any:
    """Compute orbit."""
    xs = [x]
    for _ in range(n):
        xs.append(t_map(xs[-1]))
    return xs


def word(xs: Any) -> Any:
    """Compute word."""
    return [x % 2 for x in xs[:-1]]


def runs_of_ones(w: Any) -> Any:
    """Maximal 1-runs as (start, length, truncated-at-horizon)."""
    out, i, n = [], 0, len(w)
    while i < n:
        if w[i] == 1:
            j = i
            while j < n and w[j] == 1:
                j += 1
            out.append((i, j - i, j == n))
            i = j
        else:
            i += 1
    return out


def mech_word(p: Any, q: Any, n: Any) -> Any:
    """Mechanical (lower Sturmian) word of slope p/q."""
    return [((i + 1) * p) // q - (i * p) // q for i in range(n)]


def eng(t: Any, w: Any) -> Any:
    """Compute eng."""
    return (1 << t) * (2 * w + 1) - 1


# 1. RL1 kernel and identity ------------------------------------------

checker.check(
    'RL1 kernel: v(Tx) = v(x) - 1 at every odd x in scan',
    all(v(t_map(x)) == v(x) - 1 for x in range(1, ODD_SCAN, 2)),
)
checker.check(
    'D3 >= 0 everywhere and >= 3 at odd x in scan (pd/Phi semantics)',
    all(d3(x) >= 0 for x in range(1, 3000))
    and all(d3(x) >= 3 for x in range(1, 3000, 2)),
)

climb_ok, value_ok = True, True
for x in list(range(3, RL1_ODDS, 2)) + [eng(t, w) for t, w in ENGINEERED]:
    d = v(x)
    xs = orbit(x, d)
    for j in range(d):
        if xs[j] % 2 != 1 or v(xs[j]) != d - j:
            climb_ok = False
        if (xs[j] + 1) * (1 << j) != (3**j) * (x + 1):
            value_ok = False
    if xs[d] % 2 != 0:
        climb_ok = False
checker.check(
    'RL1 climb: depth d gives d odd steps, depth d-j at step j, even '
    'landing (searched odds + engineered to ~2^180)',
    climb_ok,
)
checker.check(
    'RL1 exact value form x_{s+j}+1 = 3^j (x_s+1) / 2^j (same battery)', value_ok
)

profile_ok = True
for x0, steps in [*PREFIX_ORBITS, (eng(179, 1), 400)]:
    xs = orbit(x0, steps)
    for start, length, truncated in runs_of_ones(word(xs)):
        depth = v(xs[start])
        if (depth < length) if truncated else (depth != length):
            profile_ok = False
checker.check(
    'RL1 census: maximal 1-run length == entry depth on orbit prefixes '
    '(truncated runs are lower bounds)',
    profile_ok,
)

# 2. RL2 run cap -------------------------------------------------------

checker.check(
    'RL2 side certificates: 5/8, 41/65, 306/485 subcritical (3^p < 2^q)'
    ' and 665/1054 supercritical (3^665 > 2^1054)',
    3**5 < 2**8 and 3**41 < 2**65 and 3**306 < 2**485 and 3**665 > 2**1054,
)

for p, q in [(5, 8), (41, 65), (306, 485), (665, 1054)]:
    w = mech_word(p, q, 3 * q)
    pre = [0]
    for b in w:
        pre.append(pre[-1] + b)
    capped = True
    for i in range(len(w)):
        # full factor scan at small q; factors of length <= 400 at
        # large q (all runs are covered either way: max run is 2)
        stop = len(w) + 1 if q <= 100 else min(i + 401, len(w) + 1)
        for j in range(i + 1, stop):
            if q * (pre[j] - pre[i]) > p * (j - i) + q:
                capped = False
    max_run = max(length for _, length, _ in runs_of_ones(w))
    checker.check(
        f'RL2 mechanical word slope {p}/{q}: (alpha, 1)-upper-capped '
        f'with max 1-run exactly 2 (cap D/(1-alpha) = {q}/{q - p})',
        capped and max_run == 2 and Fraction(max_run) <= Fraction(q, q - p),
    )

w = mech_word(41, 65, 195)
w[[i for i, b in enumerate(w) if b == 0][3]] = 1
alpha = Fraction(41, 65)
pre = [0]
for b in w:
    pre.append(pre[-1] + b)
d_true = max(
    Fraction(pre[j] - pre[i]) - alpha * (j - i)
    for i in range(len(w))
    for j in range(i + 1, len(w) + 1)
)
max_run = max(length for _, length, _ in runs_of_ones(w))
checker.check(
    'RL2 defect-injected word: max run <= D_true/(1 - alpha) at the '
    "word's own honest discrepancy",
    Fraction(max_run) <= d_true / (1 - alpha),
)

# 3. RL-defer ----------------------------------------------------------

attain_ok = True
for x0 in [27, 41, 97, 703, 871, 26623, eng(40, 1), *list(range(43, 1044, 100))]:
    xs = orbit(x0, 60)
    for s in range(0, 40, 7):
        big_d, gap = d3_attain(xs[s])
        y = xs[s]
        for _ in range(gap):
            y = t_map(y)
        if not (is_pd(y) and 3 * v(y) == big_d + 2 * gap and 3 * v(y) >= 2 * gap):
            attain_ok = False
checker.check(
    'RL-defer: attainment points are pd with 3 v = D3 + 2 gap >= '
    '2 gap (searched + engineered)',
    attain_ok,
)

defer_ok, stretches = True, 0
for x0 in STRETCH_ORBITS:
    xs = orbit(x0, STRETCH_H + 60)
    flags = [is_pd(x) for x in xs[:STRETCH_H]]
    i = 0
    while i < STRETCH_H:
        if not flags[i]:
            j = i
            while j < STRETCH_H and not flags[j]:
                j += 1
            if j < STRETCH_H:
                stretches += 1
                if 3 * v(xs[j]) < 2 * (j - i):
                    defer_ok = False
            i = j
        i += 1
checker.check(
    'RL-defer: first pd time after every maximal pd-free stretch of '
    'length g carries depth >= (2/3) g',
    defer_ok and stretches > 20,
)

y = eng(300, 1)
xs = orbit((1 << 100) * y, 101)
checker.check(
    'uniform-window impossibility witness: 0^100 window capped and '
    'pd-free, payment depth 300 >= (2/3)*100 at k* = 100 out-of-window',
    all(b == 0 for b in word(xs)[:100])
    and all(not is_pd(x) for x in xs[:100])
    and is_pd(xs[100])
    and v(xs[100]) == 300
    and 3 * 300 >= 2 * 100,
)

# 4. Certified constants ----------------------------------------------

K_UP = Fraction(485, 306) + Fraction(3, 256)
WALL = 1 / K_UP

checker.check('N1: 2^84 < 3^53 (L3 > 84/53)', 2**84 < 3**53)
checker.check('N2: 3^306 < 2^485 (L3 < 485/306)', 3**306 < 2**485)
checker.check(
    'N3: 124^256 < 2^3 123^256 (c41 = log2(124/123) < 3/256), and '
    '124/123 = 1 + 1/(3*41) exactly',
    124**256 < 8 * 123**256 and Fraction(124, 123) == 1 + Fraction(1, 3 * 41),
)
checker.check(
    'the >= 41 floor is load-bearing: the analogous certificate fails '
    'at 39 (118^256 > 2^3 117^256, and 118/117 = 1 + 1/(3*39))',
    118**256 > 8 * 117**256 and Fraction(118, 117) == 1 + Fraction(1, 3 * 39),
)
checker.check(
    'K_up = 62539/39168 and the demand wall 1/K_up = 39168/62539',
    Fraction(62539, 39168) == K_UP and Fraction(39168, 62539) == WALL,
)
collar = Fraction(306, 485) - WALL
checker.check(
    'certified collar 306/485 - 39168/62539 = 140454/30331415 > 0 '
    '(wall strictly below the certified subcritical slope)',
    collar == Fraction(140454, 30331415) and collar > 0 and Fraction(306, 485) > WALL,
)
base = 3 * (1 << 20)
checker.check(
    'vanishing collar: (3*2^20+1)^8192 < 2 (3*2^20)^8192 (c(2^20) < 1/8192)',
    (base + 1) ** 8192 < 2 * base**8192,
)
collar20 = Fraction(1, 8192) * Fraction(53, 84) ** 2
checker.check(
    'collar(2^20) < (1/8192)(53/84)^2 < 1/12000 < collar/25',
    collar20 < Fraction(1, 12000) and collar20 < collar / 25,
)

# 5. RL3a assembly -----------------------------------------------------


def n_star(a: Any, big_d: Any) -> Any:
    """Compute n star."""
    cap = big_d / (1 - a)
    coeff = 24 * (1 - a * K_UP)
    if not (coeff > 0):
        raise AssertionError('check failed: coeff > 0')
    return (15 * cap + 24 * big_d * K_UP) / coeff


def n_star_star(a: Any, big_d: Any) -> Any:
    """Compute n star star."""
    return n_star(a, big_d) + Fraction(5, 2) * (big_d / (1 - a)) + 2


checker.check(
    'headline N*(62/100, 1) = 120612050/374129 (~322) and '
    'N**(62/100, 1) = 123821683/374129 (~331)',
    n_star(Fraction(62, 100), 1) == Fraction(120612050, 374129)
    and n_star_star(Fraction(62, 100), 1) == Fraction(123821683, 374129)
    and 322 < n_star(Fraction(62, 100), 1) < 323
    and 330 < n_star_star(Fraction(62, 100), 1) < 331,
)
checker.check(
    'headline N*(53/100, 1) = 538733300/28304951 (~19) and '
    'N**(53/100, 1) = 745901452/28304951 (~26)',
    n_star(Fraction(53, 100), 1) == Fraction(538733300, 28304951)
    and n_star_star(Fraction(53, 100), 1) == Fraction(745901452, 28304951)
    and 19 < n_star(Fraction(53, 100), 1) < 20
    and 26 < n_star_star(Fraction(53, 100), 1) < 27,
)
grid = [
    (Fraction(56, 100), 1),
    (Fraction(60, 100), 1),
    (Fraction(62, 100), 1),
    (Fraction(56, 100), 5),
    (Fraction(62, 100), 5),
]
values = {(a, big_d): n_star_star(a, big_d) for a, big_d in grid}
checker.check(
    'N** positive on the grid, increasing in alpha toward the wall and in D',
    all(x > 0 for x in values.values())
    and values[(Fraction(56, 100), 1)]
    < values[(Fraction(60, 100), 1)]
    < values[(Fraction(62, 100), 1)]
    and values[(Fraction(56, 100), 1)] < values[(Fraction(56, 100), 5)]
    and values[(Fraction(62, 100), 1)] < values[(Fraction(62, 100), 5)],
)
checker.check(
    'demand coefficient 24 (1 - alpha K_up) positive exactly when '
    'alpha < wall (grid spanning the wall, incl. 663/1000 above it)',
    all(
        (24 * (1 - a * K_UP) > 0) == (a < WALL)
        for a in [
            Fraction(1, 2),
            Fraction(56, 100),
            Fraction(62, 100),
            WALL,
            Fraction(663, 1000),
            Fraction(306, 485),
        ]
    ),
)

# 6. Demand line in vivo -----------------------------------------------

product_ok = True
for x0 in [27, 41, 97, 703, 26623, eng(40, 3)]:
    xs = orbit(x0, 120)
    for s, span in [(0, 40), (7, 60), (20, 90)]:
        odds = [xs[j] for j in range(s, s + span) if xs[j] % 2 == 1]
        lhs = xs[s + span] * (1 << span)
        rhs = xs[s] * 3 ** len(odds)
        for y in odds:
            lhs *= 3 * y
            rhs *= 3 * y + 1
        if lhs != rhs:
            product_ok = False
checker.check(
    'exact product identity x_{s+N} 2^N prod(3 x_j) = '
    'x_s 3^O prod(3 x_j + 1) over windows on 6 orbits',
    product_ok,
)

anchor_ok, pd_count = True, 0
for x0 in [41, 97, 271, 703, 871, 1043, 26623]:
    xs = orbit(x0, 300)
    pd_times = [i for i, x in enumerate(xs[:200]) if is_pd(x)]
    pd_count += len(pd_times)
    if pd_times:
        s_star = min(pd_times, key=lambda i: phi(xs[i]))
        if any(k > s_star and phi(xs[k]) < phi(xs[s_star]) for k in pd_times):
            anchor_ok = False
checker.check(
    'anchor semantics: the min-Phi pd time is Phi-dominated by every '
    'later pd time (7 orbits, exact integer compares)',
    anchor_ok and pd_count > 300,
)

chain_ok = True
for a in [Fraction(1, 2), Fraction(56, 100), Fraction(62, 100)]:
    for big_d in [1, 3]:
        for n in [10, 100, 1000]:
            o_max = a * n + big_d
            # sound-direction substitution is an exact identity
            if (
                24 * n - 24 * o_max * K_UP
                != 24 * n * (1 - a * K_UP) - 24 * big_d * K_UP
            ):
                chain_ok = False
        # firing: at n > N* the demand exceeds the cap's 15 CAP room
        cap = big_d / (1 - a)
        n_fire = n_star(a, big_d) + 1
        if not (24 * n_fire * (1 - a * K_UP) - 24 * big_d * K_UP > 15 * cap):
            chain_ok = False
checker.check(
    'demand chain: algebraic assembly exact and firing at n > N* '
    '(Fraction grid, certified bounds in sound directions only)',
    chain_ok,
)

# 7. CL2 coupling replay ----------------------------------------------

checker.check(
    'CL2 rung certificates 3^3 < 2^5 and 3^13 > 2^20', 3**3 < 2**5 and 3**13 > 2**20
)
eps = Fraction(1, 10)


def alpha_star(big_l: Any) -> Any:
    """Compute alpha star."""
    return (big_l - 1) / (big_l - 1 + eps * big_l)


checker.check(
    'alpha*(1/10) bracketed by the rung certificates alone: '
    '155/197 at L3 = 84/53 and 358/455 at L3 = 485/306, inside '
    '(7/9, 4/5)',
    alpha_star(Fraction(84, 53)) == Fraction(155, 197)
    and alpha_star(Fraction(485, 306)) == Fraction(358, 455)
    and Fraction(7, 9) < Fraction(155, 197) < Fraction(358, 455) < Fraction(4, 5),
)

sys.exit(checker.finish())
