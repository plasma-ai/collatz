"""Compile complete reversible counter machines into words in class transpositions.

Every function here works on exact Python integers. A residue class r(m) is
the pair ``(r, m)`` with ``0 <= r < m``; a class transposition is the
quadruple ``(r1, m1, r2, m2)`` of its two classes; a word is a list of such
quadruples, applied left letter first. A machine is a state count and a list
of ``Rule``s. Payloads follow the two modes of the L977 proof: mode P carries
the counters in the prime exponents of the payload x itself, mode O in those
of the odd value 2x + 1.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations, product
from math import gcd, prod


@dataclass(frozen=True)
class Rule:
    """An instruction: from ``source`` on the zero pattern ``positive`` to ``target``.

    ``positive`` holds True for each counter the rule reads as positive, and
    ``change`` the change of each counter, -1, 0 or +1.
    """

    source: int
    target: int
    positive: tuple[bool, ...]
    change: tuple[int, ...]


@dataclass(frozen=True)
class Branch:
    """The branch r(D) -> r'(D') of a rule at the residue r, between two states."""

    source: int
    residue: int
    modulus: int
    target: int
    target_residue: int
    target_modulus: int


def payload_value(x: int, odd: bool) -> int:
    """Return the payload value e(x): x in mode P, 2x + 1 in mode O."""
    return 2 * x + 1 if odd else x


def branches(primes: tuple[int, ...], rules: list[Rule], *, odd: bool) -> list[Branch]:
    """Return every branch of every rule, in rule order and then residue order."""
    d = prod(primes)
    out = []
    for rule in rules:
        a = prod(p for p, e in zip(primes, rule.change) if e == 1)
        b = prod(p for p, e in zip(primes, rule.change) if e == -1)
        for r in range(d):
            value = payload_value(r, odd)
            # a rule has a branch at each residue whose zero pattern it reads
            if tuple(value % p == 0 for p in primes) != rule.positive:
                continue
            # refuse a table that decrements a counter its pattern reads as zero
            if value % b:
                raise ValueError(("decrement of a zero counter", rule, r))
            image = a * value // b
            target_residue = (image - 1) // 2 if odd else image
            out.append(Branch(rule.source, r, d, rule.target, target_residue, a * d // b))
    return out


def word(
    states: int, branch_list: list[Branch], modulus: int
) -> tuple[list[tuple[int, int, int, int]], list[tuple[int, int, int, int]]]:
    """Return the letters of A, one per branch, and of B, one per state."""
    a_letters = [
        (
            2 * b.source + modulus * b.residue,
            modulus * b.modulus,
            2 * b.target + 1 + modulus * b.target_residue,
            modulus * b.target_modulus,
        )
        for b in branch_list
    ]
    b_letters = [(2 * i, modulus, 2 * i + 1, modulus) for i in range(states)]
    return a_letters, b_letters


def transpose(letter: tuple[int, int, int, int], n: int) -> int:
    """Apply one class transposition to n."""
    r1, m1, r2, m2 = letter
    if n % m1 == r1:
        return r2 + (n - r1) // m1 * m2
    if n % m2 == r2:
        return r1 + (n - r2) // m2 * m1
    return n


def apply(letters: list[tuple[int, int, int, int]], n: int) -> int:
    """Apply a word to n, left letter first."""
    for letter in letters:
        n = transpose(letter, n)
    return n


def disjoint(c1: tuple[int, int], c2: tuple[int, int]) -> bool:
    """Return whether two residue classes are disjoint."""
    return (c1[0] - c2[0]) % gcd(c1[1], c2[1]) != 0


def pairwise_disjoint(classes: list[tuple[int, int]]) -> bool:
    """Return whether the listed residue classes are pairwise disjoint."""
    return all(disjoint(c1, c2) for c1, c2 in combinations(classes, 2))


def least_power_of_two(n: int) -> int:
    """Return the least power of 2 that is at least n."""
    m = 1
    while m < n:
        m *= 2
    return m


def step(rules: list[Rule], state: int, counters: tuple[int, ...]):
    """Return the successor configuration, or None unless exactly one rule applies."""
    pattern = tuple(c > 0 for c in counters)
    matches = [r for r in rules if r.source == state and r.positive == pattern]
    if len(matches) != 1:
        return None
    rule = matches[0]
    return rule.target, tuple(c + e for c, e in zip(counters, rule.change))


def predecessor(rules: list[Rule], state: int, counters: tuple[int, ...]):
    """Return the unique predecessor configuration, or None when there is none.

    A configuration with two predecessors makes the table non-injective, which
    raises rather than choosing one.
    """
    matches = []
    for rule in rules:
        if rule.target != state:
            continue
        before = tuple(c - e for c, e in zip(counters, rule.change))
        if all(c >= 0 for c in before) and tuple(c > 0 for c in before) == rule.positive:
            matches.append((rule.source, before))
    if len(matches) > 1:
        raise ValueError(("two predecessors", state, counters, matches))
    return matches[0] if matches else None


def encode(
    modulus: int,
    primes: tuple[int, ...],
    state: int,
    counters: tuple[int, ...],
    copy: int,
    unit: int,
    *,
    odd: bool,
) -> int:
    """Return the integer coding a configuration with label ``unit`` in a copy.

    ``copy`` is 0 for the positive copy and 1 for the negative one.
    """
    # the label is prime to D, and odd in mode O
    if unit == 0 or any(unit % p == 0 for p in primes) or (odd and unit % 2 == 0):
        raise ValueError(("not a label", unit))
    value = unit * prod(p**c for p, c in zip(primes, counters))
    x = (value - 1) // 2 if odd else value
    return 2 * state + copy + modulus * x


def decode(n: int, modulus: int, primes: tuple[int, ...]) -> tuple[int, int, tuple[int, ...], int]:
    """Return (state, copy, counters, label) of an integer in mode O."""
    x, code = divmod(n, modulus)
    state, copy = divmod(code, 2)
    unit = 2 * x + 1
    counters = []
    for p in primes:
        exponent = 0
        while unit % p == 0:
            exponent += 1
            unit //= p
        counters.append(exponent)
    return state, copy, tuple(counters), unit


def examples() -> list[tuple[str, int, list[Rule]]]:
    """Return four complete injective two-counter machines with known orbits.

    The identity has only fixed points; the ray increments the first counter
    and is not surjective; the bounce machine moves tokens between the
    counters and back, so its cycles are finite with lengths 2(c1 + c2 + 1);
    and the last machine increments in state 0 forever and has infinite
    cycles.
    """
    guards = list(product((False, True), repeat=2))
    identity = [Rule(0, 0, g, (0, 0)) for g in guards]
    ray = [Rule(0, 0, g, (1, 0)) for g in guards]
    bounce = []
    infinite = []
    for g in guards:
        bounce += [
            Rule(0, 0 if g[0] else 1, g, (-1, 1) if g[0] else (0, 0)),
            Rule(1, 1 if g[1] else 0, g, (1, -1) if g[1] else (0, 0)),
        ]
        infinite += [
            Rule(0, 0, g, (1, 0)),
            Rule(1, 1 if g[0] else 0, g, (-1, 0) if g[0] else (0, 0)),
        ]
    return [
        ("identity", 1, identity),
        ("non-surjective ray", 1, ray),
        ("unbounded finite cycles", 2, bounce),
        ("infinite cycles", 2, infinite),
    ]


def pad_with_rays(states: int, counters: int, rules: list[Rule]) -> tuple[int, list[Rule]]:
    """Pad to a power-of-two state count with states that always increment counter 1."""
    padded = least_power_of_two(states)
    rules = list(rules)
    for state in range(states, padded):
        for guard in product((False, True), repeat=counters):
            rules.append(Rule(state, state, guard, (1,) + (0,) * (counters - 1)))
    return padded, rules
