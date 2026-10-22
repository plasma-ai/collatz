"""Unit propagation on an auxiliary periodic halo, independent of a target conductor."""

from __future__ import annotations

import importlib.util
from collections import deque
from pathlib import Path


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    require(spec is not None and spec.loader is not None, 'missing declared helper')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AREA = Path(__file__).resolve().parents[3]
CARRIER = load(
    'periodic_unit_carrier',
    AREA / 'L793_compact_unit_frame_carrier/evidence/util/carrier.py',
)
UNIT = load(
    'periodic_boundary_formula',
    AREA / 'L792_unit_frame_inverse_completion/evidence/util/completion.py',
)
STRIP = load(
    'periodic_small_det', AREA / 'L789_reciprocal_carry_strip/evidence/util/strip.py'
)
NONUNIT_MESSAGES = {
    'horizontal step has nonunit determinant',
    'vertical addition has nonunit determinant',
    'vertical removal has nonunit determinant',
}


def rebase(carrier, center: int):
    """Only an auxiliary-period translation; its entire digit word is periodic."""
    return CARRIER.UnitCarrier(
        carrier.word, carrier.m, center, carrier.q, carrier.p, carrier.expand()
    )


def unit_graph(segment: list[int], q: int) -> tuple[dict, int, int]:
    """Explore all units from one empty carrier; no direct determinant or solve."""
    period = len(segment)
    word = segment * 5
    root = CARRIER.UnitCarrier(word, -1, 2 * period, q, 1, [])
    known, blocked = {(-1, 0): root}, set()
    todo, attempts = deque([(-1, 0)]), 0
    while todo:
        m, n = todo.popleft()
        previous = known[m, n]
        for dm, dn in ((-1, 0), (0, -1), (0, 1), (1, 0)):
            point = m + dm, (n + dn) % period
            if not -1 <= point[0] < period or point in known or point in blocked:
                continue
            attempts += 1
            try:
                current = previous.step(dm, dn)
            except ValueError as error:
                if str(error) not in NONUNIT_MESSAGES:
                    raise
                blocked.add(point)
                continue
            canonical_center = 2 * period + point[1]
            if current.n != canonical_center:
                current = rebase(current, canonical_center)
            known[point] = current
            todo.append(point)
    terminal = next(
        (m for m in range(period) if all((m, n) not in known for n in range(period))),
        period,
    )
    return known, terminal, attempts


def zero_square(
    known: dict, terminal: int, period: int, point: tuple[int, int]
) -> tuple[int, int, int]:
    """Classify one nonterminal zero component from the completed unit mask."""
    component, todo = {point}, [point]
    while todo:
        m, n = todo.pop()
        for neighbor in (
            (m - 1, n),
            (m + 1, n),
            (m, (n - 1) % period),
            (m, (n + 1) % period),
        ):
            if (
                0 <= neighbor[0] < terminal
                and neighbor not in known
                and neighbor not in component
            ):
                component.add(neighbor)
                todo.append(neighbor)
    top = min(m for m, _ in component)
    left = next(
        n for m, n in component if m == top and (top, (n - 1) % period) in known
    )
    side = 0
    while (top, (left + side) % period) not in known:
        side += 1
        require(side < period, 'invalid nonterminal zero component')
    expected = {
        (top + i, (left + j) % period) for i in range(side) for j in range(side)
    }
    require(component == expected, 'unit mask does not give the proved square geometry')
    return top, left, side


def wall_residue(segment: list[int], q: int) -> tuple[int, dict]:
    """One original Toeplitz determinant, via its own auxiliary periodic wall."""
    require(
        q >= 1 and bool(segment) and len(segment) % 2 == 1, 'invalid halo/precision'
    )
    period = len(segment)
    m = period // 2
    known, terminal, attempts = unit_graph(segment, q)
    point = m, m
    metadata = dict(
        auxiliary_period=period,
        terminal_row=terminal,
        unit_vertices=len(known),
        unit_attempts=attempts,
    )
    if point in known:
        metadata['branch'] = 'unit'
        return known[point].p, metadata
    word, center = segment * 5, 2 * period + m
    small_det = lambda a: STRIP.division_free_det(a, 1 << q)
    if m >= terminal:
        d = m - terminal + 1
        if d >= q:
            metadata['branch'] = 'terminal-zero'
            return 0, metadata
        carrier = known[terminal - 1, m]
        a = CARRIER.matrix(word, m, center, 1 << q)
        value = UNIT.boundary_value(
            a, carrier.matrix(), carrier.expand(), carrier.p, d, 'top', q, small_det
        )
        metadata['branch'] = 'terminal-schur'
        return value, metadata
    top, left, side = zero_square(known, terminal, period, point)
    i, j = m - top, (m - left) % period
    distances = dict(top=i + 1, bottom=side - i, left=j + 1, right=side - j)
    d = min(distances.values())
    metadata['square'] = (top, left, side)
    if d >= q:
        metadata['branch'] = 'finite-zero'
        return 0, metadata
    n = 2 * period + left + j
    points = dict(
        top=(top - 1, n),
        bottom=(top + side, n),
        left=(m, 2 * period + left - 1),
        right=(m, 2 * period + left + side),
    )
    direction = next(key for key, value in distances.items() if value == d)
    mm, nn = points[direction]
    carrier = rebase(known[mm, nn % period], nn)
    a = CARRIER.matrix(word, m, n, 1 << q)
    value = UNIT.boundary_value(
        a, carrier.matrix(), carrier.expand(), carrier.p, d, direction, q, small_det
    )
    metadata['branch'] = 'finite-window'
    return value, metadata


def wall_symbol(segment: list[int], q: int) -> tuple[tuple[int, int, bool], dict]:
    require(
        q >= 1 and all(value in (0, 1) for value in segment),
        'full symbol needs binary digits',
    )
    size = len(segment) // 2 + 1
    precision = size * size + q + 2
    residue, metadata = wall_residue(segment, precision)
    modulus = 1 << precision
    exact = residue if residue < modulus // 2 else residue - modulus
    metadata['working_precision'] = precision
    return STRIP.valuation_symbol(exact, q), metadata
