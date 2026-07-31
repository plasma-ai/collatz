#!/usr/bin/env python3
"""Exhaustive finite adversarial audit of the corrected state-count lemma."""
from __future__ import annotations

import argparse
import itertools
import json
import time
from collections import Counter
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--timeout-seconds", type=int, default=1800)
    args = parser.parse_args()
    start = time.monotonic()
    deadline = start + args.timeout_seconds
    checked = 0
    max_q = 0
    cardinality_histogram: Counter[int] = Counter()
    counterexamples = []
    for tail in itertools.product(range(1, 5), repeat=5):
        directive = (1, 1) + tail
        conv: list[tuple[int, int]] = []
        pm2, pm1, qm2, qm1 = 0, 1, 1, 0
        for a in directive:
            p, q = a * pm1 + pm2, a * qm1 + qm2
            conv.append((p, q))
            pm2, pm1, qm2, qm1 = pm1, p, qm1, q
        words = [(1,), (2,)]
        for j in range(2, len(directive)):
            words.append(words[-1] * directive[j] + words[-2])
        for j in range(3, len(directive)):
            r = j - 2
            pr, qr = conv[r]
            word = words[j]
            height = 0
            states = set()
            for s, letter in enumerate(word, start=1):
                height += letter
                if s < len(word):
                    states.add(qr * height - pr * s)
            expected = qr + directive[j]
            holds = (
                len(states) == expected
                and max(states) - min(states) + 1 == expected
            )
            checked += 1
            max_q = max(max_q, len(word))
            cardinality_histogram[len(states)] += 1
            if not holds:
                counterexamples.append(
                    {
                        "directive": list(directive),
                        "j": j,
                        "r": r,
                        "q_j": len(word),
                        "z_min": min(states),
                        "z_max": max(states),
                        "z_count": len(states),
                        "expected": expected,
                    }
                )
        if time.monotonic() > deadline:
            raise TimeoutError("registered timeout reached")
    result = {
        "status": "pass" if not counterexamples else "counterexample",
        "directive_family": {
            "fixed_prefix": [1, 1],
            "tail_positions": [2, 3, 4, 5, 6],
            "tail_alphabet": [1, 2, 3, 4],
            "directive_count": 4**5,
        },
        "rows_checked": checked,
        "maximum_word_length": max_q,
        "counterexample_count": len(counterexamples),
        "counterexamples": counterexamples,
        "state_cardinality_histogram": dict(sorted(cardinality_histogram.items())),
        "seconds": time.monotonic() - start,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
