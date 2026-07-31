#!/usr/bin/env python3
"""Re-runnable dead-route probes for the corner return system.

Probe 1 (no forbidden reset transition): walk every odd seed below the census
bound on the literal plus shortcut map, extract each seed's maximal sustaining
return chain, and count consecutive reset pairs (r_k, r_{k+1}), their parity
transitions, and parity triples.

Probe 2 (reset -> window translation is non-local): for every reset word over
{0,...,max_reset} of the given length, expand it to the corner parity word,
compute the nested cylinder minima n_min(j) at every return-block boundary by
exact bit extension, form the return-block window integers
t_j = (n_min(j+1) - n_min(j)) / 2^{N_j}, and tabulate t_j against the reset
windows of widths 2 and 3 around the boundary.  Multi-valued windows refute
"t_j is a function of that window".

Deterministic, stdlib only, exact integer arithmetic.  Re-run:

    python3 dead_route_probes.py --census-bits 20 --word-length 4 --max-reset 2
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict


# ---------------------------------------------------------------- primitives

def v2(n: int) -> int:
    assert n != 0
    n = abs(n)
    return (n & -n).bit_length() - 1


def depth(x: int) -> int:
    assert x > 0 and x & 1
    return v2(x + 1)


def raw_hop(x: int) -> tuple[int, int, int]:
    """One odd-anchor block of the literal plus shortcut map."""
    assert x > 0 and x & 1
    d = depth(x)
    m = (x + 1) >> d
    even_value = 3**d * m - 1
    g = v2(even_value)
    return d, g, even_value >> g


def admissible(x: int) -> bool:
    if x <= 0 or not (x & 1):
        return False
    d, g, _ = raw_hop(x)
    return d in (1, 2) and g == 1


def is_even_q_depth_two_anchor(x: int) -> bool:
    return (admissible(x) and depth(x) == 2
            and v2(3 * x - 1) % 2 == 0)


def next_candidate(x: int) -> tuple[int, int]:
    """From an even-q depth-2 anchor, hop the depth-2 letter and the forced
    depth-1 run; return (r, endpoint)."""
    q = v2(3 * x - 1)
    r = (q - 4) // 2
    u = (3 * x - 1) >> q
    y = 1 + 2 * 3 ** (r + 1) * u
    return r, y


# ------------------------------------------------- probe 1: reset transitions

def probe_transitions(bits: int) -> dict:
    pair_counts: Counter[tuple[int, int]] = Counter()
    parity_pairs: Counter[tuple[int, int]] = Counter()
    parity_triples: set[tuple[int, int, int]] = set()
    for x in range(3, 1 << bits, 2):
        if not is_even_q_depth_two_anchor(x):
            continue
        resets: list[int] = []
        cur = x
        while is_even_q_depth_two_anchor(cur):
            r, cur = next_candidate(cur)
            resets.append(r)
        for a, b in zip(resets, resets[1:]):
            pair_counts[(a, b)] += 1
            parity_pairs[(a % 2, b % 2)] += 1
        for a, b, c in zip(resets, resets[1:], resets[2:]):
            parity_triples.add((a % 2, b % 2, c % 2))
    zero_row = [pair_counts.get((0, k), 0) for k in range(8)]
    return {
        "census_bits": bits,
        "parity_transitions": {str(k): v for k, v in sorted(parity_pairs.items())},
        "all_four_parity_transitions": len(parity_pairs) == 4,
        "parity_triples_present": len(parity_triples),
        "distinct_pairs": len(pair_counts),
        "zero_row_counts_r0_to_r7": zero_row,
        "top_pairs": {str(k): v for k, v in pair_counts.most_common(14)},
    }


# ------------------------------------------- probe 2: window integers t_j

def parity_word(resets: list[int]) -> tuple[list[int], list[int]]:
    """Expand a reset word to the corner parity word (1 = odd step); return
    the word and the boundary lengths N_j after each return block."""
    word: list[int] = []
    boundaries: list[int] = []
    for r in resets:
        word.extend([1, 1, 0])          # the depth-2 letter: two odd steps, one even
        word.extend([1, 0] * r)         # r depth-1 letters: one odd, one even each
        boundaries.append(len(word))
    return word, boundaries


def cylinder_min(word: list[int]) -> int:
    """Least positive seed whose first len(word) shortcut parities follow word.

    Standard Terras bit extension: the first k parities depend on the seed
    mod 2^k only, and flipping bit k flips the (k+1)-th parity.
    """
    n = len(word)
    s = 0
    for k in range(n):
        c = s + (1 << n)                # positive representative of s mod 2^{k+1}
        for _ in range(k):
            c = (3 * c + 1) // 2 if c & 1 else c // 2
        if (c & 1) != word[k]:
            s += 1 << k
    return s if s > 0 else 1 << n


def probe_windows(length: int, max_reset: int) -> dict:
    by_pair: dict[tuple[int, int], set[int]] = defaultdict(set)
    by_triple: dict[tuple[int, int, int], set[int]] = defaultdict(set)
    samples: list[tuple[tuple[int, ...], list[int]]] = []
    words = [[]]
    for _ in range(length):
        words = [w + [r] for w in words for r in range(max_reset + 1)]
    for resets in words:
        word, boundaries = parity_word(resets)
        mins = [cylinder_min(word[:b]) for b in boundaries]
        ts: list[int] = []
        for j in range(len(mins) - 1):
            gap = mins[j + 1] - mins[j]
            modulus = 1 << boundaries[j]
            assert gap >= 0 and gap % modulus == 0
            t = gap // modulus
            assert 0 <= t < (1 << (boundaries[j + 1] - boundaries[j]))
            ts.append(t)
            by_pair[(resets[j], resets[j + 1])].add(t)
            if j >= 1:
                by_triple[(resets[j - 1], resets[j], resets[j + 1])].add(t)
        if len(samples) < 5:
            samples.append((tuple(resets), ts))
    multi_pairs = {k: sorted(v) for k, v in by_pair.items() if len(v) > 1}
    multi_triples = {k: v for k, v in by_triple.items() if len(v) > 1}
    return {
        "word_length": length,
        "max_reset": max_reset,
        "samples": [{"resets": list(r), "t": t} for r, t in samples],
        "pairs_total": len(by_pair),
        "pairs_multivalued": len(multi_pairs),
        "pair_values": {str(k): v for k, v in sorted(multi_pairs.items())},
        "triples_total": len(by_triple),
        "triples_multivalued": len(multi_triples),
        "constant_zero_word_t": next(
            t for r, t in samples if all(x == 0 for x in r)) if any(
            all(x == 0 for x in r) for r, _ in samples) else None,
    }


# ------------------------------------------------------------------- driver

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--census-bits", type=int, default=20)
    parser.add_argument("--word-length", type=int, default=4)
    parser.add_argument("--max-reset", type=int, default=2)
    args = parser.parse_args()
    assert 12 <= args.census_bits <= 24
    assert 2 <= args.word_length <= 6 and 0 <= args.max_reset <= 4

    trans = probe_transitions(args.census_bits)
    print("PROBE 1 (reset transitions):")
    for k, v in trans.items():
        print(f"  {k}: {v}")
    assert trans["all_four_parity_transitions"]
    assert trans["parity_triples_present"] == 8

    win = probe_windows(args.word_length, args.max_reset)
    print("PROBE 2 (window integers):")
    for k, v in win.items():
        print(f"  {k}: {v}")
    assert win["pairs_multivalued"] == win["pairs_total"]
    assert win["triples_multivalued"] == win["triples_total"]

    print("DEAD-ROUTE PROBES PASS: all reset-parity transitions and triples "
          "occur (no forbidden pattern at census scope); every reset window "
          "of widths 2 and 3 carries more than one window integer t_j "
          "(no bounded-window translation at tested widths); finite scope only.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
