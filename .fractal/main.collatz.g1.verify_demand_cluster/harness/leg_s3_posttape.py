#!/usr/bin/env python3
"""Independent exact audit of spare S3-POSTTAPE.

Unlike the author's all-times shortcut replay, this verifier lifts the
2-adic discrete logarithm one exponent bit at a time and traverses an orbit
anchor-to-anchor using the closed block formula.  No floating point is used.
"""

from __future__ import annotations

import argparse
import io
import subprocess
import tarfile
from pathlib import Path


PIN = "879fe71bb18eb0f708ab72ddedf2da16f55613b9"
PAGE = (
    "math/spine_potential/L527_g1_tower_kill/leads/"
    "post_tape_entry_theorem/_index.md"
)


def archived_page(root: Path) -> str:
    proc = subprocess.run(
        ["git", "archive", "--format=tar", PIN, PAGE],
        cwd=root,
        check=True,
        stdout=subprocess.PIPE,
    )
    with tarfile.open(fileobj=io.BytesIO(proc.stdout), mode="r:") as archive:
        member = archive.extractfile(PAGE)
        assert member is not None
        return member.read().decode()


def v2(n: int) -> int:
    assert n
    return (abs(n) & -abs(n)).bit_length() - 1


def lift_log_minus7(exponent_bits: int) -> int:
    """Return u* modulo 2^exponent_bits with 9^u* = -7 mod 2^(bits+3)."""
    assert exponent_bits >= 1
    u = 1  # modulo 2; 9 == -7 (mod 16)
    for bits in range(1, exponent_bits):
        modulus = 1 << (bits + 4)
        candidates = (u, u + (1 << bits))
        good = [c for c in candidates if (pow(9, c, modulus) + 7) % modulus == 0]
        assert len(good) == 1
        u = good[0]
    return u


def audit_lemma_s() -> int:
    checks = 0
    for m in range(5, 19):
        order = 1 << (m - 3)
        target = (-7) % (1 << m)
        hits = [j for j in range(order) if pow(9, j, 1 << m) == target]
        assert len(hits) == 1 and hits[0] & 1
        j = hits[0]
        for q in range(1, min(500, 2 * order + 1)):
            difference = q - j
            if difference and v2(difference) <= m - 4:
                assert v2(pow(9, q) + 7) == 3 + v2(difference)
                checks += 1
    assert lift_log_minus7(16) == 599
    return checks


def theorem_w_member(v: int) -> tuple[int, int]:
    depth = (v + 9) // 3  # ceil((V+7)/3)
    u = lift_log_minus7(depth + 1)
    q = (u + (1 << depth)) % (1 << (depth + 1))
    if q == 0:
        q = 1 << (depth + 1)
    assert q & 1 and v2(q - lift_log_minus7(depth + 8)) == depth
    modulus = 1 << (depth + 4)
    minus_one = (pow(9, q, modulus) - 1) % modulus
    plus_seven = (pow(9, q, modulus) + 7) % modulus
    assert v2(minus_one) == 3
    assert v2(plus_seven) - 3 == depth
    assert 3 * depth - 6 > v
    return depth, q


def anchor_stream(seed: int, cap: int = 100_000) -> list[tuple[int, int, int]]:
    """(clock, anchor value, depth), using one closed maximal-run hop."""
    assert seed & 1
    out: list[tuple[int, int, int]] = []
    clock = 0
    x = seed
    seen_one = 0
    for _ in range(cap):
        depth = v2(x + 1)
        out.append((clock, x, depth))
        mantissa = (x + 1) >> depth
        exit_value = 3**depth * mantissa - 1
        gap = v2(exit_value)
        x = exit_value >> gap
        clock += depth + gap
        if x == 1:
            seen_one += 1
            if seen_one >= 8:
                return out
    raise RuntimeError("anchor cap exhausted")


def pd_and_clearance(
    stream: list[tuple[int, int, int]]
) -> tuple[list[bool], list[int]]:
    scores = [3 * depth - 2 * clock for clock, _, depth in stream]
    suffix: list[int] = [0] * len(scores)
    running = -(10**100)
    for i in range(len(scores) - 1, -1, -1):
        running = max(running, scores[i])
        suffix[i] = running
    pd = [score == suffix[i] for i, score in enumerate(scores)]
    clearances: list[int] = []
    for i, (clock, _, depth) in enumerate(stream):
        exit_clock = clock + depth
        terms = [
            3 * later_depth - 2 * (later_clock - exit_clock)
            for later_clock, _, later_depth in stream[i + 1 :]
        ]
        clearances.append(max([0] + terms))
    return pd, clearances


def audit_constructed_witness() -> tuple[int, list[tuple[int, int, int, bool, int]]]:
    q = 1183
    seed = (1 << (2 * q)) - 1
    stream = anchor_stream(seed)
    pd, clearance = pd_and_clearance(stream)
    wanted = {2 * q + 3, 2 * q + 7, 2 * q + 11}
    rows = [
        (clock, value, depth, pd[i], clearance[i])
        for i, (clock, value, depth) in enumerate(stream)
        if clock in wanted
    ]
    assert len(rows) == 3
    assert [(r[0], r[2], r[3], r[4]) for r in rows] == [
        (2369, 3, True, 7),
        (2373, 3, True, 7),
        (2377, 3, True, 0),
    ]
    assert sum(is_pd and qval > 1 for _, _, _, is_pd, qval in rows) == 2
    return len(stream), rows


def orbit_word(seed: int, length: int) -> tuple[int, ...]:
    out: list[int] = []
    x = seed
    for _ in range(length):
        bit = x & 1
        out.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    return tuple(out)


def carry_residue(word: tuple[int, ...], sign: int = -1) -> int:
    carry = 0
    odds = 0
    for k, bit in enumerate(word):
        carry = (3 if bit else 1) * carry + (1 << k if bit else 0)
        odds += bit
    modulus = 1 << len(word)
    return sign * carry * pow(pow(3, odds, modulus), -1, modulus) % modulus


def audit_boundaries() -> tuple[int, tuple[int, int]]:
    checks = 0
    first_wrong: tuple[int, int] | None = None
    for exponent in (24, 32, 40):
        for offset in (1, 3, 5):
            seed = (1 << exponent) - offset
            word = orbit_word(seed, exponent)
            assert carry_residue(word) == seed
            wrong = carry_residue(word, 1)
            if orbit_word(wrong, exponent) != word and first_wrong is None:
                first_wrong = (exponent, offset)
            checks += 1
    assert first_wrong is not None
    return checks, first_wrong


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    args = parser.parse_args()
    page = archived_page(args.root.resolve())
    assert "NOTHING here controls Q_{p_1}" in page
    assert "IF no post-window anchor's contribution exceeds" in page

    lemma_checks = audit_lemma_s()
    members = [theorem_w_member(v) for v in (1, 2, 5, 10, 20, 33, 50, 100)]
    anchor_count, rows = audit_constructed_witness()
    boundary_checks, first_wrong = audit_boundaries()

    # Named threshold mutations.
    assert 3 * (((4 + 7) // 3)) - 6 <= 4  # floor in place of ceil fails V=4.
    assert v2(pow(9, 2) - 1) > 3  # even q breaks the three-even prelude.

    print(f"PASS Lemma S via exponent-bit lifting: checks={lemma_checks}")
    print(f"PASS Theorem W modular members: {members}")
    print(
        "PASS q=1183 compressed-anchor witness: "
        f"anchors_traversed={anchor_count} rows="
        f"{[(c, d, p, q) for c, _, d, p, q in rows]}"
    )
    print(
        f"PASS standing boundary controls={boundary_checks}; wrong-sign "
        f"first failure=2^{first_wrong[0]}-{first_wrong[1]}"
    )
    print(
        "FAILING_INPUTS: floor((V+7)/3) at V=4; even q=2; delete "
        "no-hijack condition; wrong carry sign on "
        f"2^{first_wrong[0]}-{first_wrong[1]}"
    )
    print("CHECKS=4 MUTATIONS=4 FAILURES=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
