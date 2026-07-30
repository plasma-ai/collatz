#!/usr/bin/env python3
"""Independent exact-arithmetic attack on L592.

This leg is deliberately unlike the author's forward orbit enumeration.

* It starts from a prescribed terminal odd mantissa and solves the one-hop
  ledger backwards for the source mantissa.  The resulting hop is then
  reconstructed algebraically and dynamically.
* It certifies the constants in (H-REC) and the K_M collision by integer power
  comparisons and a right-Riemann lower sum for ln(2), not by the author's
  forward atanh logarithm series.

Every decisive comparison is over integers or fractions.Fraction.  Search caps
are explicit arguments, and a missing reverse hop raises rather than silently
certifying the cap artifact.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction


BOUNDARY_N = (50, 100, 500)
BOUNDARY_OFFSETS = (1, 3, 5)


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def shortcut_t(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


@dataclass(frozen=True)
class ReverseHop:
    n: int
    offset: int
    d: int
    g: int
    d_prime: int
    m: int
    m_prime: int


def reverse_hop(n: int, offset: int, cap: int) -> ReverseHop:
    """Solve the hop ledger backwards from m' = 2^n-offset.

    The search domain is the complete box 1 <= d,g,d' <= cap.  Failure to find
    a witness is loud: no cap endpoint is returned as a certified witness.
    """

    m_prime = 2**n - offset
    for d in range(1, cap + 1):
        three_d = 3**d
        for g in range(1, cap + 1):
            carry = 2**g - 1
            for d_prime in range(1, cap + 1):
                numerator = 2 ** (g + d_prime) * m_prime - carry
                if numerator % three_d:
                    continue
                m = numerator // three_d
                if m > 0 and m & 1:
                    return ReverseHop(
                        n=n,
                        offset=offset,
                        d=d,
                        g=g,
                        d_prime=d_prime,
                        m=m,
                        m_prime=m_prime,
                    )
    raise RuntimeError(
        f"reverse-hop cap exhausted: N={n}, offset={offset}, cap={cap}"
    )


def ln2_riemann_certificate(n: int, scale_bits: int) -> tuple[bool, int]:
    """Prove ln(2) > 10000/14427 by an integer right-Riemann sum.

    For decreasing 1/x,

        sum_{k=n+1}^{2n} 1/k < integral_1^2 dx/x = ln(2).

    Each floor(2^b/k)/2^b is itself below 1/k, so their sum remains a strict
    lower bound.  The returned margin is the cross-multiplied integer margin.
    """

    if n < 1 or scale_bits < 1:
        raise ValueError("Riemann parameters must be positive")
    scale = 1 << scale_bits
    lower_scaled = sum(scale // k for k in range(n + 1, 2 * n + 1))
    margin = 14427 * lower_scaled - 10000 * scale
    return margin > 0, margin


def verify_reverse_hop(
    hop: ReverseHop, mutate: str | None, ln2_ok: bool
) -> tuple[bool, str]:
    """Verify a target-first hop and the endpoint epsilon certificate."""

    d, g, dp = hop.d, hop.g, hop.d_prime
    m, mp = hop.m, hop.m_prime
    carry = 2**g - 1
    x0 = 2**d * m - 1
    x1 = 2**dp * mp - 1

    # Dynamic reconstruction: exactly d odd steps, then exactly g even steps.
    x = x0
    for k in range(d):
        if not x & 1:
            return False, f"N={hop.n},off={hop.offset}: odd run broke at k={k}"
        x = shortcut_t(x)
    if v2(x) != g:
        return False, f"N={hop.n},off={hop.offset}: even gap mismatch"
    for _ in range(g):
        x = shortcut_t(x)
    if x != x1 or v2(x + 1) != dp:
        return False, f"N={hop.n},off={hop.offset}: target anchor mismatch"

    lhs = 2 ** (g + dp) * mp
    base = 3**d * m
    claimed_carry = 0 if mutate == "drop_carry" else carry
    if lhs != base + claimed_carry:
        return (
            False,
            f"N={hop.n},off={hop.offset},m'=2^{hop.n}-{hop.offset}: "
            f"ledger lhs-base={lhs-base}, claimed carry={claimed_carry}",
        )

    # The one-hop telescope gives carry/base < 1/X exactly:
    # base = 2^g X + 1 and (2^g-1)X < 2^g X+1.
    if base != 2**g * x1 + 1 or not carry * x1 < base:
        return False, f"N={hop.n},off={hop.offset}: telescope certificate failed"
    if not ln2_ok:
        return False, "ln(2) lower certificate failed"

    # Analytic bridge, with every numeric premise certified above:
    # log_2(1+y) < y/ln(2) < (14427/10000)y.
    # Together with y=carry/base<1/X this is L592 (1.2) for H=1.
    n_steps = d + g
    nu = n_steps + dp - d
    if nu != g + dp or max(d, nu) > n_steps + dp:
        return False, f"N={hop.n},off={hop.offset}: coefficient cap failed"
    if m == mp:
        return False, f"N={hop.n},off={hop.offset}: unexpected u=1 target"
    return True, (
        f"N={hop.n},off={hop.offset}: d={d},g={g},d'={dp},"
        f" source_bits={m.bit_length()},target_bits={mp.bit_length()}"
    )


def exact_constant_certificates() -> dict[str, bool]:
    """Integer certificates for the constants used in L592's proof."""

    # log2(19/12) < 663/1000, the exact odd-step multiplier in H-REC.
    alpha_log = 19**1000 < 12**1000 * 2**663
    # O+delta' < (455 t+400)/3 then gives 102 t+89.
    hrec_slope = 1 + Fraction(455 * 663, 3000) < 102
    hrec_intercept = Fraction(400 * 663, 3000) < 89

    # The logarithmic constants used in the threshold collision.
    log102 = 102**25 < 2**167  # log2(102) < 167/25 = 6.68
    log14427 = 14427**100 < 10000**100 * 2**53

    # Independent rational certificate e < 87/32.  The first omitted term
    # after k=20 has every subsequent ratio <=1/22.
    factorial = 1
    e_partial = Fraction(1)
    for k in range(1, 21):
        factorial *= k
        e_partial += Fraction(1, factorial)
    first_omitted = Fraction(1, factorial * 21)
    e_upper = e_partial + first_omitted * Fraction(22, 21)
    e_bound = e_upper < Fraction(87, 32)
    log2e = 87**20 < 2**129  # (2e)^20 < (87/16)^20 < 2^49

    # 2 log2 H <= 3H/2: H=1 separately; H=2 base for H^4<=8^H,
    # and ((H+1)/H)^4 <= (3/2)^4 < 8 for H>=2.
    hlog_base = 2**4 <= 8**2
    hlog_step = 3**4 < 8 * 2**4

    # The u=1 exponent loses exactly one power on multiplication by O,
    # and 520 safely rounds 1.4427*360 upward.
    u1_exponent = Fraction(143, 10) - 1 == Fraction(133, 10)
    u1_constant = 14427 * 360 < 10000 * 520
    return {
        "H_REC_log_multiplier": alpha_log,
        "H_REC_slope": hrec_slope,
        "H_REC_intercept": hrec_intercept,
        "log2_102_upper": log102,
        "log2_14427_upper": log14427,
        "e_upper_87_over_32": e_bound,
        "log2_2e_upper": log2e,
        "integer_H_log_base": hlog_base,
        "integer_H_log_induction_step": hlog_step,
        "u1_exponent_143_to_133": u1_exponent,
        "u1_constant_520": u1_constant,
    }


def km_200c_note_refutation(mutate: str | None) -> tuple[bool, str]:
    """Certify the proof's printed K_M(200 C_M)=3 note is false at M=3.

    For M=3,

      C_3 = 24*(7/5)*30^6*3^(9/2)*(ln 3)^2*ln 2.

    The elementary strict bounds
      5/3 < sqrt(3) < 2,
      1 < ln(3) < 2,
      2/3 < ln(2) < 1
    give rational lower/upper bounds for C_3.  (For x>1,
    2(x-1)/(x+1)<ln x<x-1.)  They are already strong enough to put
    log2(200 C_3+1) strictly between 48 and 57.
    """

    common = Fraction(24 * 7, 5) * 30**6 * 81
    c_lo = common * Fraction(5, 3) * 1 * 1 * Fraction(2, 3)
    c_hi = common * 2 * 2**2 * 1
    bracket_ok = 2**48 < 200 * c_lo and 200 * c_hi + 1 < 2**57
    # Hence 2 < (75-log2(200C_3+1))/9 < 3, so its floor is exactly 2.
    actual = 2
    claimed = 2 if mutate == "repair_km_note" else 3
    attack_holds = bracket_ok and claimed != actual
    return attack_holds, (
        f"M=3,t=200C_3: 2^48<200C_3+1<2^57, "
        f"actual_K_M={actual}, proof_claim={claimed}"
    )


def ceil_log2_fraction(x: Fraction) -> int:
    """Return the least integer k with x <= 2^k, using integers only."""

    if x <= 0:
        raise ValueError("logarithm argument must be positive")
    k = max(0, x.numerator.bit_length() - x.denominator.bit_length())
    while x > 2**k:
        k += 1
    while k > 0 and x <= 2 ** (k - 1):
        k -= 1
    return k


def h0_cap_refutation(mutate: str | None) -> tuple[bool, str]:
    """Exhibit a cap-exhausting input for the author's ``H0_M`` routine.

    The code searches only H=1,...,400 and returns ``best`` without checking
    H=401. At Q=10^200 C, the defining inequality still holds at H=401.
    The rational C below is exactly the ``C_M_lower()`` argument passed by
    the frozen evidence. An integer ceiling for log2(t+1) makes the computed
    K a certified lower bound.
    """

    c = Fraction(24 * 7 * 30**6 * 3**4 * 2, 5 * 3)
    q = 10**200 * c
    h = 401
    t = Fraction(19, 60) * Fraction(2, 5) ** (h - 1) * q
    log_hi = ceil_log2_fraction(t + 1)
    k_lower = int(
        (Fraction(2, 5) * t - c * (log_hi + 5)) / (9 * c)
    )
    inequality_holds = h <= k_lower
    author_returns_cap = True
    if mutate == "repair_h0_cap":
        author_returns_cap = False
    attack_holds = inequality_holds and author_returns_cap
    return attack_holds, (
        "Q=10^200*C,cap=400:"
        f" certified_K_lower_at_H401={k_lower},"
        f" H401_admissible={inequality_holds},"
        f" silent_cap_return={author_returns_cap}"
    )


def threshold_attack(
    mutate: str | None,
) -> tuple[bool, list[tuple[bool, str]], str | None]:
    """Check the collision by crude exact log bounds, and attack denominator 1.

    C=10^12 is a normalized rational stand-in.  The proof is homogeneous in C
    once C exceeds the stated tiny floor.  bit_length supplies independent
    integer upper/lower bounds on every variable logarithm.
    """

    c = 10**12
    denominator = 1 if mutate == "threshold_denominator" else 9
    rows: list[tuple[bool, str]] = []
    first_failure: str | None = None
    all_ok = True

    for multiple in (200, 1000, 10_000):
        t = multiple * c
        log_t_hi = (t + 1).bit_length()
        numerator = Fraction(2, 5) * t - c * (log_t_hi + 5)
        h = max(0, int(numerator / (denominator * c)))
        if h == 0:
            rows.append((True, f"t={multiple}C: H=0 (vacuous)"))
            continue

        lhs = Fraction(2, 5) * t - 1
        log_h_hi = h.bit_length()
        # Certified upper bound for the collision RHS:
        # log2(1.4427)<1, log2(2e)<49/20, log2(102)<167/25.
        rhs_upper = (
            1
            + log_h_hi
            + c
            * (
                Fraction(49, 20)
                + log_h_hi
                + h * Fraction(167, 25)
                + log_t_hi
            )
        )

        # Certified lower bound, used to prove that the planted denominator-1
        # threshold actually crosses the wrong side of the inequality.
        log_h_lo = h.bit_length() - 1
        log_t_lo = (t + 1).bit_length() - 1
        rhs_lower = (
            log_h_lo
            + c * (2 + log_h_lo + 6 * h + log_t_lo)
        )

        if mutate == "threshold_denominator":
            ok = rhs_lower <= lhs
            detail = (
                f"C={c},t={multiple}C,H={h},"
                f" certified_RHS_lower_minus_LHS={rhs_lower-lhs}"
            )
        else:
            ok = lhs >= rhs_upper
            detail = (
                f"C={c},t={multiple}C,H={h},"
                f" certified_LHS_minus_RHS_upper={lhs-rhs_upper}"
            )
        rows.append((ok, detail))
        if not ok and first_failure is None:
            first_failure = detail
        all_ok &= ok
    return all_ok, rows, first_failure


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--mutate",
        choices=(
            "drop_carry",
            "threshold_denominator",
            "repair_km_note",
            "repair_h0_cap",
        ),
        default=None,
    )
    parser.add_argument("--search-cap", type=int, default=12)
    parser.add_argument("--riemann-n", type=int, default=300_000)
    parser.add_argument("--scale-bits", type=int, default=80)
    args = parser.parse_args()
    if args.search_cap < 1:
        raise ValueError("--search-cap must be positive")

    ln2_ok, ln2_margin = ln2_riemann_certificate(
        args.riemann_n, args.scale_bits
    )
    print(
        "PASS" if ln2_ok else "FAIL",
        "ln2_right_riemann_lower",
        f"n={args.riemann_n}",
        f"scale_bits={args.scale_bits}",
        f"cross_margin={ln2_margin}",
    )

    failures: list[str] = []
    hop_rows: list[str] = []
    for n in BOUNDARY_N:
        for offset in BOUNDARY_OFFSETS:
            hop = reverse_hop(n, offset, args.search_cap)
            ok, detail = verify_reverse_hop(hop, args.mutate, ln2_ok)
            print("PASS" if ok else "FAIL", "target_first_hop", detail)
            hop_rows.append(detail)
            if not ok:
                failures.append(detail)

    for name, ok in exact_constant_certificates().items():
        print("PASS" if ok else "FAIL", name)
        if not ok:
            failures.append(name)

    km_attack_ok, km_detail = km_200c_note_refutation(args.mutate)
    print("PASS" if km_attack_ok else "FAIL", "author_K_M_note_refutation", km_detail)
    if not km_attack_ok:
        failures.append(km_detail)

    cap_attack_ok, cap_detail = h0_cap_refutation(args.mutate)
    print("PASS" if cap_attack_ok else "FAIL", "author_H0_cap_refutation", cap_detail)
    if not cap_attack_ok:
        failures.append(cap_detail)

    threshold_ok, threshold_rows, threshold_failure = threshold_attack(args.mutate)
    for row_ok, row in threshold_rows:
        print("PASS" if row_ok else "FAIL", "threshold_collision", row)
    if not threshold_ok:
        failures.append(threshold_failure or "threshold collision")

    print(
        "work:",
        f"boundary_cases={len(hop_rows)}",
        f"search_box=1..{args.search_cap}",
        "route=target-first-reverse-ledger",
        "arithmetic=integers/Fraction",
    )
    if failures:
        print("RESULT RED first_failing_input:", failures[0])
        return 1
    print("RESULT GREEN all independent certificates and refutation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
