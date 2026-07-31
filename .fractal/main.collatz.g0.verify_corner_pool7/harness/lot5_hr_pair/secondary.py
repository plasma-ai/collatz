#!/usr/bin/env python3
"""Independent checks of (F), (G2), (S), and the position-only overclaim."""

from __future__ import annotations

import argparse
import math
from fractions import Fraction

from exact_common import (
    certified_digits,
    convergents,
    fibonacci,
    log2_3_interval,
)


def primes_below(limit: int) -> list[int]:
    sieve = bytearray(b"\x01") * limit
    sieve[:2] = b"\x00\x00"
    for p in range(2, math.isqrt(limit - 1) + 1):
        if sieve[p]:
            sieve[p * p : limit : p] = b"\x00" * (
                ((limit - 1 - p * p) // p) + 1
            )
    return [i for i, flag in enumerate(sieve) if flag]


def order(a: int, prime: int) -> int:
    x, result = a % prime, 1
    while x != 1:
        x = x * a % prime
        result += 1
    return result


def shifted_gt(power: int, x: int, y: int) -> bool:
    if power < 0:
        return False
    if power + x.bit_length() != y.bit_length():
        return power + x.bit_length() > y.bit_length()
    return (x << power) > y


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--control",
        choices=["wrong_T1", "wrong_cp_count", "erase_position_counterexample"],
    )
    args = ap.parse_args()

    digits, common = certified_digits()
    p, q = convergents(digits)

    def n_of(r: int, pp: list[int] = p) -> int:
        return pp[r + 1] - 3 * pp[r] - 21

    def g(r: int, j: int, qq: list[int] = q) -> bool:
        return qq[j] > (1 << (j - r + 1))

    def w(r: int, j: int, pp: list[int] = p, qq: list[int] = q) -> bool:
        n = pp[r + 1] - 3 * pp[r] - 21
        base = qq[j] * (qq[j] + qq[j + 1]) * 9 ** (j - r - 2)
        return shifted_gt(n, qq[r + 1] ** 4, base**4)

    r = 8
    t = 0
    while (
        fibonacci(t + 1) * q[r + 1] + fibonacci(t) * q[r]
        > (1 << (t + 2))
    ):
        t += 1
    t1 = t - 1
    next_value = fibonacci(39) * q[9] + fibonacci(38) * q[8]
    expected_t1 = 38 if args.control == "wrong_T1" else 37
    if t1 != expected_t1:
        raise AssertionError(f"T_1(8)={t1}, not {expected_t1}")
    if next_value != 1012694259971 or next_value > (1 << 40):
        raise AssertionError(f"T_1 boundary carrier moved: {next_value}")

    wr_rows = []
    for rr in (8, 13):
        ell = q[rr + 1].bit_length()
        lower = (
            Fraction(n_of(rr), 4)
            - Fraction(133, 10) * ell
            - 2
            + Fraction(572, 25)
        ) / (Fraction(572, 25) + 4)
        tt = 0
        while (
            fibonacci(tt + 1) * q[rr + 1] + fibonacci(tt) * q[rr]
            > (1 << (tt + 2))
        ):
            tt += 1
        wr_rows.append((rr, int(lower), tt - 1, Fraction(int(lower), tt - 1)))
    if [(x[0], x[1], x[2]) for x in wr_rows] != [
        (8, 194, 37),
        (13, 147681, 68),
    ]:
        raise AssertionError(f"WR/T1 rows moved: {wr_rows}")

    beta = digits[:10] + [2] * 1100
    bp, bq = convergents(beta)

    def beta_w(rr: int, j: int) -> bool:
        n = bp[rr + 1] - 3 * bp[rr] - 21
        base = bq[j] * (bq[j] + bq[j + 1]) * 9 ** (j - rr - 2)
        return shifted_gt(n, bq[rr + 1] ** 4, base**4)

    if not beta_w(8, 949) or beta_w(8, 950):
        raise AssertionError("beta_10 W expiration is not 949/950")
    if not (
        bq[950] > (1 << (950 - 8 + 1))
        and bq[1100] > (1 << (1100 - 8 + 1))
    ):
        raise AssertionError("beta_10 G carrier failed")

    periods: dict[int, int] = {}
    for prime in primes_below(20000):
        if prime < 5:
            continue
        witness = math.lcm(order(2, prime), order(3, prime))
        periods.setdefault(witness, prime)
    period_list = sorted(periods)
    expected_periods = [4, 6, 10, 11, 12, 16, 18, 23, 28, 30, 35, 36, 40, 42, 43, 48, 52, 58, 60]
    if [x for x in period_list if x <= 60] != expected_periods:
        raise AssertionError("witness-period list moved")

    def h_of(d: int) -> int:
        return math.gcd((1 << d) - 1, 3**d - 1)

    unexplained = [
        d
        for d in range(1, 121)
        if h_of(d) > 1 and not any(d % period == 0 for period in period_list)
    ]
    if unexplained:
        raise AssertionError(f"unexplained d<=120: {unexplained}")

    h_one_count = sum(h_of(d) == 1 for d in range(1, 201))
    if h_one_count != 89:
        raise AssertionError(f"H_d=1 count to 200 is {h_one_count}, not 89")
    adjacent = [(j, digits[j], h_of(digits[j])) for j in range(8, 118)]
    adjacent_free = sum(h == 1 for _, _, h in adjacent)
    exceptional_digits = sorted({a for _, a, h in adjacent if h != 1})
    expected_exceptional = [4, 6, 8, 10, 11, 12, 16, 18, 20, 23, 55]
    if exceptional_digits != expected_exceptional:
        raise AssertionError(
            f"adjacent exceptional digits moved: {exceptional_digits}"
        )
    expected_free = 87 if args.control == "wrong_cp_count" else 88
    if adjacent_free != expected_free:
        raise AssertionError(
            f"adjacent CP-free count is {adjacent_free}, not {expected_free}"
        )
    if not all(
        abs(p[j - 1] * q[j] - p[j] * q[j - 1]) == 1
        and abs(p[j - 2] * q[j] - p[j] * q[j - 2]) == digits[j]
        for j in range(2, 120)
    ):
        raise AssertionError("determinant identities failed")

    # The page's stronger prose census is false.  Its advertised checker only
    # prints the sentence and never computes this inventory.  At the claimed
    # level j=24, r=15 is active and survives both G and W, but d=13263 has
    # H_d=1 exactly.
    counter_r, counter_j = 15, 24
    counter_d = abs(p[counter_r] * q[counter_j] - p[counter_j] * q[counter_r])
    counter_h = h_of(counter_d)
    if not (
        n_of(counter_r) >= 0
        and g(counter_r, counter_j)
        and w(counter_r, counter_j)
        and counter_d == 13263
        and counter_h == 1
    ):
        raise AssertionError(
            "G2 prose-census counterexample moved: "
            f"(r,j,d,H)=({counter_r},{counter_j},{counter_d},{counter_h})"
        )

    cover: list[tuple[int, int | None]] = []
    for j in range(8, 118):
        chosen_k = None
        for k in range(2, 10):
            d = abs(p[j - k] * q[j] - p[j] * q[j - k])
            if d <= 20000 and h_of(d) == 1:
                chosen_k = k
                break
        cover.append((j, chosen_k))
    if not all(k is not None for _, k in cover):
        raise AssertionError(f"nearby witness-free coverage failed: {cover}")
    max_cover_k = max(k for _, k in cover if k is not None)
    if max_cover_k != 5:
        raise AssertionError(f"maximum nearby witness-free k is {max_cover_k}")

    lo, hi = log2_3_interval()

    def cond3_fails(j: int) -> bool:
        exponent = q[j] - 3 * q[j - 1]
        if exponent < 0:
            return True
        rhs = 49**4 * q[j + 1] ** 4
        low = exponent * lo
        high = exponent * hi
        if low >= rhs.bit_length():
            return False
        if high < rhs.bit_length() - 1:
            return True
        return 3**exponent < rhs

    cond = [j for j in range(8, 118) if cond3_fails(j)]
    small = [j for j in range(8, 118) if digits[j] <= 2]
    if cond != small or len(cond) != 68:
        raise AssertionError("Cond_3/small-digit inventory moved")

    # Refute the claimed derivation of an exact position-only HR condition.
    # A huge old digit makes the incoming ladder arbitrarily large, while all
    # later digits are 1.  At a small-digit level HR can therefore hold even
    # with no recent large digit.  This does not claim to alter log_2(3); it
    # shows (C)/(D), which are sufficient lemmas, cannot imply the page's
    # line-398 "exactly" characterization.
    abstract = [1] * 101
    abstract[20] = 10**40
    ap_, aq = convergents(abstract)
    activation = ap_[20] - 3 * ap_[19] - 21
    abstract_hr = aq[100] > (1 << (100 - 19 + 1))
    recent_large = [i for i in range(33, 100) if abstract[i] >= 3]
    if args.control == "erase_position_counterexample":
        abstract_hr = False
    if activation < 0 or not abstract_hr or recent_large:
        raise AssertionError(
            "position-only counterexample failed: "
            f"activation={activation} HR={abstract_hr} recent={recent_large}"
        )

    print(
        "PASS secondary_F "
        f"T1_8={t1} next={next_value} WR_rows={wr_rows} "
        "beta_W=949_alive/950_dead beta_G=950,1100_alive"
    )
    print(
        "PASS secondary_G2 "
        f"periods_le60={expected_periods} adjacent_free={adjacent_free}/110 "
        f"H_one_to_200={h_one_count} exceptional={exceptional_digits} "
        f"nearby_cover_max_k={max_cover_k} "
        f"counterexample=(r={counter_r},j={counter_j},d={counter_d},H=1)"
    )
    print(
        "FINDING G2_prose_census_false "
        "page lines 373-378 and cp_witness_periods.py lines 155-158 say that "
        "at j=24 every W/G survivor has H_d!=1; exact survivor r=15 has "
        "d=13263 and gcd(2^d-1,3^d-1)=1.  The checker prints but does not "
        "compute the ten-level inventory"
    )
    print(
        "PASS secondary_S "
        f"cf_common={common} Cond3_small={len(cond)}/110 L0=17 first_n=13"
    )
    print(
        "FINDING position_exactness_unsupported "
        "abstract_CF has only old a_20=10^40, a_100=1, no large digit "
        "at indices 33..99, yet last-active G/HR holds at j=100; "
        "therefore the sufficient (C)/(D) chain cannot yield an exact "
        "position-only characterization as asserted at page lines 398-400"
    )


if __name__ == "__main__":
    main()
