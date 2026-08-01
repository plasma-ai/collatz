#!/usr/bin/env python3
"""Event-clock zero-jump laws, steering, and the 3-adic fence.

All arithmetic is exact Python integer/Fraction arithmetic.  The accompanying
proofs are on the route page (the zero-jump run law subsection).  This driver deliberately
separates theorem checks from the small declared cylinder census.
"""

from __future__ import annotations

import argparse
import itertools
import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path


class CheckFailure(RuntimeError):
    pass


def check(ok: bool, message: str) -> None:
    if not ok:
        raise CheckFailure(message)


def v2(n: int) -> int:
    check(n != 0, "v2(0) is not used")
    n = abs(n)
    return (n & -n).bit_length() - 1


def v3(n: int) -> int:
    check(n != 0, "v3(0) is not used")
    n = abs(n)
    out = 0
    while n % 3 == 0:
        out += 1
        n //= 3
    return out


def parameters(h: int) -> tuple[int, int, int]:
    check(h >= 1, "event length h must be positive")
    return 3 * h + 2, pow(3, 2 * h + 1), 1 << (3 * h - 1)


def fixed_coordinate(h: int, xi: int, mutation: str | None = None) -> int:
    q, p, d = parameters(h)
    D = (1 << q) - p
    if mutation == "fixed_point_deposit":
        return D * xi + d
    return D * xi - d


def free_h(xi: int) -> int | None:
    nu = v2(xi)
    if nu % 3 != 2 or (xi >> nu) % 8 != 5:
        return None
    return (nu + 1) // 3


def zero_step(xi: int, h: int) -> int:
    """The c=0 event map T_h, requiring its exact source gate."""
    check(xi % 9 == 8, "xi is outside Xi = 8 mod 9")
    check(free_h(xi) == h, f"xi={xi} does not carry jump-free h={h}")
    q, p, d = parameters(h)
    numerator = p * xi + d
    check(numerator % (1 << q) == 0, "zero-step division failed")
    out = numerator >> q
    check(out % 9 == 8, "zero step left Xi")
    return out


def constant_h_run_literal(xi: int, h: int) -> int:
    out = 0
    while free_h(xi) == h:
        xi = zero_step(xi, h)
        out += 1
    return out


def constant_h_run_formula(xi: int, h: int, mutation: str | None = None) -> int:
    q, _, _ = parameters(h)
    return v2(fixed_coordinate(h, xi, mutation)) // q


def dlog9(target: int, modulus_exponent: int) -> int:
    """Unique e in [0,2^(k-3)) with 9^e=target mod 2^k.

    Requires target in 1+8Z/2^k.  Bit-lifting uses the exact order
    ord_{2^k}(9)=2^(k-3).
    """
    k = modulus_exponent
    check(k >= 3, "dlog modulus too small")
    modulus = 1 << k
    target %= modulus
    check(target % 8 == 1, f"target {target} is not in 1+8Z_2")
    if k == 3:
        return 0
    # Mod 16 the group has order two.
    exponent = 0 if target % 16 == 1 else 1
    check(pow(9, exponent, 16) == target % 16, "base case dlog failed")
    for n in range(4, k):
        # Lift a solution modulo 2^n to one modulo 2^(n+1).  The other
        # possible exponent differs by the old order 2^(n-3).
        modulus_next = 1 << (n + 1)
        if pow(9, exponent, modulus_next) != target % modulus_next:
            exponent += 1 << (n - 3)
        check(pow(9, exponent, modulus_next) == target % modulus_next,
              f"dlog lift failed at 2^{n+1}")
    check(0 <= exponent < (1 << (k - 3)), "dlog representative out of range")
    return exponent


def exact_all_one_steerer(r: int, mutation: str | None = None) -> dict[str, int]:
    """One steering event J followed by exactly r jump-free h=1 events."""
    check(r >= 1, "r must be positive")
    valuation_target = 5 * r + 3
    modulus = 1 << valuation_target
    constant = 143 if mutation == "steering_145_to_143" else 145
    target = pow(constant, -1, modulus)
    e0 = dlog9(target, valuation_target)
    order = 1 << (valuation_target - 3)
    # Exactly one of the two lifts modulo twice the order solves the next
    # congruence.  Choose the OTHER one, making the valuation exact.
    candidates = (e0, e0 + order)
    exact = []
    for e in candidates:
        residue = (145 * pow(9, e, 1 << (valuation_target + 1)) - 1) % (
            1 << (valuation_target + 1)
        )
        if residue != 0 and v2(residue) == valuation_target:
            exact.append(e)
    check(len(exact) == 1, f"exact steering lift count is {len(exact)}")
    e = exact[0]
    J = e + 1
    check(J % 2 == 1, "steering exponent J is not odd")
    check(J < (1 << (5 * r + 1)) + 1, "steering cost bound failed")
    return {
        "r": r,
        "J": J,
        "e": e,
        "pin_exponent_after_steering": 3 * J + 9,
        "v2_145_times_9e_minus_1": valuation_target,
    }


def steering_terminal_full(J: int) -> int:
    check(J % 2 == 1, "closed form is the odd-J branch")
    numerator = 87 * pow(9, J) + 1
    check(numerator % 8 == 0, "steering terminal is nonintegral")
    xi = numerator // 8
    check(xi % 9 == 8, "steering terminal left Xi")
    return xi


def source_residue(word: tuple[int, ...]) -> tuple[int, int]:
    """The unique xi_0 mod 2^Q whose c=0 maps spell `word`."""
    Q, P, C = 0, 1, 0
    for h in word:
        q, p, d = parameters(h)
        C = p * C + d * (1 << Q)
        P *= p
        Q += q
    residue = (-C * pow(P, -1, 1 << Q)) % (1 << Q)
    return Q, residue


def crt_with_xi(residue: int, Q: int) -> int:
    """Least positive xi = residue mod 2^Q, xi=8 mod 9."""
    modulus = 1 << Q
    k = ((8 - residue) * pow(modulus, -1, 9)) % 9
    xi = residue + k * modulus
    if xi == 0:
        xi += 9 * modulus
    check(xi % modulus == residue and xi % 9 == 8, "CRT construction failed")
    return xi


def one_event_universal_steerer(word: tuple[int, ...]) -> dict[str, object]:
    Q, residue = source_residue(word)
    check(residue % 2 == 0, "zero-continuation source residue is not even")
    modexp = Q + 3
    U = ((8 * residue - 1) * pow(87, -1, 1 << modexp)) % (1 << modexp)
    check(U % 16 == 9, "target is not in the odd-power coset of <9>")
    J = dlog9(U, modexp)
    check(J % 2 == 1 and J < (1 << Q), "universal steering exponent failed")
    numerator_residue = (87 * pow(9, J, 1 << modexp) + 1) % (1 << modexp)
    check(numerator_residue % 8 == 0, "modular steering quotient is nonintegral")
    terminal_mod = (numerator_residue // 8) % (1 << Q)
    check(terminal_mod == residue, "one-event steering missed target cylinder")

    # Independently realize the target source class as a modest positive
    # integer and walk the prescribed zero maps literally.
    xi = crt_with_xi(residue, Q)
    for h in word:
        xi = zero_step(xi, h)
    return {"word": list(word), "Q": Q, "source_residue": residue,
            "steering_J": J, "terminal_xi_after_word": xi}


def tau(h: int) -> tuple[int, int]:
    q = 3 * h + 2
    value = (pow(9, -1, 1 << q) * (5 * (1 << (3 * h - 1)) - 8)) % (1 << q)
    return q, value


def carrier_step(xi: int, P: int, h: int) -> tuple[int, int, int, int]:
    q, target = tau(h)
    kappa = (xi - 8) // 9
    c = (pow(P, -1, 1 << q) * (target - kappa)) % (1 << q)
    corrected = xi + 9 * P * c
    _, p, d = parameters(h)
    numerator = p * corrected + d
    check(numerator % (1 << q) == 0, "carrier step is nonintegral")
    xi_next = numerator >> q
    check(xi_next % 9 == 8, "carrier target left Xi")
    return c, corrected, xi_next, P * p


def literal_b1_step_x(X: int, h: int) -> int:
    """Direct value-coordinate B=1 event step (independent of the carrier)."""
    check(X > 0 and X % 128 == 107, "literal source is not an r=1 event")
    w = (X + 5) // 16
    check(v2(3 * w - 1) == 2, "literal source reset is not one")
    u = (3 * w - 1) // 4
    t = 1 + 3 * u
    check(v2(t) == 3 * h, "literal source has the wrong event length")
    a = t >> (3 * h)
    check(a % 8 == 5, "literal target reset is not one")
    w_next = pow(3, 2 * h - 1) * a
    check(v2(3 * w_next - 1) == 2, "literal target failed B=1")
    return 16 * w_next - 5


def carrier_full_steering_check(r: int, J: int) -> dict[str, object]:
    """Materialize full integers for r<=3 and check coefficients (c,0,...,0)."""
    check(r <= 3, "full-integer check intentionally capped at r=3")
    xi, P = 8, 1
    m, K = 107, 7
    coefficients = []
    c, corrected, xi, P = carrier_step(xi, P, J)
    coefficients.append(c)
    check(c != 0, "steering event unexpectedly had no jump")
    m += c << K
    K += 3 * J + 2
    check(xi == steering_terminal_full(J), "carrier/closed-form terminal mismatch")
    for _ in range(r):
        c, corrected, xi, P = carrier_step(xi, P, 1)
        coefficients.append(c)
        check(c == 0, "promised all-one zero continuation jumped")
        m += c << K
        K += 5
    check(free_h(xi) != 1, "steerer gives more than the exact promised run")

    # Third route: forget the carrier state and walk its least initial anchor
    # through the literal value-coordinate event map.
    X = m
    for h in (J,) + (1,) * r:
        X = literal_b1_step_x(X, h)
    check(m < (1 << (3 * J + 9)), "steering minimum exceeds its first pin")
    return {"r": r, "J": J, "coefficient_zero_pattern": [c == 0 for c in coefficients],
            "minimum_bit_length": m.bit_length(), "first_pin_exponent": 3 * J + 9,
            "literal_terminal_X_bit_length": X.bit_length(),
            "terminal_xi_bit_length": xi.bit_length()}


def fixed_law_checks(limit: int, mutation: str | None) -> dict[str, object]:
    checked = 0
    nonzero = 0
    maxima: dict[str, int] = {}
    for h in range(1, 6):
        maximum = 0
        q, p, d = parameters(h)
        D = (1 << q) - p
        fixed = Fraction(d, D)
        check(fixed == Fraction(1 << (3 * h - 1), D), "fixed point formula changed")
        for xi in range(8, limit, 9):
            predicted = constant_h_run_formula(xi, h, mutation)
            literal = constant_h_run_literal(xi, h)
            check(predicted == literal,
                  f"constant-h run mismatch h={h}, xi={xi}: {predicted}!={literal}")
            checked += 1
            nonzero += literal > 0
            maximum = max(maximum, literal)
        maxima[str(h)] = maximum

    fixed1 = Fraction(4, 5)
    fixed2 = Fraction(32, 13)
    check(fixed1 != fixed2, "the h=1 and h=2 maps acquired a common fixed point")
    mixed = 287_540
    sequence = []
    xi = mixed
    for _ in range(3):
        h = free_h(xi)
        check(h is not None, "mixed witness ended early")
        sequence.append(h)
        xi = zero_step(xi, h)
    check(sequence == [1, 1, 2], f"mixed witness changed: {sequence}")
    return {"states_times_h_checked": checked, "nonzero_runs": nonzero,
            "maximum_constant_runs": maxima,
            "fixed_points": {"h1": "4/5", "h2": "32/13"},
            "mixed_witness": {"xi": mixed, "first_three_h": sequence}}


def triadic_checks(mutation: str | None) -> dict[str, object]:
    rows = 0
    exact_inverse = 0
    suffix_pairs = 0
    for length in range(1, 5):
        for word in itertools.product((1, 2, 3), repeat=length):
            xi, P, L = 8, 1, 0
            for h in word:
                c, corrected, xi_next, P_next = carrier_step(xi, P, h)
                expected = 2 * h if mutation == "tri_exponent_minus_one" else 2 * h + 1
                check(v3(8 * xi_next - 1) == expected,
                      "TRI/backward-parity exponent mismatch")
                inverse = (1 << (3 * h - 1)) * (8 * xi_next - 1) // pow(3, 2 * h + 1)
                check(inverse == corrected, "BIJ inverse did not recover corrected predecessor")
                check(corrected - xi == pow(3, L + 2) * c,
                      "jump correction is visible below its claimed 3-adic level")
                rows += 1
                exact_inverse += 1
                xi, P, L = xi_next, P_next, L + 2 * h + 1

    # R10-style seed forgetting: states all congruent to 8 mod 9 and given
    # the same suffix agree modulo 3^(2 + suffix depth sum).
    seeds = [8 + 9 * s for s in range(12)]
    for word in itertools.product((1, 2, 3), repeat=3):
        outputs = []
        E = sum(2 * h + 1 for h in word)
        for seed in seeds:
            xi, P = seed, 1
            for h in word:
                _, _, xi, P = carrier_step(xi, P, h)
            outputs.append(xi % pow(3, E + 2))
        check(len(set(outputs)) == 1, f"suffix word {word} retained seed mod 3^{E+2}")
        suffix_pairs += len(seeds)
    return {"carrier_rows": rows, "exact_backward_inverses": exact_inverse,
            "suffix_seed_forgetting_checks": suffix_pairs,
            "reading": "v3(8*xi_next-1)=2h+1; inverse recovers xi+3^(L+2)c"}


def declared_cylinder_census(bits_list: list[int]) -> list[dict[str, object]]:
    """Fresh bounded DFS, computational evidence only (declared h<=20)."""
    rows = []
    for B in bits_list:
        limit = 1 << B
        stack = [(107, 7, 1, 8, (), 0)]
        nodes = 0
        maxtrail = 0
        trailword: tuple[int, ...] = ()
        largest_h = 0
        while stack:
            m, K, P, xi, word, trail = stack.pop()
            nodes += 1
            if trail > maxtrail:
                maxtrail, trailword = trail, word
            fh = free_h(xi)
            if fh is not None:
                c, _, xi2, P2 = carrier_step(xi, P, fh)
                check(c == 0, "free child jumped in census")
                stack.append((m, K + 3 * fh + 2, P2, xi2, word + (fh,), trail + 1))
            if K >= B:
                continue
            # Same explicit truncation shape as the inherited census, but this
            # is a fresh implementation/run and no theorem consumes it.
            for h in range(1, 21):
                if h == fh:
                    continue
                if 3 * h + 2 > B - K + 16:
                    break
                c, _, xi2, P2 = carrier_step(xi, P, h)
                m2 = m + (c << K)
                if m2 < limit:
                    largest_h = max(largest_h, h)
                    stack.append((m2, K + 3 * h + 2, P2, xi2, word + (h,), 0))
        rows.append({"B": B, "nodes": nodes, "max_trailing_zero_run": maxtrail,
                     "witness_word": list(trailword), "largest_h_admitted": largest_h,
                     "declared_jumping_h_cap": 20,
                     "declared_relative_window_extra_bits": 16})
    return rows


def run_checks(limit: int, mutation: str | None) -> dict[str, object]:
    fixed = fixed_law_checks(limit, mutation)

    steering = [exact_all_one_steerer(r, mutation) for r in range(1, 9)]
    full = [carrier_full_steering_check(row["r"], row["J"])
            for row in steering if row["r"] <= 3]

    universal = []
    for length in range(1, 4):
        for word in itertools.product((1, 2, 3), repeat=length):
            universal.append(one_event_universal_steerer(word))

    triadic = triadic_checks(mutation)
    census = declared_cylinder_census([28, 32, 40, 48])
    check([row["max_trailing_zero_run"] for row in census] == [1, 1, 1, 2],
          "fresh cylinder census disagrees with inherited small-B values")

    return {
        "status": "PASS",
        "constant_h_law": fixed,
        "all_h1_steering_family": steering,
        "full_integer_steering_checks": full,
        "universality": {
            "words_checked": len(universal),
            "alphabet": [1, 2, 3],
            "maximum_length": 3,
            "rows": universal,
            "theorem_checked": (
                "every finite B=1 event word is a zero-jump continuation after "
                "one odd-J steering event"
            ),
        },
        "triadic_fence": triadic,
        "fresh_declared_cylinder_census": census,
    }


def mutation_teeth(output: Path, limit: int) -> list[dict[str, object]]:
    directory = output.parent / f"{output.stem}.mutations"
    directory.mkdir(parents=True, exist_ok=True)
    rows = []
    for name in ("fixed_point_deposit", "steering_145_to_143",
                 "tri_exponent_minus_one"):
        report = directory / f"{name}.json"
        log = directory / f"{name}.log"
        cmd = [sys.executable, str(Path(__file__).resolve()), "--output", str(report),
               "--limit", str(limit), "--mutation", name]
        proc = subprocess.run(cmd, text=True, capture_output=True, check=False)
        log.write_text(proc.stdout + proc.stderr)
        check(proc.returncode != 0, f"mutation {name} survived")
        rows.append({"mutation": name, "exit_code": proc.returncode,
                     "report": str(report), "log": str(log)})
    return rows


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
    parser.add_argument("--limit", type=int, default=500_000)
    parser.add_argument("--mutation", choices=("fixed_point_deposit",
                                                "steering_145_to_143",
                                                "tri_exponent_minus_one"))
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    try:
        report = run_checks(args.limit, args.mutation)
        if args.mutation is None:
            report["mutation_teeth"] = mutation_teeth(args.output, args.limit)
        args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
        print(
            "EVENT ZERO-RUN TRANSPORT PASS: "
            f"{report['constant_h_law']['states_times_h_checked']} fixed-law rows; "
            f"{report['universality']['words_checked']} universal words; "
            f"{report['triadic_fence']['carrier_rows']} 3-adic carrier rows; "
            f"{len(report.get('mutation_teeth', []))} mutation teeth red."
        )
        return 0
    except (CheckFailure, ValueError) as exc:
        args.output.write_text(json.dumps({"status": "FAIL", "error": str(exc),
                                           "mutation": args.mutation}, indent=2) + "\n")
        print(f"EVENT ZERO-RUN TRANSPORT FAIL: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
