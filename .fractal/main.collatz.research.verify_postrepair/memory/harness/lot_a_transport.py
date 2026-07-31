#!/usr/bin/env python3
"""Independent exact audit of the frozen TRANSPORT package.

This leg does not call any author script and does not transport data recursively.
It constructs each modular section independently from the defining congruence,
exhausts every guard-admissible signed 2/3 multiplier at each recorded
conductor, and verifies the phase certificates with deterministic Miller--Rabin
primality plus global-order cofactor tests.  It also reads the frozen source
through ``git show`` to check the package's reproducibility claim.

Exit zero means that the surviving arithmetic agreed *and* the reported source
coverage mismatch was reproduced.  Any changed conductor, residue, phase,
claimed loop bound, or missing mismatch makes the leg fail.
"""

from __future__ import annotations

import subprocess
import sys
from math import gcd


PIN = "cfc37e3c8924eb6e78bffca9d633a8fa09be3c10"
ROUTE = (
    "math/g2_divergence/L419_coset_minimum_reduction/routes/"
    "transport_window_induction"
)
SPINE = (
    (3, 2),
    (5, 3),
    (8, 5),
    (19, 12),
    (27, 17),
    (46, 29),
    (65, 41),
    (84, 53),
    (149, 94),
)

# previous, current, factorization of D_previous, phase, exact order,
# prime divisors of that order
CERTS = (
    ((5, 3), (8, 5), (5,), 3, 4, (2,)),
    ((8, 5), (19, 12), (13,), 11, 12, (2, 3)),
    ((19, 12), (27, 17), (23, 311), 1686, 1705, (5, 11, 31)),
    (
        (27, 17),
        (46, 29),
        (5, 71, 14303),
        1001113,
        1001140,
        (2, 5, 7, 7151),
    ),
    (
        (46, 29),
        (65, 41),
        (39409, 44110909),
        9365962583,
        36215055468,
        (2, 3, 821, 1225303),
    ),
    (
        (65, 41),
        (84, 53),
        (19, 29, 17021, 44835377399),
        1507584097278761,
        3433941554912820,
        (2, 3, 5, 7, 23, 37, 953, 68581),
    ),
    (
        (84, 53),
        (149, 94),
        (11, 467, 11979433, 657030219467),
        1146192361748037144726,
        1146192361748037144810,
        (2, 3, 5, 137, 233, 379, 439, 2397920509),
    ),
)


def error(rung: tuple[int, int]) -> int:
    return (1 << rung[0]) - 3 ** rung[1]


def conductor(rung: tuple[int, int]) -> int:
    return abs(error(rung))


def ceil_div(a: int, b: int) -> int:
    return -((-a) // b)


def inverse(a: int, modulus: int) -> int:
    """Extended-Euclidean inverse, deliberately not Python's pow inverse."""

    old_r, r = a, modulus
    old_s, s = 1, 0
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
    if old_r != 1:
        raise ArithmeticError(f"{a} is not a unit modulo {modulus}")
    return old_s % modulus


def is_prime(n: int) -> bool:
    """Deterministic Miller--Rabin for the (<2^64) certificate factors."""

    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def frozen(path: str) -> str:
    result = subprocess.run(
        ["git", "show", f"{PIN}:{path}"],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    return result.stdout


def direct_transport() -> int:
    cells = 0
    for previous, current in zip(SPINE[1:-1], SPINE[2:]):
        ap, kp = previous
        a, k = current
        dp, d = conductor(previous), conductor(current)
        eps = 1 if error(current) > 0 else -1
        eprime = (1 << (a - ap)) - 3 ** (k - kp)
        inv_dp = inverse(dp, d)
        inv_eprime = inverse(eprime % dp, dp)
        beta = 0
        p3 = 1
        while p3 < d:
            for sigma in (1, -1):
                t, u = 0, p3
                while u < d:
                    # Independent construction at this conductor; no prior
                    # section state and no rung-to-rung recurrence is used.
                    y = sigma * u * inv_dp % d
                    numerator = y * dp - sigma * u
                    if numerator % d:
                        raise AssertionError(("nonintegral carry", previous, current, sigma, beta, t))
                    carry = numerator // d
                    residue = (
                        -sigma
                        * eps
                        * pow(3, beta - kp, dp)
                        * inv_eprime
                        * pow(2, t, dp)
                    ) % dp
                    if not (1 <= carry < dp and carry == residue):
                        raise AssertionError(
                            ("transport mismatch", previous, current, sigma, beta, t, y, carry, residue)
                        )
                    if y * dp != carry * d + sigma * u:
                        raise AssertionError("exact drift identity failed")
                    cells += 1
                    t += 1
                    u <<= 1
            beta += 1
            p3 *= 3
    if cells != 20544:
        raise AssertionError(f"unexpected guarded-cell inventory {cells}")
    return cells


def denominator_exhaustion() -> tuple[int, int]:
    """Exhaust all signed guard-admissible multipliers, not a search box."""

    aggregate_improvements = 0
    candidate_bounds = 0
    for previous, current in zip(SPINE[1:-1], SPINE[2:]):
        dp, d = conductor(previous), conductor(current)
        inv_dp = inverse(dp, d)
        T = d.bit_length() - 1
        for sigma in (1, -1):
            old_window, new_window = d, d
            for t in range(T + 1):
                u = 1 << t
                y = sigma * u * inv_dp % d
                base = (
                    ceil_div(d + u, dp)
                    if sigma == 1
                    else max(1, ceil_div(d - u, dp))
                )
                best = base
                p3 = 1
                while p3 * u < d:
                    p23 = p3
                    while p23 * u < d:
                        shifted_u = p23 * u
                        for multiplier_sign in (1, -1):
                            z = multiplier_sign * p23 * dp % d
                            shifted_sign = sigma * multiplier_sign
                            if z <= 1 or gcd(z, d) != 1 or shifted_u % z == 0:
                                continue
                            candidate_bounds += 1
                            if (y * z - shifted_sign * shifted_u) % d:
                                raise AssertionError("shifted denominator changed the represented member")
                            bound = (
                                ceil_div(d + shifted_u, z)
                                if shifted_sign == 1
                                else max(1, ceil_div(d - shifted_u, z))
                            )
                            if bound > y:
                                raise AssertionError("purported lower bound exceeds represented member")
                            best = max(best, bound)
                        p23 <<= 1
                    p3 *= 3
                old_window = min(old_window, base)
                new_window = min(new_window, best)
            aggregate_improvements += new_window > old_window
    if aggregate_improvements:
        raise AssertionError(f"unexpected recorded-cell improvement count {aggregate_improvements}")
    return candidate_bounds, aggregate_improvements


def phase_certificates() -> int:
    for previous, current, factors, phase, order, order_primes in CERTS:
        d = conductor(previous)
        product = 1
        for p in factors:
            if not is_prime(p):
                raise AssertionError(f"nonprime conductor factor {p}")
            product *= p
        if product != d:
            raise AssertionError(("factorization mismatch", previous, product, d))
        for q in order_primes:
            if not is_prime(q) or order % q:
                raise AssertionError(("bad order factor", order, q))
        if pow(2, order, d) != 1:
            raise AssertionError(("order is not an exponent", d, order))
        if any(pow(2, order // q, d) == 1 for q in order_primes):
            raise AssertionError(("order not minimal", d, order))
        position = SPINE.index(previous)
        r = SPINE[position - 1]
        da = current[0] - previous[0]
        dk = current[1] - previous[1]
        eprime = (1 << da) - 3 ** dk
        eps = 1 if error(current) > 0 else -1
        transported = (
            -eps * pow(3, -previous[1], d) * inverse(eprime % d, d)
        ) % d
        phase_base = pow(2, phase, d) * inverse(conductor(r), d) % d
        if transported not in (phase_base, (-phase_base) % d):
            raise AssertionError(("phase mismatch", previous, current, phase))
    return len(CERTS)


def source_finding() -> None:
    page = frozen(f"{ROUTE}/_index.md")
    source = frozen(f"{ROUTE}/evidence/loss_law.py")
    normalized = " ".join(page.split())
    if "searched box i <= 40, j <= 4000" not in normalized:
        raise AssertionError("frozen page no longer carries the audited search-box claim")
    if "for i in range(0, 31):" not in source:
        raise AssertionError("actual i-loop was not reproduced")
    if "for j in range(0, Tk + 1):" not in source:
        raise AssertionError("actual j-loop was not reproduced")
    if 'denominator rigidity against the whole coset-representing family' not in source:
        raise AssertionError("whole-family reproducibility claim was not reproduced")
    if "old.bit_length() / d.bit_length()" not in source or "worst >= 0.7" not in source:
        raise AssertionError("float-based exponent check was not reproduced")

    # Exact countercheck to the unqualified exponent sentence.  Equality
    # log_D(floor) = 1-log_D(Dp) would force floor*Dp=D.
    dp, d, T = 13, 7153, 12
    floor = ceil_div(d - (1 << T), dp)
    if floor != 236 or floor * dp == d:
        raise AssertionError(("exponent witness changed", floor, floor * dp, d))


def main() -> int:
    cells = direct_transport()
    candidate_bounds, improvements = denominator_exhaustion()
    certs = phase_certificates()
    source_finding()
    print(f"PASS direct guarded transport cells={cells}")
    print(
        "PASS exhaustive signed guard-admissible denominator family "
        f"candidate_bounds={candidate_bounds} aggregate_improvements={improvements}"
    )
    print(f"PASS independent Miller-Rabin/global-order phase certificates={certs}")
    print(
        "EXPECTED FINDING reproduced: page says i<=40,j<=4000 and whole family; "
        "checker executes i=0..30,j=0..T_k (T_k<=142)"
    )
    print(
        "EXPECTED FINDING reproduced: exponent witness D=7153,Dp=13,T=12,"
        "floor=236 has floor*Dp=3068 != D"
    )
    print("LOT_A_RESULT=refuted-as-stated")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (AssertionError, ArithmeticError, subprocess.SubprocessError) as exc:
        print(f"FAIL {exc}")
        raise SystemExit(1)
