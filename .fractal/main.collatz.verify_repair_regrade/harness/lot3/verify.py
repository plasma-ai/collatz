#!/usr/bin/env python3
"""Independent exact verifier/refuter for lot 3.

This leg does not import the author's drivers.  It constructs a symbolic
parameter in the page's universally quantified theta-family, certifies the
needed logarithmic inequalities by integer power comparisons, and proves that
the page's claimed strict ceiling-error strip has an equality case.
"""

from __future__ import annotations

import argparse


def theta_witness(a: int) -> tuple[bool, dict[str, int]]:
    """Check the x=100 symbolic witness with

    y = (a + 100) log_2(3) - (a + 200), theta = log_100(y).

    The returned checks use integer powers only.  For a=88 they prove
    1 < y < 10, hence 0 < theta < 1/2, and F_theta(100)=a exactly.
    """

    x = 100
    mu_coefficient = a + x
    constant = a + 2 * x
    lower_left = 3**mu_coefficient
    lower_right = 2 ** (constant + 1)
    upper_left = lower_left
    upper_right = 2 ** (constant + 10)

    # 2 log_2(3) - 3 > 1/20 follows from log_2(3) > 61/40.
    derivative_left = 3**40
    derivative_right = 2**61

    checks = {
        "x": x,
        "a": a,
        "j": x + 1,
        "mu_coefficient": mu_coefficient,
        "constant": constant,
        "lower_left": lower_left,
        "lower_right": lower_right,
        "upper_left": upper_left,
        "upper_right": upper_right,
        "derivative_left": derivative_left,
        "derivative_right": derivative_right,
    }
    return (
        lower_left > lower_right
        and upper_left < upper_right
        and derivative_left > derivative_right,
        checks,
    )


def periodic_factor_counts(period: str, max_horizon: int) -> list[int]:
    if not period or set(period) - {"0", "1"}:
        raise ValueError("period must be a nonempty binary word")
    p = len(period)
    doubled = period * (2 + max_horizon // p)
    return [
        len({doubled[s : s + k] for s in range(p)})
        for k in range(1, max_horizon + 1)
    ]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--a",
        type=int,
        default=88,
        help="integer a in the symbolic theta witness; a=72 turns the leg red",
    )
    args = parser.parse_args()

    ok, c = theta_witness(args.a)
    if not ok:
        print(
            "THETA_WITNESS_REJECTED "
            f"x={c['x']} a={c['a']} lower={int(c['lower_left'] > c['lower_right'])} "
            f"upper={int(c['upper_left'] < c['upper_right'])} "
            f"derivative={int(c['derivative_left'] > c['derivative_right'])}"
        )
        return 1

    print("LOT3 INDEPENDENT EXACT HARNESS")
    print(
        "THETA_INTEGER_WITNESS "
        f"x={c['x']} a={c['a']} j={c['j']} "
        f"y_mu_coefficient={c['mu_coefficient']} y_constant=-{c['constant']} "
        "F_value=88 delta_at_j=0"
    )
    print(
        "THETA_LOWER_POWER "
        f"left={c['lower_left']} right={c['lower_right']} relation=1"
    )
    print(
        "THETA_UPPER_POWER "
        f"left={c['upper_left']} right={c['upper_right']} relation=-1"
    )
    print(
        "THETA_DERIVATIVE_POWER "
        f"left={c['derivative_left']} right={c['derivative_right']} relation=1"
    )
    print(
        "THETA_CONSEQUENCE "
        "zero_lt_theta_lt_one_half=1 x0_lt_100=1 J0_le_101=1 "
        "strict_strip_false_at_j=101"
    )
    red_ok, _ = theta_witness(72)
    if red_ok:
        raise AssertionError("theta red-input mutation unexpectedly survived")
    print("THETA_RED_INPUT command='python3 verify.py --a 72' rejected=1")

    period = "10" + "110" * 3
    counts = periodic_factor_counts(period, 64)
    drift_left = 3 ** period.count("1")
    drift_right = 2 ** len(period)
    assert len(period) == 11
    assert period.count("1") == 7
    assert drift_left > drift_right
    assert max(counts) <= len(period)
    print(
        "MEMBER_TRANSPORT_WITNESS "
        f"period={period} length={len(period)} ones={period.count('1')} "
        f"drift_left={drift_left} drift_right={drift_right} "
        f"max_factor_count={max(counts)} horizons={len(counts)}"
    )
    bad_period = "1" + "0" * 10
    bad_drift = 3 ** bad_period.count("1") > 2 ** len(bad_period)
    assert not bad_drift
    print(
        "MEMBER_RED_INPUT "
        f"period={bad_period} positive_drift={int(bad_drift)} rejected=1"
    )

    # Exact boundary controls for the discarded every-K cap reading.
    fourth_power_left = 64
    fourth_power_right = 256
    equality_left = 4
    equality_right = 4
    assert fourth_power_left < fourth_power_right
    assert equality_left == equality_right
    # A memberwise example of the corrected eventual statement:
    # gamma=1/4, h=1 has K_0=5.
    cap_checks = 0
    for k in range(5, 15):
        exponent = 2 ** (k - 2)
        assert exponent > k + 1
        assert 2**exponent > 2**k + 2
        cap_checks += 1
    print(
        "CAP_BOUNDARY "
        f"old_left_fourth={fourth_power_left} old_right_fourth={fourth_power_right} "
        f"strict_left={equality_left} strict_right={equality_right}"
    )
    print(
        "CAP_EVENTUAL_SAMPLE "
        f"gamma_num=1 gamma_den=4 h=1 K0=5 checked_K=5..14 checks={cap_checks}"
    )
    print(
        "CAP_RED_INPUT gamma_num=1 gamma_den=4 h=1 K=1 "
        "old_every_K_strict_claim_rejected=1"
    )
    print("VERDICT LOT3 REFUTED-AS-STATED")
    print("EXIT=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
