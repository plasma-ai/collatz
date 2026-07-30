#!/usr/bin/env python3
"""Independent exact audit of the post_floor_counting_fence lead.

The frozen author legs generate schedules forward and sample actual +/-
orbits.  This leg instead uses:

* closed period transfer factors, enumerated period-by-period;
* inverse affine cylinder congruences and closed prefix states;
* dynamic programming over fixed-length P/Q macroletters;
* bit-mask square detection on the P/Q code tree; and
* exact boundary certificates rather than logarithms.

Every arithmetic comparison is over ``int`` or ``fractions.Fraction``.
Expected statement defects are printed as ``FINDING`` and are part of the
normal audit result.  A failed internal check exits nonzero.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys
from fractions import Fraction


CARD_REL = pathlib.Path(
    "math/spine_potential/L528_g2_prime_top_density_kill/"
    "leads/post_floor_counting_fence/_index.md"
)
EVIDENCE_REL = CARD_REL.parent / "evidence"
CARD_SHA256 = "c7155ce823d261d5681a74b6e2fb78ca9dbc8e626e112b556941565a038ff3b8"

FAILURES: list[str] = []


def check(ok: bool, name: str, detail: str = "") -> None:
    tag = "PASS" if ok else "FAIL"
    print(f"{tag} {name}" + (f": {detail}" if detail else ""))
    if not ok:
        FAILURES.append(f"{name}: {detail}")


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0) is not finite")
    n = abs(n)
    return (n & -n).bit_length() - 1


def floor_log2(q: Fraction) -> int:
    """Exact floor(log2(q)) for q > 0."""
    if q <= 0:
        raise ValueError("positive fraction required")
    n, d = q.numerator, q.denominator
    j = n.bit_length() - d.bit_length()
    if j >= 0:
        if n < (d << j):
            j -= 1
    elif (n << (-j)) < d:
        j -= 1
    assert Fraction(2) ** j <= q < Fraction(2) ** (j + 1)
    return j


def affine_prefixes(word: str) -> tuple[list[int], list[int]]:
    """Return O_k,c_k with 2^k T^k(x)=3^O_k x+c_k."""
    odd = 0
    carry = 0
    odds = [0]
    carries = [0]
    for k, bit in enumerate(word):
        if bit == "1":
            carry = 3 * carry + (1 << k)
            odd += 1
        elif bit != "0":
            raise ValueError(f"non-binary letter {bit!r}")
        odds.append(odd)
        carries.append(carry)
    return odds, carries


def cylinder_residue(word: str) -> int:
    """Least positive member of the word's residue class modulo 2^N."""
    odds, carries = affine_prefixes(word)
    modulus = 1 << len(word)
    r = (-carries[-1] * pow(3 ** odds[-1], -1, modulus)) % modulus
    return r if r else modulus


def closed_states(word: str, x0: int) -> list[int]:
    """Evaluate all states from the closed affine formula, without a T loop."""
    odds, carries = affine_prefixes(word)
    out = []
    for k, (odd, carry) in enumerate(zip(odds, carries)):
        numerator = 3**odd * x0 + carry
        check(
            numerator % (1 << k) == 0,
            "closed-state-integrality",
            f"k={k}",
        )
        out.append(numerator >> k)
    return out


def run_gap_word(m: int) -> str:
    return "10" + "110" * m


def period_profiles(word: str) -> tuple[Fraction, list[Fraction], list[int]]:
    ratio = Fraction(1)
    prefixes: list[Fraction] = []
    odd_offsets: list[int] = []
    for r, bit in enumerate(word, 1):
        ratio *= Fraction(3 if bit == "1" else 1, 2)
        prefixes.append(ratio)
        if bit == "1":
            odd_offsets.append(r)
    return ratio, prefixes, odd_offsets


def periodic_counts(word: str, periods: int) -> tuple[int, dict[int, int]]:
    """Enumerate by (period, within-period offset), not by forward steps."""
    factor, prefixes, _ = period_profiles(word)
    visits: dict[int, int] = {}
    for q in range(periods):
        base = factor**q
        for bit, prefix in zip(word, prefixes):
            if bit == "1":
                j = floor_log2(base * prefix)
                visits[j] = visits.get(j, 0) + 1
    return max(visits.values()), visits


def periodic_last_tame(word: str, periods: int, max_width: int) -> dict[int, int | None]:
    factor, prefixes, _ = period_profiles(word)
    last: dict[int, int | None] = {w: None for w in range(max_width + 1)}
    length = len(word)
    for q in range(periods):
        base = factor**q
        for r, prefix in enumerate(prefixes, 1):
            value = base * prefix
            for width in last:
                if value <= 2**width:
                    last[width] = q * length + r
    return last


def local_residue_leg(mutation: str) -> None:
    rows = 0
    for depth in range(1, 9):
        for mantissa in range(1, 32, 2):
            x = (1 << depth) * mantissa - 1
            expected = (1 << depth) - 1
            if mutation == "bad_residue":
                expected += 1
            check(
                x % (1 << (depth + 1)) == expected,
                "residue-x-plus-one",
                f"d={depth},m={mantissa}",
            )
            # Closed formula during the odd run:
            # x_t = 3^t 2^(d-t)m - 1 for 0 <= t <= d.
            parities = [
                (3**t * (1 << (depth - t)) * mantissa - 1) & 1
                for t in range(depth + 1)
            ]
            check(
                parities == [1] * depth + [0],
                "residue-parity-block",
                f"d={depth},m={mantissa}",
            )
            rows += 1
    print(f"INFO residue rows={rows}")


def solve_segment_m(gap: int, run: int, sign: int, lift: int) -> tuple[int, int]:
    """Solve the depth-1 segment congruence for an odd m and odd m'."""
    modulus = 1 << (gap + run)
    carry = 3 ** (run - 1) * ((1 << gap) - 1)
    residue = (-sign * carry * pow(3**run, -1, modulus)) % modulus
    # Adding the modulus changes m' by the odd number 3^run, so choose parity.
    m = residue + max(1, lift) * modulus
    numerator = 3**run * m + sign * carry
    while numerator <= 0 or (numerator // modulus) % 2 == 0:
        m += modulus
        numerator = 3**run * m + sign * carry
    return m, numerator // modulus


def cocycle_sign_leg(mutation: str) -> None:
    plus_rows = twin_rows = 0
    plus_wrong_fires = twin_wrong_fires = 0
    for gap in range(1, 7):
        for run in range(1, 7):
            carry = 3 ** (run - 1) * ((1 << gap) - 1)
            modulus = 1 << (gap + run)
            for lift in range(1, 4):
                m, mp = solve_segment_m(gap, run, +1, lift)
                claimed_sign = -1 if mutation == "flip_plus_sign" else +1
                check(
                    modulus * mp == 3**run * m + claimed_sign * carry,
                    "plus-cocycle-sign",
                    f"g={gap},s={run},m={m}",
                )
                plus_wrong_fires += int(
                    modulus * mp != 3**run * m - carry
                )
                plus_rows += 1

                m, mp = solve_segment_m(gap, run, -1, lift)
                claimed_sign = +1 if mutation == "flip_twin_sign" else -1
                check(
                    modulus * mp == 3**run * m + claimed_sign * carry,
                    "twin-cocycle-sign",
                    f"g={gap},s={run},m={m}",
                )
                twin_wrong_fires += int(
                    modulus * mp != 3**run * m + carry
                )
                twin_rows += 1
    check(plus_wrong_fires == plus_rows, "plus-sign-negative-control")
    check(twin_wrong_fires == twin_rows, "twin-sign-negative-control")
    print(f"INFO symbolic cocycle rows plus={plus_rows} twin={twin_rows}")


def segment_shape(segment: str) -> tuple[int, int]:
    check(bool(segment) and segment[0] == "1", "segment-starts-odd")
    i = 1
    while i < len(segment) and segment[i] == "0":
        i += 1
    gap = i - 1
    check(gap >= 1, "segment-positive-gap")
    check(set(segment[i:]) <= {"1"}, "segment-terminal-run")
    return gap, len(segment) - i + 1


def cocycle_chain_leg(P: str, Q: str, mutation: str) -> None:
    word = P + Q + Q + P
    x0 = cylinder_residue(word)
    states = closed_states(word, x0)
    cells = [k for k in range(len(word)) if v2(states[k] + 1) == 1]
    check(len(cells) >= 30, "closed-chain-nonvacuity", f"cells={len(cells)}")

    ledger = [Fraction(1)]
    for k, bit in enumerate(word):
        factor = 1 + Fraction(1, 3 * states[k]) if bit == "1" else 1
        ledger.append(ledger[-1] * factor)

    correction = Fraction(1)
    for ka, kb in zip(cells, cells[1:]):
        gap, run = segment_shape(word[ka:kb])
        ma = (states[ka] + 1) // 2
        mb = (states[kb] + 1) // 2
        carry = 3 ** (run - 1) * ((1 << gap) - 1)
        check(
            (1 << (gap + run)) * mb == 3**run * ma + carry,
            "closed-chain-cocycle-a",
            f"k={ka}->{kb}",
        )
        b = Fraction(carry, 1 << (gap + run))
        correction *= 1 - b / mb

    k0, kq = cells[0], cells[-1]
    m0 = (states[k0] + 1) // 2
    mq = (states[kq] + 1) // 2
    Pseg = ledger[kq] / ledger[k0]
    rhs = Fraction(m0 * (2 * mq - 1), mq * (2 * m0 - 1)) / Pseg
    check(correction == rhs, "closed-chain-identity-c")
    floor_constant = 2 if mutation != "raise_floor" else Fraction(1, 2)
    check(
        correction >= Fraction(1, floor_constant) / Pseg,
        "closed-chain-floor",
        f"constant=1/{floor_constant}",
    )
    print(
        "INFO closed chain "
        f"cells={len(cells)} correction_times_Pseg={correction * Pseg}"
    )


def block(m: int) -> str:
    return "10" + "110" * m


def macro_visit_profile(start: Fraction, macro: str) -> dict[int, int]:
    ratio = start
    counts: dict[int, int] = {}
    for bit in macro:
        ratio *= Fraction(3 if bit == "1" else 1, 2)
        if bit == "1":
            j = floor_log2(ratio)
            counts[j] = counts.get(j, 0) + 1
    return counts


def pq_occupancy_dp(P: str, Q: str, macro_count: int) -> tuple[int, int, str]:
    """Maximise each dyadic-bin count; macro-boundary ratio is code-independent."""
    factor = Fraction(3**16, 2**25)
    rows = [
        (macro_visit_profile(factor**q, P), macro_visit_profile(factor**q, Q))
        for q in range(macro_count)
    ]
    bins = sorted({j for pair in rows for profile in pair for j in profile})
    best_total = -1
    best_bin = 0
    best_code = ""
    for j in bins:
        total = 0
        code = []
        for p_counts, q_counts in rows:
            pv = p_counts.get(j, 0)
            qv = q_counts.get(j, 0)
            if pv >= qv:
                total += pv
                code.append("P")
            else:
                total += qv
                code.append("Q")
        if total > best_total:
            best_total, best_bin, best_code = total, j, "".join(code)
    return best_total, best_bin, best_code


def code_occupancy(code: str, P: str, Q: str) -> dict[int, int]:
    ratio = Fraction(1)
    counts: dict[int, int] = {}
    for letter in code:
        for bit in P if letter == "P" else Q:
            ratio *= Fraction(3 if bit == "1" else 1, 2)
            if bit == "1":
                j = floor_log2(ratio)
                counts[j] = counts.get(j, 0) + 1
    return counts


def parity_mask(code: str, P: str, Q: str) -> tuple[int, int]:
    word = "".join(P if letter == "P" else Q for letter in code)
    mask = sum((bit == "1") << i for i, bit in enumerate(word))
    return mask, len(word)


def has_big_early_square_mask(code: str, P: str, Q: str) -> bool:
    mask, n = parity_mask(code, P, Q)
    for period in range(26, n // 2 + 1):
        width_mask = (1 << period) - 1
        for start in range(min(period, n - 2 * period) + 1):
            if (((mask >> start) ^ (mask >> (start + period))) & width_mask) == 0:
                return True
    return False


def survivor_table(P: str, Q: str, max_depth: int) -> list[int]:
    level = [""]
    counts = []
    for _depth in range(1, max_depth + 1):
        level = [
            code + letter
            for code in level
            for letter in "PQ"
            if not has_big_early_square_mask(code + letter, P, Q)
        ]
        counts.append(len(level))
    return counts


def affordability_holds(seed_bits: int, repetitions: int) -> bool:
    left = (1 << seed_bits) * 3 ** (16 * repetitions)
    right = (1 << (25 * repetitions)) * (1 << (25 * (repetitions - 1)))
    return left >= right


def repetition_leg(P: str, mutation: str, max_run: int) -> None:
    expected = {64: 4, 256: 12, 1024: 43, 10**6: 40585}
    if mutation == "shift_crossover":
        expected[64] += 1
    for seed_bits, first_failure in expected.items():
        check(
            affordability_holds(seed_bits, first_failure - 1),
            "crossover-predecessor-affordable",
            f"S={seed_bits},j={first_failure - 1}",
        )
        check(
            not affordability_holds(seed_bits, first_failure),
            "crossover-first-failure",
            f"S={seed_bits},j={first_failure}",
        )
    check(2**50 > 3**16, "crossover-rate-certificate")

    word = P * 40
    x0 = cylinder_residue(word)
    states = closed_states(word, x0)
    valuation = v2(states[25] - states[0])
    check(valuation == 976, "P40-saturation-valuation", f"v2={valuation}")
    check(
        x0.bit_length() == 999 and states[25].bit_length() == 1000,
        "P40-saturation-height",
        f"bits={x0.bit_length()},{states[25].bit_length()}",
    )

    # The card itself defines c with P-runs 3,4,5,... separated by Q.
    # This finite prefix verifies the inventory pattern; its unboundedness is
    # immediate from the definition.  That directly contradicts the same
    # card's unqualified "kills every ... code with unbounded repetitions"
    # sentence once c is also declared law-affordable.
    runs = list(range(3, max_run + 1))
    if mutation == "erase_unbounded_survivor":
        runs = [3] * len(runs)
    code = "PQQQPQPPPPPP" + "".join("P" * run + "Q" for run in runs)
    observed: list[int] = []
    i = 0
    while i < len(code):
        if code[i] != "P":
            i += 1
            continue
        j = i
        while j < len(code) and code[j] == "P":
            j += 1
        observed.append(j - i)
        i = j
    # The fixed start ends in P^6, so its concatenation with the first P^3
    # tail block merges to P^9.  After that first separator, the literal
    # definition exposes P^4,P^5,... without merging.
    check(
        all(run in observed for run in range(4, max_run + 1)),
        "explicit-c-unbounded-run-prefix",
        f"max_run={max(observed)}, observed_tail={observed[-8:]}",
    )
    print(
        "FINDING unbounded-repetition wording contradicts the card's explicit "
        "law-affordable c with P-runs 3,4,5,..."
    )


def author_self_negation_leg(evidence: pathlib.Path, mutation: str) -> None:
    artifacts = sorted((evidence / "out").glob("*.json"))
    flags = [json.loads(path.read_text())["countermodel_exists"] for path in artifacts]
    all_false = bool(flags) and not any(flags)
    check(all_false, "author-json-self-negation-present", f"files={len(flags)}")
    main_text = (evidence / "main.py").read_text()
    driver_text = (evidence / "word_fence.py").read_text()
    check(
        'r["countermodel_exists"]' not in main_text,
        "aggregate-does-not-consume-driver-verdict",
    )
    check(
        'r["max_visits_per_dyadic_block"] <= 4' in driver_text,
        "driver-countermodel-threshold-found",
    )
    if mutation == "ignore_author_self_negation":
        check(False, "self-negation-mutation-tooth", "finding deliberately erased")
    print(
        "FINDING every committed driver JSON says countermodel_exists=false, "
        "while the aggregate wrapper prints its PASS marker"
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen-root", required=True)
    parser.add_argument("--periods", type=int, default=240)
    parser.add_argument("--survivor-depth", type=int, default=18)
    parser.add_argument("--max-run", type=int, default=12)
    parser.add_argument(
        "--mutation",
        choices=(
            "none",
            "bad_period_threshold",
            "bad_residue",
            "flip_plus_sign",
            "flip_twin_sign",
            "raise_floor",
            "erase_cap48_code",
            "erase_unbounded_survivor",
            "shift_crossover",
            "ignore_author_self_negation",
        ),
        default="none",
    )
    args = parser.parse_args()
    check(args.periods > 0, "positive-period-bound")
    check(1 <= args.survivor_depth <= 20, "bounded-survivor-depth")
    check(4 <= args.max_run <= 20, "bounded-run-prefix")

    frozen = pathlib.Path(args.frozen_root)
    card = frozen / CARD_REL
    evidence = frozen / EVIDENCE_REL
    digest = hashlib.sha256(card.read_bytes()).hexdigest()
    check(digest == CARD_SHA256, "frozen-card-sha256", digest)

    print("\nPERIODIC FENCE")
    factors = {
        m: Fraction(3 ** (1 + 2 * m), 2 ** (2 + 3 * m))
        for m in range(0, 10)
    }
    first_growing = next(m for m, factor in factors.items() if factor > 1)
    expected_first = 2 if args.mutation == "bad_period_threshold" else 3
    check(first_growing == expected_first, "minimal-growing-m", f"m={first_growing}")
    check(3**7 > 2**11 and 3**5 < 2**8, "m3/m2-integer-certificates")

    witness = run_gap_word(3)
    check(
        len(witness) == 11 and witness.count("1") == 7,
        "witness-period-inventory",
        witness,
    )
    check(Fraction(7, 4) >= Fraction(7, 4), "average-run-value", "7/4")
    # 7/4 >= 1/(log2(3)-1) is equivalent to 3^7 >= 2^11.
    check(3**7 > 2**11, "average-run-threshold-certificate")
    check(Fraction(4, 11) > Fraction(3, 10), "depth1-pd-density", "4/11")

    max_visits, _ = periodic_counts(witness, args.periods)
    last_tame = periodic_last_tame(witness, args.periods, 8)
    expected_last = {0: 46, 1: 156, 2: 277, 3: 398, 4: 508,
                     5: 629, 6: 739, 7: 860, 8: 970}
    check(max_visits == 75, "periodic-max-visits-p240", str(max_visits))
    check(last_tame == expected_last, "periodic-last-tame-p240", str(last_tame))
    factor = Fraction(3**7, 2**11)
    h = next(k for k in range(1, 100) if factor**k >= 2)
    check(h == 11, "uniform-occupancy-period-span", f"h={h}")
    check(7 * h == 77, "uniform-occupancy-bound", "V_j <= 77")
    check(
        Fraction(2**11, 3**7) < 1,
        "periodic-rho-geometric-ratio",
        "2^11/3^7",
    )

    print("\nLOCAL RESIDUES")
    local_residue_leg(args.mutation)

    print("\nP/Q FAMILY")
    P = block(3) + block(4)
    Q = block(4) + block(3)
    check(
        len(P) == len(Q) == 25 and P.count("1") == Q.count("1") == 16,
        "PQ-clock-inventory",
    )
    check(P != Q, "PQ-distinct-fixed-codewords")
    check(P.count("10") == 9 and Q.count("10") == 9, "PQ-depth1-count", "9/25")
    check(3**16 > 2**25, "PQ-supercritical-certificate")
    check(2**84 < 3**53, "PQ-rho-margin-certificate")
    check(
        len({"".join(bits) for bits in __import__("itertools").product("PQ", repeat=8)})
        == 2**8,
        "PQ-positive-entropy-code-injection",
        "2^8 distinct codes; fixed-length decoding proves 2^q",
    )

    cap, cap_bin, cap_code = pq_occupancy_dp(P, Q, 24)
    if args.mutation == "erase_cap48_code":
        cap_code = "P" * 24
        cap = max(macro_visit_profile(Fraction(1), P).values())
    check(
        cap == 48
        and cap_bin == 3
        and cap_code == "PPPPPQQQPPPPPPPPPPPPPPPP",
        "PQ-N600-exhaustive-occupancy-maximum",
        f"cap={cap},bin={cap_bin},code={cap_code}",
    )
    explicit_counts = code_occupancy(cap_code, P, Q)
    check(
        len(cap_code) == 24
        and len(cap_code) * 25 == 600
        and explicit_counts.get(3) == 48,
        "PQ-N600-explicit-counterexample",
        f"N={25 * len(cap_code)},V3={explicit_counts.get(3)}",
    )
    print(
        "FINDING the family-wide reading of V_j<=47 at N=600 is false: "
        f"{cap_code} has V_{cap_bin}={cap}"
    )

    counts = survivor_table(P, Q, args.survivor_depth)
    known = {
        12: 27,
        16: 389,
        18: 1507,
    }
    for depth, expected in known.items():
        if depth <= args.survivor_depth:
            check(
                counts[depth - 1] == expected,
                "early-square-survivor-count",
                f"q={depth}: {counts[depth - 1]}",
            )
    final_fraction = Fraction(counts[-1], 1 << args.survivor_depth)
    print(
        f"INFO finite early-square survivor table q={args.survivor_depth}: "
        f"{counts[-1]}/{1 << args.survivor_depth}={final_fraction}"
    )

    print("\nCOCYCLE")
    cocycle_sign_leg(args.mutation)
    cocycle_chain_leg(P, Q, args.mutation)

    print("\nREPETITION")
    repetition_leg(P, args.mutation, args.max_run)

    print("\nAUTHOR ARTIFACT CONSISTENCY")
    author_self_negation_leg(evidence, args.mutation)

    print()
    if FAILURES:
        print(f"FENCE_DISJOINT_AUDIT_FAIL failures={len(FAILURES)}")
        for failure in FAILURES[:20]:
            print(f"  - {failure}")
        return 1
    print("FENCE_DISJOINT_AUDIT_PASS")
    print("EXPECTED_FINDINGS=3")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
