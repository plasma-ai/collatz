"""Separately derived exact-z occupancy, cutoff neighbors and heap-merge census.

This module does not import the band geometry or a scanner. Input numbers are
supplied by the freshly executed numerical derivation. All acceptance is exact.
"""

import hashlib
import heapq


def require(condition, message):
    if not condition:
        raise ValueError(message)


def occupancy(low, high, residue, modulus):
    """Count the progression in the closed integer interval [low, high]."""
    if high < low:
        return 0
    first = low + (residue - low) % modulus
    return max(0, (high - first) // modulus + 1)


def zero_classes(inputs):
    """Check every exact-z class, including those with no retained members.

    The ceiling is checked at its two adjacent integers, independent of residue
    alignment. First/last slice members and the kept/excluded class neighbors
    check clipping, empty classes and strictness. The z bound is proved from
    2^z-1 <= top; all larger z have no positive member in the slice.
    """
    floor = int(inputs['left_exclusive'])
    top = int(inputs['right_inclusive'])
    lower = int(inputs['constants']['T_lo_2e400'])
    q, scale = 1 << 90, 1 << 400
    rows = []
    z = 1
    while (1 << z) - 1 <= top:
        modulus, residue = 1 << (z + 1), (1 << z) - 1
        den = 3**z * (q + 1) * scale
        num = lower * (3**z * (q + 1) + (q << z))
        quotient, remainder = divmod(num, den)
        cutoff = quotient + (remainder != 0)

        def keep(x):
            return 3**z * (scale * x - lower) * (q + 1) >= (1 << z) * lower * q

        require(keep(cutoff) and not keep(cutoff - 1),
                f'exact integer cutoff boundary failed at z={z}')
        first = floor + 1 + (residue - floor - 1) % modulus
        last = top - (top - residue) % modulus
        count_all = occupancy(floor + 1, top, residue, modulus)
        start = max(floor + 1, cutoff)
        first_kept = start + (residue - start) % modulus
        count_kept = occupancy(start, top, residue, modulus)
        count_excluded = occupancy(floor + 1, min(top, cutoff - 1), residue, modulus)
        require(count_all == count_kept + count_excluded, f'cutoff occupancy at z={z}')
        require(first_kept > floor and keep(first_kept), f'first kept point at z={z}')
        if first_kept - modulus > floor:
            require(not keep(first_kept - modulus), f'omitted kept class member at z={z}')
        if count_all:
            require(first <= last and first > floor and last <= top, 'slice alignment')
            require(first - modulus <= floor and last + modulus > top,
                    'adjacent slice class boundaries')
            require(keep(first) == (first >= cutoff), 'first slice member cutoff')
            require(keep(last) == (last >= cutoff), 'last slice member cutoff')
            require((count_kept > 0) == keep(last), 'empty kept class mishandled')
        if count_kept:
            require(first_kept <= top and (first_kept + 1) % (1 << z) == 0,
                    'first kept member outside class or slice')
            require(((first_kept + 1) >> z) % 2 == 1, 'exact z not respected')
        rows.append({
            'z': z, 'modulus': str(modulus), 'residue': str(residue),
            'cutoff': str(cutoff), 'first_slice': str(first), 'last_slice': str(last),
            'first_kept': str(first_kept), 'preceding_kept_class_member': str(first_kept - modulus),
            'odd_count': count_all, 'candidate_count': count_kept,
            'pinch_count': count_excluded,
        })
        z += 1
    require((1 << z) - 1 > top, 'unexhausted valuation range')
    odd_count = sum(row['odd_count'] for row in rows)
    candidate_count = sum(row['candidate_count'] for row in rows)
    pinch_count = sum(row['pinch_count'] for row in rows)
    require(odd_count == int(inputs['whole_slice_odd_count']), 'exact-z odd occupancy')
    require(odd_count == candidate_count + pinch_count, 'exact-z pinch partition')
    require(candidate_count == inputs['expected_candidates'], 'band/exact-z count differs')
    return rows


def ordered_candidates(rows):
    """Heap merge of disjoint exact-z progressions, with literal exhaustion."""
    heap = [(int(row['first_kept']), int(row['modulus']), row['candidate_count'])
            for row in rows if row['candidate_count']]
    heapq.heapify(heap)
    previous = -1
    while heap:
        value, period, remaining = heapq.heappop(heap)
        require(value > previous, 'exact-z merge duplicate or order error')
        previous = value
        yield value
        if remaining > 1:
            heapq.heappush(heap, (value + period, period, remaining - 1))


def compare_streams(band_stream, rows, floor):
    """Consume both streams completely, not just their shorter common prefix."""
    exact = iter(ordered_candidates(rows))
    count = 0
    digest = hashlib.sha256()
    first = last = None
    for value in band_stream:
        expected = next(exact, None)
        require(value == expected, f'band/exact-z stream differs at record {count + 1}')
        if first is None:
            first = value
        last = value
        count += 1
        digest.update(f'{value - floor}\n'.encode('ascii'))
    require(next(exact, None) is None, 'band stream ended before exact-z stream')
    require(count == sum(row['candidate_count'] for row in rows), 'stream census mismatch')
    return {'candidate_count': count, 'candidate_offsets_sha256': digest.hexdigest(),
            'first_offset': None if first is None else str(first - floor),
            'last_offset': None if last is None else str(last - floor)}
