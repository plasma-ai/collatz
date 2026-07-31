#!/usr/bin/env python3
"""C3: gap lemma and the exact second-enumerated-rung S3 witnesses."""

from __future__ import annotations

from common import format_result, small_coordinate


EXPECTED_K4 = {
    1: (7, 1302, 1309, 39959, 37187),
    7: (7, 5800, 5807, 40217, 70211),
    13: (7, 4353, 4360, 40149, 61507),
    73: (7, 4625, 4632, 40101, 55363),
}


def consecutive_gaps(offsets: list[int], period: int) -> list[tuple[int, int, int]]:
    if len(offsets) < 2:
        return []
    offsets = sorted(offsets)
    return [
        (
            (offsets[(i + 1) % len(offsets)] - offsets[i]) % period,
            offsets[i],
            offsets[(i + 1) % len(offsets)],
        )
        for i in range(len(offsets))
    ]


def run() -> list[str]:
    checked_cells = 0
    equality_cells = 0
    for k in (3, 4):
        coordinate = small_coordinate(k)
        max_v = coordinate.d.bit_length() - 1
        for row in coordinate.cosets:
            for v in range(1, max_v + 1):
                offsets = [
                    t
                    for t, value in enumerate(row.values)
                    if value & 1 and (value << v) < coordinate.d
                ]
                gaps = consecutive_gaps(offsets, coordinate.period)
                if gaps:
                    minimum = min(gap for gap, _, _ in gaps)
                    assert minimum >= v + 1
                    equality_cells += minimum == v + 1
                checked_cells += 1
    assert checked_cells == 136
    assert equality_cells > 0

    pins = {}
    coordinate = small_coordinate(4)
    for row in coordinate.cosets:
        offsets = [
            t
            for t, value in enumerate(row.values)
            if value & 1 and (value << 6) < coordinate.d and not row.zone_i[t]
        ]
        gap, start, end = min(consecutive_gaps(offsets, coordinate.period))
        pins[row.key] = (
            gap,
            start,
            end,
            row.values[start],
            row.values[end],
        )
    assert pins == EXPECTED_K4
    assert all(pin[0] == 7 < 32 for pin in pins.values())

    return [
        format_result(
            "C3",
            "CORROBORATED",
            "gap lemma: distinct v-bad heads have cyclic distance at least v+1",
            "all 136 (k,j,v) rows at k=3,4 satisfy the exact inequality; "
            "the general parity/no-reduction derivation is recorded in the report",
            "requiring gap at least v+2 fails on equality cells; changing strict "
            "2^v*x<D to admit a boundary value also changes the checked inventory",
        ),
        format_result(
            "C3",
            "CORROBORATED",
            "the universal stronger S3 spacing demand is killed at k=4",
            f"each key has the exact v=6 Zone-II pin {pins}; every gap is 7<32",
            "replacing the expected gap 7 by 8 or either direct power witness "
            "makes the exact tuple comparison fail",
        ),
    ]


if __name__ == "__main__":
    for line in run():
        print(line)
