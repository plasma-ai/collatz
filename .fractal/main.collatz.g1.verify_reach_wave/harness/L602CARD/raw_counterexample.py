#!/usr/bin/env python3
"""Independent exact-integer attack on L602 Lemma C.

This deliberately does not import or translate any author evidence code.  It
constructs the parity word from the schedule, scans its runs, and evaluates the
record/clearance definitions directly.  A second, independent finite-telescope
check exercises the required Mersenne boundary seeds.
"""

from __future__ import annotations

import argparse
from fractions import Fraction


def schedule_block(i: int) -> tuple[int, int]:
    """The positive K=1 schedule d_i=i+1, g_i=2i+1."""
    return i + 1, 2 * i + 1


def scan_blocks(count: int) -> tuple[list[int], list[int], list[int]]:
    """Generate the raw word and recover anchors/depths/scores by scanning."""
    word: list[int] = []
    for i in range(count):
        d, g = schedule_block(i)
        word.extend([1] * d)
        word.extend([0] * g)

    anchors: list[int] = []
    depths: list[int] = []
    t = 0
    while t < len(word):
        if word[t] == 0:
            t += 1
            continue
        start = t
        while t < len(word) and word[t] == 1:
            t += 1
        anchors.append(start)
        depths.append(t - start)
    scores = [3 * d - 2 * r for r, d in zip(anchors, depths)]
    return anchors, depths, scores


def clearance(
    anchors: list[int], depths: list[int], anchor_index: int
) -> int:
    """Raw L577(B) clearance, with a long finite suffix.

    For this schedule the accompanying symbolic difference certificate proves
    the first later anchor is the global maximizer, so truncation cannot hide a
    larger later value.
    """
    exit_time = anchors[anchor_index] + depths[anchor_index]
    return max(
        [0]
        + [
            3 * depths[j] - 2 * (anchors[j] - exit_time)
            for j in range(anchor_index + 1, len(anchors))
        ]
    )


def collatz_parities(seed: int, steps: int) -> list[int]:
    """Parity word for T(x)=x/2 or (3x+1)/2, using exact integers."""
    x = seed
    bits: list[int] = []
    for _ in range(steps):
        bit = x & 1
        bits.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    return bits


def complete_one_runs(bits: list[int]) -> list[tuple[int, int]]:
    """Return (start,length) for one-runs whose terminating zero is present."""
    runs: list[tuple[int, int]] = []
    t = 0
    while t < len(bits):
        if bits[t] == 0:
            t += 1
            continue
        start = t
        while t < len(bits) and bits[t] == 1:
            t += 1
        if t < len(bits):
            runs.append((start, t - start))
    return runs


def finite_block_identity(seed: int, steps: int = 192) -> tuple[int, int]:
    """Check per-one and per-run evaluations of the telescope contribution.

    Returns the number of complete blocks and whether the deliberately wrong
    Y+X mutation was rejected.  Fractions are exact; no floating point occurs.
    """
    bits = collatz_parities(seed, steps)
    runs = complete_one_runs(bits)
    assert runs and runs[0][0] == 0  # all mandated skeletons are odd

    one_sum = Fraction(0)
    run_sum = Fraction(0)
    mutated_sum = Fraction(0)
    ones_before = 0
    for start, depth in runs:
        # Recount ones before the run independently from the raw parity word.
        ones_before = sum(bits[:start])
        for k in range(start, start + depth):
            order_after = sum(bits[: k + 1])
            one_sum += Fraction(2**k, 3**order_after)
        y = Fraction(2**start, 3**ones_before)
        x = Fraction(2 ** (start + depth), 3 ** (ones_before + depth))
        run_sum += y - x
        mutated_sum += y + x
    assert one_sum == run_sum
    return len(runs), int(mutated_sum != one_sum)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--expect-card",
        action="store_true",
        help="exit nonzero when the card's un-floored affine claim is false",
    )
    args = parser.parse_args()

    anchors, depths, scores = scan_blocks(28)
    assert anchors == [(3 * i * i + i) // 2 for i in range(28)]
    assert depths == [i + 1 for i in range(28)]
    assert scores == [-3 * i * i + 2 * i + 3 for i in range(28)]
    # B_i-B_{i+1}=6i+1>0: every anchor is a future record (pd).
    assert all(scores[i] > scores[i + 1] for i in range(27))

    raw_q = [clearance(anchors, depths, i) for i in range(4, 17)]
    # For future offset k>=1, the unfloored clearance candidate is
    # i(5-6k)-3k^2+2k+5.  Its k-increment is -6i-6k-1<0, so k=1 is the
    # global maximum and Q_i=max(0,4-i).
    assert raw_q == [max(0, 4 - i) for i in range(4, 17)] == [0] * 13

    # Card parameters: M=3, p_0=1, psi_0=3; with no same-period later
    # residue, sigma*=2p_0+psi_0-2M=-1.
    sigma_star = -1
    card_affine_possible = any(
        raw_q[j + 1] - raw_q[j] == sigma_star for j in range(len(raw_q) - 1)
    )

    print("L602 Lemma C raw-definition counterexample")
    print("schedule: K=1, d_n=n+1, g_n=2n+1 (all terms positive; A=1>0)")
    print("score: B_n=-3*n^2+2*n+3; B_n-B_(n+1)=6*n+1>0, so every anchor is pd")
    print("future-offset candidate: n*(5-6*k)-3*k^2+2*k+5; maximum at k=1")
    print("raw clearance: Q_n=max(0,4-n)=0 for every n>=4")
    print("card slope: sigma*(0)=2*1+3-2*3=-1")
    print("there is no constant tau with 0=-n+tau for all sufficiently large n")

    mutation_rejections = 0
    for exponent in (64, 96, 128):
        for delta in (1, 3, 5):
            seed = 2**exponent - delta
            blocks, rejected = finite_block_identity(seed)
            mutation_rejections += rejected
            print(
                f"saturation seed 2^{exponent}-{delta}: "
                f"{blocks} complete runs; exact per-one=per-run; Y+X mutation rejected={bool(rejected)}"
            )
    assert mutation_rejections == 9
    print("exact arithmetic: Python integers and fractions.Fraction only")

    if card_affine_possible:
        print("UNEXPECTED: sampled raw clearances admit the card slope")
        return 2
    if args.expect_card:
        print("FAIL: L602 Lemma C's un-floored eventual affine equality is false")
        return 1
    print("COUNTEREXAMPLE_CONFIRMED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
