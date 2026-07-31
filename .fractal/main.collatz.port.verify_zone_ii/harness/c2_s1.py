#!/usr/bin/env python3
"""C2: disjoint inverse-doubling reproduction of the bare-floor witnesses."""

from __future__ import annotations

from common import (
    PERIODS,
    SPINE,
    conductor,
    cyclic_distance,
    format_result,
    inverse_doubling_stream,
    raw_anchor_values,
)


EXPECTED = {
    1: (370, 0, "I"),
    3: (1082, 0, "I"),
    9: (89, 0, "I"),
    13: (740, 0, "I"),
    25: (261, 22, "II"),
    27: (801, 0, "I"),
    35: (963, 12, "I"),
    39: (1452, 0, "I"),
    47: (1690, 27, "II"),
    49: (1665, 2, "I"),
    73: (779, 22, "II"),
    75: (973, 22, "II"),
    81: (1513, 0, "I"),
    105: (1675, 12, "I"),
}


def inverse_reproduction() -> dict[int, tuple[int, int, str]]:
    k = 3
    d = conductor(k)
    period = PERIODS[k]
    # The first + hover residue is beta=0: D_{k-1}^{-1} modulo D_k.
    origin = pow(conductor(k - 1), -1, d)
    stream = inverse_doubling_stream(origin, d, period + 1)
    assert len(stream) == period
    inverse_index = {value: s for s, value in enumerate(stream)}

    # Locate anchors by equality in the binary long-division stream. No dlog
    # primitive and no forward multiplication orbit is used.
    anchor_offsets = {
        (-inverse_index[value]) % period
        for value in raw_anchor_values(k)
        if value in inverse_index
    }
    assert len(anchor_offsets) == 36

    census = sorted(
        value for value in stream if value & 1 and 64 * value < d
    )
    assert census == sorted(EXPECTED)
    route: dict[int, tuple[int, int, str]] = {}
    for value in census:
        offset = (-inverse_index[value]) % period
        distance = min(
            cyclic_distance(offset, anchor, period) for anchor in anchor_offsets
        )
        route[value] = (offset, distance, "I" if distance <= 17 else "II")
    assert route == EXPECTED
    return route


def run() -> list[str]:
    route = inverse_reproduction()
    zone_ii = sorted(value for value, (_, _, zone) in route.items() if zone == "II")
    assert zone_ii == [25, 47, 73, 75]
    return [
        format_result(
            "C2",
            "CORROBORATED",
            "complete plus-hover odd-head census below D/64 and S1 witnesses",
            "binary long division gives exactly 14 heads; Zone-II values are "
            "25@261, 47@1690, 73@779, 75@973 with distances 22,27,22,22",
            "adding 23 to the expected census, replacing 25 by the Zone-I "
            "value 35, or changing rho from 17 makes an assertion fail",
        )
    ]


if __name__ == "__main__":
    for line in run():
        print(line)
