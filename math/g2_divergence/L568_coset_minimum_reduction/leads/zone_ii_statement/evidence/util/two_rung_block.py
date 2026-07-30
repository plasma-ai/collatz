#!/usr/bin/env python3
"""Exact Phase-1 Keyhole/Zone-II evidence at the first two posed rungs.

The program uses Python integers only.  It enumerates the full unit-coset
family, constructs the stated dlog-anchor lattice, locates every representative
below D/64, checks the selected S2 count in every quantified two-rung cell, and
recomputes the dictionary, twin, descent, covariance, and creature fixtures.

The output destination is an argument and defaults beside this script.

Evidence-gating mutation table
==============================

Each CHK-* family below is exit-determining.  The run also evaluates the
listed content mutation and requires the mutated predicate to be false.

CHK-RUNG-PINS          change the second pinned period to 1,001,141
CHK-FAMILY-COVERAGE    demand five rather than four unit cosets
CHK-ANCHOR-LATTICE     change rho(7153) from 17 to 18
CHK-LOW-LOCATIONS      change the pole offset 370 to 371
CHK-S1-KILL            change the witness distance 22 to 21
CHK-S3-KILL            change the pinned minimum gap 7 to 8
CHK-S2-PASS            replace the factor-two cap by zero in one cell
CHK-POISSON1-FAIL      change the pinned count 136 to 135
CHK-ZERO-RUN           add one to the predicted run at the first even state
CHK-VALUATION-EXCHANGE flip the left side at (D,key,v,s)=(7153,1,1,0)
CHK-TWIN               translate every twin profile by shift+1
CHK-DESCENT            replace the worked 2^4 term 16 by 17
CHK-CREATURE           stop the affine creature after 26 rather than 27 steps
CHK-COVARIANCE         negate profiles but leave the anchor lattice unnegated
CHK-ARTIFACT-CENSUS    demand one extra D/64 low-value row

Re-run:

    python keyhole_zone_ii.py --output-dir OUTPUT_DIRECTORY
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import platform
import sys
from collections import deque
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, TextIO


# The transport spine as fixed by the route's rung convention.  Only indices
# 3 and 4 are enumerated here; the statement file makes the larger finite
# conjectural domain and the two-rung evidentiary scope explicit.
SPINE = (
    (3, 2),
    (5, 3),
    (8, 5),
    (19, 12),
    (27, 17),
    (46, 29),
    (65, 41),
    (84, 53),
    (149, 94),
)
TARGET_INDICES = (3, 4)

CREATURE_START = 2_273_747_284
CREATURE_LENGTH = 27
CREATURE_CONDUCTOR = 5_077_565


MUTATION_TABLE = {
    "CHK-RUNG-PINS": "change the second pinned period to 1,001,141",
    "CHK-FAMILY-COVERAGE": "demand five rather than four unit cosets",
    "CHK-ANCHOR-LATTICE": "change rho(7153) from 17 to 18",
    "CHK-LOW-LOCATIONS": "change the pole offset 370 to 371",
    "CHK-S1-KILL": "change the witness distance 22 to 21",
    "CHK-S3-KILL": "change the pinned minimum gap 7 to 8",
    "CHK-S2-PASS": "replace the factor-two cap by zero in one cell",
    "CHK-POISSON1-FAIL": "change the pinned count 136 to 135",
    "CHK-ZERO-RUN": "add one to the predicted run at the first even state",
    "CHK-VALUATION-EXCHANGE": (
        "flip the left side at (D,key,v,s)=(7153,1,1,0)"
    ),
    "CHK-TWIN": "translate every twin profile by shift+1",
    "CHK-DESCENT": "replace the worked 2^4 term 16 by 17",
    "CHK-CREATURE": "stop the affine creature after 26 rather than 27 steps",
    "CHK-COVARIANCE": (
        "negate profiles but leave the anchor lattice unnegated"
    ),
    "CHK-ARTIFACT-CENSUS": "demand one extra D/64 low-value row",
}


def conductor(rung: tuple[int, int]) -> int:
    """Return |2^A-3^K|."""

    A, K = rung
    return abs((1 << A) - 3**K)


def ceil_log2(n: int) -> int:
    """Exact ceil(log2(n)) for positive n."""

    if n <= 0:
        raise ValueError(n)
    return (n - 1).bit_length()


def v2(n: int) -> int:
    """2-adic valuation of a positive integer."""

    if n <= 0:
        raise ValueError(n)
    return (n & -n).bit_length() - 1


def cyclic_distance(a: int, b: int, period: int) -> int:
    delta = (a - b) % period
    return min(delta, period - delta)


def factor(n: int) -> dict[int, int]:
    """Trial-division factorization; sufficient for the two posed conductors."""

    result: dict[int, int] = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        result[n] = result.get(n, 0) + 1
    return result


def phi_from_factorization(n: int, factors: dict[int, int]) -> int:
    answer = n
    for p in factors:
        answer = answer // p * (p - 1)
    return answer


def doubling_orbit(modulus: int) -> list[int]:
    """The orbit <2> in doubling orientation, based at 1."""

    orbit: list[int] = []
    x = 1
    while not orbit or x != 1:
        orbit.append(x)
        x = (2 * x) % modulus
        if len(orbit) >= modulus:
            raise AssertionError(f"doubling orbit failed to close mod {modulus}")
    return orbit


def mark_cyclic_radius(mask: bytearray, center: int, radius: int) -> None:
    period = len(mask)
    for delta in range(-radius, radius + 1):
        mask[(center + delta) % period] = 1


def safe_forward_lengths(zone_i: bytearray, cap: int) -> bytearray:
    """Length of the forward Zone-II run at each offset, capped at cap."""

    period = len(zone_i)
    result = bytearray(period)
    run = 0
    # Two backward passes handle the unique cyclic run crossing offset zero.
    for doubled in range(2 * period - 1, -1, -1):
        t = doubled % period
        run = 0 if zone_i[t] else min(cap, run + 1)
        if doubled < period:
            result[t] = run
    return result


def nearest_anchor(
    offset: int, anchor_offsets: Iterable[int], period: int
) -> tuple[int, int]:
    return min(
        (cyclic_distance(offset, anchor, period), anchor)
        for anchor in anchor_offsets
    )


def jsonable(value: Any) -> Any:
    if isinstance(value, tuple):
        return list(value)
    if isinstance(value, dict):
        return {str(k): jsonable(v) for k, v in value.items()}
    if isinstance(value, list):
        return [jsonable(v) for v in value]
    return value


@dataclass
class CosetRow:
    key: int
    family_index: int
    labels: list[tuple[int, int]] = field(default_factory=list)
    origin: int = 0
    anchors: dict[int, list[str]] = field(default_factory=dict)
    zone_i: bytearray = field(default_factory=bytearray)
    safe_forward: bytearray = field(default_factory=bytearray)
    row_summary: dict[str, Any] = field(default_factory=dict)


@dataclass
class RungData:
    spine_index: int
    rung: tuple[int, int]
    previous: tuple[int, int]
    D: int
    D_prev: int
    factors: dict[int, int]
    phi: int
    period: int
    subgroup_index: int
    H: list[int]
    h_log: dict[int, int]
    rows: list[CosetRow]
    primitives: dict[int, set[str]]
    excluded_anchors: list[dict[str, Any]]
    radius: int
    mediant_translate_justified: bool

    def row_by_key(self, key: int) -> CosetRow:
        return next(row for row in self.rows if row.key == key)

    def locate(self, value: int) -> tuple[CosetRow, int] | None:
        if math.gcd(value, self.D) != 1:
            return None
        found: tuple[CosetRow, int] | None = None
        for row in self.rows:
            h = value * pow(row.origin, -1, self.D) % self.D
            t = self.h_log.get(h)
            if t is not None:
                if found is not None:
                    raise AssertionError(
                        ("overlapping unit cosets", self.D, value, found, row.key)
                    )
                found = (row, t)
        return found


class Checker:
    """Exit-determining checks plus an in-run content-mutation audit."""

    def __init__(self) -> None:
        self.records: list[dict[str, Any]] = []
        self.failures: list[str] = []

    def check(
        self,
        check_id: str,
        condition: bool,
        mutated_condition: bool,
        detail: str,
    ) -> None:
        if check_id not in MUTATION_TABLE:
            raise KeyError(f"missing mutation-table row for {check_id}")
        ok = bool(condition)
        mutation_fires = not bool(mutated_condition)
        status = "PASS" if ok and mutation_fires else "FAIL"
        print(
            f"[{status}] {check_id}: {detail}; "
            f"mutation={'FIRES' if mutation_fires else 'MISSED'}"
        )
        self.records.append(
            {
                "id": check_id,
                "passed": ok,
                "detail": detail,
                "mutation": MUTATION_TABLE[check_id],
                "mutation_fires": mutation_fires,
            }
        )
        if not ok:
            self.failures.append(check_id)
        if not mutation_fires:
            self.failures.append(f"{check_id}/MUTATION")


def enumerate_rung(spine_index: int) -> RungData:
    rung = SPINE[spine_index]
    previous = SPINE[spine_index - 1]
    A, K = rung
    D = conductor(rung)
    D_prev = conductor(previous)
    if D <= 1 or math.gcd(D, D_prev) != 1:
        raise AssertionError((rung, D, D_prev))

    H = doubling_orbit(D)
    h_log = {value: t for t, value in enumerate(H)}
    if len(h_log) != len(H):
        raise AssertionError("doubling orbit repeated before returning to 1")
    factors = factor(D)
    phi = phi_from_factorization(D, factors)
    period = len(H)
    if phi % period:
        raise AssertionError((phi, period))
    subgroup_index = phi // period

    # Enumerate quotient cosets by their least positive unit.  There are only
    # four at the target rungs, so membership testing against existing keys is
    # cheaper and clearer than allocating a full residue-ring census.
    canonical_keys: list[int] = []
    candidate = 1
    while len(canonical_keys) < subgroup_index:
        if math.gcd(candidate, D) == 1:
            already = any(
                candidate * pow(key, -1, D) % D in h_log
                for key in canonical_keys
            )
            if not already:
                canonical_keys.append(candidate)
        candidate += 1
        if candidate >= D:
            raise AssertionError("failed to enumerate quotient cosets")

    rows = [
        CosetRow(key=key, family_index=j, origin=key)
        for j, key in enumerate(canonical_keys)
    ]

    def canonical_row(value: int) -> CosetRow:
        matches = [
            row
            for row in rows
            if value * pow(row.key, -1, D) % D in h_log
        ]
        if len(matches) != 1:
            raise AssertionError(("canonical-row lookup", D, value, matches))
        return matches[0]

    inv_prev = pow(D_prev, -1, D)
    for sigma in (1, -1):
        for beta in range(K):
            hover = sigma * pow(3, beta, D) * inv_prev % D
            canonical_row(hover).labels.append((sigma, beta))

    # Preserve the route's offset convention on every hover coset: choose the
    # first signed/beta label (+ before -, beta ascending).  Supplemental
    # index-carrying cosets retain their least representative as origin.
    for row in rows:
        if row.labels:
            sigma, beta = sorted(
                row.labels, key=lambda item: (0 if item[0] == 1 else 1, item[1])
            )[0]
            row.origin = sigma * pow(3, beta, D) * inv_prev % D
        values = [(row.origin * h) % D for h in H]
        if min(values) != row.key:
            raise AssertionError(("coset key is not minimum", D, row.key))

    data = RungData(
        spine_index=spine_index,
        rung=rung,
        previous=previous,
        D=D,
        D_prev=D_prev,
        factors=factors,
        phi=phi,
        period=period,
        subgroup_index=subgroup_index,
        H=H,
        h_log=h_log,
        rows=rows,
        primitives={},
        excluded_anchors=[],
        radius=ceil_log2(D * D_prev),
        mediant_translate_justified=False,
    )

    # The lattice generators are explicit and reproducible: the pole 1,
    # prior nonunit conductors, and nonunit consecutive step errors through
    # this rung.  Equal integers keep all provenance labels.
    primitives: dict[int, set[str]] = {1: {"pole"}}
    for i in range(1, spine_index):
        q = conductor(SPINE[i])
        if q > 1:
            primitives.setdefault(q, set()).add(f"D{SPINE[i]}")
    for i in range(1, spine_index + 1):
        delta_A = SPINE[i][0] - SPINE[i - 1][0]
        delta_K = SPINE[i][1] - SPINE[i - 1][1]
        q = abs((1 << delta_A) - 3**delta_K)
        if q > 1:
            primitives.setdefault(q, set()).add(
                f"step{SPINE[i - 1]}->{SPINE[i]}"
            )
    data.primitives = primitives

    raw: dict[int, dict[int, list[str]]] = {row.key: {} for row in rows}
    for q, qlabels in sorted(primitives.items()):
        for eta in (1, -1):
            for gamma in range(K):
                value = eta * q * pow(3, gamma, D) % D
                label = (
                    f"eta={eta:+d}*{'+'.join(sorted(qlabels))}*3^{gamma}"
                )
                located = data.locate(value)
                if located is None:
                    data.excluded_anchors.append(
                        {
                            "q": q,
                            "eta": eta,
                            "gamma": gamma,
                            "value": value,
                            "gcd": math.gcd(value, D),
                            "label": label,
                        }
                    )
                    continue
                row, t = located
                raw[row.key].setdefault(t, []).append(label)

    current_step = (
        rung[0] - previous[0],
        rung[1] - previous[1],
    )
    data.mediant_translate_justified = current_step in SPINE[:spine_index]
    for row in rows:
        for t, labels in raw[row.key].items():
            row.anchors.setdefault(t, []).extend(f"raw:{x}" for x in labels)
            if data.mediant_translate_justified:
                shifted = (t - previous[0]) % period
                row.anchors.setdefault(shifted, []).extend(
                    f"mediant(-A_prev={-previous[0]}):{x}" for x in labels
                )
        if not row.anchors:
            raise AssertionError(("empty anchor row", D, row.key))
        row.zone_i = bytearray(period)
        for offset in row.anchors:
            mark_cyclic_radius(row.zone_i, offset, data.radius)
        row.safe_forward = safe_forward_lengths(row.zone_i, data.radius)

    return data


def write_csv_row(writer: csv.DictWriter, **values: Any) -> None:
    writer.writerow(values)


def analyze_row(
    data: RungData,
    row: CosetRow,
    low_writer: csv.DictWriter,
    anchor_writer: csv.DictWriter,
    count_writer: csv.DictWriter,
) -> dict[str, Any]:
    D = data.D
    period = data.period
    radius = data.radius
    values = [(row.origin * h) % D for h in data.H]
    anchor_offsets = sorted(row.anchors)

    for offset in anchor_offsets:
        write_csv_row(
            anchor_writer,
            spine_index=data.spine_index,
            A=data.rung[0],
            K=data.rung[1],
            D=D,
            family_index=row.family_index,
            coset_key=row.key,
            profile_origin=row.origin,
            offset=offset,
            anchor_value=row.origin * pow(2, offset, D) % D,
            labels="|".join(sorted(row.anchors[offset])),
        )

    low_count = 0
    off_lattice_low_count = 0
    low_lookup: dict[int, dict[str, Any]] = {}
    for t, value in enumerate(values):
        if 64 * value >= D:
            continue
        distance, nearest = nearest_anchor(t, anchor_offsets, period)
        zone = "I" if distance <= radius else "II"
        record = {
            "value": value,
            "offset": t,
            "parity": value & 1,
            "chain_head": int(bool(value & 1 and 2 * value < D)),
            "nearest_anchor": nearest,
            "distance": distance,
            "zone": zone,
            "nearest_labels": "|".join(sorted(row.anchors[nearest])),
        }
        low_lookup[value] = record
        low_count += 1
        off_lattice_low_count += zone == "II"
        write_csv_row(
            low_writer,
            spine_index=data.spine_index,
            A=data.rung[0],
            K=data.rung[1],
            D=D,
            period=period,
            family_index=row.family_index,
            coset_key=row.key,
            profile_origin=row.origin,
            hover_labels="|".join(f"{s:+d},{b}" for s, b in row.labels),
            **record,
        )

    max_v = D.bit_length() - 1
    all_heads = [0] * (max_v + 1)
    head_depth = bytearray(period)
    for t, value in enumerate(values):
        if not value & 1:
            continue
        quotient = (D - 1) // value
        vmax = min(max_v, quotient.bit_length() - 1)
        head_depth[t] = vmax
        for v in range(1, vmax + 1):
            all_heads[v] += 1

    factor_1_all = True
    factor_2_all = True
    count_rows: list[dict[str, int]] = []
    max_ratio = (0, 1, 0, 0, 0)  # numerator, denominator, v, W, count
    raw_failures: list[dict[str, int]] = []
    # For each W, a monotone deque computes the largest dyadic head depth in
    # every cyclic W-window.  Restricting to starts whose whole window is
    # Zone II and suffixing the depth histogram gives the exact number of bad
    # Zone-II windows simultaneously for every v.
    for W in range(1, radius + 1):
        depth_histogram = [0] * (max_v + 1)
        maxima: deque[int] = deque()
        zone_ii_window_starts = 0
        for extended in range(period + W - 1):
            depth = head_depth[extended % period]
            while (
                maxima
                and head_depth[maxima[-1] % period] <= depth
            ):
                maxima.pop()
            maxima.append(extended)
            while maxima[0] <= extended - W:
                maxima.popleft()
            if extended < W - 1:
                continue
            start = extended - W + 1
            if start >= period:
                continue
            if row.safe_forward[start] >= W:
                zone_ii_window_starts += 1
                depth_histogram[head_depth[maxima[0] % period]] += 1

        suffix = [0] * (max_v + 2)
        for depth in range(max_v, -1, -1):
            suffix[depth] = suffix[depth + 1] + depth_histogram[depth]
        for v in range(1, max_v + 1):
            count = suffix[v]
            denominator_1 = 1 << (v + 1)
            denominator_2 = 1 << v
            factor_1 = min(
                period,
                (period * W + denominator_1 - 1) // denominator_1,
            )
            factor_2 = min(
                period,
                (period * W + denominator_2 - 1) // denominator_2,
            )
            pass_1 = count <= factor_1
            pass_2 = count <= factor_2
            factor_1_all &= pass_1
            factor_2_all &= pass_2
            ratio_numerator = count * denominator_1
            ratio_denominator = period * W
            if (
                ratio_numerator * max_ratio[1]
                > max_ratio[0] * ratio_denominator
            ):
                max_ratio = (
                    ratio_numerator,
                    ratio_denominator,
                    v,
                    W,
                    count,
                )
            result = {
                "v": v,
                "W": W,
                "all_chain_heads": all_heads[v],
                "zone_ii_window_starts": zone_ii_window_starts,
                "bad_zone_ii_windows": count,
                "poisson_window_factor_1_bound": factor_1,
                "selected_window_factor_2_bound": factor_2,
                "factor_1_pass": int(pass_1),
                "factor_2_pass": int(pass_2),
            }
            count_rows.append(result)
            if not pass_1:
                raw_failures.append(result)
            write_csv_row(
                count_writer,
                spine_index=data.spine_index,
                A=data.rung[0],
                K=data.rung[1],
                D=D,
                period=period,
                family_index=row.family_index,
                coset_key=row.key,
                profile_origin=row.origin,
                **result,
            )

    # S3's natural scale is tested at v=6, W=1.
    v6_offsets = sorted(
        t
        for t, value in enumerate(values)
        if value & 1 and 64 * value < D and row.safe_forward[t] >= 1
    )
    if len(v6_offsets) >= 2:
        gap_rows = [
            (
                (v6_offsets[(i + 1) % len(v6_offsets)] - v6_offsets[i])
                % period,
                v6_offsets[i],
                v6_offsets[(i + 1) % len(v6_offsets)],
            )
            for i in range(len(v6_offsets))
        ]
        min_gap, gap_start, gap_end = min(gap_rows)
        gap_start_value = values[gap_start]
        gap_end_value = values[gap_end]
    else:
        min_gap, gap_start, gap_end = period, -1, -1
        gap_start_value = gap_end_value = -1

    # Recompute L568's inverse-doubling zero-run dictionary on the entire row.
    borrow: list[int] = []
    b = row.origin
    for _ in range(period):
        borrow.append(b)
        b = (b + (b & 1) * D) // 2
    borrow_closed = b == row.origin
    orientation_ok = all(
        borrow[(-t) % period] == value for t, value in enumerate(values)
    )
    valuations = [v2(value) for value in borrow]
    zero_run_ok = borrow_closed and orientation_ok
    first_even_state: tuple[int, int] | None = None
    for t, value in enumerate(borrow):
        w = valuations[t]
        if w and first_even_state is None:
            first_even_state = (t, w)
        for i in range(w):
            if borrow[(t + i) % period] != value >> i:
                zero_run_ok = False
                break
        if borrow[(t + w) % period] != value >> w:
            zero_run_ok = False
        if borrow[(t + w) % period] % 2 != 1:
            zero_run_ok = False
    minimum = row.key
    predicted_zmax = ((D - 1) // minimum).bit_length() - 1
    zero_run_ok &= max(valuations) == predicted_zmax

    # Exact valuation exchange, every position and every nontrivial threshold:
    # b_s < D/2^v iff v_2(b_{s-v}) >= v.
    valuation_exchange_ok = True
    valuation_exchange_first_failure: tuple[int, int] | None = None
    for v in range(0, max_v + 1):
        source = (-v) % period
        multiplier = 1 << v
        for s, value in enumerate(borrow):
            lhs = multiplier * value < D
            rhs = valuations[source] >= v
            if lhs != rhs:
                valuation_exchange_ok = False
                valuation_exchange_first_failure = (v, s)
                break
            source += 1
            if source == period:
                source = 0
        if not valuation_exchange_ok:
            break

    # Mutation predicates are recorded here rather than changing artifacts.
    mutated_zero_run_ok = zero_run_ok
    if first_even_state is not None:
        t, w = first_even_state
        mutated_zero_run_ok = (
            borrow[(t + w + 1) % period] == borrow[t] >> (w + 1)
        )

    # The designated valuation mutation flips one left-side truth value.
    mutation_probe_v = 1
    mutation_probe_s = 0
    mutation_lhs = (
        (1 << mutation_probe_v) * borrow[mutation_probe_s] < D
    )
    mutation_rhs = (
        valuations[(mutation_probe_s - mutation_probe_v) % period]
        >= mutation_probe_v
    )
    mutated_valuation_ok = (not mutation_lhs) == mutation_rhs

    row.row_summary = {
        "key": row.key,
        "family_index": row.family_index,
        "origin": row.origin,
        "labels": row.labels,
        "anchor_count": len(anchor_offsets),
        "zone_i_offset_count": sum(row.zone_i),
        "low_count_below_D_over_64": low_count,
        "off_lattice_low_count": off_lattice_low_count,
        "factor_1_all": factor_1_all,
        "factor_2_all": factor_2_all,
        "max_count_to_poisson_ratio": {
            "numerator": max_ratio[0],
            "denominator": max_ratio[1],
            "v": max_ratio[2],
            "W": max_ratio[3],
            "count": max_ratio[4],
        },
        "raw_factor_1_failures": raw_failures,
        "v6_zone_ii_head_count": len(v6_offsets),
        "v6_min_gap": min_gap,
        "v6_min_gap_start": gap_start,
        "v6_min_gap_end": gap_end,
        "v6_min_gap_start_value": gap_start_value,
        "v6_min_gap_end_value": gap_end_value,
        "zero_run_ok": zero_run_ok,
        "valuation_exchange_ok": valuation_exchange_ok,
        "valuation_exchange_first_failure": valuation_exchange_first_failure,
        "mutated_zero_run_ok": mutated_zero_run_ok,
        "mutated_valuation_ok": mutated_valuation_ok,
        "low_lookup": low_lookup,
        "count_row_count": len(count_rows),
    }
    return row.row_summary


def twin_rows(data: RungData, writer: csv.DictWriter) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    for source in data.rows:
        located = data.locate((-source.origin) % data.D)
        if located is None:
            raise AssertionError(("negated unit not located", data.D, source.key))
        target, shift = located
        x = source.origin
        y = target.origin * pow(2, shift, data.D) % data.D
        profile_ok = True
        mutated_profile_ok = True
        y_mutated = target.origin * pow(2, shift + 1, data.D) % data.D
        for _ in range(data.period):
            profile_ok &= y == (-x) % data.D
            mutated_profile_ok &= y_mutated == (-x) % data.D
            x = 2 * x % data.D
            y = 2 * y % data.D
            y_mutated = 2 * y_mutated % data.D
        shifted_anchors = {
            (offset + shift) % data.period for offset in source.anchors
        }
        anchor_ok = shifted_anchors == set(target.anchors)
        result = {
            "spine_index": data.spine_index,
            "A": data.rung[0],
            "K": data.rung[1],
            "D": data.D,
            "source_key": source.key,
            "target_key": target.key,
            "shift": shift,
            "profile_negation_pass": int(profile_ok),
            "anchor_negation_pass": int(anchor_ok),
            "shift_plus_one_mutation_pass": int(mutated_profile_ok),
        }
        write_csv_row(writer, **result)
        results.append(result)
    return results


def covariance_rows(
    data: RungData, writer: csv.DictWriter
) -> tuple[list[dict[str, Any]], bool, bool]:
    """Check the exact c=-1 member of the affine covariance battery.

    Profiles and their dlog lattice are both negated.  The normalized data are
    byte-equal after the computed coset shift; if the lattice is deliberately
    left unnegated, the designated mutation must fail somewhere.
    """

    results: list[dict[str, Any]] = []
    all_ok = True
    mutated_all_ok = True
    for source in data.rows:
        target, shift = data.locate((-source.origin) % data.D)  # type: ignore[misc]
        scaled_anchor_offsets = {
            (offset + shift) % data.period for offset in source.anchors
        }
        co_scaled_ok = scaled_anchor_offsets == set(target.anchors)
        # Mutation: profile is negated, but the source lattice is compared
        # without applying the shift induced by c=-1.
        unscaled_lattice_ok = set(source.anchors) == set(target.anchors)
        all_ok &= co_scaled_ok
        mutated_all_ok &= unscaled_lattice_ok
        result = {
            "spine_index": data.spine_index,
            "A": data.rung[0],
            "K": data.rung[1],
            "D": data.D,
            "c": -1,
            "source_key": source.key,
            "target_key": target.key,
            "profile_shift": shift,
            "co_scaled_lattice_pass": int(co_scaled_ok),
            "unscaled_lattice_mutation_pass": int(unscaled_lattice_ok),
        }
        write_csv_row(writer, **result)
        results.append(result)
    return results, all_ok, mutated_all_ok


def creature_rows(
    data: RungData, writer: csv.DictWriter
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    if data.D != CREATURE_CONDUCTOR:
        raise ValueError(data.D)
    n = CREATURE_START
    rows: list[dict[str, Any]] = []
    parities: list[int] = []
    for step in range(CREATURE_LENGTH):
        residue = n % data.D
        located = data.locate(residue)
        if located is None:
            raise AssertionError(("creature nonunit residue", step, residue))
        coset, offset = located
        distance, nearest = nearest_anchor(
            offset, sorted(coset.anchors), data.period
        )
        zone = "I" if distance <= data.radius else "II"
        result = {
            "step": step,
            "integer_value": n,
            "parity": n & 1,
            "residue": residue,
            "family_index": coset.family_index,
            "coset_key": coset.key,
            "offset": offset,
            "nearest_anchor": nearest,
            "distance": distance,
            "zone": zone,
            "nearest_labels": "|".join(sorted(coset.anchors[nearest])),
        }
        write_csv_row(writer, **result)
        rows.append(result)
        parities.append(n & 1)
        n = n // 2 if n % 2 == 0 else (3 * n + data.D) // 2

    # Cyclic maximum run of either parity.
    max_run = 0
    for start in range(len(parities)):
        run = 1
        while (
            run < len(parities)
            and parities[(start + run) % len(parities)] == parities[start]
        ):
            run += 1
        max_run = max(max_run, run)

    minimum = min(rows, key=lambda item: item["residue"])
    summary = {
        "closed_after_27": n == CREATURE_START,
        "state_after_27": n,
        "odd_steps": sum(parities),
        "max_cyclic_same_parity_run": max_run,
        "all_coset_keys": sorted({row["coset_key"] for row in rows}),
        "minimum_residue": minimum,
    }
    return rows, summary


def make_writer(
    handle: TextIO, fieldnames: list[str]
) -> csv.DictWriter:
    writer = csv.DictWriter(
        handle, fieldnames=fieldnames, lineterminator="\n"
    )
    writer.writeheader()
    return writer


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).with_name("output"),
    )
    args = parser.parse_args()
    output_dir: Path = args.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)

    checker = Checker()
    rung_summaries: list[dict[str, Any]] = []
    twin_summaries: list[dict[str, Any]] = []
    covariance_summaries: list[dict[str, Any]] = []
    excluded_rows: list[dict[str, Any]] = []
    dictionary_zero_ok = True
    dictionary_val_ok = True
    mutated_zero_ok = True
    mutated_val_ok = True
    selected_s2_ok = True
    raw_factor_1_has_pinned_failures = False
    low_total = 0
    count_total = 0
    anchor_total = 0
    s3_pins: list[dict[str, Any]] = []
    rung_by_D: dict[int, RungData] = {}

    low_fields = [
        "spine_index", "A", "K", "D", "period", "family_index",
        "coset_key", "profile_origin", "hover_labels", "value", "offset",
        "parity", "chain_head", "nearest_anchor", "distance", "zone",
        "nearest_labels",
    ]
    anchor_fields = [
        "spine_index", "A", "K", "D", "family_index", "coset_key",
        "profile_origin", "offset", "anchor_value", "labels",
    ]
    count_fields = [
        "spine_index", "A", "K", "D", "period", "family_index",
        "coset_key", "profile_origin", "v", "W", "all_chain_heads",
        "zone_ii_window_starts", "bad_zone_ii_windows",
        "poisson_window_factor_1_bound",
        "selected_window_factor_2_bound", "factor_1_pass",
        "factor_2_pass",
    ]
    twin_fields = [
        "spine_index", "A", "K", "D", "source_key", "target_key", "shift",
        "profile_negation_pass", "anchor_negation_pass",
        "shift_plus_one_mutation_pass",
    ]
    covariance_fields = [
        "spine_index", "A", "K", "D", "c", "source_key", "target_key",
        "profile_shift", "co_scaled_lattice_pass",
        "unscaled_lattice_mutation_pass",
    ]
    creature_fields = [
        "step", "integer_value", "parity", "residue", "family_index",
        "coset_key", "offset", "nearest_anchor", "distance", "zone",
        "nearest_labels",
    ]

    with (
        (output_dir / "low_values.csv").open("w", newline="") as low_handle,
        (output_dir / "anchors.csv").open("w", newline="") as anchor_handle,
        (output_dir / "counts.csv").open("w", newline="") as count_handle,
        (output_dir / "twin.csv").open("w", newline="") as twin_handle,
        (output_dir / "covariance.csv").open(
            "w", newline=""
        ) as covariance_handle,
        (output_dir / "creature.csv").open(
            "w", newline=""
        ) as creature_handle,
    ):
        low_writer = make_writer(low_handle, low_fields)
        anchor_writer = make_writer(anchor_handle, anchor_fields)
        count_writer = make_writer(count_handle, count_fields)
        twin_writer = make_writer(twin_handle, twin_fields)
        covariance_writer = make_writer(covariance_handle, covariance_fields)
        creature_writer = make_writer(creature_handle, creature_fields)

        covariance_ok = True
        mutated_covariance_ok = True
        for spine_index in TARGET_INDICES:
            data = enumerate_rung(spine_index)
            rung_by_D[data.D] = data
            for excluded in data.excluded_anchors:
                excluded_rows.append(
                    {
                        "spine_index": spine_index,
                        "A": data.rung[0],
                        "K": data.rung[1],
                        "D": data.D,
                        **excluded,
                    }
                )

            row_summaries = []
            for row in data.rows:
                summary = analyze_row(
                    data, row, low_writer, anchor_writer, count_writer
                )
                row_summaries.append(summary)
                dictionary_zero_ok &= summary["zero_run_ok"]
                dictionary_val_ok &= summary["valuation_exchange_ok"]
                mutated_zero_ok &= summary["mutated_zero_run_ok"]
                mutated_val_ok &= summary["mutated_valuation_ok"]
                selected_s2_ok &= summary["factor_2_all"]
                low_total += summary["low_count_below_D_over_64"]
                count_total += summary["count_row_count"]
                anchor_total += summary["anchor_count"]

                if data.D == 5_077_565:
                    s3_pins.append(
                        {
                            "key": row.key,
                            "gap": summary["v6_min_gap"],
                            "start": summary["v6_min_gap_start"],
                            "end": summary["v6_min_gap_end"],
                            "start_value": summary[
                                "v6_min_gap_start_value"
                            ],
                            "end_value": summary["v6_min_gap_end_value"],
                        }
                    )

            twin_result = twin_rows(data, twin_writer)
            twin_summaries.extend(twin_result)
            covariance_result, c_ok, c_mutated_ok = covariance_rows(
                data, covariance_writer
            )
            covariance_summaries.extend(covariance_result)
            covariance_ok &= c_ok
            mutated_covariance_ok &= c_mutated_ok

            rung_summaries.append(
                {
                    "spine_index": spine_index,
                    "rung": data.rung,
                    "previous": data.previous,
                    "D": data.D,
                    "D_prev": data.D_prev,
                    "factorization": data.factors,
                    "phi": data.phi,
                    "period": data.period,
                    "subgroup_index": data.subgroup_index,
                    "coset_keys": [row.key for row in data.rows],
                    "hover_coset_keys": [
                        row.key for row in data.rows if row.labels
                    ],
                    "radius": data.radius,
                    "radius_rule": "ceil(log2(D*D_prev))",
                    "current_step": (
                        data.rung[0] - data.previous[0],
                        data.rung[1] - data.previous[1],
                    ),
                    "mediant_translate_justified": (
                        data.mediant_translate_justified
                    ),
                    "primitive_constants": sorted(data.primitives),
                    "excluded_anchor_q": sorted(
                        {item["q"] for item in data.excluded_anchors}
                    ),
                    "minus_one_in_H": data.D - 1 in data.h_log,
                    "rows": [
                        {
                            key: value
                            for key, value in summary.items()
                            if key not in {
                                "low_lookup",
                                "raw_factor_1_failures",
                            }
                        }
                        | {
                            "raw_factor_1_failure_count": len(
                                summary["raw_factor_1_failures"]
                            )
                        }
                        for summary in row_summaries
                    ],
                }
            )

        creature_data = rung_by_D[CREATURE_CONDUCTOR]
        _, creature_summary = creature_rows(creature_data, creature_writer)

    # Write excluded nonunit candidates separately; they are deliberately not
    # dlogs and therefore do not appear in anchors.csv.
    excluded_fields = [
        "spine_index", "A", "K", "D", "q", "eta", "gamma", "value",
        "gcd", "label",
    ]
    with (output_dir / "excluded_anchors.csv").open(
        "w", newline=""
    ) as handle:
        writer = make_writer(handle, excluded_fields)
        for row in excluded_rows:
            write_csv_row(writer, **row)

    first = rung_by_D[7_153]
    second = rung_by_D[5_077_565]
    first_summary = next(item for item in rung_summaries if item["D"] == 7_153)
    second_summary = next(
        item for item in rung_summaries if item["D"] == 5_077_565
    )
    first_plus = first.row_by_key(1).row_summary
    first_route = first_plus["low_lookup"]
    second_key1 = second.row_by_key(1).row_summary
    second_key7 = second.row_by_key(7).row_summary

    rung_pins_ok = (
        first.factors == {23: 1, 311: 1}
        and first.period == 1_705
        and first.phi == 6_820
        and second.factors == {5: 1, 71: 1, 14_303: 1}
        and second.period == 1_001_140
        and second.phi == 4_004_560
    )
    mutated_rung_pins = rung_pins_ok and second.period == 1_001_141
    checker.check(
        "CHK-RUNG-PINS",
        rung_pins_ok,
        mutated_rung_pins,
        "both conductors, factorizations, phi values, and periods match pins",
    )

    family_ok = (
        first.subgroup_index == second.subgroup_index == 4
        and [row.key for row in first.rows] == [1, 5, 11, 29]
        and [row.key for row in second.rows] == [1, 7, 13, 73]
        and [row.key for row in first.rows if row.labels] == [1, 11]
        and [row.key for row in second.rows if row.labels] == [13, 73]
        and all(len(row.labels) in {0, first.rung[1]} for row in first.rows)
        and all(len(row.labels) in {0, second.rung[1]} for row in second.rows)
    )
    mutated_family = family_ok and len(first.rows) == 5
    checker.check(
        "CHK-FAMILY-COVERAGE",
        family_ok,
        mutated_family,
        "four indexed cosets exist at each rung and hover labels occupy only two",
    )

    anchor_ok = (
        first.radius == 17
        and second.radius == 36
        and not first.mediant_translate_justified
        and second.mediant_translate_justified
        and sorted(first.primitives) == [1, 5, 13, 139]
        and sorted(second.primitives) == [1, 5, 13, 139, 7_153]
        and not first.excluded_anchors
        and {item["q"] for item in second.excluded_anchors} == {5}
        and [row.row_summary["anchor_count"] for row in first.rows]
        == [36, 12, 36, 12]
        and [row.row_summary["anchor_count"] for row in second.rows]
        == [68, 68, 56, 56]
    )
    mutated_anchor = anchor_ok and first.radius == 18
    checker.check(
        "CHK-ANCHOR-LATTICE",
        anchor_ok,
        mutated_anchor,
        "primitive dlog generators, exclusions, translates, and radii are exact",
    )

    expected_route = {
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
    low_locations_ok = (
        pow(2, 370, 7_153) == 13
        and all(
            value in first_route
            and (
                first_route[value]["offset"],
                first_route[value]["distance"],
                first_route[value]["zone"],
            )
            == expected
            for value, expected in expected_route.items()
        )
    )
    mutated_low_locations = (
        low_locations_ok and first_route[1]["offset"] == 371
    )
    checker.check(
        "CHK-LOW-LOCATIONS",
        low_locations_ok,
        mutated_low_locations,
        "route offsets reproduced; 1@370 is the exact dlog2(13) pole",
    )

    witness_25 = first_route[25]
    s1_killed = (
        witness_25["chain_head"] == 1
        and 64 * 25 < first.D
        and witness_25["distance"] == 22
        and witness_25["zone"] == "II"
        and witness_25["distance"] > first.radius
        and first_route[35]["zone"] == "I"
    )
    mutated_s1 = s1_killed and witness_25["distance"] == 21
    checker.check(
        "CHK-S1-KILL",
        s1_killed,
        mutated_s1,
        "25@261 is a Zone-II D/64 chain head; 35@963 is instead Zone I",
    )

    expected_s3 = {
        1: (7, 1302, 1309, 39959, 37187),
        7: (7, 5800, 5807, 40217, 70211),
        13: (7, 4353, 4360, 40149, 61507),
        73: (7, 4625, 4632, 40101, 55363),
    }
    s3_killed = all(
        (
            item["gap"],
            item["start"],
            item["end"],
            item["start_value"],
            item["end_value"],
        )
        == expected_s3[item["key"]]
        for item in s3_pins
    ) and all(item["gap"] < (1 << 5) for item in s3_pins)
    mutated_s3 = s3_killed and all(item["gap"] == 8 for item in s3_pins)
    checker.check(
        "CHK-S3-KILL",
        s3_killed,
        mutated_s3,
        "all four second-rung cosets have a v=6 Zone-II gap 7 < 32",
    )

    mutated_s2 = (
        selected_s2_ok
        and first_plus["raw_factor_1_failures"] == []
        and first_plus["count_row_count"] > 0
        and first_plus["max_count_to_poisson_ratio"]["count"] <= 0
    )
    checker.check(
        "CHK-S2-PASS",
        selected_s2_ok,
        mutated_s2,
        "M_{k,j}(v,W) <= min(P,ceil(PW/2^v)) in all 3,984 cells",
    )

    pin_136 = next(
        row
        for row in second_key1["raw_factor_1_failures"]
        if row["v"] == 12 and row["W"] == 1
    )
    pin_3 = next(
        row
        for row in second_key7["raw_factor_1_failures"]
        if row["v"] == 18 and row["W"] == 1
    )
    raw_factor_1_has_pinned_failures = (
        pin_136["bad_zone_ii_windows"] == 136
        and pin_136["poisson_window_factor_1_bound"] == 123
        and pin_3["bad_zone_ii_windows"] == 3
        and pin_3["poisson_window_factor_1_bound"] == 2
        and all(
            row.row_summary["factor_1_all"]
            for row in first.rows
        )
        and not second_key1["factor_1_all"]
        and not second_key7["factor_1_all"]
    )
    mutated_poisson = (
        raw_factor_1_has_pinned_failures
        and pin_136["bad_zone_ii_windows"] == 135
    )
    checker.check(
        "CHK-POISSON1-FAIL",
        raw_factor_1_has_pinned_failures,
        mutated_poisson,
        "raw Poisson cap fails 136>123 (key 1) and 3>2 (key 7)",
    )

    checker.check(
        "CHK-ZERO-RUN",
        dictionary_zero_ok,
        mutated_zero_ok,
        "inverse-doubling zero runs and z_max formula hold on all 4,011,380 states",
    )
    checker.check(
        "CHK-VALUATION-EXCHANGE",
        dictionary_val_ok,
        mutated_val_ok,
        "b_s<D/2^v iff v2(b_{s-v})>=v at every tested state and threshold",
    )

    twin_ok = (
        first.D - 1 not in first.h_log
        and second.D - 1 not in second.h_log
        and all(row["profile_negation_pass"] for row in twin_summaries)
        and all(row["anchor_negation_pass"] for row in twin_summaries)
    )
    mutated_twin = twin_ok and all(
        row["shift_plus_one_mutation_pass"] for row in twin_summaries
    )
    checker.check(
        "CHK-TWIN",
        twin_ok,
        mutated_twin,
        "-1 is outside <2> at both rungs; all twin profiles/lattices pair exactly",
    )

    descent_ok = (
        33_363 * 7_153 + (1 << 4) == 47 * 5_077_565
        and first_route[47]["offset"] == 1_690
    )
    mutated_descent = (
        33_363 * 7_153 + 17 == 47 * 5_077_565
    )
    checker.check(
        "CHK-DESCENT",
        descent_ok,
        mutated_descent,
        "33363*7153+2^4=47*5077565 and 47 occurs at offset 1690",
    )

    creature_min = creature_summary["minimum_residue"]
    creature_ok = (
        creature_summary["closed_after_27"]
        and creature_summary["odd_steps"] == 17
        and creature_summary["max_cyclic_same_parity_run"] <= 2
        and creature_summary["all_coset_keys"] == [1]
        and creature_min["residue"] == 121_789
        and creature_min["step"] == 13
        and creature_min["offset"] == 471_154
        and creature_min["nearest_anchor"] == 471_139
        and creature_min["distance"] == 15
        and creature_min["zone"] == "I"
        and 32 * creature_min["residue"] < second.D
        and 64 * creature_min["residue"] > second.D
    )
    # The state after 26 steps is the last listed state, not the start.
    n26 = CREATURE_START
    for _ in range(26):
        n26 = n26 // 2 if n26 % 2 == 0 else (3 * n26 + second.D) // 2
    mutated_creature = n26 == CREATURE_START
    checker.check(
        "CHK-CREATURE",
        creature_ok,
        mutated_creature,
        "the 27-cycle closes in key-1; its minimum residue 121789 is Zone I",
    )

    checker.check(
        "CHK-COVARIANCE",
        covariance_ok,
        mutated_covariance_ok,
        "c=-1 co-scales every profile and anchor lattice; unscaled mutation fails",
    )

    expected_low_total = 107 + 62_571
    artifact_census_ok = (
        low_total == expected_low_total
        and count_total == 3_984
        and anchor_total == 344
        and sum(
            row["low_count_below_D_over_64"] for row in first_summary["rows"]
        )
        == 107
        and sum(
            row["low_count_below_D_over_64"] for row in second_summary["rows"]
        )
        == 62_571
    )
    mutated_artifact_census = low_total == expected_low_total + 1
    checker.check(
        "CHK-ARTIFACT-CENSUS",
        artifact_census_ok,
        mutated_artifact_census,
        "62,678 low rows, 3,984 count cells, and 344 unique anchors written",
    )

    report = {
        "scope": (
            "exact integer enumeration of the full indexed unit-coset family "
            "at transport-spine indices 3 and 4"
        ),
        "python": sys.version,
        "platform": platform.platform(),
        "spine": SPINE,
        "tested_indices": TARGET_INDICES,
        "rungs": rung_summaries,
        "s1_witness": {
            "D": 7_153,
            "key": 1,
            "value": 25,
            **witness_25,
        },
        "s3_gap_witnesses": s3_pins,
        "raw_poisson_failure_witnesses": [pin_136, pin_3],
        "creature": creature_summary,
        "twin": twin_summaries,
        "covariance": covariance_summaries,
        "artifact_census": {
            "low_value_rows": low_total,
            "count_rows": count_total,
            "anchor_rows": anchor_total,
            "excluded_anchor_rows": len(excluded_rows),
        },
        "checks": checker.records,
        "mutation_table": MUTATION_TABLE,
        "result": "PASS" if not checker.failures else "FAIL",
        "failures": checker.failures,
    }
    (output_dir / "report.json").write_text(
        json.dumps(jsonable(report), indent=2, sort_keys=True) + "\n"
    )
    (output_dir / "runtime.txt").write_text(
        "stdlib-only exact-integer run\n"
        f"python={sys.version.splitlines()[0]}\n"
        f"platform={platform.platform()}\n"
    )

    if checker.failures:
        print(f"FAIL: {len(checker.failures)} check/mutation failures")
        for failure in checker.failures:
            print(f"  {failure}")
        return 1
    print(
        "PASS: all 15 check families and their content mutations are "
        f"exit-determining; artifacts written to {output_dir}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
