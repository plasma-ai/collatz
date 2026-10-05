#!/usr/bin/env python3
"""C5: Pohlig--Hellman deep cells and the five elementary lemmas."""

from __future__ import annotations

import math
from functools import lru_cache

from common import (
    PERIOD_FACTORS,
    PERIODS,
    PohligHellman,
    anchor_values,
    ceil_div,
    conductor,
    cyclic_distance,
    format_result,
    small_coordinate,
)


@lru_cache(maxsize=1)
def deep_analysis() -> dict[str, object]:
    """Compute every k=5 deep-threshold cell by PH/CRT, not BSGS."""

    k = 5
    d = conductor(k)
    period = PERIODS[k]
    rho = 63
    ph = PohligHellman(d, 2, period, PERIOD_FACTORS[k])
    max_heads = [
        x
        for x in range(1, (d - 1) // (1 << 34) + 1, 2)
        if math.gcd(x, d) == 1
    ]
    assert max_heads == list(range(1, 102, 2))

    # Partition the largest candidate inventory once. All deeper inventories
    # are subsets, so this also makes family identity across v explicit.
    remaining = set(max_heads)
    classes: list[dict[str, object]] = []
    anchors = anchor_values(k)
    assert len(anchors) == 662
    while remaining:
        base = min(remaining)
        base_inv = pow(base, -1, d)
        head_offsets: dict[int, int] = {}
        for head in sorted(remaining):
            offset = ph.dlog(head * base_inv % d)
            if offset is not None:
                head_offsets[head] = offset
        assert head_offsets
        remaining.difference_update(head_offsets)
        anchor_offsets = {
            offset
            for anchor in anchors
            if (offset := ph.dlog(anchor * base_inv % d)) is not None
        }
        classes.append(
            {
                "base": base,
                "head_offsets": head_offsets,
                "anchor_offsets": anchor_offsets,
            }
        )
    assert len(classes) == 21

    def is_zone_ii(offset: int, anchor_offsets: set[int]) -> bool:
        return all(
            cyclic_distance(offset, anchor, period) > rho
            for anchor in anchor_offsets
        )

    cells = 0
    identity_cells = 0
    s2_failures = 0
    s2p_failures = 0
    records: dict[tuple[int, tuple[int, ...], int], tuple[int, int, int]] = {}
    for v in range(40, 33, -1):
        admissible = {
            head for head in max_heads if (head << v) < d
        }
        assert admissible
        for cl in classes:
            offsets_all: dict[int, int] = cl["head_offsets"]  # type: ignore[assignment]
            selected = {
                head: offset
                for head, offset in offsets_all.items()
                if head in admissible
            }
            if not selected:
                continue
            anchor_offsets: set[int] = cl["anchor_offsets"]  # type: ignore[assignment]
            zone_ii_heads = {
                head: offset
                for head, offset in selected.items()
                if is_zone_ii(offset, anchor_offsets)
            }
            n_ii = len(zone_ii_heads)
            head_tuple = tuple(sorted(selected))
            for W in range(1, rho + 1):
                starts: set[int] = set()
                for offset in zone_ii_heads.values():
                    for displacement in range(-(W - 1), 1):
                        start = (offset + displacement) % period
                        if all(
                            is_zone_ii((start + i) % period, anchor_offsets)
                            for i in range(W)
                        ):
                            starts.add(start)
                M = len(starts)
                assert M == W * n_ii, (v, head_tuple, W, M, n_ii)
                identity_cells += 1
                b2 = min(period, ceil_div(period * W, 1 << v))
                b2p = min(period, W * ceil_div(period, 1 << v))
                s2_failures += M > b2
                s2p_failures += M > b2p
                records[(v, head_tuple, W)] = (M, b2, b2p)
                cells += 1

    assert cells == identity_cells
    assert records[(36, (7, 21), 63)] == (126, 34, 63)
    assert records[(36, (13, 23), 62)] == (62, 33, 62)
    assert records[(34, (11, 19, 33, 57, 99), 63)] == (315, 133, 189)
    assert records[(37, (7,), 2)] == (2, 1, 2)
    return {
        "classes": len(classes),
        "cells": cells,
        "s2_failures": s2_failures,
        "s2p_failures": s2p_failures,
        "pins": {
            "v36_class7_W63": records[(36, (7, 21), 63)],
            "v36_class13_W62": records[(36, (13, 23), 62)],
            "v34_class11_W63": records[(34, (11, 19, 33, 57, 99), 63)],
            "v37_class7_W2": records[(37, (7,), 2)],
        },
    }


def elementary_lemmas() -> dict[str, int]:
    """Exhaustively check shell/gap/dead-reduction rows at k=3,4."""

    shell_rows = 0
    gap_rows = 0
    dead_reduction_failures = 0
    for k in (3, 4):
        coordinate = small_coordinate(k)
        max_v = coordinate.d.bit_length() - 1
        for row in coordinate.cosets:
            A = [
                sum((value << v) < coordinate.d for value in row.values)
                for v in range(max_v + 2)
            ]
            N = [
                sum(
                    bool(value & 1 and (value << v) < coordinate.d)
                    for value in row.values
                )
                for v in range(max_v + 1)
            ]
            assert A[0] == coordinate.period and A[-1] == 0
            assert all(N[v] == A[v] - A[v + 1] for v in range(max_v + 1))
            assert sum(N) == coordinate.period
            shell_rows += max_v + 1
            for v in range(1, max_v + 1):
                offsets = [
                    t
                    for t, value in enumerate(row.values)
                    if value & 1 and (value << v) < coordinate.d
                ]
                if len(offsets) >= 2:
                    offsets.sort()
                    gaps = [
                        (offsets[(i + 1) % len(offsets)] - offsets[i])
                        % coordinate.period
                        for i in range(len(offsets))
                    ]
                    assert min(gaps) >= v + 1
                    assert len(offsets) <= coordinate.period // (v + 1)
                if N[v] * (1 << v) > coordinate.period:
                    dead_reduction_failures += 1
                gap_rows += 1

            # Built-in locality: every raw/final anchor offset is Zone I.
            assert all(row.zone_i[offset] for offset in row.anchors)
    assert gap_rows == 136
    assert dead_reduction_failures == 9
    return {
        "shell_rows": shell_rows,
        "gap_rows": gap_rows,
        "dead_reduction_failures": dead_reduction_failures,
    }


def run() -> list[str]:
    deep = deep_analysis()
    lemmas = elementary_lemmas()
    return [
        format_result(
            "C5",
            "CORROBORATED",
            "M=W*N^II in every stated k=5 deep-threshold cell",
            "Pohlig--Hellman prime-power lifting with CRT (no BSGS and no "
            f"orbit enumeration) partitions {deep['classes']} classes and "
            f"checks {deep['cells']} (class,v,W) cells; pins={deep['pins']}",
            "moving any anchor by one offset, deleting a Zone-II head, or "
            "requiring the identity after inserting a Zone-I start fails",
        ),
        format_result(
            "C5",
            "CORROBORATED",
            "the S2-prime repair is false",
            f"the PH/CRT leg finds {deep['s2p_failures']} failing deep cells; "
            "in particular class {7,21}, v=36, W=63 has (M,S2,S2-prime) "
            "=(126,34,63)",
            "replacing M=126 by 63 or removing head 21 makes the strict "
            "repair violation disappear and fails the pin",
        ),
        format_result(
            "C5",
            "CORROBORATED",
            "gap, shell, window/locality, and dead-reduction lemmas",
            f"exact small-rung audit={lemmas}; window union/decomposition is "
            "also realized by every PH/CRT deep cell",
            "the false W-free cap N<=P/2^v fails in exactly 9 of the 136 "
            "enumerated rows, so expecting zero failures makes the leg fail",
        ),
    ]


if __name__ == "__main__":
    for line in run():
        print(line)
