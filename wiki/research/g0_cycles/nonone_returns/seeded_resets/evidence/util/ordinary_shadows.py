"""Ordinary high-reset parameters shadowing a positive R1 rational tail.

For each N, solve (3**16)**m = 6377/2025 mod 2**(8+5N).
With e=24m+3, C=2, X=1, the actual right value at the first
post-R2 boundary is (90*3**(16m)-73)/17. It follows 2222(122)^N.
Huge powers are certified by modular arithmetic and algebra, not materialized.
The whole ordinary path stays M<2**debt because its left input is 1.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evidence"))
import json
from fractions import Fraction

from cylinders import cover, right_stop
from outputs import output_path


def req(test, message):
    if not test:
        raise RuntimeError(message)


def lift(B):
    m = 0
    for k in range(7, B + 1):
        mod = 2**k
        target = 6377 * pow(2025, -1, mod) % mod
        if pow(3, 16 * m, mod) != target:
            m += 2 ** (k - 7)
        req(pow(3, 16 * m, mod) == target, "Hensel bit lift")
    return m


def check(N):
    A = 8 + 5 * N
    m = lift(A)
    req(m > 0 and m % 8 == 4, "positive ordinary exponent parameter")
    e = 24 * m + 3
    modulus = 2 ** (A + 1)
    yy = (90 * pow(3, 16 * m, modulus) - 73) * pow(17, -1, modulus) % modulus
    target = 557 * pow(45, -1, modulus) % modulus
    req(yy == target, "literal right value shares full native cylinder")
    y = Fraction(557, 45)
    for a in [2] * 4 + [1, 2, 2] * N:
        z = 3 * y + 1
        req(
            z.numerator % 2**a == 0 and z.numerator // 2**a % 2 == 1,
            "native rational calibration",
        )
        y = z / 2**a
    req(y == Fraction(23, 5), "closed positive R1 calibration")
    shallow = 2 * N
    req(
        right_stop(e, 2, 1, 2 * shallow + 1) is None,
        "fixed look-ahead remains unresolved",
    )
    c = cover(e, 2, 0, max_depth=6 * N + 12)
    req(c["complete"], "complete adaptive cover in the declared sample")
    return {
        "N": N,
        "m": m,
        "e": e,
        "certified_right_tail": "2222" + "122" * N,
        "post_R2_rows": 4 + 3 * N,
        "unresolved_all_twos_left_depth": shallow,
        "complete_cover": c,
    }


def main():
    rows = []
    for N in range(1, 13):
        row = check(N)
        rows.append(row)
        print(json.dumps(row), flush=True)
    output_path("ordinary_shadows.json").write_text(json.dumps(rows, indent=2) + "\n")


if __name__ == "__main__":
    main()
