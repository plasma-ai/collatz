#!/usr/bin/env python3
"""Exact-integer probe for the rational-germ transfer laws.

Scope
-----
This program checks finite algebraic identities and finite orbit corpora.  It
does not prove a statement about a divergent orbit.  The mathematical proofs
of the universal identities are on the parent page; this is their machine face.

Default exhaustive/sample domains:

* one-step and one-hop identities: every positive x < 20,000 (odd x for hops);
* ordinary positive anchor corpus: every odd x < 20,000, treated as an initial
  anchor, with its actual future evaluated to the 1 <-> 2 cycle;
* L597 construction: every 1 <= d <= 300;
* (19,30) residency ladder: m = 2,3,4, every listed core;
* four 8-letter Mersenne post-tape words, t = 0,1;
* exact finite schedule fixtures stated in the output.

Arithmetic is Python arbitrary-precision integer arithmetic.  Any orbit that
does not reach a memoized state before ``--step-cap`` makes the program fail
loud; no cap-truncated value is returned.

The output path is an argument and defaults beside this script, as required by
the evidence contract.
"""

from __future__ import annotations

import argparse
import json
import math
import os
from collections import Counter
from dataclasses import dataclass
from typing import Callable


A = 21_805_902_836
B = 3**19 - 2**30
N_CELL = 30
Q = A - 4 * B
C = Q // 8


def v2(n: int) -> int:
    """2-adic valuation of a nonzero integer."""
    if n == 0:
        raise ValueError("v2(0) is infinite and is outside this probe")
    n = abs(n)
    return (n & -n).bit_length() - 1


def T(x: int, c: int = 1) -> int:
    """Shortcut 3x+c map; c is odd in every use."""
    return (3 * x + c) // 2 if x & 1 else x // 2


def orbit(x: int, steps: int, c: int = 1) -> list[int]:
    out = [x]
    for _ in range(steps):
        out.append(T(out[-1], c))
    return out


def G(x: int, a: int = A, b: int = B) -> int:
    return 4 * b * x + a


def rung(m: int) -> int:
    modulus = 1 << (N_CELL * m + 1)
    return (-A * pow(B, -1, modulus)) % modulus


@dataclass(frozen=True)
class Hop:
    x: int
    d: int
    m: int
    g: int
    dp: int
    mp: int
    xp: int
    exit_value: int


def direct_hop(x: int) -> Hop:
    if x <= 0 or not (x & 1):
        raise ValueError("direct_hop expects a positive odd anchor")
    d = v2(x + 1)
    m = (x + 1) >> d
    exit_value = 3**d * m - 1
    g = v2(exit_value)
    xp = exit_value >> g
    if not (xp & 1):
        raise AssertionError("landing is not odd")
    dp = v2(xp + 1)
    mp = (xp + 1) >> dp
    return Hop(x, d, m, g, dp, mp, xp, exit_value)


def valuation_sum_prediction(u: int, w: int, divide_bits: int) -> tuple[int, str]:
    """Predict v2((u+w)/2^divide_bits), including the equality branch."""
    vu, vw = v2(u), v2(w)
    if vu < vw:
        return vu - divide_bits, "left_lower"
    if vu > vw:
        return vw - divide_bits, "right_lower"
    normalized = u // (1 << vu) + w // (1 << vw)
    if normalized == 0:
        raise ValueError("exact cancellation is outside the finite test domain")
    return vu + v2(normalized) - divide_bits, "equal"


class FuturePotential:
    """Exact D(x)=max(score(T^k x)-2k) on paths reaching the 1<->2 cycle."""

    def __init__(self, score: Callable[[int], int], step_cap: int):
        self.score = score
        self.step_cap = step_cap
        s1, s2 = score(1), score(2)
        d1 = max(s1, s2 - 2)
        d2 = max(s2, d1 - 2)
        if d1 != max(s1, d2 - 2):
            raise AssertionError("cycle boundary is inconsistent")
        self.cache: dict[int, int] = {1: d1, 2: d2}
        self.longest_path = 0

    def __call__(self, x: int) -> int:
        path: list[int] = []
        local: set[int] = set()
        cur = x
        while cur not in self.cache:
            if cur in local:
                raise RuntimeError(f"unexpected nonterminal cycle from {x}")
            if len(path) >= self.step_cap:
                raise RuntimeError(f"step cap exhausted from {x}")
            local.add(cur)
            path.append(cur)
            cur = T(cur)
        self.longest_path = max(self.longest_path, len(path))
        val = self.cache[cur]
        for y in reversed(path):
            val = max(self.score(y), val - 2)
            self.cache[y] = val
        return self.cache[x]


def lift_word(word: list[int]) -> tuple[int, list[int]]:
    """Unique residue modulo 2^len(word), built one inverse-cylinder bit at a time."""
    seed = 0
    endpoint = 0
    pow3 = 1
    eta: list[int] = []
    for k, wanted in enumerate(word):
        bit = int((endpoint & 1) != wanted)
        if bit:
            seed += 1 << k
            endpoint += pow3
        if (endpoint & 1) != wanted:
            raise AssertionError("cylinder lift failed to set parity")
        eta.append(bit)
        endpoint = T(endpoint)
        if wanted:
            pow3 *= 3
    return seed, eta


def schedule_word(depths: list[int], gaps: list[int]) -> tuple[list[int], list[int]]:
    if len(gaps) != len(depths):
        raise ValueError("one gap (possibly terminal) is required per block")
    word: list[int] = []
    anchors: list[int] = []
    for d, g in zip(depths, gaps):
        anchors.append(len(word))
        word.extend([1] * d)
        word.extend([0] * g)
    return word, anchors


def realize_schedule(
    label: str,
    depths: list[int],
    gaps: list[int],
    d3: FuturePotential,
    dg: FuturePotential,
) -> dict[str, object]:
    word, anchors = schedule_word(depths, gaps)
    seed, eta = lift_word(word)
    xs = orbit(seed, len(word))
    got = [x & 1 for x in xs[:-1]]
    if got != word:
        raise AssertionError(f"{label}: lifted seed does not realize word")
    actual_depths = [v2(xs[r] + 1) for r in anchors]
    if actual_depths != depths:
        raise AssertionError(f"{label}: anchor depths differ")
    reads = [v2(G(xs[r])) for r in anchors]
    pd = [d3(xs[r]) == 3 * depths[i] for i, r in enumerate(anchors)]
    exits = [anchors[i] + depths[i] for i in range(len(depths))]
    ordinary_clearances = [d3(xs[e]) for e in exits]
    rational_clearances = [dg(xs[e]) for e in exits]
    deep_bad = sum(
        int(depths[i] >= 2 and reads[i] != 3) for i in range(len(depths))
    )
    return {
        "label": label,
        "blocks": len(depths),
        "word_length": len(word),
        "seed_bitlength": seed.bit_length(),
        "seed_ones": seed.bit_count(),
        "parity_exact": True,
        "anchor_reads_histogram": dict(sorted(Counter(reads).items())),
        "pd_anchor_reads_histogram": dict(
            sorted(Counter(reads[i] for i in range(len(reads)) if pd[i]).items())
        ),
        "pd_anchor_count": sum(pd),
        "depth_ge_2_read_not_3": deep_bad,
        "eta_ones_equals_seed_ones": sum(eta) == seed.bit_count(),
        "ordinary_clearance_first_last": [
            ordinary_clearances[:8],
            ordinary_clearances[-8:],
        ],
        "rational_clearance_first_last": [
            rational_clearances[:8],
            rational_clearances[-8:],
        ],
        "ordinary_clearance_max": max(ordinary_clearances),
        "rational_clearance_max": max(rational_clearances),
        "first_reads": reads[:12],
        "last_reads": reads[-12:],
    }


def ceil_log2_3pow(d: int) -> int:
    z = 3**d
    return (z - 1).bit_length()


def flat_family_row(d: int) -> dict[str, int]:
    g = next(t for t in (2, 3, 4) if (d + t) % 3 == 0)
    dp = (5 * d + 2 * g) // 3
    exponent = dp + g
    mod3 = 3**d
    beta = pow(pow(2, exponent, mod3), -1, mod3)
    if beta % 2 == 0:
        beta += mod3
    alpha = (2**exponent * beta - 1) // mod3
    s = 2**g - 1
    m, mp = s * alpha, s * beta
    x = 2**d * m - 1
    xp = 2**dp * mp - 1
    return {
        "d": d,
        "g": g,
        "dp": dp,
        "m": m,
        "mp": mp,
        "x": x,
        "xp": xp,
        "reset": 3 * dp - 2 * g,
    }


def f_mod(q: int, bits: int) -> int:
    """(9^q-1)/8 modulo 2^bits without constructing 9^q."""
    modulus8 = 1 << (bits + 3)
    numerator = (pow(9, q, modulus8) - 1) % modulus8
    if numerator % 8:
        raise AssertionError("modular numerator is not divisible by 8")
    return (numerator // 8) % (1 << bits)


def invert_f_2adic(target: int, bits: int) -> int:
    """Invert q -> (9^q-1)/8 modulo 2^bits by bit lifting."""
    q = target & 1
    for k in range(1, bits):
        mod = 1 << (k + 1)
        if f_mod(q, k + 1) != target % mod:
            q += 1 << k
        if f_mod(q, k + 1) != target % mod:
            raise AssertionError("2-adic f inverse failed")
    return q


def run(args: argparse.Namespace) -> dict[str, object]:
    if not (A > 4 * B > 0 and Q == 8 * C and C & 1):
        raise AssertionError("committed constants have unexpected arithmetic")

    mutation_counts: Counter[str] = Counter()
    one_step_branches: Counter[str] = Counter()
    one_step_checks = 0
    for x in range(1, args.seed_max):
        gx = G(x)
        if x & 1:
            carry = 4 * B - A
            if 2 * G(T(x)) != 3 * gx + carry:
                raise AssertionError(("odd one-step identity", x))
            predicted, branch = valuation_sum_prediction(3 * gx, carry, 1)
            mutation_counts["odd_wrong_carry_sign"] += int(
                2 * G(T(x)) != 3 * gx + (4 * B + A)
            )
        else:
            carry = A
            if 2 * G(T(x)) != gx + carry:
                raise AssertionError(("even one-step identity", x))
            predicted, branch = valuation_sum_prediction(gx, carry, 1)
            mutation_counts["even_wrong_carry_sign"] += int(
                2 * G(T(x)) != gx - carry
            )
        actual = v2(G(T(x)))
        if predicted != actual:
            raise AssertionError(("one-step valuation", x, predicted, actual))
        if branch == "equal":
            naive = min(v2(3 * gx if x & 1 else gx), v2(carry)) - 1
            mutation_counts["equality_replaced_by_minimum"] += int(naive != actual)
        one_step_branches[("odd_" if x & 1 else "even_") + branch] += 1
        one_step_checks += 1

    hop_branches: Counter[str] = Counter()
    hop_checks = 0
    target_depth_ge2_bad = 0
    for x in range(1, args.seed_max, 2):
        h = direct_hop(x)
        if h.mp * 2 ** (h.dp + h.g) != 3**h.d * h.m + (2**h.g - 1):
            raise AssertionError(("THEOREM U", x))
        kcarry = (
            4 * B * (3**h.d - 2**h.d)
            + A * (2 ** (h.d + h.g) - 3**h.d)
        )
        if 2 ** (h.d + h.g) * G(h.xp) != 3**h.d * G(x) + kcarry:
            raise AssertionError(("one-hop identity", x))
        predicted, branch = valuation_sum_prediction(
            3**h.d * G(x), kcarry, h.d + h.g
        )
        actual = v2(G(h.xp))
        if predicted != actual:
            raise AssertionError(("one-hop valuation", x, predicted, actual))
        if G(x) != 2 ** (h.d + 2) * B * h.m + Q:
            raise AssertionError(("source landing form", x))
        if G(h.xp) != 2 ** (h.dp + 2) * B * h.mp + Q:
            raise AssertionError(("target landing form", x))
        if h.dp >= 2 and actual != 3:
            target_depth_ge2_bad += 1
        k_mut = (
            4 * B * 2**h.d * (2**h.g + 1)
            + Q * (2 ** (h.d + h.g) - 3**h.d)
        )
        mutation_counts["hop_2g_minus1_to_plus1"] += int(
            2 ** (h.d + h.g) * G(h.xp) != 3**h.d * G(x) + k_mut
        )
        if v2(3**h.d * G(x)) == v2(kcarry):
            naive = v2(kcarry) - (h.d + h.g)
            mutation_counts["hop_equal_branch_replaced_by_minimum"] += int(
                naive != actual
            )
        hop_branches[branch] += 1
        hop_checks += 1

    d3 = FuturePotential(lambda x: 3 * v2(x + 1), args.step_cap)
    dg = FuturePotential(lambda x: 3 * v2(G(x)), args.step_cap)

    cp2_failures = 0
    cp2_equalities = 0
    for x in range(1, args.seed_max):
        value = dg(x)
        cp2_failures += int((1 << value) > G(x) ** 3)
        cp2_equalities += int((1 << value) == G(x) ** 3)
    if cp2_failures:
        raise AssertionError(("corrected CP2 sample failures", cp2_failures))

    # Two sharp negative controls for the CP2 statement.
    unrestricted_k1 = 3 * v2(G(T(1), a=8, b=3)) - 2
    unrestricted_breaks = (1 << unrestricted_k1) > G(1, a=8, b=3) ** 3
    if not unrestricted_breaks:
        raise AssertionError("unrestricted CP2 counterexample did not fire")
    x_floor = 2**20 - 1
    floor_score = 3 * v2(G(x_floor, a=4, b=1))
    exponent2_breaks = (1 << floor_score) > G(x_floor, a=4, b=1) ** 2
    if not exponent2_breaks:
        raise AssertionError("CP2 exponent-2 mutation did not fire")
    mutation_counts["cp2_unrestricted_hypothesis"] += int(unrestricted_breaks)
    mutation_counts["cp2_exponent_3_to_2"] += int(exponent2_breaks)

    # Corridor countdown, including the exact phase-return transfer.
    countdown: list[list[int]] = []
    fixed7: list[list[int]] = []
    phase_transfer_checks = 0
    phase_transfer_mutations = 0
    for mlevel in (2, 3, 4):
        xs = orbit(rung(mlevel), N_CELL * mlevel)
        reads = [v2(G(xs[2 + N_CELL * i])) for i in range(mlevel)]
        reads7 = [v2(xs[2 + N_CELL * i] + 7) for i in range(mlevel)]
        countdown.append(reads)
        fixed7.append(reads7)
        for i in range(mlevel - 1):
            left = xs[2 + N_CELL * i]
            right = xs[2 + N_CELL * (i + 1)]
            if sum(z & 1 for z in xs[2 + N_CELL * i : 2 + N_CELL * (i + 1)]) != 19:
                raise AssertionError("period block has wrong odd count")
            if 2**30 * G(right) != 3**19 * G(left):
                raise AssertionError("phase-return transfer failed")
            phase_transfer_checks += 1
            phase_transfer_mutations += int(2**29 * G(right) != 3**19 * G(left))
    expected_countdown = [[61, 31], [92, 62, 32], [121, 91, 61, 31]]
    if countdown != expected_countdown:
        raise AssertionError(("countdown mismatch", countdown))
    mutation_counts["phase_period_30_to_29"] += phase_transfer_mutations

    # Exhaustive finite actual-anchor corpus, deduplicated by the anchor state x.
    wild_h: Counter[int] = Counter()
    wild_pd_h: Counter[int] = Counter()
    wild_pd_depths: Counter[str] = Counter()
    wild_rational_q: list[int] = []
    wild_original_q: list[int] = []
    wild_checks = 0
    pd_deep_bad = 0
    exit_read_bad = 0
    rational_block_branches: Counter[str] = Counter()
    rational_block_checks = 0
    for x in range(1, args.seed_max, 2):
        h = direct_hop(x)
        read = v2(G(x))
        expected = 3 + v2(B * h.m + C) if h.d == 1 else 3
        if read != expected:
            raise AssertionError(("anchor phase formula", x, read, expected))
        exit_read_bad += int(v2(G(h.exit_value)) != 2)
        is_pd = d3(x) == 3 * h.d
        block_length = h.g + h.dp
        block_xs = orbit(h.exit_value, block_length)
        local_reset = max(
            3 * v2(G(y)) - 2 * t for t, y in enumerate(block_xs[:-1])
        )
        carried = dg(block_xs[-1]) - 2 * block_length
        qr = dg(h.exit_value)
        if qr != max(local_reset, carried):
            raise AssertionError(
                ("rational block recursion", x, qr, local_reset, carried)
            )
        if local_reset > carried:
            rational_block_branches["reset"] += 1
        elif local_reset < carried:
            rational_block_branches["carry"] += 1
        else:
            rational_block_branches["tie"] += 1
        mutation_counts["rational_block_elapsed_minus1"] += int(
            qr != max(local_reset, dg(block_xs[-1]) - 2 * (block_length - 1))
        )
        rational_block_checks += 1
        wild_h[read] += 1
        if is_pd:
            wild_pd_h[read] += 1
            wild_pd_depths["d=1" if h.d == 1 else "d>=2"] += 1
            pd_deep_bad += int(h.d >= 2 and read != 3)
            wild_rational_q.append(dg(h.exit_value))
            wild_original_q.append(d3(h.exit_value))
        wild_checks += 1
    if exit_read_bad or pd_deep_bad:
        raise AssertionError(("wild exact obstruction", exit_read_bad, pd_deep_bad))

    # L597 local construction.  It is deliberately not called globally pd.
    flat_target_hist: Counter[int] = Counter()
    flat_source_hist: Counter[int] = Counter()
    flat_local_reset_hist: Counter[int] = Counter()
    flat_selected: list[dict[str, int]] = []
    flat_failures = 0
    for d in range(1, args.flat_max + 1):
        row = flat_family_row(d)
        h = direct_hop(row["x"])
        flat_failures += int(
            (h.d, h.g, h.dp, h.m, h.mp, h.xp)
            != (
                row["d"],
                row["g"],
                row["dp"],
                row["m"],
                row["mp"],
                row["xp"],
            )
        )
        flat_failures += int(row["reset"] != 5 * d)
        flat_failures += int(v2(G(h.exit_value)) != 2)
        source_read, target_read = v2(G(row["x"])), v2(G(row["xp"]))
        flat_source_hist[source_read] += 1
        flat_target_hist[target_read] += 1
        flat_failures += int(row["dp"] < 2 or target_read != 3)

        # The local reset term from the source exit up to (but excluding)
        # the target block's next even exit.
        local_xs = orbit(h.exit_value, h.g + h.dp)
        local_terms = [
            3 * v2(G(y)) - 2 * t for t, y in enumerate(local_xs[:-1])
        ]
        local_reset = max(local_terms)
        flat_local_reset_hist[local_reset] += 1
        if d in {1, 2, 3, 5, 10, 20, 40, 80, 160, args.flat_max}:
            flat_selected.append(
                {
                    "d": d,
                    "g": row["g"],
                    "dp": row["dp"],
                    "ordinary_reset": row["reset"],
                    "source_read": source_read,
                    "target_read": target_read,
                    "local_rational_reset": local_reset,
                    "max_raw_read_in_local_block": max(
                        v2(G(y)) for y in local_xs[:-1]
                    ),
                }
            )
    if flat_failures:
        raise AssertionError(("flat family failures", flat_failures))

    # Standing schedule tests.
    near_depths = [3]
    for _ in range(8):
        near_depths.append(ceil_log2_3pow(near_depths[-1]))
    schedules = {
        "near_critical_staircase": realize_schedule(
            "near_critical_staircase",
            near_depths,
            [1] * len(near_depths),
            d3,
            dg,
        ),
        "g1_escape": realize_schedule(
            "g1_escape",
            list(range(2, 74)),
            [1] * len(range(2, 74)),
            d3,
            dg,
        ),
        "record_margin_forward": realize_schedule(
            "record_margin_forward",
            [i if i & 1 else 1 for i in range(1, 82)],
            [1] * 81,
            d3,
            dg,
        ),
    }

    # Four post-tape words, two representatives each.
    core = rung(1) // 4
    corridor_word = [z & 1 for z in orbit(core, 8)[:-1]]
    near_word, _ = schedule_word(near_depths, [1] * len(near_depths))
    escape_word, _ = schedule_word(list(range(2, 8)), [1] * 6)
    record_word, _ = schedule_word(
        [i if i & 1 else 1 for i in range(1, 9)], [1] * 8
    )
    word_cases = {
        "corridor_core": corridor_word,
        "near_critical": near_word[:8],
        "g1_escape": escape_word[:8],
        "record_margin": record_word[:8],
    }
    mersenne_rows: list[dict[str, object]] = []
    for label, word in word_cases.items():
        if len(word) != 8 or word[0] != 1:
            raise AssertionError(("bad Mersenne word", label, word))
        residue, _ = lift_word(word)
        q0 = invert_f_2adic(residue, 8)
        if not (q0 & 1):
            raise AssertionError("Mersenne exponent parameter is not odd")
        for t in (0, 1):
            qpar = q0 + t * 2**8
            n = 2 ** (2 * qpar) - 1
            y = (9**qpar - 1) // 8
            if orbit(n, 2 * qpar + 3)[-1] != y:
                raise AssertionError(("Mersenne landing", label, t))
            got_word = [z & 1 for z in orbit(y, 8)[:-1]]
            if got_word != word:
                raise AssertionError(("Mersenne word", label, t, got_word, word))
            if n.bit_length() != 2 * qpar or 2 * qpar >= 2 * qpar + 3:
                raise AssertionError("post-tape placement failed")
            mersenne_rows.append(
                {
                    "label": label,
                    "t": t,
                    "q": qpar,
                    "window_start": 2 * qpar + 3,
                    "seed_bitlength": n.bit_length(),
                    "access_payment": 0,
                    "rational_read_at_window_start": v2(G(y)),
                    "word": "".join(map(str, word)),
                }
            )
    corridor_reads = [
        int(r["rational_read_at_window_start"])
        for r in mersenne_rows
        if r["label"] == "corridor_core"
    ]
    if min(corridor_reads) < 10:
        raise AssertionError(("corridor post-tape read too shallow", corridor_reads))

    # A one-bit word mutation must lower the depth of agreement with the core.
    mutated_word = corridor_word.copy()
    mutated_word[-1] ^= 1
    mutated_residue, _ = lift_word(mutated_word)
    mutated_q = invert_f_2adic(mutated_residue, 8)
    mutated_y = (9**mutated_q - 1) // 8
    mutation_counts["corridor_word_last_bit_flip"] += int(
        v2(G(mutated_y)) < min(corridor_reads)
    )

    # H2-overlap fixtures: unbounded spikes do not give TENDING, and rare dips
    # give unbounded finite high runs without a high tail.
    sample_len = 4096
    spikes = [i if i > 0 and (i & (i - 1)) == 0 else 0 for i in range(sample_len)]
    rare_dips = [0 if i > 0 and (i & (i - 1)) == 0 else 2 for i in range(sample_len)]

    def max_run_above(seq: list[int], threshold: int) -> int:
        best = cur = 0
        for z in seq:
            if z > threshold:
                cur += 1
                best = max(best, cur)
            else:
                cur = 0
        return best

    h2 = {
        "sample_length": sample_len,
        "spike_max": max(spikes),
        "spike_max_run_above_1": max_run_above(spikes, 1),
        "spikes_have_arbitrarily_late_sample_zeros": any(
            spikes[i] == 0 for i in range(sample_len // 2, sample_len)
        ),
        "rare_dip_max_run_above_1": max_run_above(rare_dips, 1),
        "rare_dips_have_late_sample_dips": any(
            rare_dips[i] == 0 for i in range(sample_len // 2, sample_len)
        ),
    }
    if h2["spike_max_run_above_1"] != 1 or h2["rare_dip_max_run_above_1"] != 2047:
        raise AssertionError(("H2 fixtures changed", h2))

    # Affine-family covariance: exact candidate scaling/conjugacy/c-cancellation.
    affine_rows: list[dict[str, object]] = []
    for c_affine in (-1, 3, 5, B):
        checks = 0
        read_mismatches = 0
        orbit_mismatches = 0
        for seed in (1, 3, 7, 27, 703):
            plus = orbit(seed, 80)
            scaled = orbit(c_affine * seed, 80, c=c_affine)
            orbit_mismatches += sum(
                int(scaled[k] != c_affine * plus[k]) for k in range(81)
            )
            read_mismatches += sum(
                int(
                    v2(G(scaled[k], a=c_affine * A, b=B))
                    != v2(G(plus[k], a=A, b=B))
                )
                for k in range(81)
            )
            checks += 81
        affine_rows.append(
            {
                "c": c_affine,
                "checks": checks,
                "orbit_scaling_mismatches": orbit_mismatches,
                "rational_read_mismatches": read_mismatches,
                "verdict": "blind" if orbit_mismatches == read_mismatches == 0 else "fail",
            }
        )
    if any(r["verdict"] != "blind" for r in affine_rows):
        raise AssertionError(("affine covariance mismatch", affine_rows))

    # Constant-stride ghost: its fiat size transition is not the arithmetic T
    # transition, so the rational germ is not defined on the abstract points.
    ghost_sizes = [4]
    for _ in range(40):
        ghost_sizes.append((3 * ghost_sizes[-1] + 1) // 2)
    ghost_arithmetic_mismatches = sum(
        int(T(ghost_sizes[i]) != ghost_sizes[i + 1])
        for i in range(len(ghost_sizes) - 1)
    )
    if ghost_arithmetic_mismatches == 0:
        raise AssertionError("ghost unexpectedly obeys arithmetic T")

    required_mutations = {
        "odd_wrong_carry_sign",
        "even_wrong_carry_sign",
        "equality_replaced_by_minimum",
        "hop_2g_minus1_to_plus1",
        "hop_equal_branch_replaced_by_minimum",
        "cp2_unrestricted_hypothesis",
        "cp2_exponent_3_to_2",
        "phase_period_30_to_29",
        "corridor_word_last_bit_flip",
        "rational_block_elapsed_minus1",
    }
    missing_mutations = sorted(
        name for name in required_mutations if mutation_counts[name] == 0
    )
    if missing_mutations:
        raise AssertionError(("mutation controls did not fire", missing_mutations))

    return {
        "status": "PASS",
        "arithmetic": "Python arbitrary-precision integers",
        "parameters": {
            "seed_max": args.seed_max,
            "flat_max": args.flat_max,
            "step_cap": args.step_cap,
            "a": A,
            "b": B,
            "a_minus_4b": Q,
            "v2_a_minus_4b": v2(Q),
        },
        "A1": {
            "one_step_checks": one_step_checks,
            "one_step_branch_counts": dict(sorted(one_step_branches.items())),
            "one_hop_checks": hop_checks,
            "one_hop_branch_counts": dict(sorted(hop_branches.items())),
            "rational_block_recursion_checks": rational_block_checks,
            "rational_block_branch_counts": dict(
                sorted(rational_block_branches.items())
            ),
            "target_depth_ge2_read_not3": target_depth_ge2_bad,
            "corrected_cp2_checks": args.seed_max - 1,
            "corrected_cp2_failures": cp2_failures,
            "corrected_cp2_equalities": cp2_equalities,
            "unrestricted_cp2_counterexample": {
                "a": 8,
                "b": 3,
                "x": 1,
                "Gx": 20,
                "k1_score": unrestricted_k1,
                "2^score": 1 << unrestricted_k1,
                "Gx^3": 20**3,
            },
            "future_potential_longest_paths": {
                "ordinary_D3": d3.longest_path,
                "rational_D3": dg.longest_path,
            },
        },
        "A2": {
            "corridor_countdown": countdown,
            "corridor_fixed_shift_7_reads": fixed7,
            "phase_return_checks": phase_transfer_checks,
            "wild_actual_anchor_corpus": {
                "domain": f"every odd initial anchor 1 <= x < {args.seed_max}",
                "anchor_count": wild_checks,
                "raw_read_histogram": dict(sorted(wild_h.items())),
                "pd_raw_read_histogram": dict(sorted(wild_pd_h.items())),
                "pd_depth_classes": dict(sorted(wild_pd_depths.items())),
                "pd_depth_ge2_read_not3": pd_deep_bad,
                "even_exit_read_not2": exit_read_bad,
                "pd_original_clearance_max": max(wild_original_q, default=None),
                "pd_rational_clearance_max": max(wild_rational_q, default=None),
            },
            "L597_local_family": {
                "domain": f"every 1 <= d <= {args.flat_max}",
                "global_pd_or_divergence_claimed": False,
                "target_read_histogram": dict(sorted(flat_target_hist.items())),
                "source_read_histogram": dict(sorted(flat_source_hist.items())),
                "local_rational_reset_histogram": dict(
                    sorted(flat_local_reset_hist.items())
                ),
                "selected_rows": flat_selected,
            },
        },
        "A3": {
            "schedules": schedules,
            "mersenne_post_tape": {
                "rows": mersenne_rows,
                "corridor_reads": corridor_reads,
                "last_bit_mutation_read": v2(G(mutated_y)),
            },
            "H2_overlap": h2,
            "affine_covariance": {
                "rows": affine_rows,
                "candidate_scaling": "blind",
                "conjugacy": "x -> c*x exactly intertwines T_1 and T_c on the scaled lattice",
                "c_cancellation": "G_{ca,b}(c*x)=c*G_{a,b}(x), so v2 is unchanged for odd c",
            },
            "constant_stride_ghost": {
                "first_sizes": ghost_sizes[:12],
                "arithmetic_transition_mismatches_out_of_40": ghost_arithmetic_mismatches,
                "verdict": (
                    "passes this kill: the observable consumes the exact affine "
                    "integer relation, which L34's abstract ghost lacks"
                ),
            },
        },
        "mutation_controls": dict(sorted(mutation_counts.items())),
    }


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        default=os.path.join(here, "rational_germ_results.json"),
        help="JSON output destination (default: beside this script)",
    )
    parser.add_argument("--seed-max", type=int, default=20_000)
    parser.add_argument("--flat-max", type=int, default=300)
    parser.add_argument("--step-cap", type=int, default=2_000_000)
    args = parser.parse_args()
    if args.seed_max < 100 or args.flat_max < 10 or args.step_cap < 1000:
        raise SystemExit("parameters are too small for the registered controls")
    result = run(args)
    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as fh:
        json.dump(result, fh, indent=2, sort_keys=True)
        fh.write("\n")
    print(
        "PASS rational_germ_probe "
        f"one_step={result['A1']['one_step_checks']} "
        f"hops={result['A1']['one_hop_checks']} "
        f"wild={result['A2']['wild_actual_anchor_corpus']['anchor_count']} "
        f"flat={args.flat_max} "
        f"mutations={sum(result['mutation_controls'].values())}"
    )
    print(f"output={os.path.abspath(args.output)}")


if __name__ == "__main__":
    main()
