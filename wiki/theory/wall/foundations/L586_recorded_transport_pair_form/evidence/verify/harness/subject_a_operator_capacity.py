#!/usr/bin/env python3
"""Subject A: exact cut, flux, periodic-projection, shift, and CRT checks.

The page describes symmetric windows, random interface words, and a
period-eight projection exhaustion but commits no implementation.  This leg
uses an asymmetric cut sweep, algebraic permutation certificates, and direct
residue counting through period 12.  It shares neither code nor a matrix
enumeration primitive with the described route.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from typing import Callable

from common import CheckFailure, require, step


def positive(n: int) -> int:
    return int(n > 0)


def cut_leg(left: int, right: int) -> int:
    maps: dict[str, Callable[[int], int]] = {
        "V_plus": lambda n: step(n, 1),
        "V_minus": lambda n: step(n, -1),
        "s2": lambda n: 2 * n,
        "s3": lambda n: 3 * n,
        "3n_minus_1": lambda n: 3 * n - 1,
    }
    checks = 0
    for name, f in maps.items():
        for n in range(left, right + 1):
            require(
                positive(f(n)) == positive(n),
                f"cut preservation failed for {name} at n={n}",
            )
            checks += 1

    # [P,u] delta_n has coefficient 1_{n+1>0} - 1_{n>0} at delta_{n+1}.
    support = [
        n
        for n in range(left, right + 1)
        if positive(n + 1) - positive(n) != 0
    ]
    require(support == [0], f"translation commutator support {support}")
    require(
        positive(1) - positive(0) == 1,
        "translation commutator is not E_{1,0}",
    )

    # Planted mutation: treating bare translation as cut-preserving.
    mutation_survivors = [
        n
        for n in range(left, right + 1)
        if positive(n + 1) != positive(n)
    ]
    require(mutation_survivors == [0], "cut mutation was not detected")
    return checks


@dataclass(frozen=True)
class Permutation:
    name: str
    f: Callable[[int], int]
    inv: Callable[[int], int]
    displacement: int


def shift_perm(k: int) -> Permutation:
    return Permutation(
        f"u^{k}",
        lambda n, k=k: n + k,
        lambda n, k=k: n - k,
        abs(k),
    )


def transposition(a: int, b: int) -> Permutation:
    def w(n: int) -> int:
        if n == a:
            return b
        if n == b:
            return a
        return n

    return Permutation(f"swap({a},{b})", w, w, abs(a - b))


def equal_class_swap(r1: int, r2: int, modulus: int) -> Permutation:
    require(0 <= r1 < modulus and 0 <= r2 < modulus and r1 != r2, "bad residues")

    def w(n: int) -> int:
        residue = n % modulus
        if residue == r1:
            return n + (r2 - r1)
        if residue == r2:
            return n + (r1 - r2)
        return n

    return Permutation(
        f"swap({r1}({modulus}),{r2}({modulus}))",
        w,
        w,
        abs(r2 - r1),
    )


def finite_rotation(points: tuple[int, ...]) -> Permutation:
    require(len(set(points)) == len(points) and len(points) >= 2, "bad rotation")
    forward = {points[i]: points[(i + 1) % len(points)] for i in range(len(points))}
    inverse = {v: k for k, v in forward.items()}

    def f(n: int) -> int:
        return forward.get(n, n)

    def inv(n: int) -> int:
        return inverse.get(n, n)

    d = max(abs(f(n) - n) for n in points)
    return Permutation(f"rotate{points}", f, inv, d)


def compose(p: Permutation, q: Permutation) -> Permutation:
    """Return p after q."""
    return Permutation(
        f"{p.name} o {q.name}",
        lambda n: p.f(q.f(n)),
        lambda n: q.inv(p.inv(n)),
        p.displacement + q.displacement,
    )


def flux_index(p: Permutation) -> tuple[int, int, int]:
    d = p.displacement
    kernel = sum(1 for n in range(1, d + 1) if p.f(n) <= 0)
    cokernel = sum(1 for m in range(1, d + 1) if p.inv(m) <= 0)
    return kernel - cokernel, kernel, cokernel


def direct_partial_map_index(p: Permutation) -> tuple[int, int, int]:
    """Independent finite-rank count from the image of the positive domain."""
    d = p.displacement
    domain_cap = 2 * d + 2
    kernel_points = [n for n in range(1, d + 1) if p.f(n) <= 0]
    positive_images = {
        p.f(n)
        for n in range(1, domain_cap + 1)
        if p.f(n) > 0
    }
    missing_targets = [m for m in range(1, d + 1) if m not in positive_images]
    # For m>d the inverse is positive by |w^{-1}(m)-m|<=d, so the count is
    # certified complete rather than an empirical window stabilization.
    return (
        len(kernel_points) - len(missing_targets),
        len(kernel_points),
        len(missing_targets),
    )


def flux_leg() -> int:
    families: list[Permutation] = []
    families.extend(shift_perm(k) for k in range(-7, 8))
    families.extend(
        [
            transposition(-5, 3),
            transposition(0, 1),
            transposition(2, 17),
            equal_class_swap(0, 1, 4),
            equal_class_swap(1, 3, 8),
            finite_rotation((-2, 1, 4)),
            finite_rotation((-7, -1, 2, 9)),
        ]
    )
    families.extend(
        [
            compose(shift_perm(3), transposition(-5, 3)),
            compose(equal_class_swap(0, 1, 4), shift_perm(-2)),
            compose(shift_perm(-4), finite_rotation((-2, 1, 4))),
        ]
    )

    indices: dict[str, int] = {}
    for p in families:
        # First certify bijection and the displacement claim on an explicit,
        # asymmetric diagnostic range.
        for n in range(-211, 359):
            require(p.inv(p.f(n)) == n, f"{p.name}: inverse failure at {n}")
            require(
                abs(p.f(n) - n) <= p.displacement,
                f"{p.name}: displacement certificate failed at {n}",
            )
        formula = flux_index(p)
        direct = direct_partial_map_index(p)
        require(formula == direct, f"{p.name}: flux/direct mismatch {formula} {direct}")
        indices[p.name] = formula[0]

    for k in range(-7, 8):
        require(indices[f"u^{k}"] == -k, f"shift index sign failed at k={k}")
    for name in (
        "swap(-5,3)",
        "swap(0,1)",
        "swap(2,17)",
        "swap(0(4),1(4))",
        "swap(1(8),3(8))",
    ):
        require(indices[name] == 0, f"involution {name} has nonzero index")

    p = shift_perm(1)
    idx, ker, coker = flux_index(p)
    require((idx, ker, coker) == (-1, 0, 1), "u calibration failed")
    # Planted mutation: add the cokernel instead of subtracting it.
    require(ker + coker != idx, "flipped net-flux mutation survived")
    print("SUBJECT_A_FLUX_INDICES " + repr(indices))
    return len(families)


def unequal_class_transposition_leg(parameter_bound: int) -> int:
    """Check tau_{1(4),2(6)} by its integer parameter, not a matrix window."""

    def tau(n: int) -> int:
        if (n - 1) % 4 == 0:
            return 2 + 6 * ((n - 1) // 4)
        if (n - 2) % 6 == 0:
            return 1 + 4 * ((n - 2) // 6)
        return n

    checks = 0
    for q in range(-parameter_bound, parameter_bound + 1):
        a, b = 1 + 4 * q, 2 + 6 * q
        require(tau(a) == b and tau(b) == a, f"unequal class swap at q={q}")
        require(
            positive(a) == positive(b),
            f"tau_{{1(4),2(6)}} crosses cut at q={q}",
        )
        checks += 1
    # The two progressions are disjoint by parity; tau is therefore an
    # involution, cut-preserving, and has index zero despite unbounded
    # displacement (so it is not smuggled under the bounded-displacement lemma).
    return checks


def pattern_value(mask: int, period: int, n: int) -> int:
    return (mask >> (n % period)) & 1


def projection_counts(mask: int, period: int, radius: int) -> tuple[int, int, int]:
    q_nonpositive = sum(
        pattern_value(mask, period, n) for n in range(-radius, 1)
    )
    p_not_q = sum(
        1 - pattern_value(mask, period, n) for n in range(1, radius + 1)
    )
    return q_nonpositive, p_not_q, q_nonpositive + p_not_q


def periodic_projection_leg(max_period: int) -> int:
    patterns = 0
    for p in range(1, max_period + 1):
        radius = 4 * p
        for mask in range(1, (1 << p) - 1):
            small = projection_counts(mask, p, radius)
            large = projection_counts(mask, p, 2 * radius)
            require(
                large[0] > small[0] and large[1] > small[1],
                f"periodic defect did not grow p={p}, mask={mask}",
            )
            require(large[2] > small[2], "P-Q noncompactness count did not grow")
            patterns += 1

    # Certified-bracket discipline: hand count Q=even on [-24,24].
    # Q on nonpositive: -24,-22,...,0 (13); P\\Q: 1,3,...,23 (12).
    require(
        projection_counts(1, 2, 24) == (13, 12, 25),
        "hand-derived period-two count disagrees",
    )
    # Boundary mutation: all-ones is not a proper projection pattern and its
    # positive complement count does not grow.  The same checker must reject it.
    all_ones = (1 << max_period) - 1
    a = projection_counts(all_ones, max_period, 4 * max_period)
    b = projection_counts(all_ones, max_period, 8 * max_period)
    require(not (b[0] > a[0] and b[1] > a[1]), "all-ones mutation survived")
    return patterns


def crt_pair(a: int, b: int, mod2: int, mod3: int) -> int:
    """Construct x=a (mod mod2), x=b (mod mod3), 0<=x<mod2*mod3."""
    require(__import__("math").gcd(mod2, mod3) == 1, "CRT moduli not coprime")
    t = ((b - a) * pow(mod2, -1, mod3)) % mod3
    return (a + mod2 * t) % (mod2 * mod3)


def shift_and_crt_leg(pow2: int, pow3: int) -> int:
    mod2, mod3 = 1 << pow2, 3**pow3
    checked = 0
    for a in range(mod2):
        for b in range(mod3):
            x = crt_pair(a, b, mod2, mod3)
            require(x % mod2 == a and x % mod3 == b, "CRT witness failure")
            checked += 1
    require(
        direct_partial_map_index(shift_perm(1)) == (-1, 0, 1),
        "unilateral shift direct index is not -1",
    )
    return checked


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cut-left", type=int, required=True)
    parser.add_argument("--cut-right", type=int, required=True)
    parser.add_argument("--class-parameter-bound", type=int, required=True)
    parser.add_argument("--period-max", type=int, required=True)
    parser.add_argument("--crt-pow2", type=int, required=True)
    parser.add_argument("--crt-pow3", type=int, required=True)
    args = parser.parse_args()
    require(args.cut_left <= 0 < args.cut_right, "cut window misses origin")
    require(args.period_max >= 2, "period bound too small")
    try:
        cut_checks = cut_leg(args.cut_left, args.cut_right)
        flux_cases = flux_leg()
        unequal = unequal_class_transposition_leg(args.class_parameter_bound)
        patterns = periodic_projection_leg(args.period_max)
        crt = shift_and_crt_leg(args.crt_pow2, args.crt_pow3)
    except CheckFailure as exc:
        print(f"SUBJECT_A_OPERATOR_CAPACITY_FAIL {exc}")
        return 1
    print(
        f"SUBJECT_A_OPERATOR_COUNTS cut={cut_checks} flux={flux_cases} "
        f"unequal_parameters={unequal} patterns={patterns} crt={crt}"
    )
    print(
        "SUBJECT_A_OPERATOR_CAPACITY_PASS "
        f"cut=[{args.cut_left},{args.cut_right}] period={args.period_max}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
