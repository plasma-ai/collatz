#!/usr/bin/env python3
"""Exact per-configuration witness table for the 3,534 j=5 candidate slices."""

from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import math
import time
from pathlib import Path

PQS = [
    (1, 1),
    (2, 1),
    (3, 2),
    (8, 5),
    (19, 12),
    (65, 41),
    (84, 53),
]
CF = [1, 1, 1, 2, 2, 3, 1]


def stdword(j: int) -> tuple[int, ...]:
    w = {0: (1,), 1: (2,)}
    for k in range(2, j + 1):
        w[k] = w[k - 1] * CF[k] + w[k - 2]
    return w[j]


def norm_value(
    terms: list[tuple[int, int, int, int]],
    shift: tuple[int, ...],
    p: int,
    q: int,
) -> tuple[int, int, int]:
    lam = min(term[2] + u * p for term, u in zip(terms, shift))
    mu = min(term[3] - u * q for term, u in zip(terms, shift))
    C = 0
    for (sgn, coeff, a, b), u in zip(terms, shift):
        e, f = a + u * p - lam, b - u * q - mu
        assert e >= 0 and f >= 0
        C += sgn * coeff * (1 << e) * 3**f
    return C, lam, mu


def systems(
    seams: tuple[int, int, int],
    signs: tuple[int, int, int],
    collapse: str,
) -> list[tuple[int, int, int, int]]:
    j = 5
    p, q = PQS[j]
    p1, q1 = PQS[j - 1]
    p2, q2 = PQS[j - 2]
    w = stdword(j)
    heights = [0]
    for x in w:
        heights.append(heights[-1] + x)
    if collapse == "D1":
        unit = (1 << p1) - 3**q1
        base = ((-1) ** j, 1, p + p1 - 2, 1)
    elif collapse == "D2":
        unit = (1 << p2) - 3**q2
        a = CF[j]
        S = sum(3 ** ((a - 1 - t) * q1) * (1 << (t * p1)) for t in range(a))
        base = ((-1) ** (j - 1), S, p1 + p2 - 2, q2 + 1)
        assert math.gcd((1 << p) - 3**q, unit) == 1
    else:
        raise ValueError(collapse)
    terms = [base]
    for s, d in zip(seams, signs):
        V = heights[s] - (1 if d < 0 else 0)
        terms.append((d * (1 if unit > 0 else -1), abs(unit), V, q - s))
    return terms


SHIFTS = (
    (0, 0, 0, 0),
    (0, 1, 0, 0),
    (0, 1, 1, 0),
    (0, 1, 1, 1),
)


def first_witness(C: int, target: int, max_e: int) -> tuple[str, int, int, int] | None:
    """First 2^e/3^e residue separating C from target, ordered by e then base."""
    for e in range(1, max_e + 1):
        for base in (2, 3):
            mod = base**e
            c, t = C % mod, target % mod
            if c != t:
                return str(base), e, c, t
    return None


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-exponent", type=int, default=32)
    ap.add_argument("--timeout-seconds", type=int, default=120)
    ap.add_argument("--out", type=Path, default=Path("."))
    args = ap.parse_args()
    if not (1 <= args.max_exponent <= 128):
        raise SystemExit("witness bound refused")
    args.out.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    p, q = PQS[5]
    D = (1 << p) - 3**q
    assert D != 0
    M = abs(D)

    residual = []
    direct_hits = 0
    total = 0
    for seams in itertools.combinations(range(1, q + 1), 3):
        if time.monotonic() - start > args.timeout_seconds:
            raise TimeoutError(f"after {total} configurations")
        for signs in itertools.product((-1, 1), repeat=3):
            total += 1
            candidates = []
            # The route's rederivation enables D2 only when a_j = 1.
            # Here a_5 = 3, so the j=5 candidate set is the D1-only set.
            for collapse in ("D1",):
                terms = systems(seams, signs, collapse)
                for shift in SHIFTS:
                    C, lam, mu = norm_value(terms, shift, p, q)
                    candidates.append((abs(C), C, collapse, shift, lam, mu))
            best = min(candidates)
            # Every normalization is congruent up to a 2/3 unit, so direct
            # divisibility of the selected representative is decisive.
            if best[1] % D == 0:
                direct_hits += 1
            band = best[0] // M
            if band == 0:
                continue
            assert 1 <= band <= 17
            t = band if best[1] * D > 0 else -band
            target = t * D
            assert abs(best[1] - target) < M
            wit = first_witness(best[1], target, args.max_exponent)
            residual.append(
                {
                    "s1": seams[0],
                    "s2": seams[1],
                    "s3": seams[2],
                    "d1": signs[0],
                    "d2": signs[1],
                    "d3": signs[2],
                    "collapse": best[2],
                    "shift": "".join(map(str, best[3])),
                    "lambda": best[4],
                    "mu": best[5],
                    "C": best[1],
                    "abs_band": band,
                    "candidate_t": t,
                    "remainder": best[1] - target,
                    "witness_base": "" if wit is None else wit[0],
                    "witness_exponent": "" if wit is None else wit[1],
                    "C_mod_witness": "" if wit is None else wit[2],
                    "tD_mod_witness": "" if wit is None else wit[3],
                }
            )

    assert total == 8 * math.comb(q, 3) == 85_280
    assert direct_hits == 0
    assert len(residual) == 3_534
    survivors = [r for r in residual if not r["witness_base"]]
    hist_band: dict[int, int] = {}
    hist_wit: dict[str, int] = {}
    for r in residual:
        hist_band[r["abs_band"]] = hist_band.get(r["abs_band"], 0) + 1
        key = (
            "survivor"
            if not r["witness_base"]
            else f"{r['witness_base']}^{r['witness_exponent']}"
        )
        hist_wit[key] = hist_wit.get(key, 0) + 1
    assert max(hist_band) == 17

    table = args.out / "per_config.tsv"
    with table.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(residual[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(residual)
    result = {
        "domain": "all signed 3-seam configurations at j=5",
        "total": total,
        "candidate_rows": len(residual),
        "band_histogram": hist_band,
        "direct_hits": direct_hits,
        "witness_histogram": hist_wit,
        "survivors": survivors,
        "max_exponent": args.max_exponent,
        "elapsed_seconds": time.monotonic() - start,
    }
    result_path = args.out / "result.json"
    result_path.write_text(json.dumps(result, indent=2) + "\n")
    report = args.out / "REPORT.md"
    report.write_text(
        "# P3 report — j=5 candidate-slice witness kill\n\n"
        f"Exhausted {total} configurations and reproduced exactly 3,534 candidate "
        f"rows with band histogram {hist_band}.  Direct divisibility hits: "
        f"{direct_hits}.\n\n"
        f"Bounded 2/3 witness histogram: {hist_wit}.  Survivors: "
        f"{len(survivors)}.\n\n"
        "For each row the selected C lies in the signed band of exactly one "
        "possible nonzero multiple tD.  The table records the first modulus "
        "2^e or 3^e, e<=32, for which C and tD have distinct residues.  Thus "
        "every non-survivor is killed without factoring D.\n"
    )
    sums = args.out / "SHA256SUMS"
    paths = [Path(__file__), table, result_path, report]
    sums.write_text("".join(f"{digest(x)}  {x.name}\n" for x in paths))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
