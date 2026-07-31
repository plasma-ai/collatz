#!/usr/bin/env python3
"""Independent adversarial harness for frozen claim L610.

The three legs deliberately separate bug classes.

Leg A uses exact rational alternating-Mercator logarithm enclosures after
range reduction by powers of 65/64.  This is independent of both author
implementations, which use atanh series and dyadic snapping.

Leg B advances the shortcut map T one elementary step at a time and discovers
anchor hops from the resulting state stream.  It never uses the closed-form
anchor jump to generate a landing.

Leg C drives the standing saturation family 2^N-1, 2^N-3, 2^N-5 through the
same raw state machine through N=2000.

Every decision uses only int and fractions.Fraction.  Decimal text is not used
in a decision.  Each leg has a named mutation which must make that leg fail.
"""

# Keeper copy of the pooled docket harness leg (verify_l610.py, freeze pin
# 837cce4d), adopted onto this card as evidence/verify/main.py. The leg is
# self-contained (no repository paths, standard library only), runs from this
# directory with python3, and needed no adaptation beyond this note; the
# checks themselves are unedited.

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from math import factorial, gcd, isqrt
from typing import Iterable


# ---------------------------------------------------------------------------
# Exact logarithm intervals, independent of the author's atanh constructions.

# Since u <= 1/64, the omitted alternating term after 20 terms is below
# (1/64)^21/21 < 2^-126.  The strict certificate margins are many orders
# larger; using more terms only inflates exact Fraction denominators.
MERCATOR_TERMS = 20
RANGE_BASE = Fraction(65, 64)
LOG_GRID = 10**60


def snap_interval(
    interval: tuple[Fraction, Fraction],
) -> tuple[Fraction, Fraction]:
    """Widen an interval to a fixed decimal grid to control denominator size."""

    lo, hi = interval
    lo_scaled = lo * LOG_GRID
    hi_scaled = hi * LOG_GRID
    lo_int = lo_scaled.numerator // lo_scaled.denominator
    hi_int = -((-hi_scaled.numerator) // hi_scaled.denominator)
    return Fraction(lo_int, LOG_GRID), Fraction(hi_int, LOG_GRID)


def add_interval(
    left: tuple[Fraction, Fraction],
    right: tuple[Fraction, Fraction],
) -> tuple[Fraction, Fraction]:
    return left[0] + right[0], left[1] + right[1]


def scale_interval(
    scalar: Fraction | int,
    interval: tuple[Fraction, Fraction],
) -> tuple[Fraction, Fraction]:
    scalar = Fraction(scalar)
    if scalar >= 0:
        return scalar * interval[0], scalar * interval[1]
    return scalar * interval[1], scalar * interval[0]


@lru_cache(maxsize=None)
def mercator_bounds(u: Fraction) -> tuple[Fraction, Fraction]:
    """Bracket log(1+u), 0 <= u <= 1/64, by alternating partial sums."""

    if not 0 <= u <= Fraction(1, 64):
        raise ValueError(f"Mercator argument outside [0,1/64]: {u}")
    if u == 0:
        return Fraction(0), Fraction(0)
    term_power = u
    partial = Fraction(0)
    for n in range(1, MERCATOR_TERMS + 1):
        term = term_power / n
        partial = partial + term if n % 2 else partial - term
        term_power *= u
    next_term = term_power / (MERCATOR_TERMS + 1)
    next_partial = (
        partial + next_term
        if (MERCATOR_TERMS + 1) % 2
        else partial - next_term
    )
    return snap_interval(
        (min(partial, next_partial), max(partial, next_partial))
    )


LOG_RANGE_BASE = mercator_bounds(Fraction(1, 64))


@lru_cache(maxsize=None)
def log_on_one_two(x: Fraction) -> tuple[Fraction, Fraction]:
    """Bracket log(x) for 1 <= x <= 2 using powers of 65/64."""

    if not 1 <= x <= 2:
        raise ValueError(f"range-reduced logarithm argument: {x}")
    power = Fraction(1)
    exponent = 0
    while power * RANGE_BASE <= x:
        power *= RANGE_BASE
        exponent += 1
    residual = x / power
    if not 1 <= residual < RANGE_BASE:
        raise AssertionError((x, power, residual))
    base_part = scale_interval(exponent, LOG_RANGE_BASE)
    residual_part = mercator_bounds(residual - 1)
    return snap_interval(add_interval(base_part, residual_part))


LN2 = log_on_one_two(Fraction(2))
LN2_LO, LN2_HI = LN2


@lru_cache(maxsize=None)
def log_bounds(x: Fraction | int) -> tuple[Fraction, Fraction]:
    """Certified rational bracket on the natural logarithm of x > 0."""

    x = Fraction(x)
    if x <= 0:
        raise ValueError(f"logarithm argument must be positive: {x}")
    if x == 1:
        return Fraction(0), Fraction(0)
    if x < 1:
        lo, hi = log_bounds(1 / x)
        return snap_interval((-hi, -lo))

    shift = x.numerator.bit_length() - x.denominator.bit_length()
    y = x / (Fraction(2) ** shift)
    while y < 1:
        y *= 2
        shift -= 1
    while y >= 2:
        y /= 2
        shift += 1
    core = log_on_one_two(y)
    return snap_interval(add_interval(scale_interval(shift, LN2), core))


LN3 = log_bounds(3)
LN3_LO, LN3_HI = LN3


def log_interval(
    interval: tuple[Fraction, Fraction],
) -> tuple[Fraction, Fraction]:
    lo, hi = interval
    if lo <= 0 or hi < lo:
        raise ValueError(interval)
    return log_bounds(lo)[0], log_bounds(hi)[1]


def lower_e() -> Fraction:
    """A rational lower bound for e from its positive Taylor series."""

    return sum((Fraction(1, factorial(k)) for k in range(13)), Fraction(0))


def sqrt3_bounds(decimal_places: int = 70) -> tuple[Fraction, Fraction]:
    scale = 10**decimal_places
    root = isqrt(3 * scale * scale)
    lo, hi = Fraction(root, scale), Fraction(root + 1, scale)
    if not lo * lo <= 3 <= hi * hi:
        raise AssertionError("sqrt(3) bracket")
    return lo, hi


SQRT3_LO, SQRT3_HI = sqrt3_bounds()
CA_LO = 24 * Fraction(7, 5) * 30**6 * 3**4 * SQRT3_LO
CA_HI = 24 * Fraction(7, 5) * 30**6 * 3**4 * SQRT3_HI
K_LO = CA_LO * LN3_LO * LN2_LO
K_HI = CA_HI * LN3_HI * LN2_HI
A2_LO = 48 * LN3_LO / LN2_HI**4
A2_HI = 48 * LN3_HI / LN2_LO**4
DELTA_LO = log_bounds(LN2_LO)[0] + Fraction(2, 5)
DELTA_HI = log_bounds(LN2_HI)[1] + Fraction(2, 5)


def p_bounds(t: Fraction) -> tuple[Fraction, Fraction]:
    arg_lo = t / LN2_HI + 1 / LN3_HI
    arg_hi = t / LN2_LO + 1 / LN3_LO
    raw_lo = log_bounds(arg_lo)[0] + DELTA_LO
    raw_hi = log_bounds(arg_hi)[1] + DELTA_HI
    return max(raw_lo, Fraction(10)), max(raw_hi, Fraction(10))


def envelope_bounds(
    t: Fraction,
    lam: tuple[Fraction, Fraction],
) -> tuple[Fraction, Fraction]:
    """Two-sided bracket on the displayed envelope R_M(t)."""

    lam_lo, lam_hi = lam
    p_lo, p_hi = p_bounds(t)
    c2_lo = A2_LO * lam_lo * p_lo**2
    c2_hi = A2_HI * lam_hi * p_hi**2

    c3_arg_lo = t + lam_lo / LN3_HI
    c3_arg_hi = t + lam_hi / LN3_LO
    c3_lo = 2 + log_bounds(c3_arg_lo)[0] / LN2_HI
    c3_hi = 2 + log_bounds(c3_arg_hi)[1] / LN2_LO
    g_lo, g_hi = max(c2_lo, c3_lo), max(c2_hi, c3_hi)

    arch_arg_lo = 2 * t + 2 + lam_lo / LN2_HI
    arch_arg_hi = 2 * t + 2 + lam_hi / LN2_LO
    arch_lo = K_LO * lam_lo * (1 + log_bounds(arch_arg_lo)[0])
    arch_hi = K_HI * lam_hi * (1 + log_bounds(arch_arg_hi)[1])

    equal_lo = (
        log_bounds(Fraction(360) / LN2_HI)[0]
        + Fraction(133, 10) * log_bounds(t)[0]
    )
    equal_hi = (
        log_bounds(Fraction(360) / LN2_LO)[1]
        + Fraction(133, 10) * log_bounds(t)[1]
    )
    return (
        g_lo * LN2_LO + max(arch_lo, equal_lo),
        g_hi * LN2_HI + max(arch_hi, equal_hi),
    )


def psi0_lower(M: int) -> Fraction:
    """Lower bound on the real expression inside floor(Psi_0(M))."""

    lam_lo, _ = log_bounds(max(M, 2))
    w_lo = A2_LO * LN2_LO + K_LO
    c_lo = 2 * lam_lo * w_lo / LN3_HI
    a_lo = 11 + log_bounds(lam_lo)[0]
    v_lo = a_lo + log_bounds(c_lo)[0]
    if v_lo <= 0:
        raise AssertionError("positive fixpoint argument")
    return 4 * c_lo * v_lo**2


def linear_point_and_slope(gamma: int) -> dict[str, bool]:
    """Uniform point/slope certificate on lambda in [log 2, log 10^100]."""

    g = Fraction(gamma)
    lam_cap = log_bounds(10**100)
    lam_hi = lam_cap[1]
    t_hi = g * lam_hi
    p_hi = p_bounds(t_hi)[1]
    increasing_upper = (
        A2_HI * LN2_HI * p_hi**2
        + K_HI
        * (1 + log_bounds(2 * t_hi + 2 + lam_hi / LN2_LO)[1])
    )

    # The decreasing piece is extrapolated to lambda = LN2_LO, below the
    # actual endpoint, after its derivative sign has been certified.
    lam_floor = LN2_LO
    t_floor = g * lam_floor
    decreasing_upper = (
        LN2_HI
        * (
            2
            + log_bounds(t_floor + lam_floor / LN3_LO)[1] / LN2_LO
        )
        + log_bounds(Fraction(360) / LN2_LO)[1]
        + Fraction(133, 10) * log_bounds(t_floor)[1]
    ) / lam_floor

    c_decreasing_lower = (
        2 * LN2_LO
        + log_bounds(g + 1 / LN3_HI)[0]
        + log_bounds(Fraction(360) / LN2_HI)[0]
        + Fraction(133, 10) * log_bounds(g)[0]
    )
    slope_upper = (
        2 * A2_HI * LN2_HI * p_hi / g
        + Fraction(143, 10) / (g * LN2_LO)
        + K_HI / g
    )
    return {
        "point": increasing_upper + decreasing_upper <= g * LN3_LO,
        "decreasing_piece": c_decreasing_lower >= 20,
        "slope": slope_upper < LN3_LO,
    }


# ---------------------------------------------------------------------------
# Raw map walk: no closed-form landing is used to generate the next anchor.


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def T_step(x: int) -> int:
    if x <= 0:
        raise ValueError(x)
    return (3 * x + 1) // 2 if x & 1 else x // 2


def C_step(x: int) -> int:
    if x <= 0:
        raise ValueError(x)
    return 3 * x + 1 if x & 1 else x // 2


@dataclass(frozen=True)
class Hop:
    x: int
    xp: int
    d: int
    m: int
    g: int
    dp: int
    mp: int
    raw_steps: int


def raw_anchor_hop(x: int, max_raw_steps: int) -> Hop:
    """Discover the next anchor solely by elementary T steps."""

    if x <= 0 or not x & 1:
        raise ValueError(f"positive odd source required: {x}")
    source = x
    d = v2(x + 1)
    m = (x + 1) >> d

    odd_steps = 0
    while x & 1:
        if odd_steps >= max_raw_steps:
            raise RuntimeError(("odd step cap", source, max_raw_steps))
        x = T_step(x)
        odd_steps += 1
    if odd_steps != d:
        raise AssertionError(("raw odd run differs from bank", source, odd_steps, d))

    even_steps = 0
    while not x & 1:
        if odd_steps + even_steps >= max_raw_steps:
            raise RuntimeError(("even step cap", source, max_raw_steps))
        x = T_step(x)
        even_steps += 1
    g = even_steps
    if g < 1:
        raise AssertionError(("empty even run", source))
    dp = v2(x + 1)
    mp = (x + 1) >> dp
    return Hop(source, x, d, m, g, dp, mp, odd_steps + even_steps)


def bit_identity(hop: Hop) -> bool:
    source_bits = bin(3**hop.d * hop.m)[2:]
    prefix = "" if hop.mp == 1 else bin(hop.mp - 1)[2:]
    expected = prefix + "1" * hop.dp + "0" * (hop.g - 1) + "1"
    return source_bits == expected


def full_floor_5_2(hop: Hop) -> bool:
    """Certify the sampled instance of (5.2) with interval directions."""

    if hop.m == hop.mp:
        return True
    y = log_bounds(max(hop.m, 2))
    lam_prime = log_bounds(max(hop.mp, 2))
    p = p_bounds(Fraction(hop.d))
    log_6ed = add_interval(
        (Fraction(1), Fraction(1)),
        log_bounds(6 * hop.d),
    )
    c_lower = (
        A2_LO * LN2_LO * p[0] ** 2
        + K_LO * log_6ed[0]
    )
    z_upper = (
        hop.d * LN3_HI
        - K_LO * lam_prime[0] * log_6ed[0]
        - 3 * LN2_LO
        - log_bounds(hop.d)[0]
    )
    f_upper = max(
        Fraction(0),
        z_upper / c_lower - LN2_LO,
    )
    return log_bounds(hop.m)[0] >= f_upper


def simple_floor_5_3(hop: Hop) -> bool:
    if hop.m == hop.mp or hop.d > 10**100:
        return True
    log_6ed_lo = 1 + log_bounds(6 * hop.d)[0]
    lam_prime_lo = log_bounds(max(hop.mp, 2))[0]
    rhs_upper = (
        Fraction(hop.d, 1)
        / (Fraction(24, 10) * 10**12 * log_6ed_lo)
        - lam_prime_lo
        - 1
    )
    return log_bounds(hop.m)[0] >= rhs_upper


def validate_hop(hop: Hop, carry_sign: int = 1) -> dict[str, bool]:
    carry = 2**hop.g - 1
    lhs = hop.mp * 2 ** (hop.dp + hop.g)
    rhs = 3**hop.d * hop.m + carry_sign * carry
    M = max(hop.m, hop.mp, 2)
    lam_lower = log_bounds(M)[0]
    checks = {
        "source_reconstruction": hop.x == 2**hop.d * hop.m - 1,
        "landing_reconstruction": hop.xp == 2**hop.dp * hop.mp - 1,
        "theorem_u": lhs == rhs,
        "bit_identity": bit_identity(hop),
        "g_is_demanded_valuation": hop.g == v2(3**hop.d * hop.m - 1),
        "linear_ceiling_when_in_range": (
            M > 10**100
            or Fraction(hop.d) <= 94 * 10**12 * lam_lower
        ),
        "universal_psi0": psi0_lower(M) >= hop.d,
        "floor_5_2": full_floor_5_2(hop),
        "floor_5_3": simple_floor_5_3(hop),
        "gcd_carry": (2**hop.g - 1) % gcd(hop.m, hop.mp) == 0,
    }
    return checks


def transfer_check(seed: int, t_steps: int, bad_odd_index: bool = False) -> bool:
    """Directly compare T and the corresponding one/two C-step blocks."""

    t = seed
    c = seed
    j = 0
    for _ in range(t_steps):
        if t != c:
            return False
        if t & 1:
            skipped = C_step(c)
            if skipped != 3 * t + 1 or skipped & 1:
                return False
            t = T_step(t)
            if bad_odd_index:
                c = skipped
                j += 1
            else:
                c = C_step(skipped)
                j += 2
        else:
            t = T_step(t)
            c = C_step(c)
            j += 1
        if j <= 0:
            return False
    return t == c


def saturation_seeds(max_n: int) -> list[tuple[int, int, int]]:
    ns = sorted({64, 257, 1024, max_n})
    return [
        (n, offset, 2**n - offset)
        for n in ns
        for offset in (1, 3, 5)
    ]


# ---------------------------------------------------------------------------
# Check recorder and legs.


class Recorder:
    def __init__(self, leg: str) -> None:
        self.leg = leg
        self.rows: list[tuple[str, bool]] = []

    def check(self, name: str, condition: bool) -> None:
        condition = bool(condition)
        self.rows.append((name, condition))
        print(f"{'PASS' if condition else 'FAIL'}  {self.leg}:{name}")

    @property
    def ok(self) -> bool:
        return all(value for _, value in self.rows)


def leg_a(max_n: int, mutation: str) -> bool:
    rec = Recorder("A")

    # §3(a): all endpoint-reduced elementary inequalities.
    rec.check("env_8log2_minus_2_gt_3", 8 * LN2_LO - 2 > 3)
    rec.check(
        "env_invlog2_plus_invlog3_lt_e",
        1 / LN2_LO + 1 / LN3_LO < lower_e(),
    )
    rec.check(
        "env_one_plus_lambda_over_log3_le_3lambda",
        1 + LN2_HI / LN3_LO <= 3 * LN2_LO,
    )
    l328_left = log_bounds(Fraction(360) / LN2_LO)[1]
    l328_right = 20 * (11 + log_bounds(LN2_LO)[0])
    rec.check("env_L328_face_dominated_at_endpoint", l328_left <= l328_right)
    w_lo = A2_LO * LN2_LO + K_LO
    rec.check("env_coefficient_absorbs_one", LN2_LO * w_lo >= 1)

    # Correct lower directions for the fixpoint side conditions.  This is the
    # direct attack on the author's c_hi-as-lower-bound bug.
    c_lo = 2 * LN2_LO * w_lo / LN3_HI
    a_lo = 11 + log_bounds(LN2_LO)[0]
    log_c_lo = log_bounds(c_lo)[0]
    v_lo = a_lo + log_c_lo
    rec.check("fixpoint_A_ge_10", a_lo >= 10)
    rec.check("fixpoint_c_ge_exp11", log_c_lo >= 11)
    rec.check("fixpoint_v_ge_21", v_lo >= 21)
    rec.check(
        "fixpoint_21_ge_log4_plus_2log21",
        Fraction(21) >= log_bounds(4)[1] + 2 * log_bounds(21)[1],
    )
    rec.check("fixpoint_monotonicity_domain", a_lo + log_c_lo > 2)

    gamma = 75 * 10**12 if mutation == "gamma75" else 94 * 10**12
    linear = linear_point_and_slope(gamma)
    rec.check(f"linear_point_gamma_{gamma}", linear["point"])
    rec.check("linear_decreasing_piece", linear["decreasing_piece"])
    rec.check(f"linear_slope_gamma_{gamma}", linear["slope"])

    # Prove the record's precise negative statement: not an actual hop
    # counterexample, but a point above the 7.5e13 line still admitted by R.
    lam3 = log_bounds(3)
    t75 = Fraction(int(Fraction(75 * 10**12) * lam3[1]) + 1)
    envelope75 = envelope_bounds(t75, lam3)
    rec.check("7_5e13_witness_above_line", t75 > 75 * 10**12 * lam3[1])
    rec.check(
        "7_5e13_envelope_still_open",
        envelope75[0] > t75 * LN3_HI,
    )

    # §5 endpoints, branch monotonicity premises, and the filed constants.
    d_top = Fraction(10) ** 100
    log6e_1_lo = 1 + log_bounds(6)[0]
    log6e_top_lo = 1 + log_bounds(6 * d_top)[0]
    eps_1 = (
        A2_HI * LN2_HI * Fraction(100)
        / (K_LO * log6e_1_lo)
    )
    eps_top = (
        A2_HI * LN2_HI * p_bounds(d_top)[1] ** 2
        / (K_LO * log6e_top_lo)
    )
    rec.check("epsilon_d1_lt_1_4e_minus_8", eps_1 < Fraction(14, 10**9))
    rec.check("epsilon_dtop_lt_1_4e_minus_8", eps_top < Fraction(14, 10**9))
    rec.check(
        "epsilon_log_branch_L_ge_P_at_start",
        1 + log_bounds(6)[0]
        >= log_bounds(1 / LN2_LO + 1 / LN3_LO)[1] + DELTA_HI,
    )
    rec.check("epsilon_log_branch_dPdu_ge_half", LN2_HI / LN3_LO <= 1)
    rec.check(
        "tail_monotonicity",
        3 * LN2_HI <= 1 + log_bounds(6)[0],
    )
    tail_top = (
        3 * LN2_HI + log_bounds(d_top)[1]
    ) / (K_LO * log6e_top_lo)
    rec.check("tail_top_lt_1e_minus_12", tail_top < Fraction(1, 10**12))
    rec.check(
        "floor_coefficient_2_4e12",
        (1 + Fraction(1, 10**7)) * K_HI / LN3_LO
        <= Fraction(24, 10) * 10**12,
    )
    rec.check(
        "C2_theta_gt_21301",
        log_bounds(21301)[1] < 10 - DELTA_HI,
    )
    rec.check(
        "C2_regime_21300",
        Fraction(21301) - 1 / LN3_LO >= 21300,
    )
    rec.check("C2_cap_22845", 100 * A2_HI < 22845)
    rec.check(
        "archimedean_over_2adic_gt_1_6e10",
        K_LO / (A2_HI * LN2_HI) > 16 * 10**9,
    )

    # The standing boundary family is present in this leg too.  The exact
    # universal expression must dominate each source bank; gamma=0 would make
    # the linear-range subcheck fail, so this is not a tautological inventory.
    skeleton_ok = True
    for _, _, seed in saturation_seeds(max_n):
        hop = raw_anchor_hop(seed, max_n + 1000)
        M = max(hop.m, hop.mp, 2)
        skeleton_ok &= psi0_lower(M) >= hop.d
        if M <= 10**100:
            skeleton_ok &= hop.d <= 94 * 10**12 * log_bounds(M)[0]
    rec.check("saturation_family_through_Nmax", skeleton_ok)

    print(
        f"SUMMARY A checks={len(rec.rows)} mutation={mutation} "
        "arithmetic=int+Fraction log=range-reduced-alternating-Mercator"
    )
    return rec.ok


def iter_initial_odd(seed: int, max_raw_steps: int) -> tuple[int, int]:
    x = seed
    steps = 0
    while not x & 1:
        if steps >= max_raw_steps:
            raise RuntimeError(("initial-even cap", seed, max_raw_steps))
        x = T_step(x)
        steps += 1
    return x, steps


def leg_b(
    small_seed_max: int,
    max_n: int,
    max_raw_steps: int,
    max_anchor_hops: int,
    mutation: str,
) -> bool:
    rec = Recorder("B")
    carry_sign = -1 if mutation == "carry-sign" else 1
    all_hop_checks = True
    all_transfer = True
    distinct_pairs = True
    seen_anchors: set[int] = set()
    seen_pairs: dict[tuple[int, int], int] = {}
    hop_count = 0
    raw_count = 0

    seeds: list[int] = list(range(1, small_seed_max + 1))
    seeds.extend(seed for _, _, seed in saturation_seeds(max_n))
    for seed in seeds:
        all_transfer &= transfer_check(seed, min(120, max_raw_steps))
        x, initial_steps = iter_initial_odd(seed, max_raw_steps)
        raw_count += initial_steps
        local_hops = 0
        while local_hops < max_anchor_hops and raw_count <= max_raw_steps * len(seeds):
            if x in seen_anchors:
                break
            seen_anchors.add(x)
            hop = raw_anchor_hop(x, max_raw_steps)
            checks = validate_hop(hop, carry_sign=carry_sign)
            all_hop_checks &= all(checks.values())
            pair = (hop.d, hop.m)
            prior = seen_pairs.get(pair)
            if prior is not None and prior != hop.x:
                distinct_pairs = False
            seen_pairs[pair] = hop.x
            hop_count += 1
            raw_count += hop.raw_steps
            local_hops += 1
            x = hop.xp
            if x == 1:
                # Include the fixed hop once, but do not loop forever.
                if 1 not in seen_anchors:
                    fixed = raw_anchor_hop(1, max_raw_steps)
                    all_hop_checks &= all(
                        validate_hop(fixed, carry_sign=carry_sign).values()
                    )
                    seen_anchors.add(1)
                    seen_pairs[(fixed.d, fixed.m)] = 1
                    hop_count += 1
                    raw_count += fixed.raw_steps
                break

    rec.check("raw_T_hop_checks", all_hop_checks)
    rec.check("direct_C_to_T_indexing", all_transfer)
    rec.check("distinct_anchor_pairs", distinct_pairs)
    rec.check("nonempty_realized_domain", hop_count > 0)
    rec.check(
        "saturation_inputs_present",
        all(seed in seeds for _, _, seed in saturation_seeds(max_n)),
    )
    print(
        f"SUMMARY B checks={len(rec.rows)} mutation={mutation} "
        f"seeds={len(seeds)} unique_anchors={hop_count} raw_steps={raw_count} "
        "generation=elementary-T-state-walk"
    )
    return rec.ok


def leg_c(
    max_n: int,
    max_raw_steps: int,
    max_anchor_hops: int,
    mutation: str,
) -> bool:
    rec = Recorder("C")
    bad_index = mutation == "transfer-index"
    hop_ok = True
    transfer_ok = True
    extremal_ok = True
    rows = 0
    for n, offset, seed in saturation_seeds(max_n):
        transfer_ok &= transfer_check(seed, 20, bad_odd_index=bad_index)
        x = seed
        for hop_index in range(max_anchor_hops):
            hop = raw_anchor_hop(x, max_raw_steps)
            hop_ok &= all(validate_hop(hop).values())
            if offset == 1 and hop_index == 0:
                extremal_ok &= hop.d == n and hop.m == 1
            rows += 1
            x = hop.xp
            if x == 1:
                break
    rec.check("skeleton_hop_checks", hop_ok)
    rec.check("skeleton_direct_C_to_T_indexing", transfer_ok)
    rec.check("mersenne_extremal_bank_d_eq_N_m_eq_1", extremal_ok)
    rec.check("Nmax_reached", max_n >= 2000)
    rec.check("all_three_offsets_present", rows >= 3 * len({64, 257, 1024, max_n}))
    print(
        f"SUMMARY C checks={len(rec.rows)} mutation={mutation} "
        f"skeleton_hops={rows} max_N={max_n}"
    )
    return rec.ok


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--leg", choices=("A", "B", "C", "all"), default="all")
    parser.add_argument(
        "--mutation",
        choices=("none", "gamma75", "carry-sign", "transfer-index"),
        default="none",
    )
    parser.add_argument("--small-seed-max", type=int, default=750)
    parser.add_argument("--saturation-max-n", type=int, default=2000)
    parser.add_argument("--max-raw-steps", type=int, default=50_000)
    parser.add_argument("--max-anchor-hops", type=int, default=300)
    args = parser.parse_args()
    if args.small_seed_max < 1:
        parser.error("--small-seed-max must be positive")
    if args.saturation_max_n < 1024:
        parser.error("--saturation-max-n must be at least 1024")
    if args.max_raw_steps < args.saturation_max_n + 10:
        parser.error("--max-raw-steps is too small for the Mersenne bank")
    if args.max_anchor_hops < 1:
        parser.error("--max-anchor-hops must be positive")
    allowed = {
        "A": {"none", "gamma75"},
        "B": {"none", "carry-sign"},
        "C": {"none", "transfer-index"},
        "all": {"none"},
    }
    if args.mutation not in allowed[args.leg]:
        parser.error(f"mutation {args.mutation} is not assigned to leg {args.leg}")
    return args


def main() -> int:
    args = parse_args()
    outcomes: list[bool] = []
    if args.leg in ("A", "all"):
        outcomes.append(leg_a(args.saturation_max_n, args.mutation))
    if args.leg in ("B", "all"):
        outcomes.append(
            leg_b(
                args.small_seed_max,
                args.saturation_max_n,
                args.max_raw_steps,
                args.max_anchor_hops,
                args.mutation,
            )
        )
    if args.leg in ("C", "all"):
        outcomes.append(
            leg_c(
                args.saturation_max_n,
                args.max_raw_steps,
                min(args.max_anchor_hops, 4),
                args.mutation,
            )
        )
    ok = all(outcomes)
    print("RESULT", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
