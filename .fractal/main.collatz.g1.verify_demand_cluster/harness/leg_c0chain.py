#!/usr/bin/env python3
"""Independent exact-arithmetic attack on C0CHAIN.

The author's residue leg uses the closed carry recurrence.  This leg instead
lifts the unique residue one binary digit at a time and decides each lift by
raw shortcut-orbit simulation.  It also constructs and decodes an explicit
self-delimiting pair code.

No floating point or third-party package is used.  An exit of zero means every
positive check and every expected mutation rejection occurred; it does *not*
turn the finite tests into an asymptotic proof.
"""

from __future__ import annotations

from dataclasses import dataclass


CHECKS = 0
FAILURES = 0


def check(name: str, condition: bool, detail: object = "") -> None:
    global CHECKS, FAILURES
    CHECKS += 1
    if not condition:
        FAILURES += 1
    print(("PASS " if condition else "FAIL ") + name +
          (f" -- {detail}" if detail != "" else ""))


def shortcut_prefix(seed: int, length: int) -> tuple[int, ...]:
    x = seed
    out: list[int] = []
    for _ in range(length):
        bit = x & 1
        out.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    return tuple(out)


def lifted_residues(word: tuple[int, ...]) -> list[int]:
    """Return R_0,...,R_N by binary lifting, with no carry recurrence."""
    residues = [0]
    r = 0
    for k in range(len(word)):
        target = word[: k + 1]
        candidates = (r, r + (1 << k))
        matches = [u for u in candidates if shortcut_prefix(u, k + 1) == target]
        if len(matches) != 1:
            raise AssertionError((k, target, candidates, matches))
        r = matches[0]
        residues.append(r)
    return residues


def gamma(n: int) -> str:
    """Elias gamma code for a positive integer."""
    if n < 1:
        raise ValueError(n)
    bits = f"{n:b}"
    return "0" * (len(bits) - 1) + bits


def gamma_decode(bits: str, pos: int) -> tuple[int, int]:
    zeros = 0
    while pos + zeros < len(bits) and bits[pos + zeros] == "0":
        zeros += 1
    if pos + zeros >= len(bits):
        raise ValueError("truncated gamma code")
    end = pos + 2 * zeros + 1
    if end > len(bits):
        raise ValueError("truncated gamma payload")
    return int(bits[pos + zeros:end], 2), end


def pair_code(n: int, r: int) -> str:
    """Prefix code gamma(n), gamma(bit_length(r)+1), fixed-length r."""
    if n < 1 or r < 0 or r >= 1 << n:
        raise ValueError((n, r))
    ell = r.bit_length()
    payload = "" if ell == 0 else f"{r:0{ell}b}"
    return gamma(n) + gamma(ell + 1) + payload


def pair_decode(bits: str) -> tuple[int, int]:
    n, pos = gamma_decode(bits, 0)
    ell_plus_one, pos = gamma_decode(bits, pos)
    ell = ell_plus_one - 1
    if pos + ell != len(bits):
        raise ValueError("wrong payload length")
    r = 0 if ell == 0 else int(bits[pos:], 2)
    return n, r


def main() -> int:
    # Exhaustive small-cylinder bijection by the disjoint lift direction.
    for n in range(1, 11):
        words: dict[tuple[int, ...], int] = {}
        for r in range(1 << n):
            word = shortcut_prefix(r, n)
            lifted = lifted_residues(word)[-1]
            words[word] = lifted
            if lifted != r:
                break
        check(
            f"binary lifting gives every residue exactly once at N={n}",
            len(words) == (1 << n) and all(v < (1 << n) for v in words.values()),
            {"words": len(words)},
        )

    seeds = list(range(0, 257))
    bad_stabilization: list[tuple[int, int, int]] = []
    for m in seeds:
        word = shortcut_prefix(m, 20)
        residues = lifted_residues(word)
        for n, r in enumerate(residues[1:], start=1):
            expected_equal = (1 << n) > m
            if (r == m) != expected_equal:
                bad_stabilization.append((m, n, r))
                break
    check(
        "R_N=M iff 2^N>M on seeds 0..256 (direct lifted residues)",
        not bad_stabilization,
        {"mismatches": bad_stabilization[:3]},
    )

    boundary_rows = []
    for exponent in (12, 16):
        for delta in (1, 3, 5):
            m = (1 << exponent) - delta
            residues = lifted_residues(shortcut_prefix(m, exponent + 3))
            boundary_rows.append(
                {
                    "seed": f"2^{exponent}-{delta}",
                    "R_before": residues[exponent - 1],
                    "R_at": residues[exponent],
                    "R_after": residues[exponent + 1],
                    "threshold_ok": residues[exponent] == m,
                }
            )
    check(
        "standing boundary family stabilizes at its exact bit threshold",
        all(row["threshold_ok"] for row in boundary_rows),
        boundary_rows,
    )

    # Explicit prefix-code accounting.  For N>=2, this particular code obeys
    # 2^L <= (R+1) N^8 on an exhaustive cylinder range.  This is the exact
    # power form of L <= log2(R+1)+8 log2 N.
    code_bad: list[tuple[int, int, int]] = []
    decode_bad: list[tuple[int, int]] = []
    for n in range(1, 13):
        for r in range(1 << n):
            code = pair_code(n, r)
            if pair_decode(code) != (n, r):
                decode_bad.append((n, r))
            if n >= 2 and (1 << len(code)) > (r + 1) * n**8:
                code_bad.append((n, r, len(code)))
    check("the explicit pair code round-trips on all cylinders N<=12",
          not decode_bad, decode_bad[:3])
    check(
        "for N>=2 its exact length satisfies L<=log2(R+1)+8log2N",
        not code_bad,
        code_bad[:3],
    )

    # Refutation input: as filed, no additive constant or N>=2 fence exists.
    # At N=1,R=0 the right side is exactly zero for every a.  A prefix-free
    # universal machine cannot have an empty program: an empty domain word is
    # a prefix of every other program and would leave no universal domain.
    # Thus K("0")>=1, while the filed right side is 0.
    n, r = 1, 0
    filed_rhs_power = (r + 1) * n**1000  # 2^(log2(r+1)+a log2 n), any a.
    explicit_length = len(pair_code(n, r))
    check(
        "FAILING INPUT detected for the filed all-N coding inequality",
        filed_rhs_power == 1 and explicit_length > 0,
        {
            "input": "N=1, R_1=0 (the all-zero word, realized by M=0)",
            "filed_rhs_bits": 0,
            "universal_prefix_free_K_lower_bound": 1,
            "explicit_pair_code_bits": explicit_length,
            "repair": "add O(1), use log2(N+1), or state N>=2",
        },
    )

    # Mutation controls.
    word_one = (1,)
    true_r = lifted_residues(word_one)[-1]
    zero_carry_mutation_r = 0
    check(
        "zero-carry mutation is rejected",
        true_r != zero_carry_mutation_r,
        {
            "failing_input": "word=(1), N=1",
            "direct_residue": true_r,
            "C_N=0 mutation": zero_carry_mutation_r,
        },
    )
    m, n = 8, 3
    r_at = lifted_residues(shortcut_prefix(m, n))[-1]
    check(
        "non-strict stabilization-threshold mutation is rejected",
        (1 << n) >= m and r_at != m,
        {
            "failing_input": "M=8,N=3",
            "wrong_mutation": "2^N>=M implies R_N=M",
            "R_N": r_at,
        },
    )

    print(f"CHECKS={CHECKS} FAILURES={FAILURES}")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    raise SystemExit(main())
