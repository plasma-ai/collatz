"""Finite, boundary-aware checks of ANL section 3.1, over Q and F_2.

Figure 1 coordinates are restated in the owning evidence index. Components
meeting an unknown horizontal or bottom boundary are never completed windows.
Field identities check direct determinants; they never construct those values.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction

from tools import Checker

from .walls import Wall, require


@dataclass(frozen=True)
class Field:
    binary: bool

    @property
    def name(self) -> str:
        return 'F2' if self.binary else 'Q'

    def value(self, x: int) -> int:
        return x % 2 if self.binary else x

    def equal(self, x, y) -> bool:
        return (x - y) % 2 == 0 if self.binary else x == y

    def divide(self, x, y):
        require(not self.equal(y, 0), f'zero denominator in {self.name}')
        if self.binary:
            return x % 2  # the only nonzero denominator is 1
        return Fraction(x, y)


@dataclass(frozen=True)
class Window:
    top: int
    left: int
    side: int

    @property
    def delta(self) -> int:
        return self.side + 1

    def point(self, edge: str, k: int) -> tuple[int, int]:
        a, b, d = self.top - 1, self.left - 1, self.delta
        points = {
            'A': (a, b + k), 'B': (a + k, b),
            'C': (a + d - k, b + d), 'D': (a + d, b + d - k),
            'E': (a - 1, b + k), 'F': (a + k, b - 1),
            'G': (a + d - k, b + d + 1), 'H': (a + d + 1, b + d - k),
        }
        return points[edge]

    def outer_available(self, wall: Wall) -> bool:
        return all(wall.has(*self.point(edge, k))
                   for edge in 'EFGH' for k in range(self.delta + 1))


def window_census(wall: Wall, field: Field) -> tuple[list[Window], set, set, dict]:
    """Four-neighbor zero components in nonnegative rows, independently per field."""
    unseen = {(m, n) for m in range(wall.last_row + 1)
              for n in range(wall.low, wall.high) if field.value(wall.at(m, n)) == 0}
    zero_total = len(unseen)
    complete, inside, clipped = [], set(), set()
    counts, sizes, examples = Counter(), Counter(), []
    for m in range(wall.last_row + 1):
        for n in range(wall.low, wall.high):
            if (m, n) not in unseen:
                continue
            unseen.remove((m, n))
            stack, component = [(m, n)], []
            while stack:
                point = stack.pop()
                component.append(point)
                i, j = point
                for neighbor in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
                    if neighbor in unseen:
                        unseen.remove(neighbor)
                        stack.append(neighbor)
            top = min(i for i, _ in component)
            bottom = max(i for i, _ in component)
            left = min(j for _, j in component)
            right = max(j for _, j in component)
            cuts = []
            if left == wall.low:
                cuts.append('left')
            if right == wall.high - 1:
                cuts.append('right')
            if bottom == wall.last_row:
                cuts.append('bottom')
            # Row -1 is known to be one, so top=0 is a known, closed boundary.
            counts['zero_components'] += 1
            if cuts:
                clipped.update(component)
                counts['boundary_components'] += 1
                counts['boundary_zero_cells'] += len(component)
                for cut in cuts:
                    counts[f'cut_{cut}'] += 1
                tail = bottom >= wall.stream.period
                if tail:
                    counts['components_meeting_proved_periodic_tail'] += 1
                if len(examples) < 8:
                    examples.append({'bounds': [top, bottom, left, right],
                                     'cells': len(component), 'cuts': cuts,
                                     'meets_proved_periodic_tail': tail})
                continue
            side = bottom - top + 1
            require(side == right - left + 1 and len(component) == side * side,
                    f'ANL 3.2 nonsquare completed zero component: {wall.label}, '
                    f'{field.name}, {(top,bottom,left,right)}, {len(component)}')
            window = Window(top, left, side)
            require(all(field.value(wall.at(*window.point(edge, k))) != 0
                        for edge in 'ABCD' for k in range(window.delta + 1)),
                    f'completed zero square has zero inner frame: {window}')
            complete.append(window)
            inside.update(component)
            sizes[side] += 1
    require(not unseen and len(inside) + len(clipped) == zero_total,
            'zero census did not partition the complete rectangle')
    counts['zero_cells'] = zero_total
    counts['completed_windows'] = len(complete)
    counts['completed_zero_cells'] = len(inside)
    return complete, inside, clipped, {
        **dict(counts), 'side_histogram': dict(sorted(sizes.items())),
        'boundary_examples': examples,
        'negative_rows_excluded_from_window_census': [wall.first_row, -2],
    }


def ring_pivots(census: dict[int, Counter], branch: str, denominators: list[int]) -> None:
    """Count legality of the literal Q divisions after reduction, never divide."""
    for q, counts in census.items():
        if any(d == 0 for d in denominators):
            category = 'exact_zero'
        elif any(d % (1 << q) == 0 for d in denominators):
            category = 'nonzero_integer_zero_residue'
        elif any(d % 2 == 0 for d in denominators):
            category = 'nonzero_nonunit_residue'
        else:
            category = 'all_units'
        counts[f'{branch}:{category}'] += 1


def field_checks(wall: Wall, binary: bool, qs: tuple[int, ...], checker: Checker) -> dict:
    field = Field(binary)
    counts, examples = Counter(), {}
    ring = {q: Counter() for q in qs} if not binary else {}
    ring_polynomials = {q: Counter() for q in qs} if not binary else {}

    def at(m, n):
        return field.value(wall.at(m, n))

    def check(name, actual, expected, context):
        require(field.equal(actual, expected),
                f'{wall.label}, {field.name}, {name} failed at {context}: '
                f'{actual} != {expected}')
        counts[name] += 1
        examples.setdefault(name, context)

    # ANL 3.1 on every complete cross; negative constant row -1 is separate.
    for m in range(-1, wall.last_row):
        for n in range(wall.low + 1, wall.high - 1):
            x, up, down, left, right = [at(i, j) for i, j in
                                       ((m, n), (m - 1, n), (m + 1, n),
                                        (m, n - 1), (m, n + 1))]
            check('3.1_negative' if m < 0 else '3.1', x * x,
                  down * up + left * right, [m, n])
            if m >= wall.stream.period:
                counts['3.1_centers_in_proved_periodic_zero_tail'] += 1
            if not binary and m >= 0:
                for q in qs:
                    modulus = 1 << q
                    require((x % modulus) ** 2 % modulus ==
                            ((down % modulus) * (up % modulus) +
                             (left % modulus) * (right % modulus)) % modulus,
                            'reduced Desnanot-Jacobi identity failed')
                    ring_polynomials[q]['3.1'] += 1
    width = wall.high - wall.low
    require(counts['3.1'] == wall.last_row * (width - 2), '3.1 coverage mismatch')
    windows, inside, clipped, census = window_census(wall, field)
    bottom_map, outer_map = {}, {}

    for window in windows:
        z, delta = window.side, window.delta
        raw = {edge: [wall.at(*window.point(edge, k)) for k in range(delta + 1)]
               for edge in 'ABCD'}
        edges = {edge: [field.value(x) for x in seq] for edge, seq in raw.items()}
        ratios = {edge: field.divide(seq[1], seq[0]) for edge, seq in edges.items()}
        p, qratio, r, s = [ratios[edge] for edge in 'ABCD']
        origins = [raw[edge][0] for edge in 'ABCD']
        if not binary:
            ring_pivots(ring, '3.3_ratio_origins', origins)
            ring_pivots(ring, '3.3_product_quotient', origins + [raw['B'][1], raw['C'][1]])
        for edge, seq in edges.items():
            for k in range(delta):
                check('3.3_geometric', seq[k + 1], ratios[edge] * seq[k],
                      [window.top, window.left, z, edge, k])
        check('3.3_ratio_product', field.divide(p * s, qratio * r), (-1) ** z,
              [window.top, window.left, z])
        outer_ok = window.outer_available(wall)
        counts['3.5_complete_outer_windows' if outer_ok else '3.5_boundary_excluded'] += 1
        if outer_ok:
            raw.update({edge: [wall.at(*window.point(edge, k)) for k in range(delta + 1)]
                        for edge in 'EFGH'})
            edges.update({edge: [field.value(x) for x in raw[edge]] for edge in 'EFGH'})
        for k in range(delta + 1):
            a, b, c, d = [edges[edge][k] for edge in 'ABCD']
            check('3.4', field.divide(a * d, b * c), (-1) ** (z * k),
                  [window.top, window.left, z, k])
            if not binary:
                ring_pivots(ring, '3.4', [raw['B'][k], raw['C'][k]])
                for q in qs:
                    require((a * d - (-1) ** (z * k) * b * c) % (1 << q) == 0,
                            'reduced inner-frame polynomial failed')
                    ring_polynomials[q]['3.4'] += 1
            point = window.point('D', k)
            bottom_map.setdefault(point, []).append((window, k))
            outer_map.setdefault(window.point('H', k), []).append((window, k, outer_ok))
            if not outer_ok:
                continue
            e, f, g, h = [edges[edge][k] for edge in 'EFGH']
            check('3.5', qratio * field.divide(e, a) + (-1) ** k * p * field.divide(f, b),
                  r * field.divide(h, d) + (-1) ** k * s * field.divide(g, c),
                  [window.top, window.left, z, k])
            if not binary:
                ring_pivots(ring, '3.5', origins + [raw[edge][k] for edge in 'ABCD'])
                # Clear the four literal denominators before reducing; no inversion.
                nums = [raw['B'][1] * e, (-1) ** k * raw['A'][1] * f,
                        -raw['C'][1] * h, -(-1) ** k * raw['D'][1] * g]
                dens = [raw['B'][0] * a, raw['A'][0] * b,
                        raw['C'][0] * d, raw['D'][0] * c]
                cleared = sum(nums[i] * dens[(i + 1) % 4] * dens[(i + 2) % 4]
                              * dens[(i + 3) % 4] for i in range(4))
                require(cleared == 0, 'cleared outer-frame integer identity failed')
                for q in qs:
                    require(cleared % (1 << q) == 0, 'reduced outer-frame polynomial failed')
                    ring_polynomials[q]['3.5'] += 1

    # ANL 3.6 is checked separately, by branch, against the computed wall.
    # Window identification is from the complete component census, not an
    # assertion that every zero seen at an unknown boundary is a finite window.
    for m in range(wall.first_row, 1):
        for n in range(wall.low, wall.high):
            expected = 0 if m < -1 else 1 if m == -1 else wall.stream.digit(n)
            branch = '3.6_base_negative' if m < -1 else f'3.6_base_{m}'
            check(branch, at(m, n), expected, [m, n])
    for m in range(1, wall.last_row + 1):
        for n in range(wall.low, wall.high):
            point = (m, n)
            if point in inside:
                check('3.6_within_completed_window', at(m, n), 0, [m, n])
                continue
            if point in clipped:
                counts['3.6_boundary_zero_excluded'] += 1
                continue
            denominator, previous = at(m - 2, n), at(m - 1, n)
            if denominator != 0:
                if n in (wall.low, wall.high - 1):
                    counts['3.6_cross_boundary_excluded'] += 1
                    continue
                expected = field.divide(previous ** 2 - at(m - 1, n - 1) *
                                        at(m - 1, n + 1), denominator)
                check('3.6_DJ', at(m, n), expected, [m, n])
                if not binary:
                    ring_pivots(ring, '3.6_DJ', [wall.at(m - 2, n)])
                continue
            counts['3.6_DJ_zero_pivot'] += 1
            if previous == 0:
                choices = bottom_map.get(point, [])
                if not choices:
                    require((m - 2, n) in clipped, 'unexplained missing bottom frame')
                    counts['3.6_bottom_boundary_excluded'] += 1
                    continue
                window, k = choices[0]
                a, b, c = [at(*window.point(edge, k)) for edge in 'ABC']
                expected = field.divide((-1) ** (window.side * k) * b * c, a)
                check('3.6_bottom', at(m, n), expected,
                      [m, n, window.top, window.left, window.side, k])
                if not binary:
                    ring_pivots(ring, '3.6_bottom', [wall.at(*window.point('A', k))])
            else:
                choices = outer_map.get(point, [])
                available = [choice for choice in choices if choice[2]]
                if not available:
                    require(bool(choices) or (m - 2, n) in clipped,
                            'unexplained missing outer frame')
                    counts['3.6_outer_boundary_excluded'] += 1
                    continue
                window, k, _ = available[0]
                raw = {edge: [wall.at(*window.point(edge, j)) for j in (0, 1, k)]
                       for edge in 'ABCDEFG'}
                seq = {edge: [field.value(x) for x in values] for edge, values in raw.items()}
                p, qratio, r, s = [field.divide(seq[edge][1], seq[edge][0]) for edge in 'ABCD']
                a, b, c, d, e, f, g = [seq[edge][2] for edge in 'ABCDEFG']
                expected = field.divide(qratio * field.divide(e, a) +
                                        (-1) ** k * p * field.divide(f, b) -
                                        (-1) ** k * s * field.divide(g, c),
                                        field.divide(r, d))
                check('3.6_outer', at(m, n), expected,
                      [m, n, window.top, window.left, window.side, k])
                if not binary:
                    ring_pivots(ring, '3.6_outer',
                                [raw[edge][0] for edge in 'ABCD'] +
                                [raw[edge][2] for edge in 'ABCD'] + [raw['C'][1]])

    partition_keys = ('3.6_within_completed_window', '3.6_DJ', '3.6_bottom', '3.6_outer',
                      '3.6_boundary_zero_excluded', '3.6_cross_boundary_excluded',
                      '3.6_bottom_boundary_excluded', '3.6_outer_boundary_excluded')
    require(sum(counts[key] for key in partition_keys) == wall.last_row * width,
            'positive-row recurrence branch coverage does not partition the rectangle')
    absent = [key for key in ('3.3_ratio_product', '3.4', '3.5', '3.6_DJ',
                              '3.6_bottom', '3.6_outer') if not counts[key]]
    checker.check(f'{wall.label} {field.name}: completed shape and eligible frame identities', True)
    return {
        'wall': wall.label, 'field': field.name, 'rectangle_columns': [wall.low, wall.high],
        'nonnegative_rows': [0, wall.last_row], '3.1_cross_rows': [-1, wall.last_row - 1],
        '3.1_cross_columns': [wall.low + 1, wall.high - 1],
        'windows': census, 'counts': dict(sorted(counts.items())),
        'first_applicable_examples': examples, 'absent_branches_untested': absent,
        'zero_inner_frame_exclusions': 0,
        'inner_frame_hypothesis': 'all completed components have a fully nonzero inner frame; boundary components excluded',
        'ring_literal_division_eligibility': {q: dict(sorted(v.items())) for q, v in ring.items()},
        'ring_polynomial_checks_only': {q: dict(v) for q, v in ring_polynomials.items()},
        'scope': 'finite complete supports only; no ring division by nonunits; no carry-rule claim',
    }
