#!/usr/bin/env python3
"""Exact checks for the 3.13 lift-bit dictionary and anchor grammar.

The output path is the sole optional positional argument and defaults beside
this script.  All arithmetic is integer arithmetic.  The run covers:

* every shortcut-T orbit with seed 1..4000, stopped at its first 1;
* the exact 28,133 positive-clearance pd anchors extracted by the door's
  psi_lock_on_real_orbits.py census;
* 3,000 letters of each explicit cell word (L614 and STRATA-2);
* two deliberately false mutations: select the wrong endpoint parity, and
  delete the +omega_N 2^N carry term.

This is evidence for finite identities only.  It cannot establish a tail
statement or L527.
"""

from __future__ import annotations

import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


CHECKS: list[dict[str, object]] = []


def check(name: str, ok: bool, detail: object = "") -> None:
    row = {"name": name, "ok": bool(ok), "detail": detail}
    CHECKS.append(row)
    print(("PASS " if ok else "FAIL ") + name + (f" -- {detail}" if detail else ""))


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 is used only on positive integers")
    return (n & -n).bit_length() - 1


def shortcut(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit(seed: int) -> list[int]:
    xs = [seed]
    x = seed
    while x != 1:
        x = shortcut(x)
        xs.append(x)
    return xs


def l614_word(length: int, d0: int = 4) -> bytes:
    out = bytearray()
    d = d0
    while len(out) < length:
        out += b"\x01" * d + b"\x00"
        d += 1
    return bytes(out[:length])


def greedy_word(length: int) -> bytes:
    """The STRATA-2 word, copied as a definition rather than imported."""
    out = bytearray([1])
    o = n = 1
    j = 4
    while len(out) < length:
        for _ in range(j):
            out += b"\x00" * j
            n += j
            d = 0
            while 3 ** (o + d) < 2 ** (n + d):
                d += 1
            out += b"\x01" * d
            n += d
            o += d
        j += 1
    return bytes(out[:length])


@dataclass
class State:
    word: bytes
    conductor: list[int]  # G_N = 3^{O_N}
    carry: list[int]      # C_N
    residue: list[int]    # R_N
    endpoint: list[int]   # a_N = (G_N R_N + C_N)/2^N
    eta: list[int]
    beta: list[int]       # bit N of [-C_N G_N^{-1}] mod 2^{N+1}
    wrong_parity_fires: int
    dropped_carry_fires: int


def lift_state(word: bytes) -> State:
    nmax = len(word)
    gs = [1]
    cs = [0]
    rs = [0]
    aa = [0]
    etas: list[int] = []
    betas: list[int] = []
    wrong_parity_fires = 0
    dropped_carry_fires = 0
    dropped_c = 0

    for n, raw_bit in enumerate(word):
        w = int(raw_bit)
        if w not in (0, 1):
            raise AssertionError("word is not binary")
        g, c, r, a = gs[-1], cs[-1], rs[-1], aa[-1]
        mod_next = 1 << (n + 1)

        # Door coordinate: lift the OLD affine congruence one bit.
        old_lift = (-c * pow(g, -1, mod_next)) % mod_next
        if old_lift % (1 << n) != r:
            raise AssertionError(("old congruence did not lift R_N", n))
        beta = (old_lift >> n) & 1

        # True updated carry and next residue.
        c_next = (3 if w else 1) * c + w * (1 << n)
        g_next = (3 if w else 1) * g
        r_next = (-c_next * pow(g_next, -1, mod_next)) % mod_next
        diff = r_next - r
        if diff not in (0, 1 << n):
            raise AssertionError(("prefix compatibility failed", n, diff))
        eta = diff >> n

        # Unified dictionary: beta = a mod 2, sigma = omega, and
        # eta = beta xor omega = (a + omega) mod 2.
        if beta != (a & 1):
            raise AssertionError(("beta/endpoint mismatch", n))
        if eta != (beta ^ w):
            raise AssertionError(("door xor mismatch", n))
        if eta != ((a + w) & 1):
            raise AssertionError(("transport mismatch", n))

        chosen = a + eta * g
        if (chosen & 1) != w:
            raise AssertionError(("chosen endpoint has wrong parity", n))
        wrong = a + (1 - eta) * g
        if (wrong & 1) != w:
            wrong_parity_fires += 1
        a_next_transport = (3 * chosen + 1) // 2 if w else chosen // 2
        a_next_affine = (g_next * r_next + c_next) // mod_next
        if a_next_transport != a_next_affine:
            raise AssertionError(("endpoint transport mismatch", n))
        if not (0 <= a_next_affine < g_next):
            raise AssertionError(("all-low endpoint bound failed", n))

        # Mutation: delete the sign-site term omega_N 2^N.
        dropped_c = (3 if w else 1) * dropped_c
        if dropped_c != c_next:
            dropped_carry_fires += 1

        gs.append(g_next)
        cs.append(c_next)
        rs.append(r_next)
        aa.append(a_next_affine)
        etas.append(eta)
        betas.append(beta)

    if len(gs) != nmax + 1:
        raise AssertionError("state length mismatch")
    return State(
        word=word,
        conductor=gs,
        carry=cs,
        residue=rs,
        endpoint=aa,
        eta=etas,
        beta=betas,
        wrong_parity_fires=wrong_parity_fires,
        dropped_carry_fires=dropped_carry_fires,
    )


def eta_integer(state: State, start: int, length: int) -> int:
    """LSB-first integer carried by eta[start:start+length]."""
    return sum(state.eta[start + j] << j for j in range(length))


def complete_word_anchors(word: bytes) -> list[tuple[int, int]]:
    """(start, depth) for one-runs whose following zero is in the word."""
    ans: list[tuple[int, int]] = []
    n = len(word)
    i = 0
    while i < n:
        if word[i] == 0:
            i += 1
            continue
        r = i
        while i < n and word[i] == 1:
            i += 1
        d = i - r
        if i < n and word[i] == 0:
            ans.append((r, d))
    return ans


@dataclass
class GrammarCounts:
    inrun: int = 0
    run_exit: int = 0
    gaps: int = 0
    combined_hops: int = 0
    clearance_recursions: int = 0


def check_inrun_and_blocks(
    state: State,
    anchors: Iterable[tuple[int, int]],
    *,
    q_values: set[int] | None = None,
) -> GrammarCounts:
    """Check the exact run, gap, and combined anchor-block cosets."""
    counts = GrammarCounts()
    word = state.word
    pairs = list(anchors)

    for r, d in pairs:
        if r + d > len(word):
            continue
        mod_d = 1 << d
        q_d = eta_integer(state, r, d)
        expected_d = (-(state.endpoint[r] + 1) * pow(state.conductor[r], -1, mod_d)) % mod_d
        if q_d != expected_d:
            raise AssertionError(("in-run coset failed", r, d, q_d, expected_d))
        if (q_d == 0) != ((state.endpoint[r] + 1) % mod_d == 0):
            raise AssertionError(("in-run zero characterization failed", r, d))
        counts.inrun += 1
        if q_values is not None:
            q_values.add(q_d)

        e = r + d
        if e < len(word) and word[e] == 0:
            mod = 1 << (d + 1)
            q = eta_integer(state, r, d + 1)
            expected = ((1 << d) - state.endpoint[r] - 1) * pow(
                state.conductor[r], -1, mod
            ) % mod
            if q != expected:
                raise AssertionError(("maximal-run coset failed", r, d, q, expected))
            exact_depth = v2(state.endpoint[r] + 1) == d
            if (q == 0) != exact_depth:
                raise AssertionError(("maximal-run zero characterization failed", r, d))
            counts.run_exit += 1

    for (r, d), (rp, _dp) in zip(pairs, pairs[1:]):
        e = r + d
        if not (r < e <= rp <= len(word)):
            continue
        ggap = rp - e
        if ggap < 1:
            continue
        if any(word[k] != 0 for k in range(e, rp)):
            raise AssertionError(("anchor gap is not all zero", r, rp))

        # Gap plus its following anchor bit: exact v2 at the gap entry.
        if rp < len(word) and word[rp] == 1:
            mod_gap_plus = 1 << (ggap + 1)
            q_gap_plus = eta_integer(state, e, ggap + 1)
            expected_gap_plus = ((1 << ggap) - state.endpoint[e]) * pow(
                state.conductor[e], -1, mod_gap_plus
            ) % mod_gap_plus
            if q_gap_plus != expected_gap_plus:
                raise AssertionError(("gap coset failed", e, ggap))
            if (q_gap_plus == 0) != (v2(state.endpoint[e]) == ggap):
                raise AssertionError(("gap zero characterization failed", e, ggap))
            counts.gaps += 1

        # Non-overlapping anchor-to-anchor block 1^d 0^g.
        length = d + ggap
        mod = 1 << length
        q = eta_integer(state, r, length)
        inv3 = pow(pow(3, d, 1 << ggap), -1, 1 << ggap)
        target_y_plus_1 = (1 << d) * inv3
        expected = (target_y_plus_1 - state.endpoint[r] - 1) * pow(
            state.conductor[r], -1, mod
        ) % mod
        if q != expected:
            raise AssertionError(("combined block coset failed", r, d, ggap, q, expected))

        y = state.endpoint[r] + state.conductor[r] * q
        if v2(y + 1) != d:
            raise AssertionError(("combined block does not have exact run depth", r))
        mu = (y + 1) >> d
        numerator = pow(3, d) * mu - 1
        if numerator % (1 << ggap):
            raise AssertionError(("combined block misses gap divisibility", r))
        z = numerator >> ggap
        if z != state.endpoint[rp]:
            raise AssertionError(("combined block endpoint mismatch", r, rp, z, state.endpoint[rp]))
        counts.combined_hops += 1

    return counts


def add_counts(dst: GrammarCounts, src: GrammarCounts) -> None:
    for key in dst.__dataclass_fields__:
        setattr(dst, key, getattr(dst, key) + getattr(src, key))


def real_orbit_analysis(seed: int) -> tuple[State, dict[str, object], GrammarCounts]:
    xs = orbit(seed)
    word = bytes(x & 1 for x in xs[:-1])
    state = lift_state(word)

    # The affine cylinder identity on the true orbit.
    for n, x in enumerate(xs):
        if state.conductor[n] * seed + state.carry[n] != (1 << n) * x:
            raise AssertionError(("true-orbit cylinder failed", seed, n))

    depths = [v2(x + 1) for x in xs]
    scores = [3 * depths[k] - 2 * k for k in range(len(xs))]
    suffix: list[int] = [0] * len(xs)
    running = -10**100
    for k in range(len(xs) - 1, -1, -1):
        running = max(running, scores[k])
        suffix[k] = running
    is_pd = [scores[k] == suffix[k] for k in range(len(xs))]
    anchor_positions = [
        k
        for k in range(len(xs))
        if depths[k] >= 1 and (k == 0 or depths[k - 1] == 0)
    ]
    anchor_pairs = [(r, depths[r]) for r in anchor_positions if r + depths[r] <= len(word)]
    grammar = check_inrun_and_blocks(state, anchor_pairs)

    q_by_anchor: dict[int, int] = {}
    q_rows = 0
    forced_rows = 0
    post_tape_zero_rows = 0
    max_post_tape_q = -1
    q_values: set[int] = set()
    q_by_r: dict[int, int] = {}
    for r in anchor_positions:
        e = r + depths[r]
        if e >= len(xs):
            continue
        candidates = [
            3 * depths[rho] - 2 * (rho - e)
            for rho in anchor_positions
            if rho > e
        ]
        q_clear = max([0] + candidates)
        q_by_r[r] = q_clear
        if q_clear > 0 and is_pd[r]:
            q_rows += 1
            d = depths[r]
            if r + d > len(word):
                raise AssertionError(("sample anchor run incomplete", seed, r, d))
            q_eta = eta_integer(state, r, d)
            expected = (-(state.endpoint[r] + 1) * pow(
                state.conductor[r], -1, 1 << d
            )) % (1 << d)
            if q_eta != expected:
                raise AssertionError(("pd forced-window formula failed", seed, r))
            if (q_eta == 0) != ((state.endpoint[r] + 1) % (1 << d) == 0):
                raise AssertionError(("pd forced-window zero iff failed", seed, r))
            forced_rows += 1
            q_values.add(q_eta)
            if r >= seed.bit_length():
                if q_eta != 0:
                    raise AssertionError(("post-tape window was not zero", seed, r))
                post_tape_zero_rows += 1
                max_post_tape_q = max(max_post_tape_q, q_clear)

    # L577(C), wherever both finite-orbit clearances are defined.
    for r, rp in zip(anchor_positions, anchor_positions[1:]):
        e = r + depths[r]
        ep = rp + depths[rp]
        if r not in q_by_r or ep >= len(xs):
            continue
        # Define the next clearance on the same stopped-at-1 suffix.
        candp = [
            3 * depths[rho] - 2 * (rho - ep)
            for rho in anchor_positions
            if rho > ep
        ]
        q_next = max([0] + candp)
        ggap = rp - e
        rhs = max(
            0,
            3 * depths[rp] - 2 * ggap,
            q_next - 2 * (depths[rp] + ggap),
        )
        if q_by_r[r] != rhs:
            raise AssertionError(("clearance recursion failed", seed, r, rp, q_by_r[r], rhs))
        grammar.clearance_recursions += 1

    return state, {
        "pd_positive_q": q_rows,
        "forced_rows": forced_rows,
        "post_tape_zero_rows": post_tape_zero_rows,
        "max_post_tape_q": max_post_tape_q,
        "forced_q_values": len(q_values),
    }, grammar


def main() -> int:
    all_prefixes = 0
    wrong_parity_fires = 0
    dropped_carry_fires = 0
    pd_positive_q = 0
    forced_rows = 0
    post_tape_zero_rows = 0
    max_post_tape_q = -1
    real_grammar = GrammarCounts()

    for seed in range(1, 4001):
        state, facts, grammar = real_orbit_analysis(seed)
        all_prefixes += len(state.word)
        wrong_parity_fires += state.wrong_parity_fires
        dropped_carry_fires += state.dropped_carry_fires
        pd_positive_q += int(facts["pd_positive_q"])
        forced_rows += int(facts["forced_rows"])
        post_tape_zero_rows += int(facts["post_tape_zero_rows"])
        max_post_tape_q = max(max_post_tape_q, int(facts["max_post_tape_q"]))
        add_counts(real_grammar, grammar)

    check(
        "leg 1 unified dictionary on 4,000 real orbits",
        all_prefixes > 0,
        {"orbits": 4000, "prefix_steps": all_prefixes},
    )
    check(
        "mutation control: the wrong-parity lift is rejected",
        wrong_parity_fires == all_prefixes,
        {"fires": wrong_parity_fires, "opportunities": all_prefixes},
    )
    check(
        "mutation control: deleting omega_N*2^N changes the carry",
        dropped_carry_fires > 0,
        {"fires": dropped_carry_fires},
    )
    check(
        "door psi_lock anchor extraction reproduced exactly",
        pd_positive_q == 28133,
        {"pd_anchors_with_positive_clearance": pd_positive_q},
    )
    check(
        "pd-anchor forced-window formula holds on the complete 28,133-anchor battery",
        forced_rows == pd_positive_q,
        {"forced_windows": forced_rows},
    )
    check(
        "run/gap/block formulas hold on real-orbit anchors",
        min(
            real_grammar.inrun,
            real_grammar.run_exit,
            real_grammar.gaps,
            real_grammar.combined_hops,
            real_grammar.clearance_recursions,
        ) > 0,
        real_grammar.__dict__,
    )
    check(
        "finite obstruction is exercised: positive-clearance pd windows occur after tape exhaustion",
        post_tape_zero_rows > 0,
        {
            "post_tape_all_zero_pd_windows": post_tape_zero_rows,
            "max_clearance_in_sample": max_post_tape_q,
        },
    )

    cell_results: dict[str, object] = {}
    for label, word in (
        ("L614_saturation", l614_word(3000)),
        ("STRATA2_greedy", greedy_word(3000)),
    ):
        state = lift_state(word)
        anchors = complete_word_anchors(word)
        q_values: set[int] = set()
        grammar = check_inrun_and_blocks(state, anchors, q_values=q_values)
        ones = sum(state.eta)
        detail = {
            "letters": len(word),
            "eta_ones": ones,
            "eta_density": ones / len(word),
            "anchors": len(anchors),
            "forced_q_values": len(q_values),
            "grammar": grammar.__dict__,
        }
        cell_results[label] = detail
        check(
            f"leg 1 and leg 2 formulas on cell word {label}",
            0 < ones < len(word)
            and grammar.inrun > 0
            and grammar.run_exit > 0
            and grammar.combined_hops > 0,
            detail,
        )

    check(
        "cell words demonstrate that depth fixes a coset, not a constant eta block",
        all(int(v["forced_q_values"]) > 1 for v in cell_results.values()),
        {k: v["forced_q_values"] for k, v in cell_results.items()},
    )

    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_suffix(".json")
    payload = {
        "checks": CHECKS,
        "scope": {
            "claim": "finite exact identities only; no tail conclusion",
            "real_orbits": "seeds 1..4000, each stopped at first 1",
            "cell_word_letters_each": 3000,
            "arithmetic": "Python arbitrary-precision integers",
        },
    }
    out.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    failures = sum(not row["ok"] for row in CHECKS)
    print(f"WROTE {out}")
    print(f"CHECKS={len(CHECKS)} FAILURES={failures}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
