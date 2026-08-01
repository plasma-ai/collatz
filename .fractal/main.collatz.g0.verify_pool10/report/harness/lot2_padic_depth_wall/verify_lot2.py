#!/usr/bin/env python3
"""Independent exact-arithmetic audit of padic_depth_wall, Theorems 1--7.

This keeper does not import any author module.  Its central routes are direct
combination evaluation, synthesis of residues from parity subsets followed by
literal shortcut-orbit simulation, and integer cross-products.  A successful
normal run means that the verifier's refutation witness and the surviving
cross-checks reproduced; it does *not* mean that the pinned theorem suite
survived.

Every verdict gate is an explicit exception (never ``assert``), so ``python
-O`` cannot erase it.  The four controls alter values used by the normal
comparison paths and must exit nonzero.
"""

from __future__ import annotations

import argparse
import itertools
import math
import sys
from fractions import Fraction


class AuditFailure(RuntimeError):
    """A mathematical comparison or planted control did not match."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AuditFailure(message)


def carry(positions: tuple[int, ...]) -> int:
    """Literal carry, evaluated from an exponent tuple rather than a DP."""
    k = len(positions)
    return sum(3 ** (k - 1 - j) * 2**q for j, q in enumerate(positions))


def f_code(subset: tuple[int, ...], k: int, h: int) -> int:
    return sum(3 ** (k - 1 - j) * 2**r for j, r in enumerate(subset)) % (2**h)


def check_theorems_1_2() -> tuple[int, int]:
    """Directly compare literal carries with the closed fiber law."""
    cells = 0
    depth_pairs = 0
    for a in range(1, 11):
        for k in range(1, a + 1):
            words = tuple(itertools.combinations(range(a), k))
            require(len({carry(q) for q in words}) == math.comb(a, k),
                    f"carry injectivity failed at (a,k)=({a},{k})")
            for h in range(1, a + 1):
                modulus = 2**h
                actual: dict[int, int] = {}
                for q in words:
                    r = carry(q) % modulus
                    actual[r] = actual.get(r, 0) + 1

                predicted: dict[int, int] = {}
                for ell in range(0, min(h, k) + 1):
                    if not (0 <= k - ell <= a - h):
                        continue
                    for low in itertools.combinations(range(h), ell):
                        r = f_code(low, k, h)
                        require(r not in predicted,
                                f"F collision at (a,k,h)=({a},{k},{h})")
                        predicted[r] = math.comb(a - h, k - ell)
                require(actual == predicted,
                        f"fiber law failed at (a,k,h)=({a},{k},{h})")

                all_codes = {
                    f_code(low, k, h)
                    for ell in range(0, min(h, k) + 1)
                    for low in itertools.combinations(range(h), ell)
                }
                expected_count = sum(math.comb(h, ell)
                                     for ell in range(0, min(h, k) + 1))
                require(len(all_codes) == expected_count,
                        f"F injectivity failed at (k,h)=({k},{h})")
                if h <= k:
                    require(all_codes == set(range(modulus)),
                            f"F bijection failed at (k,h)=({k},{h})")
                depth_pairs += 1

            H = a - k + 1
            if 1 <= H < k:
                modulus = 2**H
                mult: dict[int, int] = {}
                vals = [carry(q) for q in words]
                for c in vals:
                    mult[c % modulus] = mult.get(c % modulus, 0) + 1
                require(set(mult) == set(range(1, modulus)),
                        f"Theorem 1 support failed at (a,k)=({a},{k})")
                literal = {
                    modulus * (3 ** (k - 1) - 2 ** (k - 1))
                    + 3 ** (k - 1) * 2**s
                    for s in range(H)
                }
                ones = {c for c in vals if mult[c % modulus] == 1}
                require(ones == literal,
                        f"Theorem 1 literal spine failed at ({a},{k})")
                for t in range(modulus):
                    shifted: dict[int, int] = {}
                    for c in vals:
                        r = (c + t) % modulus
                        shifted[r] = shifted.get(r, 0) + 1
                    J = sum(r for r, n in shifted.items() if n == 1) % modulus
                    require(J == (-3 ** (k - 1) + H * t) % modulus,
                            f"J(t) failed at ({a},{k}), t={t}")
            cells += 1
    return cells, depth_pairs


def shortcut_odd_times(x: int, n: int) -> tuple[int, ...]:
    out: list[int] = []
    z = x
    for t in range(n):
        if z & 1:
            out.append(t)
            z = (3 * z + 1) // 2
        else:
            z //= 2
    return tuple(out)


def parity_residue(subset: tuple[int, ...], n: int) -> int:
    """G(R), synthesized directly from the displayed inverse formula."""
    modulus = 2**n
    return sum(pow(3, -(j + 1), modulus) * 2**r
               for j, r in enumerate(subset)) % modulus


def check_theorem_3() -> tuple[int, int]:
    """Construct each residue from its subset, then run the literal orbit."""
    residues = 0
    orbit_rows = 0
    for n in range(1, 11):
        seen: set[int] = set()
        for mask in range(2**n):
            R = tuple(i for i in range(n) if (mask >> i) & 1)
            y = parity_residue(R, n)
            require(y not in seen, f"G collision modulo 2^{n}")
            seen.add(y)
            residues += 1
            if R and R[0] == 0:
                x = (-y) % (2**n)
                require(x > 0 and x % 2 == 1,
                        f"synthesized representative is not positive odd: n={n}")
                require(shortcut_odd_times(x, n) == R,
                        f"direct orbit disagrees with R: n={n}, x={x}, R={R}")
                orbit_rows += 1
        require(seen == set(range(2**n)), f"G not onto modulo 2^{n}")

    R1 = shortcut_odd_times(1, 2)
    require(R1 == (0,) and carry(R1) == 2**2 - 3,
            "cycle iff positive control x=1,(K,A)=(1,2) failed")
    R5 = shortcut_odd_times(5, 2)
    require(len(R5) == 1 and carry(R5) != 5 * (2**2 - 3),
            "cycle iff negative control x=5,(K,A)=(1,2) failed")
    return residues, orbit_rows


A_PIVOT = 3_542_601_694_069_804_003
K_PIVOT = 2_235_132_813_841_289_089
T0 = 11_235_001_691_093_021_257_301
XSTAR = 17_233_559_145_553_948_757_361


def check_theorem_4(control: str | None) -> tuple[int, Fraction]:
    equation6 = A_PIVOT**2 - 2 * (K_PIVOT + 1) ** 2
    require(equation6 == 2_558_389_371_806_087_854_029_259_416_928_767_809,
            f"Theorem 4 equation (6) mismatch: {equation6}")
    doubled_deficit = 91 * K_PIVOT - 2 * A_PIVOT
    require(doubled_deficit == 196_311_882_671_417_699_093,
            f"doubled deficit mismatch: {doubled_deficit}")

    lower = 98_155 * 10**15
    if control == "unsafe-deficit":
        lower = 98_156 * 10**15
    deficit = Fraction(doubled_deficit, 2)
    require(deficit > lower,
            f"deficit lower endpoint is unsafe: deficit={deficit}, lower={lower}")
    require(deficit < 98_156 * 10**15,
            f"deficit upper bracket failed: {deficit}")

    shortfall = Fraction(91 * K_PIVOT, 2 * A_PIVOT)
    require(Fraction(2870, 100) < shortfall < Fraction(2871, 100),
            f"shortfall bracket failed: {shortfall}")
    require(5**16 > 2**37 and 3**12 > 2**19,
            "integer entropy base inequalities failed")
    return doubled_deficit, shortfall


def check_theorem_5_top_congruence() -> int:
    rows = 0
    for a in range(2, 11):
        for k in range(1, a + 1):
            for q in itertools.combinations(range(a), k):
                c = carry(q)
                for m in range(1, k + 1):
                    top = sum(3**i * 2 ** q[k - 1 - i] for i in range(m))
                    require((c - top) % (3**m) == 0,
                            f"top congruence failed at a={a}, k={k}, m={m}, q={q}")
                    rows += 1
    return rows


def check_theorem_5_pinning(control: str | None) -> tuple[int, int, int, int]:
    """Verify the exact counterexample to Theorem 5(iii)'s least-depth claim."""
    m45 = 3**45
    m46 = 3**46
    require(T0 > m46 and XSTAR < 2 * m46,
            "the depth-46 quotient is not uniformly one on the corner window")
    require(XSTAR - T0 < m46,
            "depth 46 does not inject the stated corner window")

    # Depth 45 does not pin even after using oddness: these two odd window
    # integers have the same residue modulo 3^45.
    x = T0 + 2
    y = x + 2 * m45
    require(x % 2 == y % 2 == 1 and T0 < x < y <= XSTAR,
            f"depth-45 ambiguity witness left the odd window: x={x}, y={y}")
    require(x % m45 == y % m45,
            f"depth-45 ambiguity residues differ: x={x}, y={y}")

    computed_least = 46
    expected_least = 47 if control == "wrong-pinning-depth" else 46
    require(computed_least == expected_least,
            f"least window-pinning depth: computed={computed_least}, "
            f"claimed={expected_least}")
    return computed_least, x, y, m46


def tail_value(depths: tuple[int, ...], m: int, corrupt: bool = False) -> int:
    modulus = 3**m
    total = 0
    for i, d in enumerate(depths):
        exponent = d + 1 if corrupt and i == 0 else d
        total += 3**i * pow(pow(2, exponent, modulus), -1, modulus)
    return total % modulus


def check_theorem_6(control: str | None) -> tuple[int, int]:
    rows = 0
    last_size = 0
    witness: tuple[int, ...] | None = None
    for m in range(1, 6):
        A = 6 * m
        units = {r for r in range(3**m) if r % 3}
        image: set[int] = set()
        first_for_one: tuple[int, ...] | None = None
        for depths in itertools.combinations(range(1, A + 1), m):
            value = tail_value(depths, m)
            image.add(value)
            if value == 1 and first_for_one is None:
                first_for_one = depths
        require(image == units,
                f"Theorem 6 boundary saturation failed at m={m}, A={A}")
        require(first_for_one is not None, f"no witness for residue 1 at m={m}")
        if m == 4:
            witness = first_for_one
        rows += 1
        last_size = len(image)

    require(witness is not None, "missing m=4 lift witness")
    reconstructed = tail_value(witness, 4, corrupt=(control == "bad-lift-unit"))
    require(reconstructed == 1,
            f"lift-unit reconstruction failed: depths={witness}, value={reconstructed}")
    return rows, last_size


def image_mod(a: int, k: int, modulus: int) -> set[int]:
    return {carry(q) % modulus for q in itertools.combinations(range(a), k)}


def check_theorem_7(control: str | None) -> tuple[int, tuple[int, ...]]:
    rows = 0
    for a in range(2, 13):
        for k in range(1, a):
            bound = min(k, a - k) + 1
            for modulus in range(2, bound + 1):
                if math.gcd(modulus, 6) != 1:
                    continue
                require(image_mod(a, k, modulus) == set(range(modulus)),
                        f"Theorem 7 failed at a={a}, k={k}, M={modulus}")
                rows += 1

    missing = tuple(sorted(set(range(13)) - image_mod(8, 5, 13)))
    require(missing == (0,), f"(8,5),M=13 control witness changed: missing={missing}")
    if control == "over-cover":
        require(image_mod(8, 5, 13) == set(range(13)),
                f"mutated covering bound admits false case (8,5),M=13; missing={missing}")
    return rows, missing


def run(control: str | None) -> None:
    cells, depth_pairs = check_theorems_1_2()
    print(f"T1_T2_DIRECT_OK cells={cells} depth_pairs={depth_pairs}")

    residues, orbit_rows = check_theorem_3()
    print(f"T3_DIRECT_ORBIT_OK residues={residues} odd_orbit_rows={orbit_rows}")

    doubled_deficit, shortfall = check_theorem_4(control)
    print("T4_EXACT_PRICE_OK "
          f"doubled_deficit={doubled_deficit} "
          f"shortfall={shortfall.numerator}/{shortfall.denominator}")

    top_rows = check_theorem_5_top_congruence()
    print(f"T5_TOP_CONGRUENCE_OK rows={top_rows}")

    least, x, y, m46 = check_theorem_5_pinning(control)
    print("T5_III_REFUTED_AS_STATED "
          f"claimed_least=47 corrected_least={least} modulus_3^46={m46} "
          f"depth45_odd_witness=({x},{y})")

    saturation_rows, last_size = check_theorem_6(control)
    print(f"T6_BOUNDARY_SATURATION_OK depths={saturation_rows} m5_units={last_size}")

    cover_rows, missing = check_theorem_7(control)
    print(f"T7_DIRECT_COVERING_OK rows={cover_rows} control_8_5_M13_missing={missing}")
    print("LOT2_REFUTATION_VERIFIED theorem=5(iii) corrected_window_pinning_depth=46")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--control",
        choices=("unsafe-deficit", "bad-lift-unit", "over-cover",
                 "wrong-pinning-depth"),
    )
    args = parser.parse_args()
    try:
        run(args.control)
    except AuditFailure as exc:
        if args.control:
            print(f"CONTROL_DETECTED {args.control}: {exc}", file=sys.stderr)
        else:
            print(f"AUDIT_FAILURE: {exc}", file=sys.stderr)
        return 1
    if args.control:
        print(f"CONTROL_UNDETECTED {args.control}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
