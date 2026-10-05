#!/usr/bin/env python3
"""C1: exact coordinate constants, origins, anchor sets, and radii."""

from __future__ import annotations

from common import (
    CONDUCTOR_FACTORS,
    EXPECTED_Q,
    EXPECTED_RHO,
    PERIODS,
    SPINE,
    anchor_values,
    ceil_log2,
    certify_period,
    conductor,
    factor_product,
    format_result,
    has_mediant_translate,
    primitive_constants,
    raw_anchor_values,
    small_coordinate,
    verify_pocklington_fixture,
)
from pathlib import Path


EXPECTED_D = {
    3: 7_153,
    4: 5_077_565,
    5: 1_738_366_812_781,
    6: 420_491_770_248_316_829,
    7: 40_432_553_845_953_101_497_907,
    8: 6_658_797_337_875_234_031_939_788_887_132_653_648_015_943,
}


def run() -> list[str]:
    results: list[str] = []
    for k in range(3, 9):
        d = conductor(k)
        assert d == EXPECTED_D[k]
        q = primitive_constants(k)
        assert q == EXPECTED_Q[k]
        rho = ceil_log2(d * conductor(k - 1))
        assert rho == EXPECTED_RHO[k]
        expected_translate = k >= 4
        assert has_mediant_translate(k) == expected_translate
        certify_period(k)
    results.append(
        format_result(
            "C1",
            "CORROBORATED",
            "spine conductors, Q_k, rho_k, translate rule, and periods",
            "all exact pins agree for k=3,...,8; ceilings use bit_length and "
            "orders use complete prime factorizations",
            "changing rho_5 from 63 to 62, or omitting the k=4 translate, "
            "fails an equality assertion",
        )
    )

    # Independently verify the factor primes advertised for the deep conductors.
    fixture = Path(__file__).with_name("fixtures") / "primality_certificates.json"
    roots, proved = verify_pocklington_fixture(fixture)
    for k, factors in CONDUCTOR_FACTORS.items():
        assert factor_product(factors) == conductor(k)
    assert roots == 15 and proved == 54
    results.append(
        format_result(
            "C1",
            "CORROBORATED",
            "deep conductor factorizations used by the coordinate",
            "15 root factors and 39 recursive factors pass complete-"
            "factorization Pocklington verification; every factor product "
            "equals D_k",
            "altering any root factor, exponent, n-1 factor product, Fermat "
            "congruence, or gcd witness makes the fixture verifier fail",
        )
    )

    expected = {
        3: ([1, 5, 11, 29], [1, 11], [36, 12, 36, 12]),
        4: ([1, 7, 13, 73], [13, 73], [68, 68, 56, 56]),
    }
    origin_rows = []
    for k in (3, 4):
        coordinate = small_coordinate(k)
        keys, hover, anchor_counts = expected[k]
        assert [row.key for row in coordinate.cosets] == keys
        assert [row.key for row in coordinate.cosets if row.hover_labels] == hover
        assert [len(row.anchors) for row in coordinate.cosets] == anchor_counts
        for row in coordinate.cosets:
            if row.hover_labels:
                first = min(
                    row.hover_labels,
                    key=lambda pair: (0 if pair[0] == 1 else 1, pair[1]),
                )
                sign, beta = first
                expected_origin = (
                    sign
                    * pow(3, beta, coordinate.d)
                    * pow(conductor(k - 1), -1, coordinate.d)
                    % coordinate.d
                )
                assert row.origin == expected_origin
            else:
                assert row.origin == row.key
            origin_rows.append((k, row.key, row.origin, bool(row.hover_labels)))
    results.append(
        format_result(
            "C1",
            "CORROBORATED",
            "hover/supplemental origins and dlog-anchor offsets at k=3,4",
            f"origin rows={origin_rows}; anchor-count vectors are "
            "[36,12,36,12] and [68,68,56,56]",
            "reversing sign priority, shifting every origin, admitting the "
            "nonunit q=5 at k=4, or using radius rho+1 changes a checked row",
        )
    )

    # The value counts check raw-versus-translated construction without dlogs.
    counts = {}
    for k in range(3, 9):
        raw = raw_anchor_values(k)
        final = anchor_values(k)
        assert raw <= final
        if not has_mediant_translate(k):
            assert raw == final
        counts[k] = (len(raw), len(final))
    results.append(
        format_result(
            "C1",
            "CORROBORATED",
            "unit exclusions and optional mediant translate in value space",
            f"(raw,final) anchor-value counts={counts}",
            "including a nonunit q or applying the translate at k=3 changes "
            "the checked value sets",
        )
    )
    return results


if __name__ == "__main__":
    for line in run():
        print(line)
