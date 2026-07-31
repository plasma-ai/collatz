#!/usr/bin/env python3
"""Structurally disjoint exact audit of frozen Lot C (STEPCL).

The frozen programs follow the recorded Stern--Brocot spine, find quotient
orders by advancing powers of 3 until they enter <2>, and certify primes by
trial division.  This program instead:

* generates generic unimodular fans directly from determinant-one matrices;
* obtains quotient orders as the cardinality ratio |<2,3>|/|<2|;
* validates the complete saved PRUNE census by exhaustive residue classes;
* certifies its phase factors with deterministic Miller--Rabin and global
  order-cofactor witnesses.

All arithmetic is exact Python integer/residue arithmetic; no floating point
or third-party package is used.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
import sys
from collections import deque
from functools import lru_cache, reduce

PIN = "cfc37e3c8924eb6e78bffca9d633a8fa09be3c10"
BASE = (
    "math/g2_divergence/L568_coset_minimum_reduction/"
    "leads/ladder_step_closure"
)
PAGE = f"{BASE}/_index.md"
PRUNE_JSON = f"{BASE}/evidence/prune_census.json"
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
PHASE_CERTIFICATES = (
    ((5, 3), (8, 5), (5,), 3, 4),
    ((8, 5), (19, 12), (13,), 11, 12),
    ((19, 12), (27, 17), (23, 311), 1_686, 1_705),
    ((27, 17), (46, 29), (5, 71, 14_303), 1_001_113, 1_001_140),
    (
        (46, 29),
        (65, 41),
        (39_409, 44_110_909),
        9_365_962_583,
        36_215_055_468,
    ),
    (
        (65, 41),
        (84, 53),
        (19, 29, 17_021, 44_835_377_399),
        1_507_584_097_278_761,
        3_433_941_554_912_820,
    ),
    (
        (84, 53),
        (149, 94),
        (11, 467, 11_979_433, 657_030_219_467),
        1_146_192_361_748_037_144_726,
        1_146_192_361_748_037_144_810,
    ),
)


def git_text(revision: str, path: str) -> str:
    return subprocess.run(
        ["git", "show", f"{revision}:{path}"],
        check=True,
        text=True,
        stdout=subprocess.PIPE,
    ).stdout


def fail(message: str) -> None:
    raise AssertionError(message)


def E(w: tuple[int, int]) -> int:
    return (1 << w[0]) - pow(3, w[1])


def det(x: tuple[int, int], y: tuple[int, int]) -> int:
    return x[0] * y[1] - x[1] * y[0]


def closure(generators: tuple[int, ...], modulus: int) -> set[int]:
    """Generate a finite multiplicative subgroup by breadth-first closure."""
    seen = {1}
    queue = deque([1])
    while queue:
        value = queue.popleft()
        for generator in generators:
            nxt = value * generator % modulus
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return seen


@lru_cache(maxsize=None)
def quotient_order(modulus: int) -> tuple[int, set[int], set[int]]:
    h = closure((2,), modulus)
    both = closure((2, 3), modulus)
    if len(both) % len(h):
        fail(f"subgroup index nonintegral modulo {modulus}")
    return len(both) // len(h), h, both


def check_step_and_fans(page: str) -> None:
    expected_steps = (1, -1, -139, 13, -7153, -7153, -7153)
    actual_steps = []
    for previous, current in zip(SPINE, SPINE[1:]):
        a = current[0] - previous[0]
        c = current[1] - previous[1]
        step = (1 << a) - pow(3, c)
        actual_steps.append(step)
        lhs = E(current)
        rhs = (1 << a) * E(previous) + pow(3, previous[1]) * step
        if lhs != rhs:
            fail(f"conductor step identity failed at {previous}->{current}")
        if abs(E(previous)) > 1:
            if math.gcd(abs(E(previous)), abs(E(current))) != 1:
                fail("consecutive conductor gcd rider failed")
            if math.gcd(abs(step), abs(E(previous))) != 1:
                fail("step/predecessor gcd rider failed")
    if tuple(actual_steps[:7]) != expected_steps:
        fail(f"recorded step-error sequence drifted: {actual_steps}")

    generated = straight = turn = 0
    # Generate determinant-one pairs directly rather than following the
    # author's continued-fraction path.  Every u below is built from one of
    # the two fan normal forms and then checked against direct E arithmetic.
    for A in range(2, 31):
        for K in range(1, 20):
            v = (A, K)
            D = abs(E(v))
            if D <= 1 or D > 5000 or math.gcd(D, 6) != 1:
                continue
            for R in range(1, 31):
                for S in range(1, 20):
                    r = (R, S)
                    if abs(det(v, r)) != 1 or math.gcd(E(r), D) != 1:
                        continue
                    for n in range(-3, 7):
                        candidates = (
                            ("straight", (R + n * A, S + n * K)),
                            ("turn", (n * A - R, n * K - S)),
                        )
                        for mode, u in candidates:
                            if min(u) <= 0:
                                continue
                            direct = E(u) * pow(E(r), -1, D) % D
                            if mode == "straight":
                                predicted = pow(2, n * A, D)
                                straight += 1
                            else:
                                predicted = (
                                    -pow(2, u[0], D) * pow(3, -S, D)
                                ) % D
                                turn += 1
                            if direct != predicted:
                                fail(
                                    f"fan closed form failed: {mode}, "
                                    f"v={v}, r={r}, u={u}"
                                )
                            q, h, both = quotient_order(D)
                            if direct not in both and (-direct) % D not in both:
                                fail("BETA-CL failed on a generated fan")
                            # At turns, test the q<=2 criterion directly.
                            if mode == "turn":
                                closure_direct = direct in h or (-direct) % D in h
                                closure_criterion = q == 1 or (
                                    q == 2 and 3 % D in {(-x) % D for x in h}
                                )
                                if closure_direct != closure_criterion:
                                    fail("turn quotient criterion failed")
                            generated += 1
    if straight == 0 or turn == 0 or generated < 100:
        fail("generic fan generator did not cover both modes")

    if not re.search(
        r"The corpus\s+records no continuation past \(149,94\), so "
        r'"next" is an inference; C1 and\s+C2 do not depend on it\.',
        page,
    ):
        fail("C3 inference-denial fence is absent from the frozen page")
    print(
        f"PASS step identity/gcd riders on 8 rungs and determinant-generated "
        f"fan laws on {generated} cells ({straight} straight, {turn} turn)"
    )


C1_CASES = (
    ((317, 200), ((2593, 8), (6791, 5))),
    ((3647, 2301), ((601, 3),)),
    ((6809, 4296), ((961, 6),)),
    ((13133, 8286), ((8719, 6),)),
    ((22619, 14271), ((43, 3), (5953, 3))),
    ((25781, 16266), ((5167, 6),)),
    ((125743, 79335), ((42937, 3),)),
)


def check_signed_closure_refutation() -> None:
    certified = 0
    for (A, K), divisors in C1_CASES:
        for modulus, expected_q in divisors:
            if (pow(2, A, modulus) - pow(3, K, modulus)) % modulus:
                fail(f"{modulus} does not divide D({A},{K})")
            q, _, _ = quotient_order(modulus)
            if q != expected_q or q <= 2:
                fail(
                    f"quotient order mismatch at D({A},{K}), m={modulus}: "
                    f"{q} != {expected_q}"
                )
            certified += 1

    r, v, u = (233, 147), (317, 200), (84, 53)
    if not (
        abs(det(v, r)) == abs(det(v, u)) == 1
        and det(v, r) == -det(v, u)
        and (u[0] + r[0], u[1] + r[1]) == v
    ):
        fail("C2 triple is not the claimed fan turn")
    for modulus, expected_x in ((2593, 886), (6791, 2979)):
        er = (pow(2, r[0], modulus) - pow(3, r[1], modulus)) % modulus
        eu = (pow(2, u[0], modulus) - pow(3, u[1], modulus)) % modulus
        x = eu * pow(er, -1, modulus) % modulus
        q, h, _ = quotient_order(modulus)
        if x != expected_x or x in h or (-x) % modulus in h or q <= 2:
            fail(f"C2 signed-closure witness failed modulo {modulus}")
    print(
        f"PASS seven C1 conductors via {certified} subgroup-index certificates; "
        "C2 twist is outside both signs modulo 2593 and 6791"
    )


def check_transport_shift() -> None:
    checked = 0
    # Again use determinant-generated fans, not the recorded spine.
    for A in range(3, 24):
        for K in range(1, 16):
            v = (A, K)
            D = abs(E(v))
            if D <= 1 or math.gcd(D, 6) != 1:
                continue
            for R in range(1, 24):
                for S in range(1, 16):
                    r = (R, S)
                    if abs(det(v, r)) != 1 or math.gcd(E(r), D) != 1:
                        continue
                    eta = 1 if E(r) > 0 else -1
                    Dpp = abs(E(r))
                    for mode, n, u in (
                        ("straight", 1, (R + A, S + K)),
                        ("turn", 1, (A - R, K - S)),
                        ("turn", 2, (2 * A - R, 2 * K - S)),
                    ):
                        if min(u) <= 0 or abs(det(v, u)) != 1:
                            continue
                        current = (A + u[0], K + u[1])
                        eps = 1 if E(current) > 0 else -1
                        eprime = E(u)
                        if math.gcd(eprime, D) != 1:
                            continue
                        # For the straight tuple u=r+v, n=1.  For a turn,
                        # u+r=n v by construction.
                        for sigma in (1, -1):
                            for beta in range(4):
                                direct = (
                                    -sigma
                                    * eps
                                    * pow(3, beta - K, D)
                                    * pow(eprime, -1, D)
                                ) % D
                                if mode == "turn":
                                    predicted = (
                                        sigma
                                        * eps
                                        * eta
                                        * pow(3, beta + S, D)
                                        * pow(2, -(A + u[0]), D)
                                        * pow(Dpp, -1, D)
                                    ) % D
                                else:
                                    predicted = (
                                        -sigma
                                        * eps
                                        * eta
                                        * pow(3, beta, D)
                                        * pow(2, -(1 + n) * A, D)
                                        * pow(Dpp, -1, D)
                                    ) % D
                                if direct != predicted:
                                    fail(
                                        f"transport shift failed: {mode}, "
                                        f"v={v},r={r},u={u}"
                                    )
                                checked += 1
    if checked < 100:
        fail("too few generic transport cells")
    print(
        f"PASS closed-form sign/beta/phase transport on {checked} "
        "determinant-generated cells"
    )


MR_BASES_64 = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime_64(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in MR_BASES_64:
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


def lcm(values: list[int]) -> int:
    result = 1
    for value in values:
        result = math.lcm(result, value)
    return result


def check_phase_certificates() -> None:
    if len(PHASE_CERTIFICATES) != 7:
        fail("phase certificate count is not seven")
    for previous, current, factors, phase, expected_order in PHASE_CERTIFICATES:
        D = abs(E(previous))
        if reduce(lambda a, b: a * b, factors, 1) != D:
            fail(f"incomplete conductor factorization for {D}")
        if len(set(factors)) != len(factors):
            fail(f"repeated conductor factor not handled for {D}")
        for prime in factors:
            if not is_prime_64(prime):
                fail(f"conductor factor {prime} is composite")

        local_orders: list[int] = []
        for p in factors:
            order = p - 1
            p_minus_1_factors = factor_trial(p - 1)
            if reduce(
                lambda a, item: a * pow(item[0], item[1]),
                p_minus_1_factors.items(),
                1,
            ) != p - 1:
                fail(f"independent p-1 factorization failed at p={p}")
            for q in p_minus_1_factors:
                while order % q == 0 and pow(2, order // q, p) == 1:
                    order //= q
            if pow(2, order, p) != 1:
                fail(f"invalid local order at p={p}")
            for q in factor_trial(order):
                if pow(2, order // q, p) == 1:
                    fail(f"local order at p={p} reducible by q={q}")
            local_orders.append(order)

        order = lcm(local_orders)
        if order != expected_order:
            fail(f"independent order {order} != recorded {expected_order} at D={D}")
        if lcm(local_orders) != order:
            fail(f"global order is not lcm of local orders at D={D}")
        if pow(2, order, D) != 1:
            fail(f"global order does not annihilate 2 at D={D}")
        for q in factor_trial(order):
            if pow(2, order // q, D) == 1:
                fail(f"global order at D={D} reducible by q={q}")

        if not 0 <= phase < order:
            fail(f"phase outside canonical interval at D={D}")
        position = SPINE.index(previous)
        if position == 0 or SPINE[position + 1] != current:
            fail("phase certificate is not on a consecutive recorded step")
        previous_previous = SPINE[position - 1]
        delta = (current[0] - previous[0], current[1] - previous[1])
        step_error = E(delta)
        epsilon = 1 if E(current) > 0 else -1
        transported = (
            -epsilon
            * pow(3, -previous[1], D)
            * pow(step_error, -1, D)
        ) % D
        phase_base = (
            pow(2, phase, D)
            * pow(abs(E(previous_previous)), -1, D)
        ) % D
        if transported not in (phase_base, (-phase_base) % D):
            fail(f"canonical phase does not realize transported base at D={D}")
    print(
        "PASS seven conductor/prime/global-order/canonical-phase certificates "
        "via deterministic Miller-Rabin and cofactor tests"
    )


def explicit_lane(qs: list[tuple[int, int | None]], sign: int):
    modulus = lcm([q for q, _ in qs]) if qs else 1
    allowed = []
    for b in range(modulus):
        if all(
            (b % q == 0 if sign == 1 else b0 is not None and b % q == b0 % q)
            for q, b0 in qs
        ):
            allowed.append(b)
    if not allowed:
        return None
    if len(allowed) != 1:
        fail(f"lane is not one residue class: {allowed} mod {modulus}")
    return [allowed[0], modulus]


def check_prune_census(reports: list[dict]) -> None:
    if len(reports) != 38:
        fail(f"PRUNE report count is {len(reports)}, not 38")
    unique_moduli = set()
    for report in reports:
        match = re.fullmatch(
            r"\((\d+), (\d+)\)->\((\d+), (\d+)\)", report["pair"]
        )
        if not match:
            fail(f"malformed pair label {report['pair']!r}")
        A, K = int(match[1]), int(match[2])
        qs: list[tuple[int, int | None]] = []
        for divisor in report["divisors"]:
            m = divisor["m"]
            unique_moduli.add(m)
            if (pow(2, A, m) - pow(3, K, m)) % m:
                fail(f"reported PRUNE divisor {m} misses D({A},{K})")
            q, h, both = quotient_order(m)
            if q != divisor["q"] or len(h) != divisor["coset_size"]:
                fail(f"PRUNE quotient data mismatch modulo {m}")
            b0 = None
            minus_h = {(-x) % m for x in h}
            for b in range(q):
                coset = {pow(3, b, m) * x % m for x in h}
                if coset == minus_h:
                    b0 = b
                    break
            if b0 != divisor["b0_minus"]:
                fail(f"PRUNE minus class mismatch modulo {m}")
            qs.append((q, b0))
        if explicit_lane(qs, 1) != report["lane_plus"]:
            fail(f"plus-lane mismatch at {report['pair']}")
        if explicit_lane(qs, -1) != report["lane_minus"]:
            fail(f"minus-lane mismatch at {report['pair']}")

    empty_minus = sum(r["lane_minus"] is None for r in reports)
    pinned_plus = sum(r["lane_plus"] not in (None, [0, 1]) for r in reports)
    if (empty_minus, pinned_plus) != (21, 14):
        fail(
            f"PRUNE headline mismatch: empty={empty_minus}, "
            f"pinned={pinned_plus}"
        )
    print(
        f"PASS saved PRUNE census by exhaustive residue lanes: 38 pairs, "
        f"{len(unique_moduli)} unique divisors, 21 empty swap lanes, "
        "14 nontrivially pinned plus lanes"
    )


def factor_trial(n: int) -> dict[int, int]:
    factors: dict[int, int] = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors


def phi(n: int) -> int:
    result = n
    for p in factor_trial(n):
        result = result // p * (p - 1)
    return result


def check_stride_collapse() -> None:
    fired = 0
    for A in range(1, 21):
        for K in range(1, 14):
            D = abs((1 << A) - pow(3, K))
            if D <= 1 or math.gcd(D, 6) != 1:
                continue
            ph = phi(D)
            if math.gcd(K, ph) != 1:
                continue
            h = closure((2,), D)
            if 3 % D not in h:
                fail(f"premised stride collapse failed at {(A,K,D)}")
            order = len(h)
            s = next(exponent for exponent in range(order) if pow(2, exponent, D) == 3 % D)
            if s != (A * pow(K, -1, order)) % order:
                fail("forced stride formula failed")
            fired += 1
    if fired == 0:
        fail("stride premise had no checked instance")
    # Explicit failing input for deleting the premise.
    D = 7
    if pow(3, 2, D) != pow(2, 1, D) or 3 in closure((2,), D):
        fail("unpremised (1,2,7) control was not a counterexample")
    print(
        f"PASS premised stride collapse on {fired} bounded conductors; "
        "(A,K,D)=(1,2,7) rejects deletion of gcd(K,phi(D))=1"
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pin", default=PIN)
    args = parser.parse_args()
    page = git_text(args.pin, PAGE)
    prune_data = json.loads(git_text(args.pin, PRUNE_JSON))

    check_step_and_fans(page)
    check_signed_closure_refutation()
    check_transport_shift()
    check_phase_certificates()
    check_prune_census(prune_data)
    check_stride_collapse()
    print("LOT_C_RESULT=refutation-failed")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (AssertionError, subprocess.CalledProcessError, ValueError) as error:
        print(f"FAIL: {error}")
        sys.exit(1)
