#!/usr/bin/env python3
# evidence: entry
"""Exact regeneration and factor complexity of the recovered RES schedule."""

from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path

HORIZON = 200_000
QMAX = 8192
# The tracked copy of the computed 200,000-symbol schedule word; the recomputed word must equal its bytes.
TRACKED = Path(__file__).resolve().parent / "assets" / "schedule.bin"
DISPLAY_Q = sorted(set([8, 16, 24, 32] + [1 << k for k in range(14)]))


def generate(horizon: int = HORIZON):
    out = bytearray()
    target = Fraction(6)
    p3 = p2 = 1
    odd_count = 0
    peaks = []
    troughs = []
    while len(out) < horizon:
        shift = 1 << (target.numerator // target.denominator)
        climb_start = len(out)
        while p3 <= p2 * shift:
            cap = max(2, ((p3 * 27) // p2).bit_length() - 1)
            out.extend(b"\x01" * cap)
            p2 <<= cap
            odd_count += cap
            p3 *= 3**cap
            out.append(0)
            p2 <<= 1
        rho_floor = (p3 // p2).bit_length() - 1
        peaks.append(
            {
                "cycle": len(peaks) + 1,
                "target_floor": target.numerator // target.denominator,
                "N": len(out),
                "O": odd_count,
                "E": len(out) - odd_count,
                "rho_floor": rho_floor,
                "cycle_climb_letters": len(out) - climb_start,
            }
        )
        while p3 > 4 * p2:
            out.append(0)
            p2 <<= 1
        troughs.append((odd_count, len(out)))
        out.extend(b"\x01\x00")
        p2 <<= 2
        odd_count += 1
        p3 *= 3
        target = max(target * Fraction(5, 4), Fraction(rho_floor + 5))
    return bytes(out[:horizon]), peaks, troughs


def suffix_automaton_counts(word: bytes, qmax: int):
    lengths = [0]
    links = [-1]
    transitions: list[dict[int, int]] = [{}]
    last = 0
    for symbol in word:
        cur = len(lengths)
        lengths.append(lengths[last] + 1)
        links.append(-1)
        transitions.append({})
        p = last
        while p != -1 and symbol not in transitions[p]:
            transitions[p][symbol] = cur
            p = links[p]
        if p == -1:
            links[cur] = 0
        else:
            q = transitions[p][symbol]
            if lengths[p] + 1 == lengths[q]:
                links[cur] = q
            else:
                clone = len(lengths)
                lengths.append(lengths[p] + 1)
                links.append(links[q])
                transitions.append(dict(transitions[q]))
                while p != -1 and transitions[p].get(symbol) == q:
                    transitions[p][symbol] = clone
                    p = links[p]
                links[q] = links[cur] = clone
        last = cur

    difference = [0] * (len(word) + 2)
    for v in range(1, len(lengths)):
        lo = lengths[links[v]] + 1
        hi = lengths[v]
        difference[lo] += 1
        difference[hi + 1] -= 1
    counts = [0] * (qmax + 1)
    running = 0
    for q in range(1, qmax + 1):
        running += difference[q]
        counts[q] = running

    # Binary words have two length-one factors; p(q) is nondecreasing and
    # bounded by both 2^q and h-q+1.
    if counts[1] != 2:
        raise AssertionError(f"suffix automaton p(1)={counts[1]}")
    for q in range(1, qmax + 1):
        if not 1 <= counts[q] <= min(1 << q, len(word) - q + 1):
            raise AssertionError(f"factor-count bound at q={q}: {counts[q]}")
        if q > 1 and counts[q] < counts[q - 1]:
            raise AssertionError(f"factor counts decreased at q={q}")
    return counts, len(lengths)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent / "output",
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    word, peaks, troughs = generate()
    digest = hashlib.sha256(word).hexdigest()
    if word != TRACKED.read_bytes():
        raise AssertionError(f"word does not equal the tracked {TRACKED.name}")
    (args.output_dir / "schedule.bin").write_bytes(word)

    horizons = []
    for horizon in (50_000, 100_000, 200_000):
        counts, states = suffix_automaton_counts(word[:horizon], QMAX)
        rows = [{"q": q, "p": counts[q]} for q in DISPLAY_Q]
        horizons.append(
            {
                "horizon": horizon,
                "suffix_automaton_states": states,
                "display_rows": rows,
                "counts_1_to_8192": counts[1:],
            }
        )
        print(
            f"h={horizon} states={states} "
            + " ".join(f"p({r['q']})={r['p']}" for r in rows)
        )

    # Mutation: a single interior bit must change the route-facing vector.
    mutant = bytearray(word[:50_000])
    mutation_index = 12_345
    mutant[mutation_index] ^= 1
    original_small, _ = suffix_automaton_counts(word[:50_000], 32)
    mutant_small, _ = suffix_automaton_counts(bytes(mutant), 32)
    route_q = (8, 16, 24, 32)
    original_vector = [original_small[q] for q in route_q]
    mutant_vector = [mutant_small[q] for q in route_q]
    if original_vector == mutant_vector:
        raise AssertionError("mutation did not change route-facing complexity")

    result = {
        "arithmetic": "exact bytes, integers, and Fraction thresholds",
        "schedule_sha256_prefix": digest[:8],
        "digest_note": (
            "schedule_sha256_prefix is the first eight hex characters of the "
            "SHA-256 of the computed 200,000-symbol schedule word, which equals "
            "the tracked e4_res_composition/assets/schedule.bin"
        ),
        "horizon": HORIZON,
        "horizons": horizons,
        "peaks": peaks,
        "completed_troughs": sum(n <= HORIZON for _, n in troughs),
        "mutation": {
            "index": mutation_index,
            "original_route_vector": original_vector,
            "mutant_route_vector": mutant_vector,
            "detected": True,
        },
        "scope": (
            "Finite exact factor complexity only. No asymptotic complexity "
            "ceiling is inferred; the composition is instead killed by the "
            "proved rho-profile obstruction."
        ),
    }
    destination = args.output_dir / "results.json"
    destination.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(f"PASS exact Lane A probe; output {destination}")


if __name__ == "__main__":
    main()
