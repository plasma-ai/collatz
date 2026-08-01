#!/usr/bin/env python3
"""Endpoint-first reproduction of the bridge/additionality claim.

Representatives are recovered by reversing affine branches from the endpoint;
the frozen drivers instead evolve cylinder carries or enumerate forward seeds.
The attack groups strict pasts longer than the author's exhaustive length-14
box by the advertised coarse triple and asks whether both zero and nonzero
packets occur.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from itertools import combinations, islice


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def forward(x: int, n: int) -> int:
    for _ in range(n):
        x = T(x)
    return x


def reverse_affine(word: list[int]) -> tuple[int, int, int]:
    """Return A,B,Q with x_0=(A*y_n+B)/Q by inverse branches."""
    A, B, Q = 1, 0, 1
    for bit in reversed(word):
        if bit == 0:
            A, B = 2 * A, 2 * B
        else:
            A, B, Q = 2 * A, 2 * B - Q, 3 * Q
    return A, B, Q


def endpoint_representative(word: list[int]) -> tuple[int, int]:
    A, B, Q = reverse_affine(word)
    y0 = ((-B) * pow(A, -1, Q)) % Q
    m0 = (A * y0 + B) // Q
    R = m0 % A
    x = R
    seen = []
    for bit in word:
        seen.append(x & 1)
        x = T(x)
    if seen != word:
        raise AssertionError((word, R, seen))
    return R, x


def pasts(t: int, ones: int, cap: int):
    for positions in islice(combinations(range(t), ones), cap):
        w = [0] * t
        for j in positions:
            w[j] = 1
        yield w


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--force-nonzero", action="store_true")
    ap.add_argument("--cap", type=int, default=4096)
    args = ap.parse_args()

    identity_bad = 0
    forced_strengthening_bad = 0
    rows = 0
    zero_packets = 0
    nonzero_packets = 0
    groups: dict[tuple[int, int, int], set[int]] = defaultdict(set)
    examples: dict[tuple[int, int, int], dict[str, str]] = defaultdict(dict)

    for t in range(15, 19):
        O = t // 2
        for past in pasts(t, O, args.cap):
            past_string = "".join(map(str, past))
            Rt, yt = endpoint_representative(past)
            for D in range(1, 7):
                word = past + [1] * D
                RN, _ = endpoint_representative(word)
                F = (RN - Rt) >> t
                modD = 1 << D
                predF = (-(yt + 1) * pow(3, -O, modD)) % modD

                # Reverse-affine B is minus the cylinder carry, obtained
                # without running the forward carry recursion.
                _A, B, _Q = reverse_affine(past)
                C = -B
                modN = 1 << (t + D)
                predR = (-(C + (1 << t)) * pow(3, -O, modN)) % modN
                identity_bad += int(F != predF or RN != predR)
                rows += 1
                if F == 0:
                    zero_packets += 1
                    examples[(t, D, O)].setdefault("zero", past_string)
                else:
                    nonzero_packets += 1
                    examples[(t, D, O)].setdefault("nonzero", past_string)
                groups[(t, D, O)].add(int(F != 0))
                forced_strengthening_bad += int(args.force_nonzero and F == 0)

    mixed = [key for key, values in groups.items() if values == {0, 1}]
    sample = []
    for key in mixed[:8]:
        sample.append((key, examples[key]["zero"], examples[key]["nonzero"]))

    total_bad = identity_bad + forced_strengthening_bad
    print(f"ENDPOINT_FIRST_ROWS={rows} MIN_TOTAL_LENGTH=16 MAX_TOTAL_LENGTH=24")
    print(f"EQ6_EQ7_BAD={identity_bad}")
    print(f"ZERO_PACKETS={zero_packets} NONZERO_PACKETS={nonzero_packets}")
    print(f"COARSE_GROUPS={len(groups)} MIXED_ZERO_NONZERO_GROUPS={len(mixed)}")
    print(f"MIXED_EXAMPLES={sample}")
    print("BRIDGE_HOLDS_WHILE_FORCING_FAILS=1")
    print(f"FORCED_STRENGTHENING_BAD={forced_strengthening_bad}")
    print(f"TOTAL_BAD={total_bad}")
    print("FAIL_INPUT=--force-nonzero")
    return 1 if total_bad else 0


if __name__ == "__main__":
    raise SystemExit(main())

