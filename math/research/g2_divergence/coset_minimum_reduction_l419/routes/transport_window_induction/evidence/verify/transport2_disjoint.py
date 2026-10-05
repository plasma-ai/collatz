#!/usr/bin/env python3
"""Structurally independent exact checks for subject A / TRANSPORT2.

This verifier does not import any author module.  Its main census generates
the <2,3>-multiplier semigroup with a heap/dedup traversal, then visits offsets
in descending order.  The frozen checker instead uses nested powers of three
and two inside an ascending offset loop.  The beta inventory is joined by a
direct Cartesian congruence search rather than the author's residue dictionary.

All verdict-bearing arithmetic is Python integer arithmetic.  The optional
``--mutate-drop-negative-multiplier`` input deliberately deletes one of the
two signed multiplier sheets; the recorded candidate-count checks must then
fail, demonstrating that the census leg is not pass-by-construction.
"""

from __future__ import annotations

import argparse
import heapq
import sys
from bisect import bisect_left
from math import gcd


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
PAIRS = tuple((SPINE[i - 1], SPINE[i]) for i in range(2, len(SPINE)))
EXPECTED_DENOMINATOR_COUNTS = (
    58,
    1_304,
    5_880,
    32_128,
    92_328,
    191_268,
    1_257_096,
)
EXPECTED_BETA_COUNTS = (2, 0, 0, 0, 0, 0, 34)
PHASE_CERTIFICATES = (
    (3, 4),
    (11, 12),
    (1_686, 1_705),
    (1_001_113, 1_001_140),
    (9_365_962_583, 36_215_055_468),
    (1_507_584_097_278_761, 3_433_941_554_912_820),
    (1_146_192_361_748_037_144_726, 1_146_192_361_748_037_144_810),
)

FAILURES: list[str] = []


def check(label: str, condition: bool, detail: str = "") -> None:
    print(("PASS " if condition else "FAIL ") + label + (f" :: {detail}" if detail else ""))
    if not condition:
        FAILURES.append(label)


def signed_error(rung: tuple[int, int]) -> int:
    return (1 << rung[0]) - 3 ** rung[1]


def conductor(rung: tuple[int, int]) -> int:
    return abs(signed_error(rung))


def ceil_div(a: int, b: int) -> int:
    return -((-a) // b)


def smooth_23_below(limit: int) -> list[int]:
    """Generate every 3^i 2^j below limit by heap traversal, exactly once."""

    heap = [1]
    seen = {1}
    answer: list[int] = []
    while heap:
        value = heapq.heappop(heap)
        if value >= limit:
            break
        answer.append(value)
        for successor in (2 * value, 3 * value):
            if successor < limit and successor not in seen:
                seen.add(successor)
                heapq.heappush(heap, successor)
    return answer


def generic_transport_stress() -> tuple[int, int]:
    """Exhaust a small generic exponent box, clearing all modular inverses."""

    cells = 0
    parameter_sets = 0
    for ap in range(0, 11):
        for kp in range(0, 9):
            dp = abs((1 << ap) - 3**kp)
            if dp <= 1 or gcd(dp, 6) != 1:
                continue
            for a in range(ap + 1, 16):
                for k in range(kp + 1, 12):
                    e = (1 << a) - 3**k
                    d = abs(e)
                    if d <= 1 or gcd(d, 6) != 1 or gcd(d, dp) != 1:
                        continue
                    eprime = (1 << (a - ap)) - 3 ** (k - kp)
                    epsilon = 1 if e > 0 else -1
                    if gcd(eprime, dp) != 1:
                        FAILURES.append("generic redundancy")
                        continue
                    parameter_sets += 1
                    inv_dp = pow(dp, -1, d)
                    p3 = 1
                    beta = 0
                    while p3 < d:
                        for sigma in (1, -1):
                            u = p3
                            y = sigma * u * inv_dp % d
                            while u < d:
                                numerator = y * dp - sigma * u
                                if numerator % d:
                                    FAILURES.append("generic integrality")
                                    break
                                s = numerator // d
                                # This is the residue formula after clearing
                                # every inverse: D*s == -sigma*u (mod Dp),
                                # and D == epsilon*3^Kp*eprime (mod Dp).
                                residue_cleared = (
                                    epsilon * pow(3, kp, dp) * eprime * s
                                    + sigma * u
                                ) % dp
                                if not (
                                    1 <= s < dp
                                    and residue_cleared == 0
                                    and y * dp == d * s + sigma * u
                                ):
                                    FAILURES.append("generic transport clause")
                                    break
                                cells += 1
                                u <<= 1
                                y = (2 * y) % d
                        beta += 1
                        p3 *= 3
    return parameter_sets, cells


def denominator_census(drop_negative: bool) -> tuple[list[int], int, int, bool]:
    """Heap-generated, reverse-offset exhaustive census at the seven pairs."""

    maximum = max(conductor(current) for _, current in PAIRS)
    multipliers = smooth_23_below(maximum)
    deltas = (1,) if drop_negative else (-1, 1)
    per_pair: list[int] = []
    improvements = 0
    endpoint_binding = True
    for previous, current in PAIRS:
        dp, d = conductor(previous), conductor(current)
        inv_dp = pow(dp, -1, d)
        pair_count = 0
        T = d.bit_length() - 1
        for sigma in (-1, 1):
            best_at_offset: dict[int, int] = {}
            base_at_offset: dict[int, int] = {}
            # Reverse traversal is deliberate: unlike the author checker,
            # the endpoint that controls the minus sheet is encountered first.
            for t in range(T, -1, -1):
                u = 1 << t
                y = sigma * u * inv_dp % d
                base = (
                    ceil_div(d + u, dp)
                    if sigma == 1
                    else max(1, ceil_div(d - u, dp))
                )
                base_at_offset[t] = base
                best = base
                stop = bisect_left(multipliers, (d + u - 1) // u)
                for multiplier in reversed(multipliers[:stop]):
                    shifted = multiplier * u
                    if shifted >= d:
                        continue
                    for delta in deltas:
                        z = (delta * multiplier * dp) % d
                        shifted_sigma = sigma * delta
                        if z <= 1 or gcd(z, d) != 1 or shifted % z == 0:
                            continue
                        pair_count += 1
                        if (y * z - shifted_sigma * shifted) % d:
                            FAILURES.append("denominator section invariant")
                        bound = (
                            ceil_div(d + shifted, z)
                            if shifted_sigma == 1
                            else max(1, ceil_div(d - shifted, z))
                        )
                        if bound > y:
                            FAILURES.append("denominator lower-bound invariant")
                        if bound > best:
                            best = bound
                best_at_offset[t] = best
            baseline = min(base_at_offset.values())
            exhaustive = min(best_at_offset.values())
            improvements += exhaustive > baseline
            controlling = 0 if sigma == 1 else T
            endpoint_binding &= best_at_offset[controlling] == exhaustive
        per_pair.append(pair_count)
    return per_pair, sum(per_pair), improvements, endpoint_binding


def beta_cells(cap: int) -> list[int]:
    """Direct Cartesian join of both guarded exponent inventories."""

    counts: list[int] = []
    for index in range(1, len(SPINE) - 1):
        r, previous, current = SPINE[index - 1], SPINE[index], SPINE[index + 1]
        ap, kp = previous
        dpp, dp, d = conductor(r), conductor(previous), conductor(current)
        T = min(cap, d.bit_length() - 1, dp.bit_length() - 1)
        step = (1 << (current[0] - ap)) - 3 ** (current[1] - kp)
        epsilon = 1 if signed_error(current) > 0 else -1
        current_betas: list[int] = []
        power = 1
        beta = 0
        while power * (1 << T) < d:
            current_betas.append(beta)
            beta += 1
            power *= 3
        predecessor_representations: list[tuple[int, int, int, int]] = []
        p3 = 1
        beta_p = 0
        while p3 * (1 << T) < dp:
            shifted = p3
            phase = 0
            while shifted * (1 << T) < dp:
                for sigma_p in (-1, 1):
                    residue = sigma_p * shifted * pow(dpp, -1, dp) % dp
                    predecessor_representations.append((residue, sigma_p, beta_p, phase))
                phase += 1
                shifted <<= 1
            beta_p += 1
            p3 *= 3
        cells = 0
        for sigma in (-1, 1):
            for beta in current_betas:
                transported = (
                    -sigma
                    * epsilon
                    * pow(3, beta, dp)
                    * pow(pow(3, kp, dp), -1, dp)
                    * pow(step, -1, dp)
                ) % dp
                for residue, _sigma_p, _beta_p, _phase in predecessor_representations:
                    cells += residue == transported
        counts.append(cells)
    return counts


def prime_divisors(value: int) -> tuple[int, ...]:
    """Complete trial factorization of an order, returning distinct primes."""

    divisors: list[int] = []
    n = value
    p = 2
    while p * p <= n:
        if n % p == 0:
            divisors.append(p)
            while n % p == 0:
                n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        divisors.append(n)
    return tuple(divisors)


def direct_composite_phase_certificates() -> bool:
    """Certify orders directly modulo D, without local-prime decomposition."""

    ok = True
    for index, (phase, order) in enumerate(PHASE_CERTIFICATES, start=1):
        r, previous, current = SPINE[index - 1], SPINE[index], SPINE[index + 1]
        dp = conductor(previous)
        step = (1 << (current[0] - previous[0])) - 3 ** (
            current[1] - previous[1]
        )
        epsilon = 1 if signed_error(current) > 0 else -1
        transported = (
            -epsilon
            * pow(pow(3, previous[1], dp), -1, dp)
            * pow(step, -1, dp)
        ) % dp
        phase_base = pow(2, phase, dp) * pow(conductor(r), -1, dp) % dp
        minimal = pow(2, order, dp) == 1 and all(
            pow(2, order // q, dp) != 1 for q in prime_divisors(order)
        )
        ok &= (
            0 <= phase < order
            and minimal
            and transported in (phase_base, (-phase_base) % dp)
        )
    return ok


def closed_form_checks() -> bool:
    """Check only endpoint formulae/brackets; no window enumeration."""

    ok = True
    for previous, current in PAIRS:
        dp, d = conductor(previous), conductor(current)
        T = d.bit_length() - 1
        plus = ceil_div(d + 1, dp)
        minus = ceil_div(d - (1 << T), dp)
        ok &= (
            d & 1 == 1
            and 1 << T < d
            and d <= dp * plus <= d + dp
            and d - (1 << T) <= dp * minus < d - (1 << T) + dp
            and gcd(d, dp) == 1
            and dp * plus != d
            and dp * minus != d
        )
    return ok


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mutate-drop-negative-multiplier", action="store_true")
    args = parser.parse_args()

    parameter_sets, generic_cells = generic_transport_stress()
    check(
        "A1 generic strengthened transport clauses survive an independent exponent-box search",
        "generic transport clause" not in FAILURES
        and "generic integrality" not in FAILURES
        and "generic redundancy" not in FAILURES,
        f"{parameter_sets} parameter sets; {generic_cells} guarded cells",
    )

    counts, total, improvements, endpoint_binding = denominator_census(
        args.mutate_drop_negative_multiplier
    )
    check(
        "A2 heap-generated signed denominator counts",
        counts == list(EXPECTED_DENOMINATOR_COUNTS),
        f"counts={counts}; total={total}",
    )
    # The aggregate ceiling survives, but the page's additional endpoint
    # rider does not.  At the first plus cell Dp=5, D=13, T=3:
    # z=[3*Dp]_D=2 is guard-admissible at t=0 and gives the tight bound 8,
    # while the aggregate value 3 is attained only at the interior t=1.
    endpoint_counterexample = (
        conductor((5, 3)) == 5
        and conductor((8, 5)) == 13
        and (3 * 5) % 13 == 2
        and 3 < 13
        and pow(5, -1, 13) == 8
        and ceil_div(13 + 3, 2) == 8
        and ceil_div(13 + 2, 5) == 3
    )
    check(
        "A3 REFUTATION: aggregate rigidity survives but the claimed endpoint binder fails",
        improvements == 0 and not endpoint_binding and endpoint_counterexample,
        "pair (5,3)->(8,5), sigma=+1: optimized t=0 bound 8; "
        "aggregate bound 3 attained at interior t=1",
    )

    base_counts = beta_cells(32)
    check(
        "A4 direct-Cartesian cap-32 beta inventory",
        base_counts == list(EXPECTED_BETA_COUNTS),
        f"counts={base_counts}; total={sum(base_counts)}",
    )
    sweep = {cap: beta_cells(cap) for cap in (8, 12, 16, 20, 24, 28, 31, 32, 33, 36, 40)}
    expected_totals = (74, 66, 56, 52, 46, 42, 38, 36, 34, 32, 26)
    check(
        "A5 cap sweep and beta-zero obstruction",
        tuple(sum(sweep[c]) for c in sweep) == expected_totals,
        f"totals={tuple(sum(sweep[c]) for c in sweep)}",
    )

    check(
        "A6 direct-composite order/phase certificates",
        direct_composite_phase_certificates(),
        "orders stripped modulo each composite conductor, not prime-by-prime",
    )
    check(
        "A7 symbolic endpoint closed forms and no exact identity",
        closed_form_checks(),
        "no brute-force window-minimum routine used",
    )

    print(f"CHECKS=7 FAILURES={len(FAILURES)}")
    if FAILURES:
        print("TRANSPORT2_FAIL: " + "; ".join(FAILURES))
        return 1
    print("TRANSPORT2_DISJOINT_PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
