"""Functionality of position-free square-patch maps, with exact witnesses."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field

from tools import Checker

from .walls import Wall, require, symbol


@dataclass
class Observations:
    first: dict = field(default_factory=dict)
    ambiguous: set = field(default_factory=set)
    counts: Counter = field(default_factory=Counter)
    witness: dict | None = None

    def add(self, key, output, point, exact, blank):
        self.counts['samples'] += 1
        stratum = 'source_center_below_period' if point[1] < 12 else 'source_center_at_or_above_period'
        self.counts[f'{stratum}:samples'] += 1
        patch_stratum = 'all_exact_zero_patch' if blank else 'nonblank_exact_patch'
        self.counts[f'{patch_stratum}:samples'] += 1
        if key not in self.first:
            self.first[key] = (output, point, exact)
            return
        self.counts['repeated_inputs'] += 1
        previous, first_point, first_exact = self.first[key]
        if previous != output:
            self.ambiguous.add(key)
            self.counts['conflicting_later_observations'] += 1
            self.counts[f'{stratum}:conflicting_later_observations'] += 1
            self.counts[f'{patch_stratum}:conflicting_later_observations'] += 1
            if self.witness is None:
                self.witness = {
                    'target_points_sign_row_column': [first_point, point],
                    'source_points_sign_row_column': [[-p[0], p[1], p[2] + 19]
                                                       for p in (first_point, point)],
                    'target_exact_values': [first_exact, exact],
                    'target_symbols': [previous, output],
                }

    def result(self):
        return {
            **dict(self.counts), 'distinct_inputs': len(self.first),
            'ambiguous_input_classes': len(self.ambiguous),
            'first_collision': self.witness,
            'verdict': 'rejected' if self.ambiguous else
                       'finite_candidate' if self.counts['repeated_inputs'] else 'no_repeated_inputs',
        }


def test_coding(walls: dict, last_row: int, start: int, stop: int,
                qs: tuple[int, ...], radii: tuple[int, ...], checker: Checker,
                emit) -> list[dict]:
    """Intern actual patch tuples, then reuse their proved period-12 repetitions."""
    results = []
    for sigma in (1, -1):
        source = walls[13, -sigma]
        for m in range(source.first_row, source.last_row + 1):
            for n in range(source.low, source.high - 12):
                require(source.at(m, n) == source.at(m, n + 12),
                        'computed source wall violates checked digit periodicity')
    checker.check('both source walls: period-12 repetition on entire declared support', True)

    for q in (None, *qs):
        for radius in radii:
            # An ID is an exact intern of a tuple of alphabet symbols. Neither
            # sign nor row/column nor the internal period residue is in that tuple.
            intern, patch_ids, blank_patches = {}, {}, {}
            for sigma in (1, -1):
                source = walls[13, -sigma]
                for m in range(last_row + 1):
                    for n in range(start, start + 12):
                        exact_patch = source.patch(m, n + 19, radius)
                        patch = tuple(symbol(x, q) for x in exact_patch)
                        key = intern.setdefault(patch, len(intern))
                        patch_ids[sigma, m, n % 12] = key
                        blank_patches[sigma, m, n % 12] = all(x == 0 for x in exact_patch)
            groups = {1: Observations(), -1: Observations(), 'joint': Observations()}
            for sigma in (1, -1):
                target = walls[7153, sigma]
                for m in range(last_row + 1):
                    for n in range(start, stop):
                        key = patch_ids[sigma, m, n % 12]
                        blank = blank_patches[sigma, m, n % 12]
                        exact = target.at(m, n)
                        output = symbol(exact, q)
                        point = [sigma, m, n]
                        groups[sigma].add(key, output, point, exact, blank)
                        groups['joint'].add(key, output, point, exact, blank)
            for group, observations in groups.items():
                result = observations.result()
                expected_samples = (2 if group == 'joint' else 1) * (last_row + 1) * (stop - start)
                require(result['samples'] == expected_samples and
                        result['distinct_inputs'] + result['repeated_inputs'] == expected_samples,
                        'functionality census coverage mismatch')
                # Re-check the first witness using the actual coordinates, without
                # period-residue lookup or the interned patch ID.
                witness = result['first_collision']
                require(witness is not None, 'expected tested-coding rejection not reproduced')
                a, b = witness['target_points_sign_row_column']
                patch_a = walls[13, -a[0]].patch(a[1], a[2] + 19, radius)
                patch_b = walls[13, -b[0]].patch(b[1], b[2] + 19, radius)
                require(tuple(symbol(x, q) for x in patch_a) == tuple(symbol(x, q) for x in patch_b),
                        'reported collision has different actual source patches')
                require(symbol(walls[7153, a[0]].at(a[1], a[2]), q) !=
                        symbol(walls[7153, b[0]].at(b[1], b[2]), q),
                        'reported collision has equal outputs')
                record = {
                    'R_0': last_row, 'q': q, 'R': radius,
                    'alphabet': 'pure_F2' if q is None else 'A_q=(residue,capped_v2,exact_zero)',
                    'target_signs': [1, -1] if group == 'joint' else [group],
                    'sign_is_input_label': False,
                    'separate_sign_function_allowed': group != 'joint',
                    'target_rows': [0, last_row], 'target_columns': [start, stop],
                    'source_shift': 19, 'source_sign': 'negative of target sign',
                    'anchors': {'source_positive': 8, 'source_negative': 5,
                                'target_positive': 2201, 'target_negative': 4952},
                    'source_rows_proved_period_degenerate': [12, last_row] if last_row >= 12 else [],
                    'source_rows_observed_all_zero': {
                        sigma: [m for m in range(last_row + 1)
                                if not any(walls[13, -sigma].rows[m])]
                        for sigma in (1, -1)
                    },
                    **result,
                }
                emit('coding', record)
                results.append(record)
                checker.check(f'coding q={q} R={radius} signs={group}: witnessed rejection',
                              bool(result['repeated_inputs']) and bool(result['ambiguous_input_classes']))
    return results


def fixed_collisions(walls: dict, controls: dict, qs: tuple[int, ...],
                     radii: tuple[int, ...], checker: Checker, emit) -> None:
    columns = controls['target_columns']
    require(controls['source_columns'] == [n + 19 for n in columns], 'control alignment mismatch')
    for control in controls['collisions']:
        sigma = control['target_sign']
        source, target = walls[13, -sigma], walls[7153, sigma]
        require(source.stream.base == control['source_base'] and
                target.stream.base == control['target_base'], 'control base mismatch')
        row0 = [target.at(0, n) for n in columns]
        row8 = [target.at(8, n) for n in columns]
        require(row0 == control['row0'] and row8 == control['row8'],
                f'fixed determinant controls failed for sign {sigma}')
        for radius in radii:
            for m in (0, 8):
                a, b = [source.patch(m, n + 19, radius) for n in columns]
                require(a == b, f'fixed exact source patches differ: {sigma,m,radius}')
            require(symbol(row0[0], None) != symbol(row0[1], None), 'missing F2 row-zero collision')
            for q in qs:
                require(symbol(row8[0], q) != symbol(row8[1], q), 'missing ring row-eight collision')
        require(row8[0] % 2 == row8[1] % 2, 'row-eight parity control changed')
        checker.check(f'sign {sigma:+d}: fixed row-0 and interior row-8 collisions', True)
        patch = source.patch(8, 83, 8)
        emit('fixed_collision', {
            **control, 'source_columns': [83, 95], 'target_columns': columns,
            'radii_checked': radii, 'q_checked': qs,
            'row0_symbols_F2': [symbol(x, None) for x in row0],
            'row8_symbols': {q: [symbol(x, q) for x in row8] for q in qs},
            'row8_is_F2_collision': False,
            'radius8_source_rows': [0, 16], 'radius8_source_column_intervals': [[75, 92], [87, 104]],
            'common_exact_radius8_row8_patch': [patch[i:i+17] for i in range(0, len(patch), 17)],
        })
