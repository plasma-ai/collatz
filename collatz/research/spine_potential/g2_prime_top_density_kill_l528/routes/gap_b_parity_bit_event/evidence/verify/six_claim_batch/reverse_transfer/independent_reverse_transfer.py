#!/usr/bin/env python3
"""Independent exact attack on (T6)'s GAP-window transfer.

This does not import or line-port either frozen verifier.  It enumerates depth
words in reverse binary order, constructs each cylinder residue by repeatedly
trying the two possible high-bit lifts and running the actual shortcut orbit,
and computes the band carry from its closed deposit sum rather than its forward
recurrence.  Python arbitrary-precision integers are the only arithmetic.

Rerun from the worktree root:
  python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_b_parity_bit_event/evidence/verify/six_claim_batch/reverse_transfer/independent_reverse_transfer.py --max-blocks 9
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product


def step(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def realizes(seed: int, word: list[int]) -> bool:
    x = seed
    for letter in word:
        if (x & 1) != letter:
            return False
        x = step(x)
    return True


def orbit_lift(word: list[int]) -> int:
    """Least residue mod 2^len(word), found by two-lift orbit trials."""
    residue = 0
    for k in range(len(word)):
        candidates = (residue + (1 << k), residue)  # high lift first
        good = [a for a in candidates if realizes(a, word[: k + 1])]
        assert len(good) == 1, (k, residue, good)
        residue = good[0]
    assert 0 <= residue < (1 << len(word))
    assert realizes(residue, word)
    return residue or (1 << len(word))


def tape(depths: tuple[int, ...], blocks: int, extra_ones: int = 0,
         following_gap: bool = False) -> list[int]:
    out: list[int] = []
    for d in depths[:blocks]:
        out.extend([1] * d)
        out.append(0)
    out.extend([1] * extra_ones)
    if following_gap:
        out.append(0)
    return out


def iterate(seed: int, steps: int) -> int:
    x = seed
    for _ in range(steps):
        x = step(x)
    return x


def closed_band(depths: tuple[int, ...], n: int) -> tuple[int, int, int, int]:
    """Return D,H,C,b using a closed sum, never the author's recurrence."""
    D = sum(depths[:n])
    H_prefix = [0]
    for r in range(1, n + 1):
        H_prefix.append(sum(1 + depths[i] for i in range(1, r + 1)))
    C = 0
    for r in range(n):
        later_depth = sum(depths[r + 1 : n])
        C += (3**later_depth) * (1 << H_prefix[r])
    H = H_prefix[n]
    P = 3**D
    b = (C * pow(1 << H, -1, P)) % P
    return D, H, C, b


@dataclass(frozen=True)
class Row:
    depths: tuple[int, ...]
    n: int
    position: int
    b: int
    gap_bit: int
    g: int
    wrong_left: int
    twin_numerator_divisible: bool
    twin_g: int | None


def check_row(depths: tuple[int, ...], n: int) -> Row:
    d = depths[n]
    prefix = tape(depths, n)
    augmented = tape(depths, n, extra_ones=d)
    next_prefix = tape(depths, n, extra_ones=d, following_gap=True)
    plain = orbit_lift(prefix)
    aug = orbit_lift(augmented)
    nxt = orbit_lift(next_prefix)
    L = len(prefix)
    position = L + d
    assert (aug - plain) % (1 << L) == 0
    t = (aug - plain) // (1 << L)
    assert 0 <= t < (1 << d)
    assert (nxt - aug) % (1 << position) == 0
    s = (nxt >> position) & 1
    assert nxt == aug + s * (1 << position)

    D, H, _, b = closed_band(depths, n)
    assert L + d == depths[0] + H
    P = 3**D
    x = iterate(plain, L)
    numerator = x + 1 + P * t
    assert numerator % (1 << d) == 0
    g = numerator // (1 << d)
    assert g == b
    assert ((b & 1) == 0) == (s == 1)

    twin_num = x - 1 + P * t
    twin_ok = twin_num % (1 << d) == 0
    twin_g = twin_num // (1 << d) if twin_ok else None
    wrong_left = (nxt >> (position - 1)) & 1
    return Row(depths, n, position, b, s, g, wrong_left, twin_ok, twin_g)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-blocks", type=int, default=9)
    args = ap.parse_args()
    assert 3 <= args.max_blocks <= 12

    rows: list[Row] = []
    words = 0
    # Opposite direction from the frozen forward mask walk: 2 precedes 1.
    for length in range(args.max_blocks, 2, -1):
        for depths in product((2, 1), repeat=length):
            words += 1
            for n in range(length - 2, 0, -1):
                rows.append(check_row(depths, n))

    left = next(
        r for r in rows
        if (((r.b & 1) == 0) != (r.wrong_left == 1))
    )
    twin = next(r for r in rows if (not r.twin_numerator_divisible) or r.twin_g != r.b)
    both = {r.gap_bit for r in rows}
    assert both == {0, 1}
    print(
        "SUBJECT E INDEPENDENT REVERSE TRANSFER PASS: "
        f"words={words} rows={len(rows)} gap_bits={sorted(both)}"
    )
    print(
        "OFF_BY_ONE RED WITNESS: "
        f"depths={left.depths} N={left.n} true_position={left.position} "
        f"b={left.b} true_gap_bit={left.gap_bit} left_bit={left.wrong_left}"
    )
    print(
        "SIGN-FLIP RED WITNESS: "
        f"depths={twin.depths} N={twin.n} b={twin.b} "
        f"twin_divisible={twin.twin_numerator_divisible} twin_g={twin.twin_g}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
