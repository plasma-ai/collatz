#!/usr/bin/env python3
"""Exhibit the frozen PERTIF package's owner-grade contradiction.

This leg binds the exact frozen page, then checks the pure-period 1110
counterexample to the sentence saying eventually periodic words are excluded
from the TIF* class.  It does not import or execute either earlier harness.
All arithmetic is integral or an exact numerator/denominator pair.

Failing input: ``--expect-cp 20`` must fail check S2.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path


PINNED_PAGE_SHA256 = "5033ef9794aa88d289bad2b35ff0c10da474c72176462877b17eab84e127a516"
LOT = Path(
    "math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif"
)


def normalized(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True,
                        help="root of the git-archive extraction")
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--expect-cp", type=int, default=19)
    args = parser.parse_args()

    page = args.root / LOT / "_index.md"
    raw = page.read_bytes()
    text = normalized(raw.decode("utf-8"))
    failures: list[str] = []
    checks: list[dict[str, object]] = []

    def check(label: str, ok: bool, detail: dict[str, int | str]) -> None:
        checks.append({"label": label, "ok": ok, "detail": detail})
        fields = " ".join(f"{key}={value}" for key, value in detail.items())
        print(("PASS " if ok else "FAIL ") + label + " :: " + fields)
        if not ok:
            failures.append(label)

    digest = hashlib.sha256(raw).hexdigest()
    theorem_phrase = "TIF* holds outright on the eventually-periodic class"
    counterexample_phrase = "Every TIF* counterexample word is aperiodic"
    correct_scope_phrase = (
        "record excludes eventually periodic words from the "
        "TIF*-*counterexample* class"
    )
    false_grade_phrase = (
        "record excludes eventually periodic words from the TIF\\* class"
    )
    phrase_bits = [
        theorem_phrase in text,
        counterexample_phrase in text,
        correct_scope_phrase in text,
        false_grade_phrase in text,
    ]
    check(
        "S1 frozen page binds both theorem and owner-grade consequence",
        digest == PINNED_PAGE_SHA256 and all(phrase_bits),
        {
            "sha_match": int(digest == PINNED_PAGE_SHA256),
            "theorem": int(phrase_bits[0]),
            "aperiodicity": int(phrase_bits[1]),
            "correct_scope": int(phrase_bits[2]),
            "false_grade": int(phrase_bits[3]),
        },
    )

    # Direct polynomial evaluation for bits 1110: three one positions 0,1,2.
    p = 4
    k = 3
    cp = (3**2) * (2**0) + (3**1) * (2**1) + (3**0) * (2**2)
    d = 3**k - 2**p
    nu_num, nu_den = -cp, d
    check(
        "S2 exact pure-period 1110 data",
        (p, k, cp, d, nu_num, nu_den)
        == (4, 3, args.expect_cp, 11, -19, 11),
        {
            "p": p,
            "k": k,
            "C_p": cp,
            "expected_C_p": args.expect_cp,
            "D": d,
            "nu_num": nu_num,
            "nu_den": nu_den,
        },
    )

    div_star = 3**k > 2**p
    negative_rational = nu_num < 0 and nu_den > 0 and nu_den % 2 == 1
    # Finite 2-adic binary support is a nonnegative integer N.  Such an N
    # cannot solve nu_den*N = nu_num when nu_den>0>nu_num.
    finite_support_impossible = negative_rational
    tif_star = div_star and finite_support_impossible
    check(
        "S3 1110 is eventually periodic, in DIV*, and in TIF*",
        div_star and tif_star,
        {
            "eventually_periodic": 1,
            "three_power": 3**k,
            "two_power": 2**p,
            "negative_rational": int(negative_rational),
            "finite_support_impossible": int(finite_support_impossible),
            "TIF_star": int(tif_star),
        },
    )

    contradiction = phrase_bits[3] and tif_star
    check(
        "S4 owner-grade exclusion from the TIF* class is refuted",
        contradiction,
        {
            "owner_excludes_eventual_from_TIF_star": int(phrase_bits[3]),
            "eventual_member_of_TIF_star": int(tif_star),
            "contradiction": int(contradiction),
        },
    )

    result = {
        "checks": checks,
        "failures": failures,
        "frozen_page_sha256": digest,
        "result": "PASS" if not failures else "FAIL",
    }
    args.output_dir.mkdir(parents=True, exist_ok=True)
    target = args.output_dir / "semantic_contradiction.json"
    target.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    if json.loads(target.read_text()) != result:
        print("FAIL S5 output read-back")
        return 1
    print(f"CHECKS={len(checks)} FAILURES={len(failures)}")
    print("RESULT " + result["result"])
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
