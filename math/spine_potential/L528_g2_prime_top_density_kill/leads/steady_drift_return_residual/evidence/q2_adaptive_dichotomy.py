#!/usr/bin/env python3
"""Exact checks for Q2 adaptive-modulus factorisation and saturation.

Usage:
    python3 q2_adaptive_dichotomy.py [OUTPUT_JSON]

The optional output path defaults beside this script.  Stdlib only.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from pathlib import Path


def v2(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length() - 1


def constants(word: tuple[int, ...]) -> tuple[int, int, int]:
    n = dsum = b = 0
    for d in word:
        b = pow(3, d) * b + (1 << (n + d))
        n += d + 1
        dsum += d
    return n, dsum, b


def cylinder(word: tuple[int, ...]) -> tuple[int, int]:
    n, dsum, b = constants(word)
    mod = 1 << n
    return (-b * pow(pow(3, dsum), -1, mod)) % mod, mod


def run_blocks(z0: int, word: tuple[int, ...]) -> int:
    z = z0
    for d in word:
        if v2(z) != d:
            raise AssertionError("depth mismatch")
        num = pow(3, d) * z + (1 << d)
        den = 1 << (d + 1)
        if num % den:
            raise AssertionError("nonintegral block")
        z = num // den
    return z


def crt_pair(a: int, m: int, b: int, n: int) -> tuple[int, int]:
    """CRT for coprime positive moduli, including modulus 1."""
    if math.gcd(m, n) != 1:
        raise ValueError("moduli not coprime")
    if m == 1:
        return b % n, n
    if n == 1:
        return a % m, m
    k = ((b - a) * pow(m, -1, n)) % n
    return (a + m * k) % (m * n), m * n


def seed_in_cylinder(word: tuple[int, ...], a: int, odd_mod: int) -> int:
    c, two_n = cylinder(word)
    z, mod = crt_pair(c, two_n, a, odd_mod)
    if z <= 0:
        z += mod
    return z


def effective_modulus(dsum: int, m: int, h: int) -> tuple[int, int]:
    e = max(m - dsum, 0)
    return h * pow(3, e), e


def decode_terminal(t: int, n: int, dsum: int, bcarry: int, m: int, h: int) -> int:
    e_mod, e = effective_modulus(dsum, m, h)
    if h == 1:
        a_h = 0
    else:
        a_h = ((pow(2, n, h) * (t % h) - (bcarry % h)) * pow(pow(3, dsum, h), -1, h)) % h

    three_e = pow(3, e)
    if e == 0:
        a_3 = 0
    else:
        three_m = pow(3, m)
        c3 = (bcarry * pow(pow(2, n, three_m), -1, three_m)) % three_m
        delta = ((t % three_m) - c3) % three_m
        three_d = pow(3, dsum)
        if delta % three_d:
            raise AssertionError("terminal residue lies outside its image coset")
        a_3 = ((delta // three_d) * pow(2, n, three_e)) % three_e

    a, mod = crt_pair(a_h, h, a_3, three_e)
    if mod != e_mod:
        raise AssertionError("effective modulus mismatch")
    return a


def sample_residues(mod: int) -> list[int]:
    if mod <= 243:
        return list(range(mod))
    out = {0, 1, 2, 3, mod // 3, mod // 2, mod - 3, mod - 2, mod - 1}
    x = 29
    for _ in range(18):
        x = (1664525 * x + 1013904223) % mod
        out.add(x)
    return sorted(out)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("q2_adaptive_dichotomy_report.json"),
    )
    args = parser.parse_args()

    words = [
        w
        for length in range(1, 8)
        for w in itertools.product((2, 3), repeat=length)
    ]
    hs = (1, 5, 7, 11, 25, 35, 55)

    checks = 0
    decoder_cells = 0
    exhaustive_image_cells = 0
    fixed_three_forgetting_pairs = 0
    compatible_transcripts = 0
    mixed_suffix_checks = 0
    precision_mutant_failures = 0
    suffix_mutant_failures = 0
    digest = hashlib.sha256()

    for word in words:
        n, dsum, bcarry = constants(word)
        # Include fixed, boundary, and growing triadic precisions.
        m_values = sorted({0, 1, 2, 3, max(dsum - 1, 0), dsum, dsum + 1, dsum + 3})
        for m in m_values:
            three_m = pow(3, m)
            for h in hs:
                q = three_m * h
                eff, e = effective_modulus(dsum, m, h)
                residues = sample_residues(eff)
                outputs: set[int] = set()
                for a in residues:
                    z0 = seed_in_cylinder(word, a, eff)
                    z_j = run_blocks(z0, word)
                    t = z_j % q
                    decoded = decode_terminal(t, n, dsum, bcarry, m, h)
                    if decoded != z0 % eff or decoded != a % eff:
                        raise AssertionError("effective-seed decoder mismatch")

                    s = min(m, dsum)
                    if s:
                        three_s = pow(3, s)
                        c_s = (bcarry * pow(pow(2, n, three_s), -1, three_s)) % three_s
                        if t % three_s != c_s:
                            raise AssertionError("wrong terminal image coset")

                    # Direct re-encoding from the decoded seed residue.
                    predicted = ((pow(3, dsum, q) * decoded + bcarry) * pow(pow(2, n, q), -1, q)) % q
                    if predicted != t:
                        raise AssertionError("terminal re-encoding mismatch")
                    outputs.add(t)
                    checks += 3
                    decoder_cells += 1

                    # Mutation: claim one extra triadic seed digit survives.
                    # The available quotient has only e base-3 digits, so its
                    # fabricated next digit is zero.  Actual seeds detect this.
                    three_extra = pow(3, e + 1)
                    if m == 0:
                        fake_extra = 0
                    else:
                        c3 = (bcarry * pow(pow(2, n, three_m), -1, three_m)) % three_m
                        delta = (t % three_m - c3) % three_m
                        if delta % pow(3, min(dsum, m)):
                            raise AssertionError("internal mutation setup failure")
                        fake_extra = ((delta // pow(3, min(dsum, m))) * pow(2, n, three_extra)) % three_extra
                    if fake_extra != z0 % three_extra:
                        precision_mutant_failures += 1

                    digest.update(
                        f"{word}|{m}|{h}|{eff}|{a}|{z0}|{z_j}|{t}|{decoded}\n".encode()
                    )

                if len(residues) == eff:
                    if len(outputs) != eff:
                        raise AssertionError("wrong exact terminal image size")
                    exhaustive_image_cells += eff

                # When m <= D, changing the seed by a cylinder-preserving
                # multiple with a new mod-3^m value leaves terminal mod 3^m
                # unchanged: exact fixed-triadic forgetting.
                if m > 0 and m <= dsum:
                    c, two_n = cylinder(word)
                    z_a = c if c > 0 else two_n
                    z_b = z_a + two_n
                    t_a = run_blocks(z_a, word) % three_m
                    t_b = run_blocks(z_b, word) % three_m
                    if t_a != t_b:
                        raise AssertionError("fixed triadic seed did not disappear")
                    fixed_three_forgetting_pairs += 1

        # A compatible adaptive transcript across three unrelated odd
        # moduli.  Decode target classes all come from the same chosen a.
        schedules = ((dsum + 1, 5), (max(dsum - 2, 0), 7), (dsum + 3, 11))
        effective = [effective_modulus(dsum, m, h)[0] for m, h in schedules]
        common_mod = math.lcm(*effective)
        a_common = (17 * len(word) + sum(word)) % common_mod
        z0 = seed_in_cylinder(word, a_common, common_mod)
        z_j = run_blocks(z0, word)
        for (m, h), eff in zip(schedules, effective):
            q = pow(3, m) * h
            decoded = decode_terminal(z_j % q, n, dsum, bcarry, m, h)
            if decoded != z0 % eff:
                raise AssertionError("compatible transcript failed")
            checks += 1
        compatible_transcripts += 1

    # Mixed 2^a * odd readers: a supplied future suffix determines the 2-part
    # of the terminal state.  Check every split of all words through length 8.
    for total_len in range(2, 9):
        for full in itertools.product((2, 3), repeat=total_len):
            c_full, mod_full = cylinder(full)
            z0 = c_full if c_full > 0 else mod_full
            for split in range(1, total_len):
                prefix = full[:split]
                suffix = full[split:]
                z_mid = run_blocks(z0, prefix)
                c_suffix, mod_suffix = cylinder(suffix)
                if z_mid % mod_suffix != c_suffix:
                    raise AssertionError("future suffix failed to determine 2-part")
                mixed_suffix_checks += 1
                checks += 1
                # Mutation: shift the suffix class by one bit.
                bad = (c_suffix + (mod_suffix >> 1)) % mod_suffix
                if z_mid % mod_suffix != bad:
                    suffix_mutant_failures += 1

    if precision_mutant_failures == 0:
        raise AssertionError("effective-precision mutation escaped")
    if suffix_mutant_failures == 0:
        raise AssertionError("future-cylinder mutation escaped")

    # Finite exhibits for the coherent-tower lemma (the proof is in prose).
    integer_n = 137
    integer_chain = [pow(5, j) for j in range(1, 8)]
    integer_residues = [integer_n % e for e in integer_chain]
    if integer_residues[-1] != integer_n:
        raise AssertionError("integer tower failed to stabilize")
    minus_one_residues = [e - 1 for e in integer_chain]
    if not all(b % a == (a - 1) % a for a, b in zip(integer_chain, minus_one_residues[1:])):
        raise AssertionError("noninteger coherent tower setup failed")

    report = {
        "verdict": "PASS",
        "scope": {
            "word_lengths": [1, 7],
            "word_count": len(words),
            "h_values": list(hs),
            "triadic_exponents": "{0,1,2,3,D-1,D,D+1,D+3} after deduplication",
            "mixed_total_block_lengths": [2, 8],
            "arithmetic": "exact Python integers",
        },
        "checks": checks,
        "decoder_cells": decoder_cells,
        "exhaustive_image_cells": exhaustive_image_cells,
        "fixed_three_forgetting_pairs": fixed_three_forgetting_pairs,
        "compatible_adaptive_transcripts": compatible_transcripts,
        "mixed_suffix_checks": mixed_suffix_checks,
        "mutations": {
            "effective_precision_plus_one_detected": precision_mutant_failures,
            "future_suffix_class_shift_detected": suffix_mutant_failures,
        },
        "coherent_tower_exhibits": {
            "integer": integer_n,
            "moduli": integer_chain,
            "integer_residues": integer_residues,
            "minus_one_residues": minus_one_residues,
        },
        "sha256_of_checked_rows": digest.hexdigest(),
        "claim_not_checked": (
            "Finite checks do not prove the coherent-tower limit lemma, do not "
            "wall nonlocal Archimedean coupling, and do not prove P5."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(
        f"PASS q2: {checks} checks, {decoder_cells} decoder cells, "
        f"{compatible_transcripts} compatible transcripts"
    )
    print(args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

