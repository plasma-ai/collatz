#!/usr/bin/env python3
"""Heuristic beam through exact-good representatives of a reverse cylinder.

At depth ``h`` a symbolic state denotes

    x = x0 + 2^(J+h) s,     s >= 0.

Its representative ``s=0`` is called exact-good when its complete terminating
orbit has at least two *leading compliant pd anchors* at clocks >= h.  Such a
representative already has a legal prefix into the designed pair; it becomes
an exact post-tape witness as soon as ``bit_length(x0) <= h``.

The even predecessor of an exact-good representative is exact-good without a
new orbit calculation.  The odd predecessor generally changes the ternary
root digit and is checked from scratch.  Retaining only exact-good
representatives is a heuristic beam, not an exhaustive or uniform certificate:
a discarded cylinder whose s=0 representative is bad may have a good higher
representative.  A reported witness, however, is rechecked from its full orbit
and is an exact finite certificate.
"""

from __future__ import annotations

import argparse
import heapq
import json
from dataclasses import dataclass
from pathlib import Path

from explore_rooted import T, profile, word_residue
from symbolic_rooted_search import designed_word


@dataclass(frozen=True, slots=True)
class State:
    x0: int
    t0: int
    odd_count: int
    cp_count_after_root: int
    convergence_clock: int
    first_bad_clock: int


def all_floor(states: dict[int, State], h: int) -> int | None:
    """Legacy diagnostic floor; NOT sound for width-vs-floor decisions."""
    if not states:
        return None
    return min(s.x0.bit_length() - h for s in states.values())


def guard_legal_floor(states: dict[int, State], h: int) -> int | None:
    """Minimum tape gap among states with the required compliant prefix."""
    gaps = [
        s.x0.bit_length() - h
        for s in states.values()
        if s.cp_count_after_root >= 2
    ]
    return min(gaps) if gaps else None


def good_profile(
    n: int, V: int, h: int
) -> tuple[int, int, list[tuple[int, int, int]], int]:
    """Return exact target count/data and the first noncompliant-pd clock."""
    full = profile(n, V)
    rows = [(r, d, q) for r, d, q, _ in full["cp"] if r >= h]
    bad = next((r for r, d, q, x in full["pd"] if q <= V), 10**9)
    return len(rows), full["one"], rows, bad


def odd_parent(s: State, modulus: int, V: int, new_h: int) -> State | None:
    digit = ((2 - s.x0) * pow(modulus, -1, 3)) % 3
    lifted = s.x0 + modulus * digit
    p0 = (2 * lifted - 1) // 3
    assert p0 & 1 and T(p0) == lifted
    try:
        count, one, _, bad = good_profile(p0, V, new_h)
    except RuntimeError:
        return None
    return State(
        p0,
        s.t0 + pow(3, s.odd_count) * digit,
        s.odd_count + 1,
        count,
        one,
        bad,
    )


def mix_select(
    states: dict[int, State],
    beam: int,
    good_small_pct: int,
    good_hash_pct: int,
    hash_seed: int,
) -> dict[int, State]:
    """Keep exact-good states plus small/diverse exploratory bad states.

    This is explicitly heuristic.  The deterministic multiplicative hash
    avoids making the whole search a single "small x0" ray.
    """
    if len(states) <= beam:
        return states
    def hash_key(x: int) -> int:
        if hash_seed == 0:
            # Preserve the exact discovery ordering of the V=22 run.
            return (x * 11400714819323198485) & ((1 << 64) - 1)
        z = (x ^ hash_seed) & ((1 << 64) - 1)
        z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9 & ((1 << 64) - 1)
        z = (z ^ (z >> 27)) * 0x94D049BB133111EB & ((1 << 64) - 1)
        return z ^ (z >> 31)

    good = [s for s in states.values() if s.cp_count_after_root >= 2]
    bad = [s for s in states.values() if s.cp_count_after_root < 2]
    good_small_cap = min(len(good), (good_small_pct * beam) // 100)
    good_hash_cap = min(
        max(0, len(good) - good_small_cap),
        (good_hash_pct * beam) // 100,
    )
    small_bad_cap = min(len(bad), beam // 5)
    kept: dict[int, State] = {}
    for s in heapq.nsmallest(good_small_cap, good, key=lambda z: z.x0):
        kept[s.x0] = s
    good_pool = [s for s in good if s.x0 not in kept]
    for s in heapq.nsmallest(
        good_hash_cap,
        good_pool,
        key=lambda z: hash_key(z.x0),
    ):
        kept[s.x0] = s
    for s in heapq.nsmallest(
        small_bad_cap,
        bad,
        key=lambda z: (-z.first_bad_clock, z.x0),
    ):
        kept[s.x0] = s
    remaining = beam - len(kept)
    if remaining:
        pool = [s for s in bad if s.x0 not in kept]
        for s in heapq.nsmallest(
            remaining,
            pool,
            key=lambda z: hash_key(z.x0),
        ):
            kept[s.x0] = s
    return kept


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--V", type=int, required=True)
    ap.add_argument("--max-depth", type=int, default=1000)
    ap.add_argument("--beam", type=int, default=100_000)
    ap.add_argument(
        "--design",
        choices=("minimal", "equal"),
        default="minimal",
        help="'equal' uses (1^D 0)^3 instead of depths d0,D,D",
    )
    ap.add_argument(
        "--D",
        type=int,
        help="optional explicit depth for --design equal",
    )
    ap.add_argument("--good-small-pct", type=int, default=30)
    ap.add_argument("--good-hash-pct", type=int, default=30)
    ap.add_argument("--hash-seed", type=int, default=0)
    ap.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("exact_good_beam.json"),
    )
    args = ap.parse_args()
    assert 0 <= args.good_small_pct <= 60
    assert 0 <= args.good_hash_pct <= 60
    assert args.good_small_pct + args.good_hash_pct <= 60

    d0, D, word = designed_word(args.V)
    if args.D is not None:
        assert args.design == "equal"
        assert 3 * args.D - 2 > args.V
        D = args.D
    if args.design == "equal":
        word = ([1] * D + [0]) * 3
    J = len(word)
    residue = word_residue(word)
    modulus = 1 << J
    count, one, root_rows, root_bad = good_profile(residue, args.V, 0)
    assert count >= 2
    layer = {
        residue: State(
            x0=residue,
            t0=0,
            odd_count=0,
            cp_count_after_root=count,
            convergence_clock=one,
            first_bad_clock=root_bad,
        )
    }
    rows = []
    witness = None
    args.output.parent.mkdir(parents=True, exist_ok=True)

    for h in range(1, args.max_depth + 1):
        generated: dict[int, State] = {}
        odd_attempts = 0
        odd_good = 0
        for s in layer.values():
            # The even edge preserves the exact future and introduces no
            # anchor, so its exact-good status is inherited.
            e = State(
                2 * s.x0,
                s.t0,
                s.odd_count,
                s.cp_count_after_root,
                s.convergence_clock + 1,
                s.first_bad_clock + 1,
            )
            generated[e.x0] = e
            if h > 1:
                odd_attempts += 1
                o = odd_parent(s, modulus, args.V, h)
                if o is not None:
                    if o.cp_count_after_root >= 2:
                        odd_good += 1
                    old = generated.get(o.x0)
                    if old is not None:
                        assert old == o
                    generated[o.x0] = o

        layer = mix_select(
            generated,
            args.beam,
            args.good_small_pct,
            args.good_hash_pct,
            args.hash_seed,
        )
        modulus <<= 1

        candidates = sorted(
            (
                s
                for s in layer.values()
                if s.x0 < (1 << h) and s.cp_count_after_root >= 2
            ),
            key=lambda s: s.x0,
        )
        for s in candidates:
            # Independent full-orbit recheck of the terminal claim.
            count2, one2, post, _ = good_profile(
                s.x0, args.V, s.x0.bit_length()
            )
            if count2 < 2:
                continue
            root = residue + (s.t0 << J)
            x = s.x0
            for _ in range(h):
                x = T(x)
            assert x == root
            witness = {
                "V": args.V,
                "n": s.x0,
                "bitlength": s.x0.bit_length(),
                "reverse_depth": h,
                "root": root,
                "root_parameter": s.t0,
                "odd_reverse_steps": s.odd_count,
                "post_tape_rows": post,
                "convergence_clock": one2,
            }
            break

        # D4 repair: the old ``best_bits_minus_h`` mixed
        # exact-good and guard-illegal representatives.  It is retained only
        # as a diagnostic.  Every tape-crossing / width-vs-floor decision is
        # keyed to the minimum over exact-good (hence guard-legal) states.
        best_gap = all_floor(layer, h)
        best_guard_legal_gap = guard_legal_floor(layer, h)
        row = {
            "h": h,
            "odd_attempts": odd_attempts,
            "odd_good": odd_good,
            "generated_good": len(generated),
            "retained_good": len(layer),
            "retained_exact_good": sum(
                s.cp_count_after_root >= 2 for s in layer.values()
            ),
            "best_bits_minus_h": best_gap,
            "best_guard_legal_bits_minus_h": best_guard_legal_gap,
            "size_candidates": len(candidates),
        }
        rows.append(row)
        # Checkpoint every completed layer so a command-level timeout leaves a
        # machine-readable exact envelope instead of only a terminal log.
        checkpoint = {
            "scope": {
                "V": args.V,
                "J": J,
                "word": word,
                "root_residue": residue,
                "root_rows": root_rows,
                "design": args.design,
                "D": D,
                "max_depth": args.max_depth,
                "beam": args.beam,
                "good_small_pct": args.good_small_pct,
                "good_hash_pct": args.good_hash_pct,
                "hash_seed": args.hash_seed,
                "selection": (
                    f"{args.good_small_pct}% smallest exact-good, "
                    f"{args.good_hash_pct}% hash-diverse exact-good, "
                    "20% late-bad/small, 20% hash-diverse bad representatives"
                ),
                "status": "heuristic unless witness is non-null",
            },
            "rows": rows,
            "witness": witness,
            "complete": False,
            "completed_depth": h,
        }
        args.output.write_text(
            json.dumps(checkpoint, indent=2, sort_keys=True) + "\n"
        )
        if h <= 10 or h % 10 == 0 or candidates or witness:
            print(
                f"h={h} odd_good={odd_good}/{odd_attempts} "
                f"gen={len(generated)} keep={len(layer)} "
                f"exact_good={row['retained_exact_good']} "
                f"best_all={best_gap} best_guard_legal={best_guard_legal_gap} "
                f"candidates={len(candidates)}"
            )
        if witness:
            print("WITNESS", json.dumps(witness, sort_keys=True))
            break

    payload = {
        "scope": {
            "V": args.V,
            "J": J,
            "word": word,
            "root_residue": residue,
            "root_rows": root_rows,
            "design": args.design,
            "D": D,
            "max_depth": args.max_depth,
            "beam": args.beam,
            "good_small_pct": args.good_small_pct,
            "good_hash_pct": args.good_hash_pct,
            "hash_seed": args.hash_seed,
            "selection": (
                f"{args.good_small_pct}% smallest exact-good, "
                f"{args.good_hash_pct}% hash-diverse exact-good, "
                "20% late-bad/small, 20% hash-diverse bad representatives"
            ),
            "status": "heuristic unless witness is non-null",
        },
        "rows": rows,
        "witness": witness,
        "complete": True,
        "completed_depth": rows[-1]["h"] if rows else 0,
    }
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(f"WROTE {args.output}")


if __name__ == "__main__":
    main()
