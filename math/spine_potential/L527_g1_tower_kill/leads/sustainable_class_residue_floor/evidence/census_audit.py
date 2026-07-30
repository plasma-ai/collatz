#!/usr/bin/env python3
"""Independent finite audit of the 20.2 outer-surrogate census.

This script deliberately does not call census_source.test_A/test_B for its
third semantics.  It exhausts the integer future-score threshold G on each
word, checks the definition literally, and compares that accepted residue set
with both source implementations.

It also separates three mutations which the survey report conflated:

* inverse-only: replace 3^{-O} by 5^{-O} in the final residue map, leaving the
  accepted word set and the +1 gauge untouched;
* gauge-no-carry: replace X' = 3X + 2^k by X' = 3X in acceptance;
* ledger: replace the interior coefficient 3 d' by 2 d'.

All domains are finite and explicit on the command line.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import census_source as src


NEG = -(10**9)


def residue(word: list[int], inverse_base: int = 3) -> int:
    """Return -C_N * inverse_base^{-O_N} mod 2^N, with 0 represented by 2^N."""
    n = len(word)
    modulus = 1 << n
    carry = 0
    ones = 0
    for k, bit in enumerate(word):
        if bit:
            carry = 3 * carry + (1 << k)
            ones += 1
    r = (-carry * pow(pow(inverse_base, ones, modulus), -1, modulus)) % modulus
    return modulus if r == 0 else r


def last_dip_independent(word: list[int], v: int, *, no_carry: bool = False) -> int:
    """Last k with Delta(k) <= v, in numerator form X_k <= v 2^k."""
    x = 1
    last = 0
    for k, bit in enumerate(word):
        if bit:
            x = 3 * x if no_carry else 3 * x + (1 << k)
        if x <= (v << (k + 1)):
            last = k + 1
    return last


def anchor_data(word: list[int]) -> tuple[list[tuple[int, int, int]], tuple[int, int] | None]:
    """Complete anchors (r,d,B) and optional truncated trailing run."""
    out: list[tuple[int, int, int]] = []
    truncated = None
    k = 0
    n = len(word)
    while k < n:
        if word[k] == 0:
            k += 1
            continue
        r = k
        while k < n and word[k] == 1:
            k += 1
        d = k - r
        if k == n:
            truncated = (r, d)
        else:
            out.append((r, d, 3 * d - 2 * r))
    return out, truncated


def threshold_representatives(
    anchors: list[tuple[int, int, int]], truncated: tuple[int, int] | None
) -> list[int]:
    """One representative for every distinct pd(G) set relevant to a start."""
    if truncated is None:
        lower = min((b for _, _, b in anchors), default=0) - 1
    else:
        lower = 3 * truncated[1] - 2 * truncated[0]
    vals = {lower}
    vals.update(b for _, _, b in anchors if b >= lower)
    # B+1 is redundant when another anchor score is the next threshold, but
    # retaining it independently audits the source's compressed candidate set.
    vals.update(b + 1 for _, _, b in anchors if b + 1 >= lower)
    return sorted(vals)


def accept_literal(
    word: list[int],
    v: int,
    f: int,
    *,
    no_carry: bool = False,
    ledger_coefficient: int = 3,
) -> bool:
    """Literal ACCEPT(C;N,V,F) semantics from survey report §1.2."""
    anchors, truncated = anchor_data(word)
    last = last_dip_independent(word, v, no_carry=no_carry)
    if truncated is not None and truncated[0] <= f and last < truncated[0]:
        return True
    if not anchors:
        return False

    for g in threshold_representatives(anchors, truncated):
        pd: list[int] = []
        for i, (_, _, b) in enumerate(anchors):
            later_max = max((bb for _, _, bb in anchors[i + 1 :]), default=NEG)
            if b >= later_max and b >= g:
                pd.append(i)
        starts = [i for i in pd if anchors[i][0] <= f and anchors[i][0] > last]
        if not starts:
            continue
        start = starts[-1]  # definition takes the largest qualifying p*
        chain = [i for i in pd if i >= start]
        okay = True
        for j, i in enumerate(chain):
            r, d, _ = anchors[i]
            if j + 1 < len(chain):
                r2, d2, _ = anchors[chain[j + 1]]
                q = 2 * d + ledger_coefficient * d2 - 2 * (r2 - r)
                if q <= v:
                    okay = False
                    break
            elif 5 * d <= v:
                okay = False
                break
        if okay:
            return True
    return False


def word_from_residue(c: int, n: int) -> list[int]:
    x = c
    word = []
    for _ in range(n):
        bit = x & 1
        word.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    return word


def digest(values: set[int]) -> str:
    payload = ",".join(map(str, sorted(values))).encode()
    return hashlib.sha256(payload).hexdigest()


def audit(n: int, values: list[int], f: int) -> dict:
    modulus = 1 << n
    rows = {}
    roundtrip_failures = []
    all_correct_residues = set()
    all_wrong_inverse_residues = set()

    for tail in range(1 << (n - 1)):
        word = [1] + [(tail >> k) & 1 for k in range(n - 1)]
        r = residue(word, 3)
        rw = word_from_residue(r, n)
        if rw != word and len(roundtrip_failures) < 20:
            roundtrip_failures.append({"word_index": tail, "residue": r})
        all_correct_residues.add(r)
        all_wrong_inverse_residues.add(residue(word, 5))

    for v in values:
        literal: set[int] = set()
        source_a: set[int] = set()
        source_b: set[int] = set()
        wrong_inverse_multiset: list[int] = []
        no_carry_count = 0
        ledger_mut_count = 0

        for tail in range(1 << (n - 1)):
            word = [1] + [(tail >> k) & 1 for k in range(n - 1)]
            r = residue(word, 3)
            anchors, trunc = src.runs_of(word, n)
            numerators = src.deltas_A(word, n)
            ld = src.last_dip(numerators, v, n)
            a = src.test_A(anchors, trunc, ld, v, f, n)
            b = src.test_B(anchors, trunc, ld, v, f, n)
            lit = accept_literal(word, v, f)
            if a:
                source_a.add(r)
            if b:
                source_b.add(r)
            if lit:
                literal.add(r)
                wrong_inverse_multiset.append(residue(word, 5))
            if accept_literal(word, v, f, no_carry=True):
                no_carry_count += 1
            if accept_literal(word, v, f, ledger_coefficient=2):
                ledger_mut_count += 1

        wrong_set = set(wrong_inverse_multiset)
        rows[str(v)] = {
            "literal": {
                "count": len(literal),
                "min": min(literal) if literal else None,
                "sha256": digest(literal),
            },
            "source_A": {
                "count": len(source_a),
                "min": min(source_a) if source_a else None,
                "sha256": digest(source_a),
            },
            "source_B": {
                "count": len(source_b),
                "min": min(source_b) if source_b else None,
                "sha256": digest(source_b),
            },
            "A_equals_B_equals_literal": source_a == source_b == literal,
            "inverse_only_mutation": {
                "accepted_word_count": len(wrong_inverse_multiset),
                "unique_output_residues": len(wrong_set),
                "collisions": len(wrong_inverse_multiset) - len(wrong_set),
                "min": min(wrong_set) if wrong_set else None,
                "sha256": digest(wrong_set),
                "leaf_count_changed": len(wrong_inverse_multiset) != len(literal),
            },
            "gauge_no_carry_count": no_carry_count,
            "gauge_count_changed": no_carry_count != len(literal),
            "ledger_coefficient_2_count": ledger_mut_count,
            "ledger_count_changed": ledger_mut_count != len(literal),
        }

    return {
        "N": n,
        "F": f,
        "V": values,
        "total_odd_classes": 1 << (n - 1),
        "correct_residue_bijection": {
            "unique": len(all_correct_residues),
            "expected": 1 << (n - 1),
            "roundtrip_failures": roundtrip_failures,
        },
        "wrong_inverse_global": {
            "unique": len(all_wrong_inverse_residues),
            "expected": 1 << (n - 1),
            "collisions": (1 << (n - 1)) - len(all_wrong_inverse_residues),
        },
        "rows": rows,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--N", type=int, required=True)
    parser.add_argument("--F", type=int, required=True)
    parser.add_argument("--V", type=int, nargs="+", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not (2 <= args.N <= 20):
        raise SystemExit("--N must lie in [2,20] for this exhaustive audit")
    result = audit(args.N, args.V, args.F)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, sort_keys=True))
    if result["correct_residue_bijection"]["roundtrip_failures"]:
        return 1
    if any(not row["A_equals_B_equals_literal"] for row in result["rows"].values()):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
