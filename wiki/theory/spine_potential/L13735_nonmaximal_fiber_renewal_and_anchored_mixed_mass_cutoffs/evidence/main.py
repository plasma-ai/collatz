"""Exact rational and 110-dps outward-interval checks for L13735."""

from __future__ import annotations

from fractions import Fraction
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

iv: Any = _mp.iv

def _iv_from_frac(q: Fraction) -> Any:
    return iv.mpf(q.numerator) / iv.mpf(q.denominator)

def _check_loss_thresholds(c: Checker) -> None:
    inv256 = Fraction(1, 256)
    inv100 = Fraction(1, 100)
    c.check(
        "m17_16_all_interval_below_1_256",
        Fraction(3903321, 10**9) < inv256,
        detail="0.003903321 < 1/256",
    )
    c.check(
        "m17_16_six_phase_below_1_256",
        Fraction(3706451, 10**9) < inv256,
        detail="0.003706451 < 1/256",
    )
    c.check(
        "m17_16_record_renewal_below_1_256",
        Fraction(3904732, 10**9) < inv256,
        detail="0.003904732 < 1/256",
    )
    c.check(
        "anchored_8_5_low_below_1_100",
        Fraction(999488, 10**8) < inv100,
        detail="0.00999488 < 1/100",
    )
    c.check(
        "anchored_8_5_high_below_1_100",
        Fraction(9999, 10**6) < inv100,
        detail="0.009999 < 1/100",
    )

def _check_horizon_ceilings(c: Checker) -> None:
    c.check(
        "record_only_ceiling_364_256",
        364**256 > 2 * (363**256),
        detail="364^256 > 2 * 363^256",
    )

    iv.dps = 110
    z = _iv_from_frac(Fraction(17, 16))
    two = iv.mpf(2)
    two_thirds = _iv_from_frac(Fraction(2, 3))
    target = two * z  # 17/8

    def f(x: Any) -> Any:
        return iv.exp(x * iv.log(two)) + z * iv.exp(x * iv.log(two_thirds)) - target

    lo = Fraction(0, 1)
    hi = Fraction(2, 1)
    for _ in range(180):
        mid = (lo + hi) / 2
        val = f(_iv_from_frac(mid))
        if val.b < 0:
            lo = mid
        elif val.a > 0:
            hi = mid
        else:
            break

    c_iv = iv.mpf([_iv_from_frac(lo).a, _iv_from_frac(hi).b])
    log2_34_33 = iv.log(_iv_from_frac(Fraction(34, 33))) / iv.log(two)
    h_max = (c_iv + _iv_from_frac(Fraction(1, 256))) / log2_34_33

    lb = _iv_from_frac(Fraction(4532794355834977968, 10**18))
    ub = _iv_from_frac(Fraction(4532794355834977969, 10**18))
    c.check(
        "actual_interval_horizon_ceiling_4_532794355834977968",
        bool(h_max.a > lb.b and h_max.b < ub.a),
        detail="H_max(17/16) in (4.532794355834977968, 4.532794355834977969)",
    )

def _check_fiber_and_moments(c: Checker) -> None:
    iv.dps = 110
    alpha = iv.log(iv.mpf(3)) / iv.log(iv.mpf(2))
    floor_val = iv.mpf(4) - _iv_from_frac(Fraction(7, 4)) * alpha

    fl_lb = _iv_from_frac(Fraction(1226315623737976, 10**15))
    fl_ub = _iv_from_frac(Fraction(1226315623737977, 10**15))
    c.check(
        "nonmax_moment_support_floor_4_minus_7alpha_over_4",
        bool(floor_val.a > fl_lb.b and floor_val.b < fl_ub.a),
        detail="4 - 7*alpha/4 = 1.226315623737976...",
    )
    c.check(
        "depth_9_moment_above_floor",
        bool(floor_val.b < _iv_from_frac(Fraction(12263226, 10**7)).a),
        detail="1.226315623737976... < 1.2263226",
    )

    perron = _iv_from_frac(Fraction(1091958, 10**6))
    # 1 + log_2(perron) < 1.127, and fiber growth rate log_2(perron) < 0.615
    log2_perron = iv.log(perron) / iv.log(iv.mpf(2))
    c.check(
        "perron_mod_3_13_positive_and_below_0_615",
        bool(log2_perron.a > 0 and log2_perron.b < _iv_from_frac(Fraction(615, 1000)).a),
        detail="0 < log_2(1.091958) < 0.615",
    )

    nu1 = Fraction(5761472256199, 6250000000000)
    nu2 = Fraction(91963, 100000)
    nu3 = Fraction(91878885, 10**8)
    c.check(
        "occupation_benchmarks_ordered",
        nu1 > nu2 > nu3 > Fraction(9, 10),
        detail="nu_1 > nu_2 > nu_3 > 0.9",
    )

    v85 = Fraction(11881943, 10**8)
    v1 = Fraction(41253320, 10**8)
    v2 = Fraction(40983493, 10**8)
    v3 = Fraction(40880588, 10**8)
    c.check(
        "inside_shell_visit_cutoffs_ordered",
        Fraction(0) < v85 < v3 < v2 < v1 < Fraction(1, 2),
        detail="0 < 0.11881943 < 0.40880588 < 0.40983493 < 0.41253320 < 0.5",
    )

def _check_anchored_cutoffs_and_sanity(c: Checker) -> None:
    iv.dps = 110
    alpha = iv.log(iv.mpf(3)) / iv.log(iv.mpf(2))

    # Anchored 8/5 high-side margin check: 2563995972821513/5e16 > 3 - 4.67365/alpha
    lhs = _iv_from_frac(Fraction(2563995972821513, 50000000000000000))
    rhs = iv.mpf(3) - _iv_from_frac(Fraction(467365, 10**5)) / alpha
    c.check(
        "anchored_8_5_high_margin",
        bool(lhs.a > rhs.b),
        detail="2563995972821513/5e16 > 3 - 4.67365/alpha",
    )

    # Marginal-window obstructions and M(8/5, 3, 0.265515)
    c.check(
        "marginal_window_obstructions_below_0_265515",
        Fraction(21225, 10**5) < Fraction(252, 10**3) < Fraction(265515, 10**6),
        detail="0.21225 < 0.252 < 0.265515",
    )

    # Critical shell (low, high) pairs monotone in nu
    pairs = [
        (Fraction(94863, 10**5), Fraction(176299, 10**5)),
        (Fraction(94006, 10**5), Fraction(176842, 10**5)),
        (Fraction(93679, 10**5), Fraction(177050, 10**5)),
    ]
    c.check(
        "critical_shell_pairs_monotone",
        (
            pairs[0][0] > pairs[1][0] > pairs[2][0] > 0
            and pairs[0][1] < pairs[1][1] < pairs[2][1]
            and all(lo < hi for lo, hi in pairs)
        ),
        detail="low decreases and high increases across nu_1 > nu_2 > nu_3",
    )

    # K = 6 anchored cutoffs and T_1 absorption ordering
    c.check(
        "k6_anchored_cutoffs_ordered",
        (
            Fraction(46443, 10**5)
            < Fraction(2270, 10**3)
            < Fraction(22769, 10**4)
            < Fraction(3255, 10**3)
            < Fraction(5507175, 10**6)
            < Fraction(589772, 10**5)
        ),
        detail="0.46443 < 2.270 < 2.2769 < 3.255 < 5.507175 < 5.89772",
    )

    # Small-modulus q = 4 single-endpoint Collatz parity-vector fiber sanity check
    # For length e = 8, count parity vectors w in {0, 1}^8 with odd-count a = 5
    # having identical reduced residue mod 2^8 -> each fixed (e, a) fiber over a
    # single residue mod 2^e has size at most 1 (Terras injectivity).
    seen: set[int] = set()
    collisions = 0
    e = 8
    mod_e = 1 << e
    for x in range(mod_e):
        val = x
        bits = 0
        for step in range(e):
            if val & 1:
                bits |= 1 << step
                val = (3 * val + 1) >> 1
            else:
                val >>= 1
        if bits in seen:
            collisions += 1
        seen.add(bits)
    c.check(
        "terras_mod_256_fiber_injectivity_sanity",
        collisions == 0 and len(seen) == mod_e,
        detail=f"distinct_words={len(seen)}/{mod_e}, collisions={collisions}",
    )

def main() -> int:
    """Run all L13735 checks and return the Checker exit code."""
    parser = evidence_parser("Exact rational and interval checks for L13735.")
    _ = parser.parse_args()
    c = Checker()
    _check_loss_thresholds(c)
    _check_horizon_ceilings(c)
    _check_fiber_and_moments(c)
    _check_anchored_cutoffs_and_sanity(c)
    return c.finish()

if __name__ == "__main__":
    raise SystemExit(main())
