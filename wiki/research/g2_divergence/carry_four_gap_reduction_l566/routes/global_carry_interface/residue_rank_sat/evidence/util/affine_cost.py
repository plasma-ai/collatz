"""Exact linear obligations for additive affine costs of positive prefixes."""

from __future__ import annotations

from dataclasses import dataclass

from .rewrites import BASE, DIGIT, LEFT, LETTERS, RIGHT, rules

Linear = dict[str, int]


@dataclass(frozen=True)
class Inequality:
    """The homogeneous linear expression coefficients*x is nonnegative."""

    name: str
    coefficients: Linear


def combine(*terms: tuple[int, Linear]) -> Linear:
    """Form an exact integer linear combination, removing zero entries."""
    out: Linear = {}
    for factor, vector in terms:
        for name, coefficient in vector.items():
            out[name] = out.get(name, 0) + factor * coefficient
    return {name: coefficient for name, coefficient in out.items() if coefficient}


def cost(word: tuple[tuple[int, str], ...]) -> tuple[Linear, Linear]:
    """Symbolic slope and intercept of sum_i (a_(q_i,c_i)*p_i+b_(q_i,c_i))."""
    slope: Linear = {}
    intercept: Linear = {}
    p_a, p_b = 1, 0
    for q, c in word:
        variable_a = {f'a_{q}_{c}': 1}
        variable_b = {f'b_{q}_{c}': 1}
        slope = combine((1, slope), (p_a, variable_a))
        intercept = combine((1, intercept), (p_b, variable_a), (1, variable_b))
        p_a, p_b = BASE[c] * p_a, BASE[c] * p_b + DIGIT[c]
    return slope, intercept


def inequalities(bound: int) -> tuple[Inequality, ...]:
    """Necessary and sufficient local constraints for this specified ansatz.

    Each digit cost is nonnegative on every positive prefix in its residue
    class. Every local rewrite is weakly nonincreasing. Auxiliary exchanges
    are checked on every positive prefix of the incoming residue, and left
    conversions are checked only at the exact prefix one.
    """
    modulus = 2 ** (bound + 1)
    result = []
    for q in range(modulus):
        for c in LETTERS:
            a, b = cost(((q, c),))
            result.append(Inequality(f'positive_slope_{q}_{c}', a))
            result.append(
                Inequality(f'positive_cost_{q}_{c}', combine((q or modulus, a), (1, b)))
            )
    for i, rule in enumerate(rules(bound)):
        lhs = tuple(s for s in rule.lhs if s not in (LEFT, RIGHT))
        rhs = tuple(s for s in rule.rhs if s not in (LEFT, RIGHT))
        la, lb = cost(lhs)
        ra, rb = cost(rhs)
        a, b = combine((1, la), (-1, ra)), combine((1, lb), (-1, rb))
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
