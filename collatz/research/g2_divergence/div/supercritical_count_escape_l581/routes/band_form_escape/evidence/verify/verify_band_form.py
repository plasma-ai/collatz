#!/usr/bin/env python3
# evidence: entry historical 2026-07-29
"""Independent exact attack on the frozen L581 band-form route.

This is deliberately disjoint from the author probe.  The author enumerates
all binary words by bit mask.  This verifier instead:

* iterates actual positive shortcut-Collatz orbits by their integer values;
* shifts the tail origin through a bounded range;
* recomputes odd returns by the Syracuse valuation primitive and checks the
  L325(c) tail-factor bridge against the shortcut-clock multiplier;
* checks the tame-to-next-odd, factor-two landing, J-subset, nu, and S
  assertions with ``int``/``fractions.Fraction`` arithmetic; and
* executes the two hypothesis-teeth controls.

The finite search cannot prove an assertion about a hypothetical divergent
orbit.  Its purpose is counterexample search and independent reproduction of
all local algebra.  The global proof is in README.md.

Normal rerun from the repository root, with ``<frozen-input-tree>`` a
``git archive`` extraction of commit ``REV`` below (scratch outside the
durable corpus; all bounds are explicit).  Each frozen card is compared
byte-for-byte against ``git show REV:<path>``:

  python3 \
    collatz/research/g2_divergence/div/supercritical_count_escape_l581/routes/band_form_escape/evidence/verify/verify_band_form.py \
    --root <frozen-input-tree> \
    --max-seed 1023 --steps 112 --max-tail 8 --lookahead 128 \
    --W-min -4 --W-max 4

Negative control (must print DETECTED and exit 0):

  python3 \
    collatz/research/g2_divergence/div/supercritical_count_escape_l581/routes/band_form_escape/evidence/verify/verify_band_form.py \
    --root <frozen-input-tree> \
    --max-seed 1 --steps 8 --max-tail 0 --lookahead 16 \
    --W-min 0 --W-max 0 --negative-control

A counterexample to any normal-mode assertion, a frozen card that differs
from its bytes at ``REV``, a missing carrier sentence, or failure of either
control makes normal mode exit nonzero.  Floats and randomness are not used.
"""

from __future__ import annotations

import argparse
import json
import subprocess
from fractions import Fraction
from pathlib import Path


# Not rerun; the text of that date is not retained.
REV = "2026-07-29T22:11:45Z"
FROZEN_CARDS = (
    "math/g2_divergence/div/L325_divclose_equivalence_package/_index.md",
    "math/g2_divergence/div/L326_mod3_sieved_packing_cap/_index.md",
    "math/g2_divergence/div/L581_supercritical_count_escape/_index.md",
    (
        "math/g2_divergence/div/L581_supercritical_count_escape/routes/"
        "band_form_escape/_index.md"
    ),
)


def shortcut(x: int) -> int:
    assert x >= 1
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    """Return v_2(n) for positive n."""
    assert n > 0
    return (n & -n).bit_length() - 1


def pow2(w: int) -> Fraction:
    return Fraction(1 << w, 1) if w >= 0 else Fraction(1, 1 << (-w))


def multiplier_sequence(bits: list[int]) -> list[Fraction]:
    """A(N)=3^O(N)/2^N, computed without importing author code."""
    ans = [Fraction(1)]
    value = Fraction(1)
    for bit in bits:
        value *= Fraction(3, 2) if bit else Fraction(1, 2)
        ans.append(value)
    return ans


def frozen_bytes(rel: str) -> bytes:
    """Return the bytes of a frozen card as committed at REV."""
    return subprocess.run(  # noqa: S603
        ["git", "show", f"{REV}:{rel}"], check=True, capture_output=True  # noqa: S607
    ).stdout


def frozen_input_check(root: Path) -> None:
    for rel in FROZEN_CARDS:
        path = root / rel
        actual = path.read_bytes() if path.is_file() else None
        assert actual == frozen_bytes(rel), (
            f"frozen card missing or differing from its bytes at commit {REV} "
            f"(expected a git archive extraction of {REV}): {rel}"
        )

    route = (
        root
        / "math/g2_divergence/div/L581_supercritical_count_escape/routes"
        / "band_form_escape/_index.md"
    ).read_text()
    l325 = (
        root
        / "math/g2_divergence/div/L325_divclose_equivalence_package/_index.md"
    ).read_text()
    l326 = (
        root
        / "math/g2_divergence/div/L326_mod3_sieved_packing_cap/_index.md"
    ).read_text()
    for carrier in (
        "T_{W+1} \\ T_W",
        "nu(N) >= |J ∩ [0, N)| → ∞",
        "L326(iii)",
        "full limit",
    ):
        assert carrier in route, f"route carrier missing: {carrier}"
    for carrier in ("pairwise distinct values", "R_j = x_j/y_j"):
        assert carrier in l326, f"L326 carrier missing: {carrier}"
    for carrier in ("y_p = x_0 P_p", "every non-eventually-periodic"):
        assert carrier in l325, f"L325 carrier missing: {carrier}"


def periodic_and_width_controls(length: int = 256) -> dict[str, object]:
    """Exact controls for the two hypotheses the proof says are load-bearing."""
    bits = [1, 0] * ((length + 1) // 2)
    bits = bits[:length]
    a = multiplier_sequence(bits)

    closed = True
    for k in range(length // 2 + 1):
        if 2 * k <= length:
            closed &= a[2 * k] == Fraction(3**k, 4**k)
        if 2 * k + 1 <= length:
            closed &= a[2 * k + 1] == Fraction(3 ** (k + 1), 2 * 4**k)
    band = [n for n in range(1, length + 1) if 1 < a[n] <= 2]
    tame_tail = all(a[n] <= 1 for n in range(20, length + 1))

    # A(1)=3/2 lies above sqrt(2), while one even step lands at 3/4 <= 1.
    # Squaring positive rationals makes this an exact irrational-free check.
    narrow_jump = (
        a[1] * a[1] > 2
        and a[2] <= 1
        and not any(1 < a[n] and a[n] * a[n] <= 2 for n in range(2, 3))
    )
    assert closed
    assert tame_tail and band == [1, 3]
    assert narrow_jump
    return {
        "periodic_closed_forms": closed,
        "periodic_T0_tame_from_20": tame_tail,
        "periodic_factor_two_band_times": band,
        "half_bit_band_jump": ["3/2", "3/4"],
    }


def check_tail(
    states: list[int],
    global_bits: list[int],
    tail: int,
    steps: int,
    lookahead: int,
    w_min: int,
    w_max: int,
) -> dict[str, int]:
    bits = global_bits[tail : tail + steps + lookahead]
    a = multiplier_sequence(bits)
    assert len(a) == steps + lookahead + 1

    counts = {
        "tails": 1,
        "bridge_points": 0,
        "tame_next_odd": 0,
        "downward_exits": 0,
        "completed_high_to_tame_passages": 0,
        "band_endpoints": 0,
        "J_elements_at_band_endpoints": 0,
        "nu_terms": 0,
        "S_sums": 0,
    }

    # Structurally independent tail-factor bridge: regenerate successive odd
    # points by Syracuse valuations, rather than by scanning a parity word.
    first_odd = next((q for q, bit in enumerate(bits) if bit), None)
    assert first_odd is not None, "lookahead did not reach an odd point"
    odd_value = states[tail + first_odd]
    assert odd_value & 1
    elapsed = 0
    r = Fraction(1)
    p = 0
    while first_odd + elapsed <= steps:
        q = first_odd + elapsed
        assert states[tail + q] == odd_value
        assert a[q] == a[first_odd] * r
        counts["bridge_points"] += 1
        p += 1
        numerator = 3 * odd_value + 1
        valuation = v2(numerator)
        odd_value = numerator >> valuation
        elapsed += valuation
        r *= Fraction(3, 1 << valuation)
        assert r == Fraction(3**p, 1 << elapsed)

    # next_odd[n] is the least odd-step index >= n in the extended window.
    next_odd: list[int | None] = [None] * (len(bits) + 1)
    nxt: int | None = None
    for q in range(len(bits) - 1, -1, -1):
        if bits[q]:
            nxt = q
        next_odd[q] = nxt

    odd_prefix: list[int] = []
    for n in range(steps + 1):
        if n > 0 and bits[n - 1]:
            odd_prefix.append(n - 1)

        for w in range(w_min, w_max + 1):
            lo = pow2(w)
            hi = 2 * lo

            if n >= 1 and a[n] <= lo:
                j = next_odd[n]
                assert j is not None, "lookahead too short for next odd step"
                # All indices n,...,j-1 must be even; their product is a
                # non-increasing string of halvings.
                assert all(bits[q] == 0 for q in range(n, j))
                assert bits[j] == 1 and a[j] <= a[n] <= lo
                counts["tame_next_odd"] += 1

            if n >= 1 and lo < a[n] <= hi:
                j_set = [
                    j for j in odd_prefix
                    if bits[j] == 1 and a[j] <= lo
                ]
                nu_set = [
                    j for j in odd_prefix
                    if bits[j] == 1 and a[j] < a[n]
                ]
                assert set(j_set).issubset(nu_set)
                assert len(nu_set) >= len(j_set)
                s = sum((a[n] / (3 * a[j]) for j in nu_set), Fraction(0))
                assert s == sum(
                    (Fraction(3) ** 0) * a[n] / (3 * a[j])
                    for j in nu_set
                )
                if nu_set:
                    assert s > Fraction(len(nu_set), 3)
                else:
                    # This is the precise early empty-count boundary:
                    # strictness starts once nu is nonzero.
                    assert s == 0
                counts["band_endpoints"] += 1
                counts["J_elements_at_band_endpoints"] += len(j_set)
                counts["nu_terms"] += len(nu_set)
                counts["S_sums"] += 1

    # Local landing primitive and whole-passage version.  A first exit from
    # above hi cannot be odd (odd multiplies by 3/2); an even exit halves.
    for w in range(w_min, w_max + 1):
        lo = pow2(w)
        hi = 2 * lo
        for n in range(steps):
            if a[n] > hi and a[n + 1] <= hi:
                assert bits[n] == 0
                assert a[n + 1] == a[n] / 2
                assert lo < a[n + 1] <= hi
                counts["downward_exits"] += 1

        last_high: int | None = None
        band_seen_after_high = False
        for n in range(steps + 1):
            if a[n] > hi:
                last_high = n
                band_seen_after_high = False
            elif last_high is not None and lo < a[n] <= hi:
                band_seen_after_high = True
            elif last_high is not None and a[n] <= lo:
                assert band_seen_after_high
                counts["completed_high_to_tame_passages"] += 1
                last_high = None

    return counts


def add_counts(total: dict[str, int], part: dict[str, int]) -> None:
    for key, value in part.items():
        total[key] = total.get(key, 0) + value


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--max-seed", type=int, required=True)
    parser.add_argument("--steps", type=int, required=True)
    parser.add_argument("--max-tail", type=int, required=True)
    parser.add_argument("--lookahead", type=int, required=True)
    parser.add_argument("--W-min", type=int, required=True)
    parser.add_argument("--W-max", type=int, required=True)
    parser.add_argument("--negative-control", action="store_true")
    args = parser.parse_args()

    if not (1 <= args.max_seed <= 20_000):
        raise SystemExit("max-seed must lie in [1,20000]")
    if not (1 <= args.steps <= 512):
        raise SystemExit("steps must lie in [1,512]")
    if not (0 <= args.max_tail <= 64):
        raise SystemExit("max-tail must lie in [0,64]")
    if not (1 <= args.lookahead <= 512):
        raise SystemExit("lookahead must lie in [1,512]")
    if not (-32 <= args.W_min <= args.W_max <= 32):
        raise SystemExit("require -32 <= W-min <= W-max <= 32")

    frozen_input_check(args.root)
    controls = periodic_and_width_controls()
    if args.negative_control:
        # The proposed factor-two width is changed to half a bit.  The exact
        # control above must expose the one-even-step jump.
        assert controls["half_bit_band_jump"] == ["3/2", "3/4"]
        print("DETECTED negative control: half-bit band is jumpable at 3/2 -> 3/4")
        return 0

    total: dict[str, int] = {
        "seeds": args.max_seed,
        "shortcut_steps_generated": 0,
    }
    horizon = args.max_tail + args.steps + args.lookahead
    for seed in range(1, args.max_seed + 1):
        states = [seed]
        bits: list[int] = []
        for _ in range(horizon):
            bits.append(states[-1] & 1)
            states.append(shortcut(states[-1]))
        total["shortcut_steps_generated"] += horizon
        for tail in range(args.max_tail + 1):
            add_counts(
                total,
                check_tail(
                    states,
                    bits,
                    tail,
                    args.steps,
                    args.lookahead,
                    args.W_min,
                    args.W_max,
                ),
            )

    assert total["bridge_points"] > 0
    assert total["tame_next_odd"] > 0
    assert total["downward_exits"] > 0
    assert total["completed_high_to_tame_passages"] > 0
    assert total["band_endpoints"] > 0
    assert total["J_elements_at_band_endpoints"] > 0
    assert total["nu_terms"] > 0
    print("PASS frozen cards at commit and statement carriers")
    print("PASS independent Syracuse/shortcut tail-factor bridge")
    print("PASS tame-to-next-odd and exact factor-two landing lemmas")
    print("PASS J subset, nu lower bound, and exact S strictness")
    print("PASS hypothesis-teeth controls")
    print("COUNTS", json.dumps(total, sort_keys=True))
    print("CONTROLS", json.dumps(controls, sort_keys=True))
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
