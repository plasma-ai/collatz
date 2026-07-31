#!/usr/bin/env python3
"""Independent exact audit of frozen Lot D (DRIFT).

This leg uses extended-Euclidean inverses, determinant-mode fan generation,
global order cofactor tests, and brute-force inverse-cylinder enumeration.  The
frozen author scripts instead use ``pow(...,-1,...)``, a Stern--Brocot walk,
forward order iteration, and a closed cylinder-carry recurrence.

It also checks the frozen prose itself.  The turn equality printed there has an
extra factor 3^S: the combined carry formula in ``three_twist.py`` is correct,
but it does not prove that displayed equality.
"""

from __future__ import annotations

import argparse
import functools
import math
import re
import subprocess
import sys

PIN = "cfc37e3c8924eb6e78bffca9d633a8fa09be3c10"
PAGE = (
    "math/g2_divergence/L419_coset_minimum_reduction/routes/"
    "transport_window_induction/_index.md"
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
PHASES = (
    3,
    11,
    1686,
    1_001_113,
    9_365_962_583,
    1_507_584_097_278_761,
    1_146_192_361_748_037_144_726,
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


def E(z: tuple[int, int]) -> int:
    return (1 << z[0]) - pow(3, z[1])


def cond(z: tuple[int, int]) -> int:
    return abs(E(z))


def sign(value: int) -> int:
    return 1 if value > 0 else -1


def det(x: tuple[int, int], y: tuple[int, int]) -> int:
    return x[0] * y[1] - x[1] * y[0]


def egcd(a: int, b: int) -> tuple[int, int, int]:
    if b == 0:
        return a, 1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


def inverse(value: int, modulus: int) -> int:
    g, x, _ = egcd(value % modulus, modulus)
    if g != 1:
        fail(f"{value} not invertible modulo {modulus}")
    return x % modulus


def power(base: int, exponent: int, modulus: int) -> int:
    if exponent >= 0:
        return pow(base, exponent, modulus)
    return pow(inverse(base, modulus), -exponent, modulus)


def carry(
    predecessor: tuple[int, int],
    current: tuple[int, int],
    sigma: int,
    offset: int,
) -> tuple[int, int]:
    Dp, D = cond(predecessor), cond(current)
    y = sigma * inverse(Dp, D) * pow(2, offset, D) % D
    numerator = y * Dp - sigma * (1 << offset)
    if numerator % D:
        fail("carry numerator not divisible")
    return y, numerator // D


def mode_data(
    r: tuple[int, int],
    v: tuple[int, int],
    current: tuple[int, int],
    sigma: int,
) -> tuple[str, int, int, int, int]:
    u = (current[0] - v[0], current[1] - v[1])
    eps, eta = sign(E(current)), sign(E(r))
    if det(v, u) == det(v, r):
        n_num = u[0] - r[0]
        if n_num % v[0] or u[1] - r[1] != (n_num // v[0]) * v[1]:
            fail("straight determinant mode lacks integral normal form")
        n = n_num // v[0]
        return "straight", -sigma * eps * eta, 0, (n + 1) * v[0], n
    if det(v, u) != -det(v, r):
        fail("fan is neither straight nor turn")
    total = (u[0] + r[0], u[1] + r[1])
    if total[0] % v[0] or total[1] != (total[0] // v[0]) * v[1]:
        fail("turn determinant mode lacks integral normal form")
    m = total[0] // v[0]
    return "turn", sigma * eps * eta, r[1], v[0] + u[0], m


def check_drift_and_twist(page: str) -> None:
    modes: list[str] = []
    deltas: list[int] = []
    drift_cells = twist_cells = 0
    false_turn_rows = []
    for index in range(2, len(SPINE)):
        r, v, current = SPINE[index - 2 : index + 1]
        Dp, Dpp, D = cond(v), cond(r), cond(current)
        u = (current[0] - v[0], current[1] - v[1])
        for sigma in (1, -1):
            mode, sigma_p, beta_p, delta, multiplier = mode_data(
                r, v, current, sigma
            )
            if sigma == 1:
                modes.append(mode)
                deltas.append(delta)
            drift_base = (
                sigma_p
                * power(3, beta_p, Dp)
                * inverse(Dpp, Dp)
                * power(2, -delta, Dp)
            ) % Dp
            if mode == "straight":
                combined_three_exponent = -(multiplier + 1) * v[1]
                low_shift = 0
            else:
                combined_three_exponent = r[1] - (multiplier + 1) * v[1]
                low_shift = r[0]

                # Frozen prose says this is 2^{-Delta}; the correct exponent
                # omits S.  Record a refuting row whenever the extra 3^S does
                # not happen to be 1 modulo Dp.
                lhs = power(2, -delta, Dp)
                page_rhs = (
                    power(3, combined_three_exponent, Dp)
                    * power(2, r[0], Dp)
                ) % Dp
                corrected_rhs = (
                    power(3, -(multiplier + 1) * v[1], Dp)
                    * power(2, r[0], Dp)
                ) % Dp
                if lhs != page_rhs and sigma == 1:
                    false_turn_rows.append(
                        (r, v, current, Dp, lhs, page_rhs, corrected_rhs)
                    )
                if lhs != corrected_rhs:
                    fail("corrected turn drift equality failed")

            twist_base = (
                sigma_p
                * power(3, combined_three_exponent, Dp)
                * inverse(Dpp, Dp)
                * power(2, low_shift, Dp)
            ) % Dp
            for offset in reversed(range(D.bit_length())):
                _, s = carry(v, current, sigma, offset)
                if s != drift_base * pow(2, offset, Dp) % Dp:
                    fail("drifted hover identification failed")
                if s != twist_base * pow(2, offset, Dp) % Dp:
                    fail("corrected combined 3-twist failed")
                drift_cells += 1
                twist_cells += 1

    # Each mode was appended twice above only at sigma=+1?  The condition does
    # append once per pair, so compare the exact seven-entry lists.
    if modes != [
        "straight",
        "turn",
        "straight",
        "straight",
        "turn",
        "turn",
        "straight",
    ]:
        fail(f"mode list drifted: {modes}")
    if deltas != [5, 19, 19, 27, 65, 84, 84]:
        fail(f"delta list drifted: {deltas}")
    if len(false_turn_rows) != 2:
        fail(f"expected two nonaccidental false turn equalities, got {false_turn_rows}")
    if not all(row[4] == row[6] and row[4] != row[5] for row in false_turn_rows):
        fail("false turn equality witness is malformed")

    # The source claim and the checker are deliberately distinguished.
    if (
        "at a turn 2^{−Δ} ≡ 3^{S−(m+1)K_p}·2^R" not in page
        or "e3 = r[1] - v[1] - m * v[1]" not in git_text(
            PIN,
            "math/g2_divergence/L419_coset_minimum_reduction/routes/"
            "transport_window_induction/evidence/three_twist.py",
        )
    ):
        fail("frozen prose/source signatures for the finding changed")
    print(
        f"PASS drifted hover and corrected combined 3-twist on {drift_cells} "
        f"cells; EXPECTED FINDING: frozen turn equality fails at "
        f"{len(false_turn_rows)} of 3 turns"
    )
    for row in false_turn_rows:
        print(
            "  FALSE_TURN_EQUALITY "
            f"r={row[0]} v={row[1]} current={row[2]} Dp={row[3]} "
            f"lhs={row[4]} page_rhs={row[5]} corrected_rhs={row[6]}"
        )


def ceil_div(a: int, b: int) -> int:
    return -((-a) // b)


def check_floors() -> None:
    windows = 0
    for index in range(2, len(SPINE)):
        _, v, current = SPINE[index - 2 : index + 1]
        Dp, D = cond(v), cond(current)
        for sigma in (1, -1):
            data = [
                carry(v, current, sigma, offset)
                for offset in reversed(range(D.bit_length()))
            ]
            # Reorder back to increasing offset only after independent
            # construction in the opposite direction.
            data.reverse()
            ys = [row[0] for row in data]
            ss = [row[1] for row in data]
            for N in range(2, len(data) + 1):
                mu, actual = min(ss[:N]), min(ys[:N])
                floor = (
                    ceil_div(D * mu + 1, Dp)
                    if sigma == 1
                    else max(1, ceil_div(D * mu - (1 << (N - 1)), Dp))
                )
                if actual < floor:
                    fail("conditional sign-split floor failed")
                windows += 1
    y, s = carry((5, 3), (8, 5), -1, 3)
    if (y, s) != (1, 1):
        fail("tight minus cycle-shadow cell failed")
    print(f"PASS conditional exact-mu floors on {windows} windows and tight cell")


def pinned_census(unphased: bool = False) -> tuple[int, int, set]:
    false_cells = total = 0
    failed_pairs = set()
    for index in range(2, len(SPINE)):
        r, v, current = SPINE[index - 2 : index + 1]
        Dpp, Dp, D = cond(r), cond(v), cond(current)
        phase = PHASES[index - 2]
        for sigma in (1, -1):
            _, s0 = carry(v, current, sigma, 0)
            phase_base = inverse(Dpp, Dp) * power(2, phase, Dp) % Dp
            tau = 1 if unphased else (1 if s0 == phase_base else -1)
            current_values = [
                sigma * inverse(Dp, D) * pow(2, t, D) % D
                for t in range(D.bit_length())
            ]
            pinned_values = [
                tau * inverse(Dpp, Dp) * pow(2, t, Dp) % Dp
                for t in range(D.bit_length())
            ]
            for N in range(2, D.bit_length() + 1):
                current_min = min(current_values[:N])
                mu = min(pinned_values[:N])
                asserted = (
                    ceil_div(D * mu + 1, Dp)
                    if sigma == 1
                    else max(1, ceil_div(D * mu - (1 << (N - 1)), Dp))
                )
                total += 1
                if asserted > current_min:
                    false_cells += 1
                    failed_pairs.add((v, current))
    return total, false_cells, failed_pairs


def check_workshop_kills() -> None:
    retained = pinned_census(False)
    unphased = pinned_census(True)
    if retained[:2] != (704, 327) or len(retained[2]) != 6:
        fail(f"retained K1 census mismatch: {retained}")
    if unphased[:2] != (704, 435) or len(unphased[2]) != 6:
        fail(f"unphased K1 census mismatch: {unphased}")

    # Intrinsic K1 witness and its opposite sheet.
    v, current, r = (19, 12), (27, 17), (8, 5)
    Dp, D, Dpp = cond(v), cond(current), cond(r)
    true_min = min(carry(v, current, -1, t)[0] for t in range(2))
    phase_base = inverse(Dpp, Dp) * power(2, 1686, Dp) % Dp
    _, s0 = carry(v, current, -1, 0)
    tau = 1 if s0 == phase_base else -1
    pinned_base = inverse(Dpp, Dp)
    mu = min(tau * pinned_base * pow(2, t, Dp) % Dp for t in range(2))
    opposite_mu = min(-tau * pinned_base * pow(2, t, Dp) % Dp for t in range(2))
    asserted = max(1, ceil_div(D * mu - 2, Dp))
    opposite_asserted = max(1, ceil_div(D * opposite_mu - 2, Dp))
    if (true_min, mu, asserted, opposite_mu) != (319433, 2201, 1562383, 2751):
        fail(
            "K1 witness fields mismatch: "
            f"{(true_min, mu, asserted, opposite_mu, opposite_asserted)}"
        )
    if not opposite_asserted > asserted > true_min:
        fail("K1 witness does not survive the opposite sheet")

    # K2.
    _, s = carry((8, 5), (19, 12), 1, 0)
    sheets = {
        inverse(cond((5, 3)), cond((8, 5))),
        -inverse(cond((5, 3)), cond((8, 5))) % cond((8, 5)),
    }
    if s != 4 or sheets != {5, 8} or s in sheets:
        fail("K2 same-offset counterexample failed")

    # K3: derive the exact order by cofactor tests, not forward iteration.
    modulus, order = cond((19, 12)), 1705
    if pow(2, order, modulus) != 1:
        fail("K3 proposed order is not an exponent")
    for prime in (5, 11, 31):
        if pow(2, order // prime, modulus) == 1:
            fail(f"K3 order reducible by {prime}")
    _, first_carry = carry((19, 12), (27, 17), -1, 0)
    shifted = (-19) % order
    numerator = first_carry * cond((8, 5)) - (1 << shifted)
    if numerator % modulus:
        fail("K3 composite not integral")
    q = numerator // modulus
    if q >= 0 or abs(q).bit_length() != 1674 or 1 <= q <= 12:
        fail("K3 composite did not leave canonical range")
    print(
        "PASS K1 retained/unphased censuses 327/704 and 435/704, "
        "opposite-sheet witness; K2 same-offset and K3 range kills"
    )


def T(value: int) -> int:
    return (3 * value + 1) // 2 if value & 1 else value // 2


def parity_prefix(value: int, length: int) -> tuple[int, ...]:
    bits = []
    for _ in range(length):
        bits.append(value & 1)
        value = T(value)
    return tuple(bits)


@functools.lru_cache(maxsize=None)
def residue_bruteforce(bits: tuple[int, ...]) -> int:
    modulus = 1 << len(bits)
    matches = [value for value in range(modulus) if parity_prefix(value, len(bits)) == bits]
    if len(matches) != 1:
        fail(f"parity cylinder has {len(matches)} residues for {bits}")
    return matches[0]


def check_boundary_desert() -> None:
    instances = 0
    for length in range(1, 8):
        for mask in range(1 << length):
            prefix = tuple((mask >> i) & 1 for i in range(length))
            for width in range(1, 5):
                bits = list(prefix)
                etas = []
                for _ in range(width):
                    N = len(bits)
                    residue = residue_bruteforce(tuple(bits))
                    endpoint = residue
                    for _ in range(N):
                        endpoint = T(endpoint)
                    bits.append(endpoint & 1)
                    extended = residue_bruteforce(tuple(bits))
                    etas.append((extended - residue) // (1 << N))
                N = len(bits)
                residue = residue_bruteforce(tuple(bits))
                endpoint = residue
                for _ in range(N):
                    endpoint = T(endpoint)
                bits.append(1 - (endpoint & 1))
                extended = residue_bruteforce(tuple(bits))
                etas.append((extended - residue) // (1 << N))
                if etas != [0] * width + [1]:
                    fail("brute inverse-cylinder boundary desert failed")
                instances += 1
    print(
        f"PASS K4 by brute inverse-cylinder enumeration on {instances} "
        "(prefix,width) inputs"
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pin", default=PIN)
    args = parser.parse_args()
    page = git_text(args.pin, PAGE)
    check_drift_and_twist(page)
    check_floors()
    check_workshop_kills()
    check_boundary_desert()
    print("LOT_D_RESULT=refuted-as-stated")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (AssertionError, subprocess.CalledProcessError, ValueError) as error:
        print(f"FAIL: {error}")
        sys.exit(1)
