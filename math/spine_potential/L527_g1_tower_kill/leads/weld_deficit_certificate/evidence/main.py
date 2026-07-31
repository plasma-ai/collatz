#!/usr/bin/env python3
"""Evidence for the finite weld certificate and its executed frontier.

Exact integer arithmetic; no third-party imports.  With no arguments, writes
to ./output/results.json.  An optional --output destination permits a verifier
to rerun without overwriting the preserved artifact.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

FAIL: list[str] = []


def check(name: str, condition: bool, detail: str = "") -> None:
    print(f"[{'PASS' if condition else 'FAIL'}] {name}"
          + (f" -- {detail}" if detail else ""))
    if not condition:
        FAIL.append(name)


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def T(n: int) -> int:
    return (3 * n + 1) // 2 if n & 1 else n // 2


def orbit(seed: int) -> list[int]:
    xs = [seed]
    while xs[-1] != 1:
        xs.append(T(xs[-1]))
        if len(xs) > 1_000_000:
            raise RuntimeError("orbit cap")
    return xs


def anchor_rows(seed: int) -> list[dict[str, int | bool]]:
    xs = orbit(seed)
    rows: list[dict[str, int | bool]] = []
    for r, x in enumerate(xs):
        if x & 1 and (r == 0 or not (xs[r - 1] & 1)):
            d = v2(x + 1)
            rows.append({
                "clock": r, "depth": d, "score": 3 * d - 2 * r,
            })
    terminal = len(xs) - 1
    # Exact normalization of the omitted 1,2 tail: its next anchor is 1 at
    # terminal+2.  This gives the terminal anchor its true clearance Q=1.
    suffix = 3 - 2 * (terminal + 2)
    for row in reversed(rows):
        score = int(row["score"])
        row["pd"] = score >= suffix
        row["Q"] = max(
            0, suffix + 2 * (int(row["clock"]) + int(row["depth"]))
        )
        suffix = max(score, suffix)
    return rows


def weld(seed: int, V: int) -> dict[str, object]:
    pd = [row for row in anchor_rows(seed) if row["pd"]]
    prefix = []
    for row in pd:
        if int(row["Q"]) <= V:
            break
        prefix.append(row)
    post = [row for row in prefix if int(row["clock"]) >= seed.bit_length()]
    return {
        "seed": seed,
        "V": V,
        "bits": seed.bit_length(),
        "prefix": prefix,
        "post": post,
    }


def cylinder(word: list[int]) -> tuple[int, int, int]:
    C = O = 0
    for k, bit in enumerate(word):
        C = (3 if bit else 1) * C + (bit << k)
        O += bit
    mod = 1 << len(word)
    R = (-C * pow(pow(3, O, mod), -1, mod)) % mod
    return O, C, R


def word_of(seed: int, N: int) -> list[int]:
    out = []
    x = seed
    for _ in range(N):
        out.append(x & 1)
        x = T(x)
    return out


def crossing(word: list[int], beta: int, score: int) -> bool:
    N = len(word)
    O, C, _ = cylinder(word)
    A = pow(3, O) * ((1 << beta) - 1) + C + (1 << N)
    return 5 * N + score >= 0 and A**3 < (1 << (5 * N + score))


def finite_certificate(seed: int, V: int, N: int, target: int) -> dict[str, object]:
    xs = orbit(seed)
    while len(xs) <= N:
        xs.append(T(xs[-1]))
    word = [x & 1 for x in xs[:N]]
    check(f"certificate {seed}: word ends even", word[-1] == 0)
    rows = []
    for r in range(N):
        if not (xs[r] & 1) or (r and xs[r - 1] & 1):
            continue
        d = v2(xs[r] + 1)
        if r + d >= N:
            continue
        rows.append({
            "clock": r,
            "depth": d,
            "exit": r + d,
            "score": 3 * d - 2 * r,
        })
    suffix = None
    for row in reversed(rows):
        row["finite_pd"] = suffix is None or row["score"] >= suffix
        row["finite_Q"] = 0 if suffix is None else max(
            0, suffix + 2 * row["exit"]
        )
        suffix = row["score"] if suffix is None else max(row["score"], suffix)
    records = [
        row for row in rows if row["clock"] <= target and row["finite_pd"]
    ]
    M = min(row["score"] for row in records)
    beta = seed.bit_length()
    O, C, R = cylinder(word)
    check(f"certificate {seed}: dictionary residue", R == seed)
    check(f"certificate {seed}: exact crossing", crossing(word, beta, M))
    check(f"certificate {seed}: all finite records clear V",
          all(row["finite_Q"] > V for row in records))
    check(f"certificate {seed}: two records post-tape",
          sum(row["clock"] >= beta for row in records) >= 2)
    return {
        "seed": seed, "V": V, "N": N, "target": target, "beta": beta,
        "M": M, "O": O, "C": C, "R": R, "records": records,
    }


def demand_shape(V: int) -> dict[str, object]:
    D = (V + 5) // 3
    A = -(-(3 * D - 2) // 5)
    beta = A + 1
    prefix = (
        [1] * A + [0] + [1] * D + [0]
        + [1] * D + [0] + [1] * D
    )
    score = D - 2 * A - 4
    h = 1
    while not crossing(prefix + [0] * h, beta, score):
        h += 1
    word = prefix + [0] * h
    _, _, R = cylinder(word)
    # Firing controls.
    check(f"V={V}: D-1 breaks compliance", 3 * (D - 1) - 2 <= V)
    check(f"V={V}: removing least tail zero breaks crossing",
          h == 1 or not crossing(prefix + [0] * (h - 1), beta, score))
    check(f"V={V}: residue replays its word", word_of(R, len(word)) == word)
    check(f"V={V}: corrupt residue digit breaks replay",
          word_of(R ^ 2, len(word)) != word)
    return {
        "V": V, "D": D, "A": A, "tail": h, "N": len(word),
        "demand": len(word) - beta,
        "placement_minimum": 3 * D + 3,
        "residue": R,
        "actual_deficit": len(word) - R.bit_length(),
        "inhabited": R < (1 << beta),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).resolve().parent / "output" / "results.json",
    )
    args = parser.parse_args()

    terminal = anchor_rows(1)
    check(
        "implicit 1,2 tail gives the terminal anchor Q=1",
        len(terminal) == 1 and terminal[0]["pd"] and terminal[0]["Q"] == 1,
    )

    expected = [
        (173_715_739, 14, [(28, 8, 25), (37, 9, 17)]),
        (504_856_617, 15, [(29, 6, 29), (37, 11, 30)]),
        (11_333_377_767, 18, [(36, 7, 22), (44, 8, 25)]),
        (41_308_974_939, 21, [(36, 10, 26), (48, 10, 22)]),
    ]
    witnesses = []
    for seed, V, pair in expected:
        got = weld(seed, V)
        actual = [
            (int(row["clock"]), int(row["depth"]), int(row["Q"]))
            for row in got["post"][:2]
        ]
        check(f"seed {seed} verifies through V={V}", len(got["post"]) >= 2
              and actual == pair, f"got {actual}")
        # Witness-digit mutation: it must not reproduce the pinned pair.
        mut = weld(seed ^ 2, V)
        mut_pair = [
            (int(row["clock"]), int(row["depth"]), int(row["Q"]))
            for row in mut["post"][:2]
        ]
        check(f"seed {seed}: corrupt digit breaks pinned witness", mut_pair != pair)
        witnesses.append(got)

    certificates = [
        finite_certificate(655_961, 10, 59, 33),
        finite_certificate(7_429_887, 12, 74, 39),
        finite_certificate(173_715_739, 14, 73, 37),
        finite_certificate(504_856_617, 15, 81, 37),
        finite_certificate(11_333_377_767, 18, 109, 44),
        finite_certificate(41_308_974_939, 21, 112, 48),
    ]
    shapes = [demand_shape(V) for V in range(1, 201)]
    check("optimized shapes V<=200 are uninhabited",
          not any(row["inhabited"] for row in shapes))
    check("optimized-shape actual deficits are in [0,6]",
          min(row["actual_deficit"] for row in shapes) >= 0
          and max(row["actual_deficit"] for row in shapes) <= 6)

    payload = {
        "status": "PASS" if not FAIL else "FAIL",
        "failures": FAIL,
        "witnesses": witnesses,
        "finite_certificates": certificates,
        "demand_shapes": shapes,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n")
    if FAIL:
        raise SystemExit(f"{len(FAIL)} failure(s): {FAIL}")
    print("PASS: witnesses, finite certificates, demand law, and mutations")
    print(f"WROTE {args.output}")


if __name__ == "__main__":
    main()
