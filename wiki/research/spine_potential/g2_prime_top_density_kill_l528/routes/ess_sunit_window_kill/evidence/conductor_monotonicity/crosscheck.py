#!/usr/bin/env python3
"""Independent exact finite-prefix check for conductor monotonicity.

Unlike the primary certificate's direct atanh(1/2) expansion for ln 3,
this checker uses ln 3 = ln 2 + 2*atanh(1/5).  It independently rebuilds
the spine and compares the digest of the recomputed transition records with
its expected value.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path


# SHA-256 of the compact JSON serialization of the 648 computed
# transition rows.
EXPECTED_DIGEST = "8ab253d3b55a8767568b7948c9f2cc6f87148054beb406781c15e0adb897b471"


def series(d: int, scale: int, terms: int) -> tuple[int, int]:
    lo = hi = 0
    power = d
    for j in range(terms):
        den = (2 * j + 1) * power
        q, r = divmod(2 * scale, den)
        lo += q
        hi += q + int(bool(r))
        power *= d * d
    num = 2 * d * d * scale
    den = (2 * terms + 1) * (d * d - 1) * d ** (2 * terms + 1)
    q, r = divmod(num, den)
    hi += q + int(bool(r))
    return lo, hi


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--output-dir", type=Path, default=Path(__file__).with_name("output")
    )
    ns = ap.parse_args()
    try:
        Q = 10**1100
        l2 = series(3, Q, 2500)
        l32 = series(5, Q, 2500)
        l3 = (l2[0] + l32[0], l2[1] + l32[1])
        left, right = (1, 1), (2, 1)
        previous = None
        rows = []
        direct = criterion_count = 0
        while True:
            a, k = left[0] + right[0], left[1] + right[1]
            low = a * l2[0] - k * l3[1]
            high = a * l2[1] - k * l3[0]
            if low > 0:
                sign = 1
            elif high < 0:
                sign = -1
            else:
                raise AssertionError(f"ambiguous independent interval at {a},{k}")
            if previous is not None:
                aprev, kprev = previous
                q = k - kprev
                if 10 * q > 120 + 133 * k.bit_length():
                    mode = "L328_bit_criterion"
                    criterion_count += 1
                else:
                    if not abs((1 << a) - 3**k) > abs((1 << aprev) - 3**kprev):
                        raise AssertionError("independent direct comparison failed")
                    mode = "direct_integer"
                    direct += 1
                rows.append((aprev, kprev, a, k, mode))
            if sign < 0:
                left = (a, k)
            else:
                right = (a, k)
            previous = (a, k)
            if k >= 1 << 200:
                break
        digest = hashlib.sha256(json.dumps(rows, separators=(",", ":")).encode()).hexdigest()
        if digest != EXPECTED_DIGEST:
            raise AssertionError(f"transition digest {digest} != {EXPECTED_DIGEST}")
        if (len(rows), direct, criterion_count) != (648, 14, 634):
            raise AssertionError("independent transition counts changed")
        report = {
            "claim": "independent exact finite-prefix reproduction",
            "ln3_identity": "ln3=2*atanh(1/3)+2*atanh(1/5)",
            "scale_digits": 1100,
            "terms_per_series": 2500,
            "transitions": len(rows),
            "direct": direct,
            "criterion": criterion_count,
            "transition_sha256": digest,
            "last_A": rows[-1][2],
            "last_K": rows[-1][3],
        }
        ns.output_dir.mkdir(parents=True, exist_ok=True)
        out = ns.output_dir / "monotonicity_crosscheck.json"
        out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
        print(
            "INDEPENDENT EXACT CROSSCHECK PASS: alternative ln3 series reproduced "
            f"{len(rows)} transitions; digest={digest}; output={out}"
        )
        return 0
    except (AssertionError, ValueError, KeyError) as exc:
        print(f"INDEPENDENT CROSSCHECK FAILED: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
