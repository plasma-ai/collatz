#!/usr/bin/env python3
"""Certified theta=2/5 collision table for plan 23.14 / P2."""

from __future__ import annotations

from fractions import Fraction
from functools import lru_cache
import hashlib
import json
import math
from pathlib import Path
import sys
import time


HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
# The recorded sha256 values are digests of computed objects, not of any
# repository file.
WORD_DIGEST_NOTE = (
    "The word digest (word.sha256) is the digest of the computed "
    "60,000-symbol word, not of a repository file."
)
PAIR_DIGEST_NOTE = (
    "Each pair certificate digest (pair_certificate_sha256, collected by q "
    "as pair_digests) is the digest of the computed pair-crossing "
    "certificate rows for that q (one line per certified pair: q, i, k, "
    "floor_start, floor_end, crossings), not of a repository file."
)
N = 60_000
QS = (8, 16, 32, 64, 128, 256, 512, 1024)
XCAP = 200_000
P, D, J0 = 2, 5, 6
MU_LO = Fraction(2_894_197, 1_826_035)
MU_HI = Fraction(301_994, 190_537)
ROOT_BITS = 160


def hard_guard() -> None:
    if len(sys.argv) != 1:
        raise SystemExit(
            "REGISTERED-DOMAIN GUARD: no arguments accepted; "
            "N, q-list, XCAP, and theta are frozen in PRECOMMIT.md"
        )


def mu_certificate() -> dict[str, object]:
    lo_ok = 3 ** MU_LO.denominator > 2 ** MU_LO.numerator
    hi_ok = 3 ** MU_HI.denominator < 2 ** MU_HI.numerator
    assert lo_ok and hi_ok and MU_LO < MU_HI
    return {
        "lo": str(MU_LO),
        "hi": str(MU_HI),
        "lower_integer_power_orientation": lo_ok,
        "upper_integer_power_orientation": hi_ok,
        "width": str(MU_HI - MU_LO),
    }


class Uncertified(Exception):
    def __init__(self, record: dict[str, object]):
        self.record = record
        super().__init__(json.dumps(record, sort_keys=True))


class WordOracle:
    def __init__(self) -> None:
        self.comparisons = 0
        self.true = 0
        self.false = 0
        self.failures: list[dict[str, object]] = []

    def ge_root(self, A: int, B: int, j: int) -> bool:
        """Certify A*mu-B >= j^(2/5), with exact integer comparisons."""
        self.comparisons += 1
        if j == 0:
            answer = 3**A >= 2**B
            self.true += int(answer)
            self.false += int(not answer)
            return answer
        lo = A * MU_LO - B
        hi = A * MU_HI - B
        if hi < 0:
            self.false += 1
            return False
        if lo > 0:
            lower_cmp = lo.numerator**D - (
                (j**P) * (lo.denominator**D)
            )
        else:
            lower_cmp = -1
        upper_cmp = hi.numerator**D - ((j**P) * (hi.denominator**D))
        if lower_cmp > 0:
            self.true += 1
            return True
        if upper_cmp < 0:
            self.false += 1
            return False
        rec = {
            "kind": "word_ceil",
            "A": A,
            "B": B,
            "j": j,
            "linear_lo": str(lo),
            "linear_hi": str(hi),
            "lower_power_gap": str(lower_cmp),
            "upper_power_gap": str(upper_cmp),
        }
        self.failures.append(rec)
        raise Uncertified(rec)

    def ceil_F(self, j: int) -> int:
        if j == 0:
            return 0
        # Display-quality floating arithmetic supplies only a starting point.
        # Both correction loops terminate on exact oracle comparisons.
        mu_hint = math.log2(3)
        a = max(0, int((j ** (P / D) + j * (2 - mu_hint)) / (mu_hint - 1)) - 3)
        while a > 0 and self.ge_root(a - 1 + j, a - 1 + 2 * j, j):
            a -= 1
        while not self.ge_root(a + j, a + 2 * j, j):
            a += 1
        return a


def generate_word() -> tuple[bytes, WordOracle]:
    oracle = WordOracle()
    word = bytearray([2]) * J0
    previous = oracle.ceil_F(J0 - 1)
    for j in range(J0, N):
        current = oracle.ceil_F(j)
        increment = current - previous
        if increment not in (0, 1):
            raise AssertionError((j, previous, current))
        word.append(1 + increment)
        previous = current
    return bytes(word), oracle


def suffix_automaton_complexities(word: bytes) -> tuple[list[int], int]:
    lengths = [0]
    links = [-1]
    transitions: list[dict[int, int]] = [{}]
    last = 0
    for symbol in word:
        cur = len(lengths)
        lengths.append(lengths[last] + 1)
        links.append(-1)
        transitions.append({})
        q = last
        while q != -1 and symbol not in transitions[q]:
            transitions[q][symbol] = cur
            q = links[q]
        if q == -1:
            links[cur] = 0
        else:
            r = transitions[q][symbol]
            if lengths[q] + 1 == lengths[r]:
                links[cur] = r
            else:
                clone = len(lengths)
                lengths.append(lengths[q] + 1)
                links.append(links[r])
                transitions.append(dict(transitions[r]))
                while q != -1 and transitions[q].get(symbol) == r:
                    transitions[q][symbol] = clone
                    q = links[q]
                links[r] = links[cur] = clone
        last = cur
    difference = [0] * (len(word) + 2)
    for state in range(1, len(lengths)):
        lo = lengths[links[state]] + 1
        hi = lengths[state]
        difference[lo] += 1
        difference[hi + 1] -= 1
    counts = [0] * (len(word) + 1)
    running = 0
    for q in range(1, len(word) + 1):
        running += difference[q]
        counts[q] = running
    return counts, len(lengths)


def x0_ceil(q: int) -> int:
    def condition(n: int) -> bool:
        lo = D * (MU_LO - 1)
        hi = D * (MU_HI - 1)
        rhs = (P * q) ** D
        lower = (lo.numerator**D) * (n ** (D - P))
        lower_rhs = rhs * (lo.denominator**D)
        upper = (hi.numerator**D) * (n ** (D - P))
        upper_rhs = rhs * (hi.denominator**D)
        if lower >= lower_rhs:
            return True
        if upper < upper_rhs:
            return False
        raise Uncertified(
            {
                "kind": "X0",
                "q": q,
                "n": n,
                "lower_gap": str(lower - lower_rhs),
                "upper_gap": str(upper - upper_rhs),
            }
        )

    hint = max(
        J0,
        math.ceil(
            ((P * q / D) / (math.log2(3) - 1)) ** (D / (D - P))
        ),
    )
    while hint > J0 and condition(hint - 1):
        hint -= 1
    while not condition(hint):
        hint += 1
    return max(J0, hint)


def iroot(n: int, k: int) -> int:
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + k - 1) // k)
    while True:
        y = ((k - 1) * x + n // (x ** (k - 1))) // k
        if y >= x:
            break
        x = y
    while (x + 1) ** k <= n:
        x += 1
    while x**k > n:
        x -= 1
    return x


@lru_cache(maxsize=None)
def root_iv(n: int) -> tuple[Fraction, Fraction]:
    scale = 1 << ROOT_BITS
    target = (n**P) * (scale**D)
    z = iroot(target, D)
    assert z**D <= target < (z + 1) ** D
    return Fraction(z, scale), Fraction(z + 1, scale)


def G_iv(k: int, y: int) -> tuple[Fraction, Fraction]:
    a, b = root_iv(y + k)
    c, e = root_iv(y)
    h_lo, h_hi = a - e, b - c
    lo = ((2 - MU_HI) * k + h_lo) / (MU_HI - 1)
    hi = ((2 - MU_LO) * k + h_hi) / (MU_LO - 1)
    return lo, hi


def certified_floor(
    iv: tuple[Fraction, Fraction],
    *,
    q: int,
    i: int,
    k: int,
    endpoint: str,
) -> int:
    lo, hi = iv
    floor_lo = lo.numerator // lo.denominator
    # The root enclosure is conservative; require the upper endpoint to lie
    # strictly below the next integer.
    if hi < floor_lo + 1:
        return floor_lo
    raise Uncertified(
        {
            "kind": "collision_floor",
            "q": q,
            "i": i,
            "k": k,
            "endpoint": endpoint,
            "interval_lo": str(lo),
            "interval_hi": str(hi),
            "gap_width": str(hi - lo),
            "floor_lo": floor_lo,
            "floor_hi": hi.numerator // hi.denominator,
        }
    )


def event_census(q: int, X0: int) -> tuple[dict[str, object], list[dict[str, object]]]:
    total = 0
    maximum = 0
    histogram: dict[int, int] = {0: 0, 1: 0}
    failures: list[dict[str, object]] = []
    digest = hashlib.sha256()
    examples: list[dict[str, int]] = []
    for k in range(1, q + 1):
        for i in range(0, q - k + 1):
            try:
                floor_start = certified_floor(
                    G_iv(k, X0 + i), q=q, i=i, k=k, endpoint="X0+i"
                )
                floor_end = certified_floor(
                    G_iv(k, XCAP + i), q=q, i=i, k=k, endpoint="XCAP+i"
                )
            except Uncertified as exc:
                failures.append(exc.record)
                continue
            crossings = floor_start - floor_end
            digest.update(f"{q},{i},{k},{floor_start},{floor_end},{crossings}\n".encode())
            total += crossings
            maximum = max(maximum, crossings)
            histogram[crossings] = histogram.get(crossings, 0) + 1
            if crossings and len(examples) < 12:
                examples.append(
                    {
                        "i": i,
                        "k": k,
                        "floor_start": floor_start,
                        "floor_end": floor_end,
                        "crossings": crossings,
                    }
                )
    return (
        {
            "pairs": q * (q + 1) // 2,
            "certified_pairs": q * (q + 1) // 2 - len(failures),
            "crossings": total,
            "max_per_pair": maximum,
            "histogram": {str(k): v for k, v in sorted(histogram.items())},
            "pair_certificate_sha256": digest.hexdigest(),
            "first_crossing_examples": examples,
        },
        failures,
    )


def main() -> None:
    hard_guard()
    started = time.monotonic()
    failures: list[dict[str, object]] = []
    try:
        word, oracle = generate_word()
    except Uncertified as exc:
        failures.append(exc.record)
        word = b""
        oracle = WordOracle()

    rows: list[dict[str, object]] = []
    if word:
        counts, automaton_states = suffix_automaton_complexities(word)
        for q in QS:
            try:
                X0 = x0_ceil(q)
                census, local_failures = event_census(q, X0)
                failures.extend(local_failures)
            except Uncertified as exc:
                failures.append(exc.record)
                X0 = -1
                census = {
                    "pairs": q * (q + 1) // 2,
                    "certified_pairs": 0,
                    "crossings": None,
                    "max_per_pair": None,
                    "histogram": {},
                    "pair_certificate_sha256": None,
                    "first_crossing_examples": [],
                }
            theorem_bound = (
                X0 + (q + 1) + q * (q + 1) // 2 + (J0 + 1)
                if X0 >= 0
                else None
            )
            smoke_bound = (
                X0 + q * (q + 1) // 2 + 2 * q + 64 if X0 >= 0 else None
            )
            row = {
                "q": q,
                "X0_ceil": X0,
                "p_prefix": counts[q],
                "theorem_display_bound": theorem_bound,
                "smoke_bound": smoke_bound,
                "display_pass": theorem_bound is not None
                and counts[q] <= theorem_bound,
                "smoke_pass": smoke_bound is not None and counts[q] <= smoke_bound,
                "events": census,
            }
            rows.append(row)
            print("ROW " + json.dumps(row, sort_keys=True), flush=True)
    else:
        automaton_states = 0

    all_floors_certified = not failures
    crossing_cap_pass = bool(rows) and all(
        row["events"]["max_per_pair"] is not None
        and row["events"]["max_per_pair"] <= 1
        for row in rows
    )
    bounds_pass = bool(rows) and all(
        row["display_pass"] and row["smoke_pass"] for row in rows
    )
    registered_pass = all_floors_certified and crossing_cap_pass and bounds_pass
    result = {
        "probe": "P2_theta_2_over_5_collision_certificate",
        "registered_domain": {
            "theta": [P, D],
            "N": N,
            "q": list(QS),
            "XCAP": XCAP,
            "J0": J0,
        },
        "mu_certificate": mu_certificate(),
        "root_bits": ROOT_BITS,
        "digest_note": WORD_DIGEST_NOTE + " " + PAIR_DIGEST_NOTE,
        "word": {
            "length": len(word),
            "twos": word.count(2),
            "sha256": hashlib.sha256(word).hexdigest() if word else None,
            "suffix_automaton_states": automaton_states,
            "oracle_comparisons": oracle.comparisons,
            "oracle_true": oracle.true,
            "oracle_false": oracle.false,
        },
        "rows": rows,
        "uncertified_anchors_with_exact_gaps": failures,
        "predicates": {
            "all_word_and_floor_decisions_certified": all_floors_certified,
            "all_pair_crossing_caps_pass": crossing_cap_pass,
            "all_complexity_bounds_pass": bounds_pass,
        },
        "root_cache_entries": root_iv.cache_info().currsize,
        "registered_pass": registered_pass,
        "elapsed_seconds": time.monotonic() - started,
    }
    OUT.mkdir(exist_ok=True)
    (OUT / "collision_table.json").write_text(
        json.dumps(
            {"digest_note": PAIR_DIGEST_NOTE, "rows": rows},
            indent=2,
            sort_keys=True,
        )
        + "\n"
    )
    (OUT / "certification_log.json").write_text(
        json.dumps(
            {
                "mu_certificate": result["mu_certificate"],
                "root_bits": ROOT_BITS,
                "digest_note": result["digest_note"],
                "word": result["word"],
                "uncertified_anchors_with_exact_gaps": failures,
                "pair_digests": {
                    str(row["q"]): row["events"]["pair_certificate_sha256"]
                    for row in rows
                },
            },
            indent=2,
            sort_keys=True,
        )
        + "\n"
    )
    (OUT / "verdict.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        "RESULT "
        + json.dumps(
            {
                "registered_pass": registered_pass,
                "predicates": result["predicates"],
                "uncertified_count": len(failures),
                "elapsed_seconds": result["elapsed_seconds"],
            },
            sort_keys=True,
        ),
        flush=True,
    )
    raise SystemExit(0 if registered_pass else 1)


if __name__ == "__main__":
    main()

