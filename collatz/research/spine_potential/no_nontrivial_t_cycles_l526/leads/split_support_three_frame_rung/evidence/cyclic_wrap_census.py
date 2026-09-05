#!/usr/bin/env python3
"""Exact cyclic split-support census at j=7,8.

The constant-time rho update is derived from the cyclic seam law
Delta E_i = -d_0 + d_i (1 <= i < q), and is cross-checked against direct
word reconstruction before being used for the full census.
"""
from __future__ import annotations

import argparse
import itertools
import json
import signal
from collections import Counter
from pathlib import Path

CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55]


def convergents():
    out = []
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    for a in CF:
        p, q = a * pm1 + pm2, a * qm1 + qm2
        out.append((p, q))
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
    return out


CONV = convergents()
WORDS = [(1,), (2,)]
for j in range(2, len(CF)):
    WORDS.append(WORDS[j - 1] * CF[j] + WORDS[j - 2])


def rho(word):
    value, two = 0, 1
    for letter in word:
        value = 3 * value + two
        two <<= letter
    return value


def changed_word(word, seam_signs):
    result = list(word)
    q = len(word)
    for seam, sign in seam_signs.items():
        result[(seam - 1) % q] += sign
        result[seam] -= sign
    return result


def level(j: int, direct_limit: int) -> dict:
    p, q = CONV[j]
    word = WORDS[j]
    assert len(word) == q and sum(word) == p
    D = (1 << p) - 3**q
    modulus = abs(D)
    base = rho(word)
    base0 = 3 ** (q - 1)
    inv2 = pow(2, -1, modulus)

    heights = [0]
    for letter in word:
        heights.append(heights[-1] + letter)
    term_mod = [
        ((1 << heights[i]) * pow(3, q - 1 - i, modulus)) % modulus
        for i in range(q)
    ]

    counts = Counter()
    hits = []
    direct_checks = 0
    direct_by_case = Counter()
    valid_by_case = Counter()
    minimum_per_present_case = 100
    for r in range(q):
        pair = (r, (r + 1) % q)
        excluded = {(r - 1) % q, r, (r + 1) % q, (r + 2) % q}
        for singleton in range(q):
            if singleton in excluded:
                continue
            seams = (pair[0], pair[1], singleton)
            for signs in itertools.product((1, -1), repeat=3):
                seam_signs = dict(zip(seams, signs))
                candidate = changed_word(word, seam_signs)
                if min(candidate) <= 0:
                    continue
                counts["valid"] += 1
                is_wrap = 0 in seam_signs
                counts["wrap" if is_wrap else "nonwrap"] += 1
                is_original_fixedcut = (
                    1 <= r < q - 2 and 1 <= singleton < q
                )
                counts[
                    "original_fixedcut" if is_original_fixedcut else "cyclic_edge_extension"
                ] += 1
                case_name = (
                    "absent"
                    if 0 not in seam_signs
                    else "singleton0"
                    if singleton == 0
                    else "pair01"
                    if r == 0
                    else "pair_last0"
                )
                valid_by_case[case_name] += 1

                d0 = seam_signs.get(0, 0)
                scale = {0: 1, 1: inv2, -1: 2}[d0]
                residue = (base0 + scale * (base - base0)) % modulus
                for seam, sign in seam_signs.items():
                    if seam == 0:
                        continue
                    multiplier_minus_one = 1 if sign == 1 else -inv2
                    residue = (
                        residue
                        + scale * term_mod[seam] * multiplier_minus_one
                    ) % modulus

                if (
                    direct_checks < direct_limit
                    or direct_by_case[case_name] < minimum_per_present_case
                ):
                    assert rho(candidate) % modulus == residue
                    direct_checks += 1
                    direct_by_case[case_name] += 1
                if residue == 0:
                    counts["hits"] += 1
                    if len(hits) < 20:
                        hits.append(
                            {
                                "pair_start": r,
                                "singleton": singleton,
                                "signs": list(signs),
                                "wrap": is_wrap,
                                "word": candidate,
                            }
                        )

    expected_nonwrap = {7: 168_555, 8: 810_753}[j]
    assert counts["original_fixedcut"] == expected_nonwrap
    assert counts["hits"] == 0
    assert direct_checks >= direct_limit, (j, direct_checks, direct_limit, dict(direct_by_case))
    assert set(direct_by_case) == set(valid_by_case)
    assert all(
        direct_by_case[name] >= min(minimum_per_present_case, valid)
        for name, valid in valid_by_case.items()
    )
    counts["hits"] = 0
    return {
        "j": j,
        "p": p,
        "q": q,
        "D_sign": (D > 0) - (D < 0),
        "counts": dict(counts),
        "direct_update_checks": direct_checks,
        "direct_update_checks_by_case": dict(direct_by_case),
        "valid_rows_by_case": dict(valid_by_case),
        "hits": hits,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--timeout-seconds", type=int, default=180)
    parser.add_argument("--direct-checks-per-level", type=int, default=1000)
    args = parser.parse_args()
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError("alarm")))
    signal.alarm(args.timeout_seconds)
    args.out.mkdir(parents=True, exist_ok=True)
    rows = [level(j, args.direct_checks_per_level) for j in (7, 8)]
    result = {
        "arithmetic": "exact modular integers; direct full-rho cross-checks",
        "family": "all cyclic adjacent-pair plus separated-singleton seam configurations",
        "rows": rows,
        "total_valid": sum(row["counts"]["valid"] for row in rows),
        "total_wrap": sum(row["counts"]["wrap"] for row in rows),
        "total_nonwrap": sum(row["counts"]["nonwrap"] for row in rows),
        "total_hits": sum(row["counts"]["hits"] for row in rows),
    }
    (args.out / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
