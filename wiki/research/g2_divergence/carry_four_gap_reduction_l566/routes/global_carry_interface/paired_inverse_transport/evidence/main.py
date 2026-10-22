"""Exact controls for paired inverse transport and its scoped failures.

Full and quick modes have identical finite coverage and write no files.
The universal separator theorem has a separate mathematical proof.
No divergent orbit, infinite forcing theorem, or independent review is
claimed. Uses only stdlib and the repository's Checker.
"""

from __future__ import annotations

from collections import deque
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def step(n: int) -> int:
    """Positive shortcut map."""
    return (3 * n + 1) // 2 if n % 2 else n // 2


def valuation(n: int) -> int:
    """Exact two-adic valuation of a positive integer."""
    if n <= 0:
        raise ValueError('valuation needs a positive integer')
    return (n & -n).bit_length() - 1


def segment(n: int, length: int) -> list[int]:
    """Literal positive trajectory, including both endpoints."""
    out = [n]
    for _ in range(length):
        out.append(step(out[-1]))
    return out


def odd_step(n: int) -> tuple[int, int]:
    """Actual accelerated odd step and its exponent."""
    if n <= 0 or n % 2 != 1:
        raise ValueError('odd_step needs a positive odd integer')
    a = valuation(3 * n + 1)
    return (3 * n + 1) >> a, a


def inverse(y: int, ell: int) -> int:
    """Legal positive inverse, checked against the actual forward map."""
    if ell < 1 or y <= 0 or y % 2 != 1:
        raise ValueError('bad inverse input')
    z, residue = divmod((1 << ell) * y - 1, 3)
    if residue or z <= 0 or z % 2 != 1 or odd_step(z) != (y, ell):
        raise ValueError('nonlegal inverse')
    return z


def backward(y: int, word: tuple[int, ...]) -> list[int]:
    """Literal inverse execution with all guards retained."""
    values = [y]
    for ell in word:
        values.append(inverse(values[-1], ell))
    return values


def check_transport(checks: Checker) -> None:
    """Negative intermediate gain, signed offset, and exact remainders."""
    y, h, c = 59, 1, Fraction(1)
    seen = []
    for x_before, a, ell in ((79, 1, 3), (421, 4, 2)):
        x_after, actual_a = odd_step(x_before)
        if actual_a != a or Fraction(x_after - c) / Fraction(2) ** h != y:
            raise ValueError('incorrect paired input state')
        h = h + a - ell
        c = (Fraction(2) ** a * c + Fraction(2) ** h - 1) / 3
        y = inverse(y, ell)
        seen.append((y, h, c))
        if Fraction(x_before - c) / Fraction(2) ** h != y:
            raise ValueError('incorrect paired output state')
    checks.check('separator crossing keeps the necessary negative intermediate h',
                 seen == [(157, -1, Fraction(1, 2)), (209, 1, Fraction(3))])
    checks.check('literal paths and the insufficient exponent-two separator',
                 segment(421, 10)[-1] == segment(209, 9)[-1] == 101
                 and segment(105, 8)[-1] == 101 and 209 > 105
                 and segment(61, 8)[-1] == segment(7, 5)[-1] == 20)
    checks.check('a legal first inverse can be a dead three-multiple',
                 inverse(179, 3) == 477 and 477 % 3 == 0
                 and inverse(179, 5) == 1909 and 1909 % 3 != 0)

    correct = True
    for t in range(32):
        target = 11 + 54 * t
        large = backward(target, (1, 4, 2))
        small = backward(target, (3, 1, 2))
        correct &= large == [target, 7 + 36*t, 37 + 192*t, 49 + 256*t]
        correct &= small == [target, 29 + 144*t, 19 + 96*t, 25 + 128*t]
        correct &= small[-1] == (large[-1] + 1) // 2 < large[-1]
        y = target
        greedy = []
        for j in range(3):
            ell = 1 if y % 3 == 2 else 2
            z = inverse(y, ell)
            if j < 2 and z % 3 == 0:
                ell += 2
                z = inverse(y, ell)
            greedy.append(ell)
            y = z
        correct &= greedy == [1, 4, 2] and y == large[-1]
    checks.check('32 literal controls of the greedy failure and signed offset', correct)

    height = remainder = True
    cases = 0
    for y in (1, 3, 11, 59):
        for r in range(1, 5):
            for word in product(range(1, 5), repeat=r):
                actual = Fraction(y)
                gain = Fraction(1)
                debt = Fraction(0)
                for ell in word:
                    actual = ((1 << ell) * actual - 1) / 3
                    gain *= Fraction(1 << ell, 3)
                    debt = ((1 << ell) * debt + 1) / 3
                h = sum(ell - 1 for ell in word)
                lower = 2**h * (Fraction(2, 3)**r * (y + 1)
                                - Fraction(2, 3)) - Fraction(1, 3)
                height &= actual >= lower
                remainder &= actual == gain*y - debt and debt > 0
                cases += 1
    checks.check('1360 rational inverse words check the uniform height lower bound',
                 cases == 1360 and height)
    checks.check('every tested affine word retains its positive subtractive remainder',
                 remainder)


def ancestors_below(y: int, r: int, n: int) -> tuple[dict[int, tuple[int, ...]], int]:
    """All odd r-step ancestors below n, with no exponent cutoff.

    Only the proved lower bound I_1^t(z)=(2/3)^t(z+1)-1 prunes.
    In particular an intermediate value above the paired original point
    is not pruned. Increasing ell eventually exceeds this final-height
    bound, so the enumeration has a justified finite end at each vertex.
    """
    p2 = [1 << j for j in range(r + 1)]
    p3 = [3**j for j in range(r + 1)]
    found: dict[int, tuple[int, ...]] = {}
    nodes = 0

    def visit(z: int, left: int, word: tuple[int, ...]) -> None:
        nonlocal nodes
        nodes += 1
        if p2[left] * (z + 1) >= p3[left] * (n + 1):
            return
        if left == 0:
            found[z] = word
            return
        if z % 3 == 0:
            return
        ell = 1 if z % 3 == 2 else 2
        while True:
            candidate = ((1 << ell) * z - 1) // 3
            if p2[left - 1] * (candidate + 1) >= p3[left - 1] * (n + 1):
                break
            visit(candidate, left - 1, (*word, ell))
            ell += 2

    visit(y, r, ())
    return found, nodes


def check_complete_search(checks: Checker) -> None:
    """Independent forward enumeration validates the pruning and all outputs."""
    correct = True
    cases = 0
    for y in range(1, 64, 2):
        for r in range(7):
            found, _ = ancestors_below(y, r, 65)
            literal = {}
            for m in range(1, 65, 2):
                x = m
                word = []
                for _ in range(r):
                    x, a = odd_step(x)
                    word.append(a)
                if x == y:
                    literal[m] = tuple(reversed(word))
            correct &= found == literal
            cases += 1
    checks.check('224 full inverse outputs equal independent smaller-origin simulation',
                 cases == 224 and correct)


def complete_small_orbit(n: int) -> list[int]:
    """Prove the particular finite start reaches the {1,2} cycle."""
    values = [n]
    seen = {n}
    while values[-1] != 1:
        nxt = step(values[-1])
        if nxt in seen or len(values) >= 1000:
            raise ValueError('small-origin termination or coverage failed')
        seen.add(nxt)
        values.append(nxt)
    values.append(2)
    if step(1) != 2 or step(2) != 1:
        raise ValueError('wrong terminal cycle')
    return values


def check_terminal_census(checks: Checker) -> None:
    """All clocks, since every smaller trajectory reaches its checked cycle."""
    targets = (159, 239, 359, 539, 809)
    hits: dict[int, list[tuple[int, int, int]]] = {x: [] for x in (*targets, 319, 911)}
    for m in range(1, 111):
        odd_count = 0
        seen_targets = set()
        for time, x in enumerate(complete_small_orbit(m)):
            if x in hits and x not in seen_targets:
                hits[x].append((odd_count, m, time))
                seen_targets.add(x)
            odd_count += x % 2
    checks.check('all 110 smaller positive starts miss all five half-neighbor terminals',
                 all(not hits[x] for x in targets))
    checks.check('complete endpoint count minima retain the seven-step excess',
                 min(hits[319]) == (13, 103, 19)
                 and min(hits[911]) == (19, 103, 27))
    original = segment(111, 16)
    checks.check('111 is a surviving finite prefix with the stated deep run',
                 min(original) == 111 and original[8] == 319
                 and original[-1] == 911
                 and sum(x % 2 for x in original[:8]) == 6
                 and sum(x % 2 for x in original[:-1]) == 12
                 and valuation(319 + 1) == 6)
    word = (2, 1, 2, 1, 1, 3, 2, 1, 1, 1, 2, 1, 1)
    checks.check('the direct-endpoint replacement is a guarded literal path',
                 backward(319, word)[-1] == 103 and sum(word) == 19
                 and segment(103, 19)[-1] == 319)
    checks.check('one extra odd step per original even step is insufficient',
                 13 > 6 + (8 - 6) and 19 > 12 + (16 - 12)
                 and min(row[0] for row in hits[319]) == 13
                 and min(row[0] for row in hits[911]) == 19)


def negative_odd_step(b: int) -> tuple[int, int]:
    """Accelerated 3b-1, only on the named finite positive controls."""
    a = valuation(3 * b - 1)
    return (3 * b - 1) >> a, a


def check_shadows(checks: Checker) -> None:
    """Check the finite exceptional table and a bounded whole shadow tree."""
    table = {}
    for b in (5, 9, 17):
        row = [b]
        for _ in range(4):
            row.append(negative_odd_step(row[-1])[0])
        table[b] = row
    checks.check('exceptional negative-shadow proof uses the exact four-step controls',
                 negative_odd_step(3) == (1, 3)
                 and table == {5: [5, 7, 5, 7, 5],
                               9: [9, 13, 19, 7, 5],
                               17: [17, 25, 37, 55, 41]}
                 and Fraction(4, 3)**5 > 4)
    cap = 16
    todo = deque([(1, 0)])
    seen = {(1, 0)}
    correct = True
    while todo:
        b, h = todo.popleft()
        correct &= b % 2 == 1 and 1 <= b <= 2**h
        if h >= 2:
            correct &= b != 2**(h - 2) + 1
        if b % 3 == 0:
            continue
        ell = 1 if b % 3 == 1 else 2
        while h + ell - 1 <= cap:
            c = ((1 << ell) * b + 1) // 3
            state = c, h + ell - 1
            if state not in seen:
                seen.add(state)
                todo.append(state)
            ell += 2
    checks.check('complete excess-at-most-16 shadow tree has no exceptional state',
                 correct and {(1, 0), (3, 2), (11, 4), (15, 5)} <= seen)
    checks.check('the final rational constants have the required strict direction',
                 Fraction(81, 16) > Fraction(576, 121))


def separator_family(d: int, depth: int, offset: int) -> tuple[int, int, int, int]:
    """CRT family, with an initial three-multiple and two terminal zeros."""
    modulus = 1 << (depth + 3)
    qmod = pow(3, depth, 4)
    u0 = (((1 << (depth + 1)) * qmod - 1)
          * pow(3**d, -1, modulus)) % modulus
    u = next(u0 + modulus*j for j in range(3)
             if (u0 + modulus*j) % 3 == pow(2, -d, 3))
    u += 3 * modulus * offset
    n = (1 << d) * u - 1
    z = (3**d * u - 1) // 2
    q = (z + 1) // (1 << depth)
    return n, z, u, q


def check_separator_families(checks: Checker) -> None:
    """All permitted inverse exponents on 84 actual finite family members."""
    correct = True
    members = trees = nodes = 0
    for allowance in range(6):
        d = 2 * allowance + 4
        for depth in (2, 4, 8):
            cuts = sorted({0, min(1, depth - 2), depth - 2})
            for offset in (0, 1):
                n, z, u, q = separator_family(d, depth, offset)
                original = segment(n, d + 1 + depth + 2)
                correct &= n % 3 == 0 and u % 2 == q % 2 == 1
                correct &= valuation(n + 1) == d and valuation(z + 1) == depth
                correct &= original[d + 1] == z and min(original) == n
                correct &= tuple(x % 2 for x in original[:-1]) == (
                    (1,) * d + (0,) + (1,) * depth + (0, 0))
                for cut in cuts:
                    x = original[d + 1 + cut]
                    y = (x - 1) // 2
                    count = d + cut
                    correct &= y % 2 == 1 and valuation(x + 1) >= 2
                    # Check the actual local merger without an ancestor search.
                    correct &= segment(y, depth - cut + 1)[-1] == original[-1]
                    for r in range(count + allowance + 1):
                        found, cost = ancestors_below(y, r, n)
                        correct &= not found
                        trees += 1
                        nodes += cost
                    members += 1
    checks.check('84 deep finite controls retain all actual word and floor hypotheses',
                 members == 84 and correct)
    checks.check('all bounded-count inverse trees finish without any smaller origin',
                 trees == 1170 and correct)
    print(f'Finite separator coverage: {members} cuts, {trees} trees, {nodes} nodes.')


def main() -> int:
    """Run the complete deterministic finite coverage."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    check_transport(checks)
    check_complete_search(checks)
    check_terminal_census(checks)
    check_shadows(checks)
    check_separator_families(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
