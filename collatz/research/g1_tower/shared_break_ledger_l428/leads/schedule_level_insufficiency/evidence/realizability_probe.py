#!/usr/bin/env python3
"""Bounded forward-realizability probe for the B2 spike-ban lead.

It realizes the survey's alternating deep/shallow schedule as an actual
positive-integer Collatz prefix via the parity-vector cylinder algorithm.  This
tests genuine (d,m) coupling, not an abstract schedule.  It does *not* assert
that one positive integer realizes the infinite limiting schedule.
"""

from __future__ import annotations

import argparse
import json


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def crt_lift(word):
    """Minimal positive residue modulo 2^len(word) realizing word."""
    r = 0
    for i, bit in enumerate(word):
        x = r
        for _ in range(i):
            x = T(x)
        if (x & 1) != bit:
            r += 1 << i
    return r if r > 0 else 1 << len(word)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--levels", type=int, required=True,
                    help="number of strictly increasing spike events")
    ap.add_argument("--max-word-bits", type=int, required=True)
    args = ap.parse_args()
    assert args.levels >= 1

    # Deep D_k=2k+3, gap 1; shallow depth 1, gap 1.  Each shallow ->
    # next-deep hop has score 3D_{k+1}-2, strictly increasing.
    blocks = []
    event_block_indices = []
    for k in range(args.levels + 1):
        blocks.append((2 * k + 3, 1, "deep"))
        if k < args.levels:
            blocks.append((1, 1, "shallow"))
            event_block_indices.append(len(blocks) - 1)
    word = []
    for d, g, _ in blocks:
        word.extend([1] * d)
        word.extend([0] * g)
    if len(word) > args.max_word_bits:
        raise SystemExit(
            f"BOUND HIT word_bits={len(word)} > max_word_bits={args.max_word_bits}")

    seed = crt_lift(word)
    xs = [seed]
    for _ in range(len(word) + 1):
        xs.append(T(xs[-1]))
    got = [x & 1 for x in xs[:-1]]
    parity_failures = [i for i, (a, b) in enumerate(zip(got, word)) if a != b]

    # Read complete blocks back from the actual stream.
    rec = []
    rho = 0
    for expected_d, expected_g, kind in blocks:
        x = xs[rho]
        d = v2(x + 1)
        m = (x + 1) >> d
        y = pow(3, d) * m - 1
        g = v2(y)
        rp = rho + d + g
        dp = v2(xs[rp] + 1)
        rec.append((rho, d, g, dp, m, kind))
        if d != expected_d or g != expected_g:
            parity_failures.append(("block", rho, expected_d, expected_g, d, g))
        rho = rp

    coupling_failures = []
    wrong_sign_hits = 0
    for i in range(len(rec) - 1):
        rho, d, g, dp, m, _ = rec[i]
        rp, dnext, *_ = rec[i + 1]
        z = pow(3, d) * m
        mp = (xs[rp] + 1) >> dnext
        if mp * (1 << (dnext + g)) != z + (1 << g) - 1:
            coupling_failures.append(("hop", i))
        mod = 1 << (g + dnext)
        if (z - (1 - (1 << g))) % mod:
            coupling_failures.append(("signed-congruence", i))
        if (z - (1 + (1 << g))) % mod:
            wrong_sign_hits += 1

    U = [3 * d - 2 * rho for rho, d, *_ in rec]
    suffix = [0] * len(U)
    top = None
    for i in range(len(U) - 1, -1, -1):
        top = U[i] if top is None else max(top, U[i])
        suffix[i] = top
    finite_pd = [U[i] >= suffix[i] for i in range(len(U))]
    events = []
    for idx in event_block_indices:
        # idx is the shallow predecessor; idx+1 is the deep landing.
        rho0, d0, g0, _, _, _ = rec[idx]
        rho1, d1, *_ = rec[idx + 1]
        score = 3 * d1 - 2 * g0
        events.append({
            "predecessor_block": idx, "landing_rho": rho1,
            "d_next": d1, "g": g0, "score": score,
            "landing_suffix_pd_in_prefix": finite_pd[idx + 1],
        })

    # Mutation control: seed+1 cannot realize the same first parity symbol.
    mutant = seed + 1
    mutation_hits = int((mutant & 1) != word[0])
    scores = [e["score"] for e in events]
    ok = (not parity_failures and not coupling_failures
          and len(events) == args.levels
          and all(b > a for a, b in zip(scores, scores[1:]))
          and all(e["landing_suffix_pd_in_prefix"] for e in events)
          and mutation_hits > 0 and wrong_sign_hits > 0)

    print(f"BOUND levels={args.levels} max_word_bits={args.max_word_bits}")
    print(f"REALIZED word_bits={len(word)} seed_bits={seed.bit_length()}")
    print("EVENTS", json.dumps(events))
    print("PARITY_FAILURES", json.dumps(parity_failures))
    print("COUPLING_FAILURES", json.dumps(coupling_failures))
    print(f"MUTATION_HITS seed_plus_one={mutation_hits} wrong_sign={wrong_sign_hits}")
    print("RESULT", "GREEN" if ok else "RED")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
