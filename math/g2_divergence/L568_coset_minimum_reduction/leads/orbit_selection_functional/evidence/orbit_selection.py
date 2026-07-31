#!/usr/bin/env python3
"""Exact evidence for the dictionary-layer orbit-selection functional.

All arithmetic is over Python integers.  The driver writes a JSON certificate
to --output-dir and exits nonzero when any recorded assertion fails.  It uses
no floating-point arithmetic and no third-party packages.

The anchored offsets in the L568 ladder use the doubling convention
    y(t) = a * 2^t (mod D),
whereas the least-significant-first rational digit recurrence is inverse
doubling.  If a word has base state b = -X (mod D) = a*2^tau, then the event
at doubling offset t is read at inverse-doubling position s = tau-t (mod P).
Consequently a well-formed dictionary event is read exactly when aH=bH.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any


SPINE = [
    (3, 2),
    (5, 3),
    (8, 5),
    (19, 12),
    (27, 17),
    (46, 29),
    (65, 41),
    (84, 53),
    (149, 94),
]
COND = [abs(2**a - 3**k) for a, k in SPINE]

# Each value is certified below: 2^P == 1 and 2^(P/q) != 1 for every
# prime q | P.  These are the three target rungs used by this driver.
ORD2 = {5: 4, 13: 12, 7153: 1705, 5077565: 1001140}

ZONE_WITNESSES = ((25, 261), (47, 1690), (73, 779), (75, 973))
EXPECTED_LIFT_BITS = {25: 21, 47: 29, 73: 53, 75: 22}


@dataclass
class Check:
    name: str
    passed: bool
    detail: str


class Recorder:
    def __init__(self) -> None:
        self.checks: list[Check] = []

    def check(self, name: str, condition: bool, detail: Any = "") -> None:
        self.checks.append(Check(name, bool(condition), str(detail)))

    @property
    def passed(self) -> bool:
        return all(c.passed for c in self.checks)


def prime_divisors(n: int) -> list[int]:
    out: list[int] = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        out.append(n)
    return out


def certify_order_two(d: int, p: int) -> bool:
    return pow(2, p, d) == 1 and all(
        pow(2, p // q, d) != 1 for q in prime_divisors(p)
    )


def bsgs_two(target: int, d: int, p: int) -> int | None:
    """Return x in [0,p) with 2^x=target mod d, or None.

    The caller supplies a certified order p.  This is used only as an exact
    subgroup-membership/dlog test, never as a heuristic.
    """

    target %= d
    m = math.isqrt(p) + 1
    table: dict[int, int] = {}
    x = 1
    for j in range(m):
        table.setdefault(x, j)
        x = (2 * x) % d
    step_inv = pow(pow(2, m, d), -1, d)
    gamma = target
    for i in range(m + 1):
        j = table.get(gamma)
        if j is not None:
            ans = i * m + j
            if ans < p and pow(2, ans, d) == target:
                return ans
        gamma = (gamma * step_inv) % d
    return None


def in_same_two_coset(a: int, b: int, d: int, p: int) -> bool:
    if math.gcd(a, d) != 1 or math.gcd(b, d) != 1:
        return False
    ratio = a * pow(b, -1, d) % d
    return bsgs_two(ratio, d, p) is not None


def order_orbit(a: int, d: int, p: int) -> tuple[list[int], dict[int, int]]:
    vals: list[int] = []
    offsets: dict[int, int] = {}
    x = a % d
    for t in range(p):
        if x in offsets:
            break
        offsets[x] = t
        vals.append(x)
        x = 2 * x % d
    return vals, offsets


def inverse_step(b: int, d: int, wrong_sign: bool = False) -> int:
    if wrong_sign and b % 2 == 0:
        # Mutation control: corrupt the zero-state halving itself.
        return b // 2 + 1
    if b % 2 == 0:
        return b // 2
    if wrong_sign:
        return (b - d) // 2
    return (b + d) // 2


def rational_digits(base: int, d: int, count: int) -> tuple[list[int], list[int]]:
    """Return digits of -base/d and its inverse-doubling state sequence.

    If the current state is B, the next 2-adic digit of -B/d is B mod 2,
    and the next state is (B + (B mod 2)d)/2.  The state list therefore has
    length count+1 and starts at ``base``.
    """

    digits: list[int] = []
    states = [base]
    for _ in range(count):
        digits.append(states[-1] & 1)
        states.append(inverse_step(states[-1], d))
    return digits, states


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0) is not used")
    n = abs(n)
    out = 0
    while n % 2 == 0:
        n //= 2
        out += 1
    return out


def q_set(k: int) -> list[int]:
    qs = {1}
    qs.update(COND[i] for i in range(1, k) if COND[i] > 1)
    for i in range(1, k + 1):
        da = SPINE[i][0] - SPINE[i - 1][0]
        dk = SPINE[i][1] - SPINE[i - 1][1]
        step = abs(2**da - 3**dk)
        if step > 1:
            qs.add(step)
    return sorted(qs)


def anchor_coord(dp: int, d: int, u: int) -> tuple[int, int, int]:
    """The filed three-field carriage coordinate (y,r,lambda)."""

    y = u * pow(dp, -1, d) % d
    numerator = dp * y - u
    if numerator % d:
        raise AssertionError("nonintegral carriage section")
    s = numerator // d
    lam, r = divmod(s, dp)
    return y, r, lam


def anchor_uncoord(dp: int, d: int, y: int, r: int, lam: int) -> int:
    return dp * y - d * r - lam * d * dp


def word_record(n: int, a: int, k: int) -> dict[str, int | str]:
    A, K = SPINE[k]
    d = COND[k]
    m = 1 << A
    residue = n % m
    xhat = d * residue % m
    base = (-xhat) % d
    x = n
    bits: list[str] = []
    for _ in range(a):
        bits.append(str(x & 1))
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    return {
        "n": n,
        "A": A,
        "K": K,
        "D": d,
        "R": residue,
        "Xhat": xhat,
        "base": base,
        "parity_prefix": "".join(bits),
    }


def reconstruct_parity_residue(bits: str) -> int:
    """Independent bit-by-bit reconstruction of the parity cylinder seed."""

    candidates = [0]
    for i, wanted in enumerate(bits):
        new: list[int] = []
        for low in candidates:
            for candidate in (low, low + (1 << i)):
                x = candidate
                got: list[str] = []
                for _ in range(i + 1):
                    got.append(str(x & 1))
                    x = (3 * x + 1) // 2 if x & 1 else x // 2
                if "".join(got) == bits[: i + 1]:
                    new.append(candidate)
        candidates = sorted(set(new))
    if len(candidates) != 1:
        raise AssertionError(f"parity reconstruction has {len(candidates)} candidates")
    return candidates[0]


def selector_score(word_base: int, event_origin: int, d: int, p: int) -> int:
    """The non-lift Boolean score: zero exactly on the word's 2-coset."""

    return 0 if in_same_two_coset(word_base, event_origin, d, p) else 1


def tape_hamming(seed: int, end: int, pattern: tuple[int, ...]) -> int:
    """Hamming mismatch against tape bits ending at absolute position end."""

    start = end - len(pattern) + 1
    if start < 0:
        return len(pattern) + 1
    return sum(((seed >> (start + j)) & 1) != bit for j, bit in enumerate(pattern))


def shortcut_to_one(seed: int, cap: int = 10000) -> tuple[int, int, int]:
    """Run the genuine +1 shortcut orbit, returning (last, steps, peak)."""

    x = seed
    peak = x
    steps = 0
    while x != 1 and steps < cap:
        x = (3 * x + 1) // 2 if x & 1 else x // 2
        peak = max(peak, x)
        steps += 1
    return x, steps, peak


def build_target_plus_word(k: int, selector_sign_mutation: bool = False) -> int:
    """A positive seed whose target-rung base is the plus hover origin."""

    A, _ = SPINE[k]
    d, dp = COND[k], COND[k - 1]
    a = pow(dp, -1, d)
    # Xhat=-a makes the rational digit base -Xhat equal a.  The mutation
    # reverses that sign and must therefore select the twin at a split rung.
    xhat = a if selector_sign_mutation else (-a) % d
    return xhat * pow(d, -1, 1 << A) % (1 << A)


def run(mutation: str) -> tuple[Recorder, dict[str, Any]]:
    rec = Recorder()
    report: dict[str, Any] = {"mutation": mutation or "none"}

    # Exact order certificates: no factorization of D is assumed.
    order_rows: list[dict[str, Any]] = []
    for d, p in ORD2.items():
        ok = certify_order_two(d, p)
        rec.check(f"order_D_{d}", ok, f"P={p}, prime divisors={prime_divisors(p)}")
        order_rows.append({"D": d, "P": p, "certified": ok})
    report["order_certificates"] = order_rows

    # The main word is a genuine positive-integer Collatz orbit word and its
    # (19,12) base is the plus hover origin a=13^{-1} mod 7153.
    k = 3
    A, _ = SPINE[k]
    d, dp, p = COND[k], COND[k - 1], ORD2[COND[k]]
    mutate_selector = mutation == "selector_sign"
    n = build_target_plus_word(k, mutate_selector)
    wr = word_record(n, A, k)
    plus_origin = pow(dp, -1, d)
    rec.check("positive_word", 0 < n < (1 << A), f"n={n}")
    rec.check("canonical_numerator", wr["Xhat"] == ((-plus_origin) % d), wr)
    rec.check("word_base_plus_hover", wr["base"] == plus_origin, wr)
    reconstructed = reconstruct_parity_residue(str(wr["parity_prefix"]))
    rec.check("parity_word_reconstruction", reconstructed == n, reconstructed)
    # A single genuine positive integer word selects exactly the four generic
    # Zone-II v=6 events.  The three high bits do not alter the rung residue;
    # the low event at inverse position 15 is already present in n's prefix.
    selector_seed = n + (1 << 732) + (1 << 926) + (1 << 1444)
    selector_wr = word_record(selector_seed, A, k)
    rec.check("selector_word_positive", selector_seed > 0, selector_seed.bit_length())
    rec.check("selector_word_same_rung_residue", selector_seed % (1 << A) == n, selector_seed % (1 << A))
    rec.check("selector_word_same_base", selector_wr["base"] == wr["base"] == plus_origin, selector_wr)
    # Xhat/D is the rational completion that genuinely agrees with the seed
    # modulo 2^A.  L568 normalizes instead to -b/D with b=-Xhat (mod D), so
    # Xhat/D = carry_index - b/D.  This finite integer carry is part of the
    # reading identity, not a lift-size threshold.  Here carry_index=1 and its
    # binary carry propagation ends before every tested event window.
    carry_index = (int(selector_wr["Xhat"]) + int(selector_wr["base"])) // d
    minus_completion = (
        -int(selector_wr["base"]) * pow(d, -1, 1 << A)
    ) % (1 << A)
    completion_differences = [
        j
        for j in range(A)
        if ((minus_completion >> j) & 1) != ((selector_seed >> j) & 1)
    ]
    rec.check(
        "lifted_completion_matches_seed_prefix",
        (int(selector_wr["Xhat"]) * pow(d, -1, 1 << A)) % (1 << A)
        == selector_seed % (1 << A),
        {"carry_index": carry_index, "different_positions": completion_differences},
    )
    rec.check(
        "normalization_carry_clears_before_windows",
        carry_index == 1 and completion_differences == [0, 1, 2, 3],
        completion_differences,
    )
    orbit_last, orbit_steps, orbit_peak = shortcut_to_one(selector_seed)
    expected_steps = 6645 if mutation == "orbit_steps" else 6646
    rec.check("selector_word_reaches_one", orbit_last == 1, orbit_last)
    rec.check("selector_word_stopping_time", orbit_steps == expected_steps, orbit_steps)
    report["main_word"] = wr
    report["selector_word"] = {
        "n_decimal": str(selector_seed),
        "bit_length": selector_seed.bit_length(),
        "low_residue_mod_2^19": selector_seed % (1 << A),
        "Xhat": selector_wr["Xhat"],
        "base": selector_wr["base"],
        "parity_prefix_19": selector_wr["parity_prefix"],
        "added_tape_one_positions": [732, 926, 1444],
        "normalization_carry_index": carry_index,
        "normalization_changed_prefix_positions": completion_differences,
        "shortcut_orbit": {
            "last": orbit_last,
            "steps_to_one": orbit_steps,
            "peak_bit_length": orbit_peak.bit_length(),
        },
    }

    # The (19,12) anchor lattice and the exact forward/cyclic collars.
    orbit, offsets = order_orbit(plus_origin, d, p)
    rec.check("plus_orbit_period", len(orbit) == p and len(offsets) == p, len(orbit))
    # Two translated lattices coexist in the filed conventions.  The Zone-II
    # lattice consists of the primitive values w=eta*q*3^beta themselves;
    # the carriage/budget labels have origins w*D_prev^{-1}.  Their cardinality
    # and collar counts agree, but their offset origins differ.  Keep both.
    anchors: list[tuple[int, int]] = []  # budget labels (w, offset of w*a)
    zone_anchor_offsets: list[int] = []  # offsets of primitive values w
    for q in q_set(k):
        for beta in range(SPINE[k][1]):
            for eta in (1, -1):
                w = eta * q * 3**beta
                origin = w * plus_origin % d
                off = offsets.get(origin)
                if math.gcd(abs(w), d) == 1 and off is not None:
                    anchors.append((w, off))
                zone_off = offsets.get(w % d)
                if math.gcd(abs(w), d) == 1 and zone_off is not None:
                    zone_anchor_offsets.append(zone_off)
    budget_lattice = sorted({off for _, off in anchors})
    zone_lattice = sorted(set(zone_anchor_offsets))
    # Exact ceil(log2(d*dp)); no floating logarithm participates.
    rho = (d * dp - 1).bit_length()
    if mutation == "rho":
        rho -= 1
    forward = {
        (a + delta) % p
        for a in budget_lattice
        for delta in range(rho + 1)
    }
    cyclic = {
        t
        for t in range(p)
        if min(
            min((t - a) % p, (a - t) % p)
            for a in zone_lattice
        )
        <= rho
    }
    rec.check("anchor_label_count", len(anchors) == 36, len(anchors))
    rec.check("budget_lattice_count", len(budget_lattice) == 36, len(budget_lattice))
    rec.check("zone_lattice_count", len(zone_lattice) == 36, len(zone_lattice))
    rec.check("rho_19_12", rho == 17, rho)
    rec.check("forward_collar_count", len(forward) == 549, len(forward))
    rec.check("cyclic_zone_I_count", len(cyclic) == 957, len(cyclic))
    rec.check("coset_gate_full_period", len(orbit) == 1705, len(orbit))
    rec.check(
        "coset_gate_not_budget0_collar",
        len(orbit) > len(forward),
        f"selected={len(orbit)}, forward={len(forward)}",
    )
    report["collar"] = {
        "rho": rho,
        "anchor_labels": len(anchors),
        "budget_lattice_offsets": len(budget_lattice),
        "zone_lattice_offsets": len(zone_lattice),
        "forward_collar": len(forward),
        "cyclic_zone_I": len(cyclic),
        "coset_gate_offsets": len(orbit),
        "period": p,
    }

    # Every mandatory Zone-II witness is read by the SAME genuine word.  The
    # direct inverse recurrence checks the doubling/inverse-doubling phase.
    zone_rows: list[dict[str, Any]] = []
    wrong_recurrence = mutation == "recurrence"
    witnesses = list(ZONE_WITNESSES)
    if mutation == "zone_value":
        witnesses[0] = (26, witnesses[0][1])
    for y, t in witnesses:
        expected_y = plus_origin * pow(2, t, d) % d
        inverse_pos = (-t) % p  # tau=0 because the word base is plus_origin.
        state = plus_origin * pow(pow(2, inverse_pos, d), -1, d) % d
        coset_score = selector_score(int(selector_wr["base"]), plus_origin, d, p)
        hamming_score = tape_hamming(selector_seed, inverse_pos, (0, 0, 0, 0, 0, 0, 1))
        score = 7 * coset_score + hamming_score
        cyclic_distance = min(
            min((t - a) % p, (a - t) % p) for a in zone_lattice
        )
        forward_distance = min((t - a) % p for a in budget_lattice)

        start = (1 << 6) * y
        walked = start
        emitted: list[int] = []
        for _ in range(6):
            emitted.append(walked & 1)
            walked = inverse_step(walked, d, wrong_recurrence)

        full_digits, full_states = rational_digits(plus_origin, d, inverse_pos + 1)
        keyhole_block = full_digits[inverse_pos - 6 : inverse_pos + 1]
        tape_block = [
            (selector_seed >> j) & 1
            for j in range(inverse_pos - 6, inverse_pos + 1)
        ]

        # Minimal absolute lift over every licensed plus-hover label.
        best_abs: int | None = None
        best_label: tuple[int, int] | None = None
        for w, off in anchors:
            m = (t - off) % p
            u = w * (1 << m)
            yy, _, lam = anchor_coord(dp, d, u)
            if yy != y:
                continue
            if best_abs is None or abs(lam) < best_abs:
                best_abs = abs(lam)
                best_label = (w, m)
        lift_bits = 0 if best_abs is None else best_abs.bit_length()

        rec.check(f"zone_{y}_value", y == expected_y, f"expected {expected_y}")
        rec.check(f"zone_{y}_inverse_position", state == y, f"state={state}, s={inverse_pos}")
        rec.check(f"zone_{y}_six_bad", y % 2 == 1 and start < d, f"start={start}")
        rec.check(
            f"zone_{y}_zero_run",
            emitted == [0] * 6 and walked == y and v2(start) == 6,
            f"emitted={emitted}, walked={walked}",
        )
        rec.check(f"zone_{y}_outside", cyclic_distance > 17, cyclic_distance)
        rec.check(f"zone_{y}_selected", score == 0, score)
        rec.check(
            f"zone_{y}_completion_match",
            keyhole_block == tape_block == [0, 0, 0, 0, 0, 0, 1]
            and full_states[inverse_pos] == y,
            {"keyhole": keyhole_block, "tape": tape_block},
        )
        expected_bits = EXPECTED_LIFT_BITS.get(y)
        rec.check(f"zone_{y}_lift_bits", lift_bits == expected_bits, lift_bits)
        zone_rows.append(
            {
                "y": y,
                "doubling_offset": t,
                "inverse_position": inverse_pos,
                "selector_score": score,
                "coset_score": coset_score,
                "tape_hamming_score": hamming_score,
                "keyhole_digit_block": keyhole_block,
                "seed_tape_block": tape_block,
                "cyclic_anchor_distance": cyclic_distance,
                "forward_anchor_distance": forward_distance,
                "minimal_abs_lift": str(best_abs),
                "minimal_lift_bits": lift_bits,
                "best_label_and_offset": best_label,
            }
        )
    report["zone_ii_witnesses"] = zone_rows

    # Exhaust the full v=6 head catalog in this coset.  The score-zero set is
    # exactly the four Zone-II witnesses, hence cannot be any forward collar:
    # every collar Col^+_R(Lambda), R>=0, contains Lambda itself, while this
    # four-point set is disjoint from both nonempty anchor lattices.
    v6_rows: list[dict[str, Any]] = []
    zero_offsets: set[int] = set()
    for t, y in enumerate(orbit):
        if not (y % 2 == 1 and (1 << 6) * y < d):
            continue
        h = (-t) % p
        coset_score = selector_score(int(selector_wr["base"]), plus_origin, d, p)
        mismatch = tape_hamming(selector_seed, h, (0, 0, 0, 0, 0, 0, 1))
        score = 7 * coset_score + mismatch
        if score == 0:
            zero_offsets.add(t)
        v6_rows.append(
            {
                "y": y,
                "doubling_offset": t,
                "inverse_tape_end": h,
                "score": score,
                "zone": "I" if t in cyclic else "II",
            }
        )
    expected_zero = {t for _, t in ZONE_WITNESSES}
    rec.check("v6_head_catalog_count", len(v6_rows) == 14, len(v6_rows))
    rec.check("v6_zero_sublevel_exact", zero_offsets == expected_zero, sorted(zero_offsets))
    rec.check("v6_zero_sublevel_all_zone_II", all(t not in cyclic for t in zero_offsets), sorted(zero_offsets))
    rec.check(
        "v6_zero_sublevel_not_any_forward_collar",
        bool(zone_lattice)
        and bool(budget_lattice)
        and zero_offsets.isdisjoint(zone_lattice)
        and zero_offsets.isdisjoint(budget_lattice),
        (
            f"zero={sorted(zero_offsets)}, zone_lattice={zone_lattice}, "
            f"budget_lattice={budget_lattice}"
        ),
    )
    report["v6_catalog"] = {
        "rows": v6_rows,
        "zero_sublevel_offsets": sorted(zero_offsets),
        "zero_sublevel_values": sorted(row["y"] for row in v6_rows if row["score"] == 0),
        "not_any_forward_collar_reason": (
            "every Col^+_R(Lambda) contains Lambda, but the zero sublevel "
            "is disjoint from both the Zone and budget anchor lattices"
        ),
    }

    # The exact four-field collision and its selection verdict.
    source_k, target_k = 2, 3
    d0, dp0 = COND[source_k], COND[source_k - 1]
    d1, dp1 = COND[target_k], COND[target_k - 1]
    beta2 = 2 if mutation == "collision_beta" else 3
    collision_rows: list[dict[str, Any]] = []
    source_word = word_record(n, SPINE[source_k][0], source_k)
    for sigma in (1, -1):
        source: list[dict[str, Any]] = []
        target: list[dict[str, Any]] = []
        for beta in (0, beta2):
            w = sigma * 3**beta
            ys, rs, ls = anchor_coord(dp0, d0, w)
            yt, rt, lt = anchor_coord(dp1, d1, w)
            source.append(
                {
                    "beta": beta,
                    "u": w,
                    "y": ys,
                    "r": rs,
                    "lambda": ls,
                    "score": selector_score(int(source_word["base"]), ys, d0, ORD2[d0]),
                }
            )
            target.append(
                {
                    "beta": beta,
                    "u": w,
                    "y": yt,
                    "r": rt,
                    "lambda": lt,
                    "score": selector_score(int(wr["base"]), yt, d1, ORD2[d1]),
                }
            )
            rec.check(
                f"carriage_roundtrip_sigma_{sigma}_beta_{beta}",
                anchor_uncoord(dp0, d0, ys, rs, ls) == w
                and anchor_uncoord(dp1, d1, yt, rt, lt) == w,
                (ys, rs, ls, yt, rt, lt),
            )

        four_field_collision = (
            source[0]["y"], source[0]["lambda"], sigma
        ) == (
            source[1]["y"], source[1]["lambda"], sigma
        )
        three_field_distinguishes = source[0]["r"] != source[1]["r"]
        same_source_score = source[0]["score"] == source[1]["score"] == 0
        same_target_score = target[0]["score"] == target[1]["score"]
        target_offset = bsgs_two(
            int(target[1]["y"]) * pow(int(target[0]["y"]), -1, d1) % d1,
            d1,
            ORD2[d1],
        )
        rec.check(f"collision_four_field_sigma_{sigma}", four_field_collision, source)
        rec.check(f"collision_three_field_sigma_{sigma}", three_field_distinguishes, source)
        rec.check(f"collision_source_score_sigma_{sigma}", same_source_score, source)
        rec.check(f"collision_target_alias_score_sigma_{sigma}", same_target_score, target)
        rec.check(f"collision_target_offset_sigma_{sigma}", target_offset == 431, target_offset)
        expected_target_score = 0 if sigma == 1 else 1
        rec.check(
            f"collision_target_sign_score_sigma_{sigma}",
            target[0]["score"] == expected_target_score,
            target,
        )
        collision_rows.append(
            {
                "sigma": sigma,
                "source": source,
                "target": target,
                "four_field_distinguishes": False,
                "three_field_distinguishes": three_field_distinguishes,
                "selector_distinguishes_labels": False,
                "relative_target_offset": target_offset,
            }
        )
    report["collision"] = collision_rows

    # Three recorded rung pairs.  Each row uses one genuine positive word
    # constructed to select the target plus-hover coset.  The third row is an
    # exact witness that current-rung reading is not automatically preserved
    # backward by the carriage identity.
    pair_rows: list[dict[str, Any]] = []
    expected_pair_rows = {
        2: (217, 1, 8, (0, 0), (0, 0), True, True),
        3: (32984, 12, 2201, (0, 0), (0, 1), True, False),
        4: (40104061, 2539, 4758132, (1, 1), (0, 1), False, False),
    }
    for target_index in (2, 3, 4):
        source_index = target_index - 1
        nt = build_target_plus_word(target_index)
        sw = word_record(nt, SPINE[source_index][0], source_index)
        tw = word_record(nt, SPINE[target_index][0], target_index)
        ds, dt = COND[source_index], COND[target_index]
        ps, pt = ORD2[ds], ORD2[dt]
        prevprev = COND[source_index - 1]
        plus_s = pow(prevprev, -1, ds)
        twin_s = (-plus_s) % ds
        plus_t = pow(ds, -1, dt)
        twin_t = (-plus_t) % dt
        scores_s = (
            selector_score(int(sw["base"]), plus_s, ds, ps),
            selector_score(int(sw["base"]), twin_s, ds, ps),
        )
        scores_t = (
            selector_score(int(tw["base"]), plus_t, dt, pt),
            selector_score(int(tw["base"]), twin_t, dt, pt),
        )
        merge_s = bsgs_two((-1) % ds, ds, ps) is not None
        merge_t = bsgs_two((-1) % dt, dt, pt) is not None
        exp = expected_pair_rows[target_index]
        actual = (
            nt,
            int(sw["base"]),
            int(tw["base"]),
            scores_s,
            scores_t,
            merge_s,
            merge_t,
        )
        rec.check(f"pair_row_{target_index}", actual == exp, actual)
        pair_rows.append(
            {
                "source_rung": SPINE[source_index],
                "target_rung": SPINE[target_index],
                "word_seed": nt,
                "source_base": sw["base"],
                "target_base": tw["base"],
                "source_plus_twin_scores": scores_s,
                "target_plus_twin_scores": scores_t,
                "source_twin_merge": merge_s,
                "target_twin_merge": merge_t,
            }
        )
    rec.check(
        "sign_split_change_13_to_7153",
        pair_rows[1]["source_twin_merge"] is True
        and pair_rows[1]["target_twin_merge"] is False
        and tuple(pair_rows[1]["source_plus_twin_scores"]) == (0, 0)
        and tuple(pair_rows[1]["target_plus_twin_scores"]) == (0, 1),
        pair_rows[1],
    )
    rec.check(
        "cross_rung_preservation_fails",
        tuple(pair_rows[2]["source_plus_twin_scores"]) == (1, 1)
        and tuple(pair_rows[2]["target_plus_twin_scores"]) == (0, 1),
        pair_rows[2],
    )
    report["rung_pairs"] = pair_rows

    # F7: the mathematical verdict is an integer power comparison.  The
    # deliberately truncated 79/50 surrogate flips the (19,12) sign, proving
    # this control would catch a low-precision log2(3) decision.
    exact_supercritical = 3**12 > 2**19
    surrogate_num = 80 if mutation == "f7" else 79
    surrogate_den = 50
    surrogate_supercritical = 12 * surrogate_num > 19 * surrogate_den
    rec.check("F7_exact_integer_sign", exact_supercritical, f"3^12={3**12}, 2^19={2**19}")
    rec.check(
        "F7_truncated_surrogate_flips",
        exact_supercritical != surrogate_supercritical,
        f"surrogate={surrogate_num}/{surrogate_den}",
    )
    report["precision_control"] = {
        "exact_comparison": {"3^12": 3**12, "2^19": 2**19, "3^12_gt_2^19": exact_supercritical},
        "display_surrogate": f"{surrogate_num}/{surrogate_den}",
        "surrogate_verdict": surrogate_supercritical,
        "flipped": exact_supercritical != surrogate_supercritical,
    }

    return rec, report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).with_name("output") / "orbit_selection",
    )
    parser.add_argument(
        "--mutation",
        choices=("", "zone_value", "selector_sign", "collision_beta", "rho", "f7", "recurrence", "orbit_steps"),
        default="",
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    rec, report = run(args.mutation)
    report["status"] = "PASS" if rec.passed else "FAIL"
    report["checks"] = [asdict(c) for c in rec.checks]
    report["check_count"] = len(rec.checks)
    report["failed_checks"] = [c.name for c in rec.checks if not c.passed]
    (args.output_dir / "certificate.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    lines = [
        f"ORBIT-SELECTION CERTIFICATE: {report['status']}",
        f"checks={report['check_count']}",
        f"failed={','.join(report['failed_checks']) if report['failed_checks'] else 'none'}",
    ]
    (args.output_dir / "summary.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if rec.passed else 1


if __name__ == "__main__":
    sys.exit(main())
