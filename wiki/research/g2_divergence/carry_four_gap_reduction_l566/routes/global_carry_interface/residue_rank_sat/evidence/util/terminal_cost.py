"""Exact affine-prefix inequalities with a nonnegative terminal charge."""

from __future__ import annotations

from fractions import Fraction

from .affine_cost import Inequality, Linear, combine, cost, inequalities
from .rewrites import BASE, DIGIT, LEFT, RIGHT, Word, rules


def terminal_cost(word: Word, incoming: int, modulus: int) -> tuple[Linear, Linear]:
    """Terminal H at the exact affine output, in the incoming prefix variable."""
    a, b, q = 1, 0, incoming
    for _, c in word:
        a, b = BASE[c] * a, BASE[c] * b + DIGIT[c]
        q = (BASE[c] * q + DIGIT[c]) % modulus
    return {f'h_a_{q}': a}, {f'h_a_{q}': b, f'h_b_{q}': 1}


def terminal_inequalities(bound: int) -> tuple[Inequality, ...]:
    """Local nonnegativity, terminal nonnegativity, and all weak rule drops."""
    modulus = 2 ** (bound + 1)
    result = [r for r in inequalities(bound) if r.name.startswith('positive_')]
    for q in range(modulus):
        result.append(Inequality(f'terminal_slope_{q}', {f'h_a_{q}': 1}))
        result.append(
            Inequality(
                f'terminal_min_{q}',
                {f'h_a_{q}': q or modulus, f'h_b_{q}': 1},
            )
        )
    for i, rule in enumerate(rules(bound)):
        lhs = tuple(s for s in rule.lhs if s not in (LEFT, RIGHT))
        rhs = tuple(s for s in rule.rhs if s not in (LEFT, RIGHT))
        la, lb = cost(lhs)
        ra, rb = cost(rhs)
        a, b = combine((1, la), (-1, ra)), combine((1, lb), (-1, rb))
        if rule.kind in ('even', 'odd'):
            q = lhs[0][0]
            ha, hb = terminal_cost(lhs, q, modulus)
            ka, kb = terminal_cost(rhs, q, modulus)
            a = combine((1, a), (1, ha), (-1, ka))
            b = combine((1, b), (1, hb), (-1, kb))
        if rule.kind == 'left':
            result.append(Inequality(f'left_{i}', combine((1, a), (1, b))))
        else:
            q = lhs[0][0]
            result.append(Inequality(f'{rule.kind}_slope_{i}', a))
            result.append(
                Inequality(
                    f'{rule.kind}_min_{i}',
                    combine((q or modulus, a), (1, b)),
                )
            )
    return tuple(result)


def target_rows(rows: tuple[Inequality, ...]) -> set[str]:
    """Left drops, binary cost slopes/minima, and terminal slopes."""
    return {
        r.name
        for r in rows
        if r.name.startswith(('left_', 'terminal_slope_'))
        or (r.name.startswith('positive_') and r.name.endswith(('_f', '_t')))
    }


def terminal_dual_valid(data: dict) -> bool:
    """Replay all rational coefficients; no optimizer or cached result is used."""
    rows = {r.name: r for r in terminal_inequalities(2)}
    expected = target_rows(tuple(rows.values()))
    if data.get('bound') != 2 or data.get('kind') != 'terminal_affine':
        return False
    targets = data.get('target_rows', [])
    if len(targets) != len(expected) or set(targets) != expected:
        return False
    total: dict[str, Fraction] = {}
    for name in targets:
        for key, coefficient in rows[name].coefficients.items():
            total[key] = total.get(key, Fraction(0)) + coefficient
    for name, value in data.get('multipliers', {}).items():
        if name not in rows:
            return False
        weight = Fraction(value)
        if weight < 0:
            return False
        for key, coefficient in rows[name].coefficients.items():
            total[key] = total.get(key, Fraction(0)) + weight * coefficient
    return bool(expected) and all(x == 0 for x in total.values())
