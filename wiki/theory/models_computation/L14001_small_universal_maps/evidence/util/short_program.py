"""Rebuild the 16-guard example and check its instruction addresses.

The register input for program e and argument x is 17**C_e * 5**(3**x).
The finite checks concern the compiler and the stored integer, not
universality of the underlying guarded interpreter.
"""

from __future__ import annotations

from collections.abc import Callable, Iterator
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path
from typing import NamedTuple

HEX = Path(__file__).resolve().parents[1] / 'assets' / 'program.hex'

# Schroeder, section 4.2, p. 10, with the primes 2, 3, 5, 7, 11, 13, 17
# replaced respectively by 11, 7, 19, 13, 3, 5, 17.
# https://michaelschroeder.ai/research/OLOA144/oloa144_manuscript.pdf#page=10
# Each row is (label, prime, numerator, multiplier, yes, no).
GUARDS = (
    (1, 11, 1, 1, 3, 10),
    (3, 11, 1, 1, 5, 12),
    (5, 11, 7, 15, 1, 20),
    (10, 3, 1, 7, 20, 20),
    (12, 5, 1, 7, 20, 20),
    (20, 7, 7, 1, 21, 0),
    (21, 13, 1, 1, 21, 23),
    (23, 17, 19, 11, 23, 27),
    (27, 13, 11, 1, 27, 29),
    (29, 11, 13, 13, 31, 31),
    (31, 19, 17, 17, 33, 33),
    (33, 19, 19, 1, 34, 35),
    (34, 11, 13, 1, 31, 27),
    (35, 11, 11, 1, 36, 23),
    (36, 7, 1, 1, 37, 37),
    (37, 7, 7, 1, 23, 1),
)
TESTED = 3 * 5 * 7 * 11 * 13 * 17 * 19
M = 864_913
DELTA = 60
START = 90
STOP = 450


def correction(x: int, y: int, dest: int) -> Fraction:
    """After doubling the register, realize x/y up to an untested factor."""
    if dest == 0:
        return Fraction(3)  # make the final register divisible by 3
    if x == y:
        return Fraction(1)  # the first pass already multiplied by 2
    c = 1
    while c * x < 4 * y or gcd(c, TESTED) != 1:
        c += 1
    return Fraction(c * x, 2 * y)


class Letter(NamedTuple):
    """One instruction and its successor names."""

    request: str
    parity: int  # first counter modulo 2 at entry
    yes: int  # next name on success
    no: int  # next name on failure, or 0 if success is forced


def compile_program() -> tuple[list[Letter], dict[int, int]]:
    """Emit the exact names, starting at 1. Resolve guard labels at the end."""
    code: list[tuple[str, int, int | str, int | str]] = [('', 0, 0, 0)]
    entry = {}

    def word(
        letters: str, parity: int, dest: int | str, failure: int | str = 0
    ) -> None:
        # Only the first letter can be a genuine test.
        for h, op in enumerate(letters):
            target = dest if h + 1 == len(letters) else len(code) + 1
            code.append((op, parity ^ (h % 2), target, failure if h == 0 else 0))

    def emit_pass(d: int, k: int, period: int, exits: list[str]) -> None:
        # A group is A^(d-1)(BA)^k A. Skip 21 unpaired As in total,
        # jumping into a shared group at offset h after r whole groups.
        r, h = divmod(21, d)
        if d % 2 or not 0 < h < d or k < 0:
            raise ValueError('invalid group or entry offset')
        prefix = 'A' + 'BA' * (19 + r * k)
        group = 'A' * (d - 1) + 'BA' * k + 'A'
        base = len(code) + len(prefix)
        drains = base + period * len(group)
        word(prefix, 0, base + (r % period) * len(group) + h)
        for j in range(period):
            success = base + ((j + 1) % period) * len(group)
            failure = drains + (0 if j == 0 else 2)
            word(group, 0, success, failure)
        for dest in exits:
            word('BB', 1, len(code), dest)

    for q, p, u, w, yes, no in GUARDS:
        entry[str(q)] = len(code)
        arms = ((correction(u, p, yes), str(yes)), (correction(w, 1, no), str(no)))
        exits = [
            dest if ratio == 1 else f'{q}.{r}' for r, (ratio, dest) in enumerate(arms)
        ]
        emit_pass(2 * gcd(15, p), 0, p, exits)
        for r, (ratio, dest) in enumerate(arms):
            if ratio != 1:
                entry[f'{q}.{r}'] = len(code)
                s, t = ratio.denominator, ratio.numerator
                emit_pass(2 * s, 2 * t - 4 * s, 1, [dest])

    entry['0'] = len(code)
    word('A' * 9 + 'B' * 17, 0, len(code) + 26)
    code.append(Letter('H', 0, 0, 0))

    def resolve(label: int | str) -> int:
        return entry[label] if isinstance(label, str) else label

    program = [
        Letter(op, bit, resolve(pos), resolve(neg)) for op, bit, pos, neg in code
    ]
    return program, {int(q): s for q, s in entry.items() if q.isdigit()}


PROGRAM, ENTRY = compile_program()
m = len(PROGRAM) - 1


def primes_below(limit: int) -> bytearray:
    """Sieve the possible odd parts of address moduli."""
    prime = bytearray([1]) * limit
    prime[:2] = bytes(2)
    for p in range(2, isqrt(limit - 1) + 1):
        if prime[p]:
            prime[p * p :: p] = bytes((limit - 1 - p * p) // p + 1)
    return prime


def allocate_addresses() -> tuple[list[int], dict[int, int]]:
    """Return j for each name and the name copied to each used address."""
    prime = primes_below(2 * M)
    even = [i for i in range(90, M - 13, 30) if prime[M + i]]
    odd = [i for i in range(105, M - 13, 60) if prime[(M + i) // 2]]
    pairs = iter(i for i in even if i + DELTA < M - 13 and prime[M + i + DELTA])
    placed = {START: 1, STOP: m}
    jumps = [0] * (m + 1)
    jumps[m - 1] = STOP - DELTA  # the last B goes to the stop

    # First place both successors of each genuine test.
    for s in range(1, m):
        op, _, yes, no = PROGRAM[s]
        if no:
            j = next(i for i in pairs if i not in placed and i + DELTA not in placed)
            jumps[s] = j
            placed[j], placed[j + DELTA] = (yes, no) if op == 'A' else (no, yes)

    # All other nonterminal requests are forced positive.
    pool = iter(even), iter(odd)
    for s in range(1, m - 1):
        op, parity, yes, no = PROGRAM[s]
        if not no:
            stream = pool[parity ^ (op == 'B')]
            i = next(i for i in stream if i not in placed)
            placed[i] = yes
            jumps[s] = i if op == 'A' else i - DELTA

    return jumps, placed


JUMP, PLACED = allocate_addresses()


def congruences() -> Iterator[tuple[int, int]]:
    """Use the odd prime part of each modulus. The first condition fixes parity."""
    yield 25_558, 28_830
    for i, s in PLACED.items():
        yield JUMP[s], (M + i) // (2 if i % 2 else 1)


def crt(equations: list[tuple[int, int]]) -> tuple[int, int]:
    """Combine coprime congruences in a balanced tree."""
    if len(equations) == 1:
        return equations[0]
    split = len(equations) // 2
    a, p = crt(equations[:split])
    b, q = crt(equations[split:])
    return a + p * ((b - a) * pow(p, -1, q) % q), p * q


C, PERIOD = crt(list(congruences()))


def _link(s: int) -> bool:
    op, parity, yes, no = PROGRAM[s]
    j = JUMP[s]
    return (
        0 < j < M - 13
        and j % 15 == 0
        and (parity + j) % 2 == (op == 'B')
        and PROGRAM[yes].parity == 1 - parity
        and PLACED.get(j + DELTA * (op == 'B')) == yes
        and (
            not no
            or (
                parity == (op == 'B')
                and PROGRAM[no].parity == 1 - parity
                and PLACED.get(j + DELTA * (op == 'A')) == no
            )
        )
    )


def _guard(row: tuple[int, ...], n: int) -> bool:
    q, p, u, w, yes, no = row
    x, y, dest = (u, p, yes) if n % p == 0 else (w, 1, no)
    expected = 2 * n * correction(x, y, dest)
    if expected.denominator != 1 or expected < 2 * n:
        return False
    # Each A raises the sum by one. Restoring b to two requires two
    # Bs per A, so there must be exactly 90*(expected-n) steps.
    s, a, b = ENTRY[q], 30 * n - 20, 2
    for step in range(90 * (int(expected) - n)):
        if step and s in ENTRY.values():
            return False
        op, parity, success, failure = PROGRAM[s]
        if parity != a % 2 or min(a, b) < 0:
            return False
        if not a or not b:
            if not failure or (op == 'A') != (a == 0) or (a + b) % 30 != 11:
                return False
            s = failure
            op = 'B' if op == 'A' else 'A'
        else:
            s = success
        a, b = (a - 1, b + 2) if op == 'A' else (a + 1, b - 1)
    if s != ENTRY[dest] or (a, b) != (30 * expected - 20, 2):
        return False
    if dest:
        factor = expected * y / (x * n)
        return factor.denominator == 1 and gcd(factor.numerator, TESTED) == 1
    for op in 'A' * 9 + 'B' * 17:
        request, parity, s, failure = PROGRAM[s]
        if request != op or parity != a % 2 or failure or min(a, b) <= 0:
            return False
        a, b = (a - 1, b + 2) if op == 'A' else (a + 1, b - 1)
    return expected == 6 * n and s == m and (a, b) == (180 * n - 12, 3)


def check_program(check: Callable[[str, bool], bool]) -> None:
    """Check the explicit 3,722 instructions, guard samples and all CRT residues."""
    check(
        '18 six controls, instruction counts, entry and stop',
        len(GUARDS) == 16
        and m == 3722
        and len(PLACED) == 3968
        and max(PLACED) == 392_940
        and sum(bool(s.no) for s in PROGRAM[1:]) == 246
        and PLACED[START] == ENTRY[1] == 1
        and PROGRAM[1].parity == 0
        and PLACED[STOP] == m
        and PROGRAM[m] == Letter('H', 0, 0, 0)
        and PROGRAM[m - 1] == Letter('B', 1, m, 0)
        and JUMP[m] == 0
        and set(PLACED.values()) == set(range(1, m + 1)),
    )
    check(
        '18 six controls, every successor and request parity',
        all(_link(s) for s in range(1, m)),
    )
    check(
        '18 six controls, guards on each input residue and the terminal word',
        all(_guard(row, n) for row in GUARDS for n in range(1, row[1] + 2)),
    )
    check(
        '18 six controls, exact program integer and all 3,968 remainders',
        C.bit_length() == 78_875
        and C % 28_830 == 25_558
        and 0 < C < PERIOD
        and int(''.join(HEX.read_text().split()), 16) == C
        and all(
            i % 15 == 0 and DELTA < i < M - 13 and C % (M + i) == JUMP[s]
            for i, s in PLACED.items()
        ),
    )
    modulus = 31**3
    check(
        '18 six controls, transfer parameters and failure and stop residues',
        M % 28_830 == 13
        and M % 8 == 1
        and DELTA == 60
        and pow(81, C, modulus) * pow(5, M + DELTA, modulus) * 11 % modulus == 19_897
        and pow(81, C, 96) * pow(5, M + DELTA, 96) * 11 % 96 == 39
        and 3 * 19_897 % modulus == 3 * 31 + 16
        and pow(16, 15, 341) == pow(5, 15, 341) == 1
        and 16**13 * 31**11 % 341 == 124
        and 16**13 * 11**11 % 341 == 220
        and (M + STOP) % 18 == 13
        and pow(11, -12, 54) * 31**3 * 5**13 % 54 == 5,
    )
