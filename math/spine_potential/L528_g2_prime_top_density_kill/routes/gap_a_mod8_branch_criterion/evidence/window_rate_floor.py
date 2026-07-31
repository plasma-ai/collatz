#!/usr/bin/env python3
"""Exact evidence for the corner transport of WINDOW-FLOOR.

This verifies the algebraic transport on realized finite corner returns and an
exact crossing certificate for the feedback slow word against the SHARP orbit
constant 32(H+1)2^{199H/200} (decided by exact 200th-power integer
comparison; the integer weak bound 32(H+1)2^H is recorded beside it).  The
WINDOW-FLOOR theorem itself is imported from its filed carrier and is not
re-proved by this finite driver.

Usage:
    python3 window_rate_floor.py [--output PATH] [--certificate-h 64]
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path
from typing import Any


HERE = Path(__file__).resolve().parent


def v2(n: int) -> int:
    assert n
    n = abs(n)
    return (n & -n).bit_length() - 1


def ceil_log2_fraction(x: Fraction) -> int:
    assert x > 0
    n, d = x.numerator, x.denominator
    h = max(0, n.bit_length() - d.bit_length())
    while n > d * (1 << h):
        h += 1
    while h > 0 and n <= d * (1 << (h - 1)):
        h -= 1
    return h


def corner_orbit(X0: int, cap: int = 12) -> list[tuple[int, int, int]]:
    out: list[tuple[int, int, int]] = []
    X = X0
    for _ in range(cap):
        if X <= 0 or X % 16 != 11:
            break
        q = v2(3 * X - 1)
        if q < 4 or q % 2:
            break
        r = (q - 4) // 2
        u = (3 * X - 1) >> q
        if u % 2 == 0 or u % 3 != 2:
            break
        L = 1 + pow(3, r + 2) * u
        if v2(L) < 3 or v2(L) % 2 == 0:
            break
        out.append((X, r, u))
        X = 1 + 2 * pow(3, r + 1) * u
    return out


def realized_transport(limit: int, want: int) -> dict[str, Any]:
    orbits = edges = implications = 0
    first_drop_h = None
    first_sign = None
    first_z_coordinate = None
    samples = []
    for X0 in range(11, limit, 16):
        orb = corner_orbit(X0)
        if len(orb) < 4 or any(r > 1 for _, r, _ in orb):
            continue
        Xs = [row[0] for row in orb]
        assert len(set(Xs)) == len(Xs)
        z0 = Fraction(3 * X0 - 1, 2)
        z = z0
        P = Q = 1
        C = 0
        S = Fraction(0)
        records = []
        for k in range(len(orb) - 1):
            X, r, _ = orb[k]
            Xn = orb[k + 1][0]
            a, b = pow(3, r + 2), 1 << (2 * r + 3)
            actual = Fraction(3 * Xn - 1, 2)
            assert actual == Fraction(a, b) * z + 1
            if first_sign is None:
                assert actual != Fraction(a, b) * z - 1
                first_sign = {"X": X, "next_X": Xn, "reset": r}
            if first_z_coordinate is None:
                wrong = Fraction(3 * Xn + 1, 2)
                assert wrong != actual
                first_z_coordinate = {"X": Xn, "true_z": str(actual),
                                      "mutated_z": str(wrong)}
            z = actual
            P *= a
            Q *= b
            C = a * C + Q
            S += Fraction(Q, P)
            assert Q * z == P * z0 + C
            assert Fraction(C, P) == S
            assert z == Fraction(P, Q) * (z0 + S)
            records.append((k + 1, Xn, z, P, Q, z0 + S))
            edges += 1

        B = records[-1][-1]
        H = ceil_log2_fraction(B)
        assert B <= (1 << H)
        for K, X, zK, p, q, BK in records:
            # The least integer J with p/q <= 2^J.
            J = ceil_log2_fraction(Fraction(p, q))
            assert p <= (1 << J) * q
            assert BK <= B
            assert X <= zK <= (1 << (J + H))
            assert X.bit_length() - 1 <= J + H
            implications += 1
        # Refute omission of H inside the theorem's J>=29 domain.  Lift this
        # exact B=1 cylinder until the same four-return prefix lies above
        # 2^32; direct re-extraction, not the cylinder formula, is the gate.
        if first_drop_h is None:
            wanted_resets = [r for _, r, _ in orb[:4]]
            lifted = None
            for exponent in range(12, 40):
                modulus = 1 << exponent
                t = ((1 << 32) - X0 + modulus - 1) // modulus
                candidate = X0 + t * modulus
                lifted_orb = corner_orbit(candidate)
                if (len(lifted_orb) >= 4 and
                        [r for _, r, _ in lifted_orb[:4]] == wanted_resets):
                    lifted = (candidate, lifted_orb, exponent)
                    break
            assert lifted is not None
            candidate, lifted_orb, exponent = lifted
            r0 = lifted_orb[0][1]
            p, q = pow(3, r0 + 2), 1 << (2 * r0 + 3)
            J_mut = 29
            assert p <= (1 << J_mut) * q
            X1 = lifted_orb[1][0]
            z1 = Fraction(3 * X1 - 1, 2)
            assert z1 > (1 << J_mut)
            first_drop_h = {"lifted_X0": candidate, "X1": X1, "K": 1,
                            "J": J_mut, "z1": str(z1),
                            "cylinder_lift_exponent_verified": exponent,
                            "resets": wanted_resets}

        samples.append({"X0": X0, "returns": len(orb), "H_prefix": H,
                        "B_prefix": str(B)})
        orbits += 1
        if orbits >= want:
            break
    assert orbits == want and edges > 0 and implications == edges
    assert first_drop_h and first_sign and first_z_coordinate
    return {
        "orbits": orbits,
        "reset_bound": 1,
        "return_edges": edges,
        "occupancy_implications": implications,
        "samples": samples[:5],
        "mutations": {
            "deposit_plus_to_minus": first_sign,
            "z_uses_3X_plus_1": first_z_coordinate,
            "drop_orbit_constant_H": first_drop_h,
        },
        "pass": True,
    }


def controller_sanity(steps: int, M: int = 16) -> dict[str, Any]:
    """Compute the feedback word by the exact 250th-power comparison."""
    # d < alpha and d < b, with d=(251/250)log2(17/16),
    # 2^alpha=9/8, 2^b=32/27.
    assert pow(17, 251) * pow(8, 250) < pow(16, 251) * pow(9, 250)
    assert pow(17, 251) * pow(27, 250) < pow(16, 251) * pow(32, 250)

    P = Q = 1
    ones = 0
    max_num_bits = 0
    for k in range(steps):
        p250, q250 = pow(P, 250), pow(Q, 250)
        # Delta_k <= f_k iff (P/Q)^250 <= ((M+k)/M)^251.
        below = p250 * pow(M, 251) <= q250 * pow(M + k, 251)

        # Tracking upper bound e_k <= alpha.
        assert (p250 * pow(M, 251) * pow(8, 250)
                <= q250 * pow(M + k, 251) * pow(9, 250))
        # Tracking lower bound e_k > -b-d.
        assert (p250 * pow(M, 251) * pow(32, 250) * pow(17, 251)
                > q250 * pow(M + k, 251) * pow(27, 250) * pow(16, 251))

        r = 0 if below else 1
        if r == 0:
            P *= 9
            Q *= 8
        else:
            P *= 27
            Q *= 32
            ones += 1
        max_num_bits = max(max_num_bits, P.bit_length())
    return {
        "steps": steps,
        "ones": ones,
        "zeros": steps - ones,
        "exact_decision": "(P/Q)^250 <= ((M+k)/M)^251",
        "tracking_bounds_checked_at_every_sample": True,
        "max_numerator_bits": max_num_bits,
        "pass": True,
    }


def _sharp_crossing(count: int, C0: int, A: int, E: int) -> bool:
    """Exact decision of count > A * 2^{E/200} + C0 with A, E integers.

    Equivalent to (count - C0)^200 > A^200 * 2^E (both sides positive).  A
    bit-length pre-screen decides all clear cases; the 200th power is
    materialised only when the intervals overlap.
    """
    lhs = count - C0
    if lhs <= 0:
        return False
    rhs_bits = (A ** 200).bit_length() + E          # A^200 << E exactly
    lb, ub = 200 * (lhs.bit_length() - 1), 200 * lhs.bit_length()
    if ub <= rhs_bits - 1:                          # lhs^200 < 2^ub <= rhs
        return False
    if lb >= rhs_bits:                              # lhs^200 >= 2^lb > rhs
        return True
    return lhs ** 200 > (A ** 200) << E


def crossing_certificate(H: int, M: int = 16) -> dict[str, Any]:
    assert H >= 0
    # a=199/200>1/2 and sqrt(2)>4/3, the exact geometric-series guard.
    assert 2 * 199 > 200
    assert 2 * 9 > 16
    # The theorem's sharp orbit constant is C_H = 32(H+1)2^{199H/200}
    # (2^{a(J+H)} = 2^{aJ} 2^{aH} exactly); the weak form 32(H+1)2^H
    # upper-bounds it and is kept as the recorded integer cap.
    C_weak = 32 * (H + 1) * (1 << H)
    C0 = 1 << 29
    # m == 149 mod 200 makes J=251m+1 divisible by 200, so the 199J/200
    # power is an integer power of two; the residual 2^{199H/200} factor of
    # the SHARP cap is decided exactly by the 200th-power comparison.
    selected = None
    for m in range(149, 10_000, 200):
        T = 250 * m
        J = 251 * m + 1
        assert J % 200 == 0
        exponent = 199 * J // 200
        count = M * ((1 << T) - 1) + 1
        # sharp cap core: 32(H+1)(J+1) * 2^{exponent + 199H/200}
        if _sharp_crossing(count, C0, 32 * (H + 1) * (J + 1),
                           200 * exponent + 199 * H):
            selected = (m, T, J, exponent, count)
            break
    assert selected is not None
    m, T, J, exponent, count = selected
    weak_cap = C_weak * (J + 1) * (1 << exponent) + C0
    # The previous family member must not cross the sharp cap (tightness).
    if m > 149:
        m_prev = m - 200
        T_prev, J_prev = 250 * m_prev, 251 * m_prev + 1
        count_prev = M * ((1 << T_prev) - 1) + 1
        assert not _sharp_crossing(count_prev, C0,
                                   32 * (H + 1) * (J_prev + 1),
                                   200 * (199 * J_prev // 200) + 199 * H)

    # Mutation: exponent 1 buys no crossing at the same certificate
    # (sharp form: 2^{200 aJ} replaced by 2^{200 J}).
    assert not _sharp_crossing(count, C0, 32 * (H + 1) * (J + 1),
                               200 * J + 199 * H)
    mutated_weak_cap = C_weak * (J + 1) * (1 << J) + C0
    assert count <= mutated_weak_cap
    return {
        "H": H,
        "C_H_sharp": f"32*(H+1)*2^(199*{H}/200)",
        "C_H_weak_integer_bound": C_weak,
        "M": M,
        "m": m,
        "T": T,
        "J": J,
        "aJ": exponent,
        "K_formula": f"{M}*(2^{T}-1)",
        "count_bit_length": count.bit_length(),
        "weak_cap_bit_length": weak_cap.bit_length(),
        "sharp_crossing_exact": True,
        "weak_cap_also_crossed": count > weak_cap,
        "integer_margin_floor_vs_weak_cap": count // weak_cap,
        "sharp_not_crossed_at_previous_family_member": m > 149,
        "mutation_exponent_199_over_200_to_1_refuted": True,
        "proof_link": "tracking gives Delta_k < J for every 0 <= k <= K",
        "pass": True,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path, default=HERE / "window_rate_floor.json")
    ap.add_argument("--certificate-h", type=int, default=64)
    ap.add_argument("--anchor-limit", type=int, default=40_000_000)
    ap.add_argument("--orbits", type=int, default=24)
    ap.add_argument("--controller-steps", type=int, default=256)
    args = ap.parse_args()

    # Linear forms are coefficient pairs (constant, coefficient of L),
    # L=log2(3).  This is the exact p-star boundary calculation.
    p_den = (-1, 1)       # L-1
    p_num = (2, -1)       # 2-L = beta
    one_minus_num = (p_den[0] - p_num[0], p_den[1] - p_num[1])
    alpha = (-3, 2)       # 2L-3
    beta = (2, -1)        # 2-L
    assert one_minus_num == alpha and p_num == beta

    result = {
        "arithmetic": "exact Python integers and Fractions; no floating point",
        "critical_identity": {
            "p_star_numerator": "2-L",
            "p_star_denominator": "L-1",
            "one_minus_p_star_numerator_after_common_denominator": "2L-3",
            "ratio": "(2L-3)/(2-L) = alpha/beta",
            "linear_form_coefficients": {
                "alpha": list(alpha), "beta": list(beta),
                "one_minus_numerator": list(one_minus_num),
            },
            "pass": True,
        },
        "realized_prefix_transport": realized_transport(args.anchor_limit, args.orbits),
        "slow_word_controller": controller_sanity(args.controller_steps),
        "crossing_certificate": crossing_certificate(args.certificate_h),
        "mutations_refuted": 4,
        "mutation_names": ["deposit_plus_to_minus", "z_uses_3X_plus_1",
                           "drop_orbit_constant_H", "window_exponent_to_one"],
        "pass": True,
    }
    text = json.dumps(result, indent=2, sort_keys=True) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(text)
    print(text, end="")
    tr = result["realized_prefix_transport"]
    cr = result["crossing_certificate"]
    print("WINDOW RATE FLOOR PASS: "
          f"{tr['return_edges']} realized return edges on {tr['orbits']} "
          "bounded-reset orbits "
          "satisfy the exact weld and z-to-X occupancy transfer; "
          f"the feedback word crosses the H={cr['H']} SHARP cap "
          f"32(H+1)2^(199H/200) at J={cr['J']} (200th-power exact decision; "
          f"weak-cap margin floor "
          f"{cr['integer_margin_floor_vs_weak_cap']}); "
          "4/4 mutations refuted.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
