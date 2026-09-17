#!/usr/bin/env python3
"""Independent stdlib verifier for the weighted-lattice certificates."""

from __future__ import annotations

import hashlib
import json
from math import gcd
from pathlib import Path


HERE = Path(__file__).resolve().parent


def affine_numerator(pattern: tuple[int, ...]) -> int:
    c = 0
    elapsed = 0
    for d in pattern:
        elapsed += d + 1
        c = 3**d * c + 2**elapsed
    return c


def main() -> int:
    data = json.loads((HERE / "output" / "svp_verdict.json").read_text())
    assert data["formulation_sha256"] == hashlib.sha256(
        (HERE / "FORMULATION.txt").read_bytes()
    ).hexdigest()
    assert data["rows_expected"] == data["rows_completed"] == len(data["rows"]) == 14
    hits = 0
    rows_out = []
    for row in data["rows"]:
        pattern = tuple(map(int, row["pattern"]))
        length, delta = len(pattern), sum(pattern)
        total = length + delta
        f = 3**delta - 2**total
        c = affine_numerator(pattern)
        m = f // gcd(c, f)
        q = m * 3 ** row["r"]
        modulus = 2 ** (2 * total)
        u = (-q) % modulus
        starts = []
        elapsed = 0
        for d in pattern:
            starts.append(elapsed)
            elapsed += d + 1
        exponents = starts + [total + e for e in starts]
        widths = [2**d for d in pattern] * 2
        assert (length, delta, total, f, c, m, q, modulus, u) == (
            row["L"],
            row["Delta"],
            row["S"],
            row["F"],
            row["C"],
            row["M"],
            row["q"],
            row["N"],
            row["u"],
        )
        assert exponents == row["exponents"] and widths == row["widths"]
        assert q < 2**total

        x, nu, weighted = row["x"], row["nu"], row["weighted_shortest_vector"]
        assert len(x) == len(widths) and len(weighted) == len(widths) + 1
        decoded = []
        for i, width in enumerate(widths):
            weight = 4 * q // width
            assert weighted[i] % weight == 0
            decoded.append(weighted[i] // weight)
        assert decoded == x and weighted[-1] == 8 * nu
        assert row["shortest_squared_norm"] == sum(z * z for z in weighted)
        residues = [(u * (1 << e)) % modulus for e in exponents]
        relation = sum(a * v for a, v in zip(x, residues)) - nu
        assert relation % modulus == 0
        assert relation // modulus == row["congruence_quotient"]

        in_box = (
            (any(x) or nu != 0)
            and all(abs(a) <= width - 1 for a, width in zip(x, widths))
            and abs(nu) <= q // 2
        )
        assert in_box == row["in_naive_box"]
        if row["status"] == "short-vector-found":
            assert in_box
            hits += 1
        elif row["status"] == "unresolvable-from-rows":
            assert not in_box
        else:
            raise AssertionError((row["name"], row["status"]))

        # Realize x as an actual pair of allowed corner words and check their
        # exact centered modular displacement.  This is independent of fplll.
        a = sum(max(t, 0) * (1 << e) for t, e in zip(x, exponents))
        b = sum(max(-t, 0) * (1 << e) for t, e in zip(x, exponents))
        assert all(max(t, 0) < w and max(-t, 0) < w for t, w in zip(x, widths)) \
            if in_box else True
        ra, rb = (u * a) % modulus, (u * b) % modulus
        centered = (ra - rb) % modulus
        if centered > modulus // 2:
            centered -= modulus
        if in_box:
            assert centered == nu
        rows_out.append(
            {
                "name": row["name"],
                "status": row["status"],
                "exact_congruence_verified": True,
                "naive_box_verified": in_box,
                "realized_pair_residues": [ra, rb],
                "realized_pair_hits_fibre": [0 < ra < q, 0 < rb < q],
                "centered_displacement": centered,
            }
        )
    assert hits == 13
    assert data["verdict"] == "short-vector-found"
    assert data["verdict_fields"] == {
        "no-short-vector-at-naive-density-threshold": False,
        "short-vector-found": True,
        "unresolvable-from-rows": False,
    }
    result = {
        "verified": True,
        "rows": len(data["rows"]),
        "short_vector_certificates": hits,
        "global_verdict": data["verdict"],
        "row_checks": rows_out,
    }
    (HERE / "output" / "certificate_verification.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n"
    )
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
