#!/usr/bin/env python3
"""C7: the sibling lead's dlog-boundary resolution paragraph."""

from __future__ import annotations

from c2_s1 import inverse_reproduction
from c3_gap import EXPECTED_K4, consecutive_gaps
from c4_s2 import four_deep_certificates
from c5_deep import deep_analysis
from common import conductor, format_result, small_coordinate


def run() -> list[str]:
    route = inverse_reproduction()
    assert pow(2, 370, conductor(3)) == 13
    assert route[1] == (370, 0, "I")
    assert route[35] == (963, 12, "I")
    assert {
        value: route[value] for value in (25, 47, 73, 75)
    } == {
        25: (261, 22, "II"),
        47: (1690, 27, "II"),
        73: (779, 22, "II"),
        75: (973, 22, "II"),
    }

    coordinate = small_coordinate(4)
    pins = {}
    for row in coordinate.cosets:
        offsets = [
            t
            for t, value in enumerate(row.values)
            if value & 1 and (value << 6) < coordinate.d and not row.zone_i[t]
        ]
        gap, start, end = min(consecutive_gaps(offsets, coordinate.period))
        pins[row.key] = (gap, start, end, row.values[start], row.values[end])
    assert pins == EXPECTED_K4
    assert four_deep_certificates() == {
        5: (7, 37, 2, 1),
        6: (7, 55, 2, 1),
        7: (7, 72, 2, 1),
        8: (11, 138, 2, 1),
    }
    deep = deep_analysis()
    assert deep["pins"]["v36_class7_W63"] == (126, 34, 63)  # type: ignore[index]

    return [
        format_result(
            "C7",
            "CORROBORATED",
            "the sibling dlog-boundary resolution paragraph's exact facts",
            "inverse long division verifies the pole, 35's Zone-I distance, "
            "and four corrected Zone-II witnesses; independent gap, S2, and "
            "PH/CRT legs verify the three shape kills",
            "exponent 371, witness 35 as Zone II, gap 8, or anchor witness "
            "x=1 in the deep certificate each makes a named assertion fail",
        )
    ]


if __name__ == "__main__":
    for line in run():
        print(line)
