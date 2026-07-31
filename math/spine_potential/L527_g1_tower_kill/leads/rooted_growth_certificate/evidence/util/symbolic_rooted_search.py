#!/usr/bin/env python3
"""Symbolic rooted reverse-cylinder search in exact arithmetic.

At reverse depth h a state represents the whole arithmetic progression

    x = x0 + 2^(J+h) s,  s >= 0,

whose h-step image lies in the designed continuation cylinder

    y = r + 2^J t.

An even reverse edge preserves the free parameter.  An odd reverse edge
chooses the unique ternary digit of the parameter that makes the odd
preimage integral.  Thus it never enumerates root lifts individually.

The state also propagates a *lower bound* q <= D3(x), obtained from the finite
designed suffix and the exact recursion

    D3(x) = max(3*v2(x+1), D3(Tx)-2).

For an odd run it carries e <= D3(exit).  When an even predecessor declares
the current odd point to be an anchor, the branch is retained only if the
lower data prove the anchor non-pd (q>3d) or prove its clearance >V (e>V).
This is an undercount: ambiguity is rejected, never accepted.

If x0 < 2^h, s=0 is a seed whose designed root lies post-tape.  Every such
candidate is then checked from its full terminating orbit.  The bounded run
is computational evidence only.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path

from explore_rooted import T, profile, v2, word_residue


@dataclass(frozen=True, slots=True)
class State:
    x0: int
    # Original root parameter is t = t0 + 3^odd_count*s.
    t0: int
    odd_count: int
    # Certified lower bound for D3 at x.
    q: int
    # Certified lower bound at the exit of x's current odd run; -1 if even.
    exit_q: int


def designed_word(V: int) -> tuple[int, int, list[int]]:
    """Minimal three-anchor design: depths d0,D,D and unit gaps."""
    D = (V + 5) // 3
    d0 = (3 * D - 2 + 4) // 5
    word = [1] * d0 + [0] + [1] * D + [0] + [1] * D + [0]
    return d0, D, word


def finite_d3_lower(word: list[int]) -> list[int]:
    """Finite-horizon D3 lower bounds, terminal bound zero."""
    N = len(word)
    depth = [0] * N
    run = 0
    for k in range(N - 1, -1, -1):
        if word[k]:
            run += 1
            depth[k] = run
        else:
            run = 0
    q = [0] * (N + 1)
    for k in range(N - 1, -1, -1):
        q[k] = max(3 * depth[k], q[k + 1] - 2)
    return q


def uniform_depth(x0: int, modulus: int) -> int | None:
    """v2(x+1), common to x=x0 mod modulus, or None if not determined."""
    assert 0 <= x0 < modulus and modulus & (modulus - 1) == 0
    if x0 % 2 == 0:
        return 0
    z = x0 + 1
    d = v2(z)
    if d >= modulus.bit_length() - 1:
        return None
    return d


def anchor_safe(state: State, modulus: int, V: int) -> bool:
    assert state.x0 & 1
    d = uniform_depth(state.x0, modulus)
    if d is None:
        return False
    assert state.q >= 3 * d
    # q>3d proves actual D3>3d and hence non-pd.  At q=3d the actual
    # point may or may not be pd, so only a clearance lower bound >V is safe.
    return state.q > 3 * d or state.exit_q > V


def even_parent(state: State, modulus: int, V: int) -> State | None:
    """p=2x.  If x is odd this closes x as an anchor."""
    if state.x0 & 1 and not anchor_safe(state, modulus, V):
        return None
    p0 = 2 * state.x0
    assert p0 < 2 * modulus
    return State(
        x0=p0,
        t0=state.t0,
        odd_count=state.odd_count,
        q=max(0, state.q - 2),
        exit_q=-1,
    )


def odd_parent(state: State, modulus: int) -> State | None:
    """Restrict the free parameter to the unique digit making p=(2x-1)/3."""
    # x=x0+modulus*s.  Solve x == 2 mod 3 for s=s_digit+3u.
    digit = ((2 - state.x0) * pow(modulus, -1, 3)) % 3
    lifted_x0 = state.x0 + modulus * digit
    assert lifted_x0 % 3 == 2
    p0 = (2 * lifted_x0 - 1) // 3
    new_modulus = 2 * modulus
    assert 0 <= p0 < new_modulus and p0 & 1
    d = uniform_depth(p0, new_modulus)
    if d is None:
        return None
    if state.x0 & 1:
        assert state.exit_q >= 0
        exit_q = state.exit_q
    else:
        exit_q = state.q
        # An odd predecessor of an even value has depth exactly one.
        assert d == 1
    return State(
        x0=p0,
        t0=state.t0 + pow(3, state.odd_count) * digit,
        odd_count=state.odd_count + 1,
        q=max(3 * d, state.q - 2),
        exit_q=exit_q,
    )


def iterate(n: int, h: int) -> int:
    for _ in range(h):
        n = T(n)
    return n


def run(V: int, max_depth: int, output: Path, print_every: int) -> dict:
    d0, D, word = designed_word(V)
    J = len(word)
    modulus = 1 << J
    residue = word_residue(word)
    qword = finite_d3_lower(word)
    assert word[0] == 1
    root_exit = d0
    root = State(
        x0=residue,
        t0=0,
        odd_count=0,
        q=qword[0],
        exit_q=qword[root_exit],
    )
    assert root.q == 3 * d0
    assert root.exit_q > V
    print(
        f"ROOT V={V} d0={d0} D={D} J={J} residue={residue} "
        f"q={root.q} exit_q={root.exit_q}"
    )
    layer: dict[int, State] = {root.x0: root}
    rows = []
    witness = None
    for h in range(1, max_depth + 1):
        new_modulus = modulus << 1
        new: dict[int, State] = {}
        rejected = 0
        for state in layer.values():
            # At the first reverse step require the even branch, so the root
            # remains the first designed anchor.
            parents = (even_parent(state, modulus, V),)
            if h > 1:
                parents += (odd_parent(state, modulus),)
            for p in parents:
                if p is None:
                    rejected += 1
                    continue
                old = new.get(p.x0)
                if old is not None:
                    assert old == p
                new[p.x0] = p
        modulus = new_modulus
        layer = new
        candidates = []
        unsafe_small = 0
        best_gap = None
        for state in layer.values():
            gap = state.x0.bit_length() - h
            best_gap = gap if best_gap is None else min(best_gap, gap)
            if state.x0 >= (1 << h):
                continue
            if state.x0 & 1 and not anchor_safe(state, modulus, V):
                unsafe_small += 1
                continue
            candidates.append(state)
        row = {
            "h": h,
            "frontier": len(layer),
            "rejected": rejected,
            "best_bits_minus_h": best_gap,
            "unsafe_small": unsafe_small,
            "candidates": len(candidates),
        }
        rows.append(row)
        if h <= 10 or h % print_every == 0 or candidates or not layer:
            print(
                f"h={h} frontier={len(layer)} rejected={rejected} "
                f"best(bits-h)={best_gap} unsafe_small={unsafe_small} "
                f"candidates={len(candidates)}"
            )
        for state in sorted(candidates, key=lambda z: z.x0):
            n = state.x0
            root_value = residue + (state.t0 << J)
            assert iterate(n, h) == root_value
            # Verify the designed word at the actual root.
            x = root_value
            got = []
            for _ in word:
                got.append(x & 1)
                x = T(x)
            assert got == word
            try:
                full = profile(n, V)
            except RuntimeError:
                continue
            post = [
                (r, d, q)
                for r, d, q, _ in full["cp"]
                if r >= n.bit_length()
            ]
            if len(post) >= 2:
                witness = {
                    "V": V,
                    "n": n,
                    "bitlength": n.bit_length(),
                    "reverse_depth": h,
                    "root": root_value,
                    "root_parameter": state.t0,
                    "odd_reverse_steps": state.odd_count,
                    "post_tape_rows": post,
                    "compliant_prefix": [
                        (r, d, q) for r, d, q, _ in full["cp"]
                    ],
                    "convergence_clock": full["one"],
                }
                print("WITNESS", json.dumps(witness, sort_keys=True))
                break
        if witness is not None or not layer:
            break
    payload = {
        "scope": {
            "V": V,
            "max_depth": max_depth,
            "design": {"d0": d0, "D": D, "J": J, "word": word},
            "root_residue": residue,
        },
        "rows": rows,
        "witness": witness,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(f"WROTE {output}")
    return payload


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--V", type=int, required=True)
    ap.add_argument("--max-depth", type=int, default=100)
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--print-every", type=int, default=5)
    args = ap.parse_args()
    run(args.V, args.max_depth, args.output, args.print_every)


if __name__ == "__main__":
    main()
