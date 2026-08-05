#!/usr/bin/env python3
"""Disjoint exact audit of the two-block section and its printed surfaces."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


T0 = 11235001691093021257301
XSTAR = 17233559145553948757361
K_CORNER = 205632218873398596256
A_CORNER = 325919355854421968365
L_CORNER = A_CORNER - K_CORNER


def rho(bits: list[int]) -> int:
    """Build the carry by affine composition, not the target closed form."""
    carry = 0
    for position, bit in enumerate(bits):
        if bit:
            carry = 3 * carry + 2**position
    return carry


def v2(n: int) -> int:
    assert n
    return ((n & -n).bit_length() - 1)


def oddpart(n: int) -> int:
    return n >> v2(n)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--page", required=True, type=Path)
    args = parser.parse_args()
    page = args.page.read_text(encoding="utf-8")
    failures: list[str] = []

    required = {
        "complement identity": r"3\^bR-2\^fS=\\Delta",
        "valuation bound": r"a=v_2\(x\+1\)\\le72",
        "R upper direction": r"0<R<2\^\{L\+147\}",
        "oddpart identity": r"R=\\Delta\\cdot\\mathrm\{oddpart\}\(y\+1\)",
        "largest-start sentence": (
            r"the largest\s+admissible first-block start is "
            r"\\\(x\+1=3\\cdot2\^\{72\}\\\)"
        ),
    }
    for name, pattern in required.items():
        if re.search(pattern, page) is None:
            failures.append(f"page no longer carries expected {name}")

    rows = positive_rows = 0
    closures: list[tuple[int, int, int, int, int]] = []
    for K in range(2, 15):
        for L in range(2, 15):
            delta = 2 ** (K + L) - 3**K
            for a in range(1, K):
                b = K - a
                for e in range(1, L):
                    f = L - e
                    bits = [1] * a + [0] * e + [1] * b + [0] * f
                    S = rho(bits)
                    R = 2 ** (a + f) * (2**e - 1) + 3**a * (2**f - 1)
                    rows += 1
                    if 3**b * R - 2**f * S != delta:
                        failures.append(f"complement identity failed at {(K,L,a,e)}")
                    if delta > 0:
                        positive_rows += 1
                        if S % delta == 0 and S // delta > 0:
                            closures.append((K, L, a, e, S // delta))
    if (rows, positive_rows, closures) != (
        8281,
        7014,
        [(2, 2, 1, 1, 1)],
    ):
        failures.append(
            f"small-cell census mismatch rows={rows} positive={positive_rows} "
            f"closures={closures}"
        )

    # Window-only arithmetic.  An admissible start here means exactly what the
    # sentence uses to prove the valuation cap: odd x in (t0, X*].
    allowed: dict[int, tuple[int, int, int]] = {}
    for a in range(1, 81):
        scale = 1 << a
        lo = (T0 + 2 + scale - 1) // scale
        hi = (XSTAR + 1) // scale
        first = lo if lo & 1 else lo + 1
        last = hi if hi & 1 else hi - 1
        if first <= last:
            allowed[a] = (first, last, (last - first) // 2 + 1)
    max_a = max(allowed)
    if max_a != 72 or allowed[72] != (3, 3, 1) or 73 in allowed:
        failures.append(f"valuation-window census wrong: max={max_a}, a72={allowed.get(72)}")

    claimed_start = 3 * 2**72
    endpoint_start = XSTAR + 1
    if not (
        endpoint_start > claimed_start
        and T0 < endpoint_start - 1 <= XSTAR
        and (endpoint_start - 1) & 1
        and v2(endpoint_start) == 1
    ):
        failures.append("largest-start counterexample did not verify")

    # A sharper derivation of the printed loose exponent comparison.
    term1_exp = L_CORNER + 72
    term2_exp = L_CORNER + 143
    sum_exp = max(term1_exp, term2_exp) + 1
    delta_exp = K_CORNER - 74
    if not (sum_exp <= L_CORNER + 144 < L_CORNER + 147 <= delta_exp):
        failures.append("corner exponent comparison failed")

    # The unique small positive closure directly realizes the oddpart reading.
    delta = 7
    x = 1
    a = e = b = f = 1
    y_num = 3**a * (x + 1) - 2**a
    y, rem = divmod(y_num, 2 ** (a + e))
    R = 2 ** (a + f) * (2**e - 1) + 3**a * (2**f - 1)
    if rem or R != delta * oddpart(y + 1):
        failures.append("oddpart identity failed at the unique positive fixture")

    # Twin-spend figures, recomputed without importing the target engine.
    twin_S = rho([1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0])
    twin_R = 2**7 * (2**1 - 1) + 3**4 * (2**3 - 1)
    if not (twin_S == 2363 == 17 * 139 and twin_R == 695 == 5 * 139):
        failures.append(f"twin fixture mismatch S={twin_S} R={twin_R}")

    print(f"M2_IDENTITY rows={rows} positive_rows={positive_rows} closures={closures}")
    print(f"M2_VALUATION max_a={max_a} a72_cofactors={allowed[72]} a73=none")
    print(
        "M2_LARGEST_SENTENCE FALSE "
        f"claimed={claimed_start} endpoint={endpoint_start} "
        f"endpoint_v2={v2(endpoint_start)}"
    )
    print(
        f"M2_ENVELOPE R<2^{sum_exp}; Delta>2^{delta_exp}; "
        f"margin={delta_exp-sum_exp}"
    )
    print(f"M2_ODDPART delta={delta} y={y} R={R} oddpart(y+1)={oddpart(y+1)}")
    print(f"M2_TWIN S={twin_S}=17*139 R={twin_R}=5*139")
    if failures:
        for failure in failures:
            print("FAIL:", failure)
        print("M2_AUDIT FAIL")
        return 1
    print("M2_AUDIT PASS (core survived; printed largest-start sentence refuted)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
