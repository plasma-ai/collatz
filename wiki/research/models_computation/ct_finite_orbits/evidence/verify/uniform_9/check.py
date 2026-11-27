"""Independent exact checks for the frozen nine-transposition argument.

Subject: assets/nine_generators.txt, frozen 2026-11-04 22:20:29 UTC.
Run from the repository root with uv run --no-sync python <this path>.
The full run takes a few seconds on an ordinary laptop. --quick reduces only
the macro grid. Integers and Fraction are exact; no search cap is a success.
This is finite diagnostic coverage, not a proof of uniform termination or of
the external FRACTRAN theorem. The report supplies the universal reasoning.
The four --fault options deliberately corrupt one mathematical clause and
must exit nonzero, including under Python -O.
"""

from __future__ import annotations

import ast
from collections.abc import Iterator
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm, prod
from pathlib import Path

from tools import Checker, evidence_parser

COUNTERS = tuple('DYZWQUVBKET')
SUBJECT = Path(__file__).with_name('assets') / 'nine_generators.txt'
NAMES = ('halve', 'scan', 'wrap', 'mask', 'restore', 'grow', 'clear', 'restart')


def require(condition: bool, message: str) -> None:
    """Reject a failed obligation even under optimized Python."""
    if not condition:
        raise ValueError(message)


def split_fields(text: str) -> list[str]:
    """Split a table cell without splitting the arguments of max."""
    fields, start, depth = [], 0, 0
    for pos, char in enumerate(text):
        depth += (char == '(') - (char == ')')
        if char == ',' and depth == 0:
            fields.append(text[start:pos].strip())
            start = pos + 1
    fields.append(text[start:].strip())
    return fields


def integer_expression(text: str, constants: dict[str, int]) -> int:
    """Read only the integer expression grammar used by the frozen table."""

    def evaluate(node: ast.AST) -> int:
        if isinstance(node, ast.Constant) and type(node.value) is int:
            return node.value
        if isinstance(node, ast.Name) and node.id in constants:
            return constants[node.id]
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return -evaluate(node.operand)
        if isinstance(node, ast.BinOp):
            a, b = evaluate(node.left), evaluate(node.right)
            if isinstance(node.op, ast.Add):
                return a + b
            if isinstance(node.op, ast.Sub):
                return a - b
            if isinstance(node.op, ast.Mult):
                return a * b
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == 'max' and not node.keywords:
                return max(evaluate(arg) for arg in node.args)
        raise ValueError(f'Unsupported expression: {text}')

    return evaluate(ast.parse(text, mode='eval').body)


@dataclass
class Row:
    """A guarded translation parsed from the frozen mathematical subject."""

    name: str
    exact: dict[str, int]
    lower: dict[str, int]
    delta: dict[str, int]

    def enabled(self, state: dict[str, int]) -> bool:
        """Evaluate the conjunction of exact and lower guards."""
        return all(state[c] == n for c, n in self.exact.items()) and all(
            state[c] >= n for c, n in self.lower.items()
        )

    def advance(self, state: dict[str, int]) -> dict[str, int]:
        """Apply the translation once."""
        return {c: state[c] + self.delta[c] for c in COUNTERS}

    def minimum(self) -> dict[str, int]:
        """Return the least tuple allowed by each coordinate constraint."""
        return {c: self.exact.get(c, self.lower.get(c, 0)) for c in COUNTERS}


def parse_rows(d: int, m: int, reserve: int, fault: str = '') -> list[Row]:
    """Instantiate the eight rows, with an optional deliberate defect."""
    rows = []
    constants = {'d': d, 'M': m, 'L': reserve}
    for line in SUBJECT.read_text().splitlines():
        cells = [cell.strip() for cell in line.split('|')]
        if len(cells) != 5 or cells[1] not in NAMES:
            continue
        name, guard, update = cells[1:4]
        exact, lower = {}, {}
        for test in split_fields(guard):
            if '>=' in test:
                counter, value = test.split('>=')
                lower[counter] = max(
                    lower.get(counter, 0), integer_expression(value, constants)
                )
            else:
                *counters, value = test.split('=')
                for counter in counters:
                    exact[counter] = integer_expression(value, constants)
        delta = dict.fromkeys(COUNTERS, 0)
        delta['T'] = 1
        for change in split_fields(update):
            counter, sign, value = change[0], change[1], change[2:]
            require(sign in '+-', f'Bad update: {change}')
            delta[counter] = (1 if sign == '+' else -1) * integer_expression(
                value, constants
            )
        if fault == 'reserve' and name == 'halve':
            delta['E'] += 1
        if fault == 'grow_sector' and name == 'grow':
            exact.pop('K')
        rows.append(Row(name, exact, lower, delta))
    require(
        tuple(row.name for row in rows) == NAMES, 'The eight frozen rows were not read'
    )
    return rows


def invariants(state: dict[str, int]) -> tuple[int, int, int]:
    """Compute the three affine invariant values independently of the rows."""
    return (
        state['B'] + state['Y'],
        state['K'] + state['Y'] - state['W'] - state['V'],
        state['U'] + state['V'],
    )


def parameter_sets(max_h: int) -> Iterator[tuple[int, tuple[int, ...], int]]:
    """Enumerate all instruction-position sets in the stated finite grid."""
    for h in range(2, max_h + 1):
        for size in range(h - 1):
            for positions in combinations(range(1, h - 1), size):
                yield h, positions, 2**h - sum(2**r for r in positions)


def check_bits(fault: str = '') -> None:
    """Check the ceiling-mask identity and its terminal bit."""
    for h, positions, m in parameter_sets(9):
        require(m >= 4 and m % 2 == 0 and 2 ** (h - 1) < m <= 2**h, 'Mask range')
        require((m - 1).bit_length() == h, 'Mask length')
        for r in range(h):
            y = m // 2**r if fault == 'floor' else (m + 2**r - 1) // 2**r
            require(
                y % 2 == (r in positions),
                f'Mask parity: H={h}, positions={positions}, r={r}',
            )
        require((m + 2**h - 1) // 2**h == 1, 'Sentinel')


def select(program: tuple[Fraction, ...], n: int) -> int | None:
    """Use direct rational integrality to select the first source fraction."""
    return next((i for i, f in enumerate(program) if (f * n).denominator == 1), None)


def check_normalization() -> None:
    """Compare original and normalized FRACTRAN prefixes on the declared grid."""
    fractions = tuple(
        Fraction(a, b) for a, b in ((1, 2), (2, 3), (3, 2), (1, 1), (5, 3), (3, 4))
    )
    for size in range(3):
        for original in product(fractions, repeat=size):
            d = lcm(*(f.denominator for f in original))
            last, multipliers, transformed = Fraction(1), [], []
            for f in original:
                c = 1
                while c * f <= last:
                    c += d
                require(gcd(c, d) == 1, 'Normalization unit')
                multipliers.append(c)
                transformed.append(c * f)
                last = c * f
            for start in range(1, 17):
                left = right = start
                factor = 1
                for _ in range(24):
                    i, j = select(original, left), select(tuple(transformed), right)
                    require(
                        i == j and right == factor * left,
                        'Selected index or value relation',
                    )
                    if i is None:
                        break
                    left = int(left * original[i])
                    right = int(right * transformed[i])
                    factor *= multipliers[i]
    require(
        select((Fraction(1, 2),), 1) is None and select((Fraction(1),), 1) == 0,
        'The non-unit normalization control did not distinguish applicability',
    )


def check_rows(fault: str = '') -> None:
    """Attack conservation, decrement guards, sector isolation, and overlap."""
    for d, m in product(range(1, 9), (4, 6, 10)):
        reserve = 4 * (m - 1).bit_length() * (m + 1) * (d + 1)
        rows = parse_rows(d, m, reserve, fault)
        require(
            len({tuple(row.delta[c] for c in COUNTERS) for row in rows}) == 8,
            'Translation vectors not distinct',
        )
        for row in rows:
            state = row.minimum()
            require(row.enabled(state), f'Empty guard: {row.name}')
            target = row.advance(state)
            require(min(target.values()) >= 0, f'Unguarded decrement: {row.name}')
            require(
                invariants(state) == invariants(target),
                f'Invariant failure: {row.name}',
            )
            expected = reserve + 1 if row.name == 'grow' else 0
            require(
                sum(row.delta.values()) == expected, f'Reserve conservation: {row.name}'
            )
            require(row.delta['T'] == 1, 'Clock increment')
            if row.name == 'grow':
                require(
                    invariants(state) == (m, m, d - 1),
                    'Growth outside the correct sector',
                )
                for c in COUNTERS:
                    if c not in row.exact:
                        perturbed = state | {c: state[c] + 1}
                        require(
                            invariants(perturbed) == (m, m, d - 1),
                            f'Growth guard leaves invariant coordinate free: {c}',
                        )
    for d, m in product(range(1, 7), (4, 6, 10)):
        rows = parse_rows(d, m, 4 * (m - 1).bit_length() * (m + 1) * (d + 1))
        for y, w, v, z, n, q, e in product(
            range(m + 1), range(3), range(d), range(3), range(3), range(3), (0, 3, 4)
        ):
            state = dict(
                zip(COUNTERS, (n, y, z, w, q, d - 1 - v, v, m - y, m - y + w + v, e, 0))
            )
            require(
                sum(row.enabled(state) for row in rows) <= 1,
                f'Correct-sector overlap: {state}',
            )
    # An inconsistent sector really can be nondeterministic.
    state = dict(zip(COUNTERS, (1, 2, 1, 0, 0, 1, 0, 5, 6, 4, 0)))
    rows = parse_rows(2, 6, 252)
    require(
        [row.name for row in rows if row.enabled(state)] == ['halve', 'scan'],
        'Malformed overlap witness lost',
    )
    require(invariants(state) == (7, 8, 1), 'Malformed witness invariants')


def check_macros(quick: bool) -> None:
    """Compare complete table macros with direct fraction selection."""
    for h, positions, m in parameter_sets(4 if quick else 6):
        for d, n in product(range(1, 7), range(1, 4 if quick else 8)):
            a, reserve = 4 * h * (m + 1), 4 * h * (m + 1) * (d + 1)
            rows = parse_rows(d, m, reserve)
            state = dict(zip(COUNTERS, (n, m, 0, 0, 0, d - 1, 0, 0, 0, a * n, 0)))
            accepted = next((r for r in positions if ((d + r) * n) % d == 0), None)
            cap = 2 * h * m + 3 * h * n + m + 2
            restarted = False
            for _ in range(cap):
                enabled = [row for row in rows if row.enabled(state)]
                require(len(enabled) <= 1, 'Intended macro nondeterminism')
                if not enabled:
                    break
                row = enabled[0]
                state = row.advance(state)
                require(
                    min(state.values()) >= 0 and invariants(state) == (m, m, d - 1),
                    'Macro left its sector',
                )
                if row.name == 'restart':
                    restarted = True
                    break
            else:
                raise ValueError('Macro cap exhausted')
            require(
                restarted == (accepted is not None),
                f'Wrong macro outcome: {(h, positions, d, n)}',
            )
            if accepted is None:
                require(
                    (state['D'], state['Y'], state['Z'], state['W']) == (n, 1, 0, 0),
                    'Halting outside the sentinel',
                )
                require(
                    d * (state['Q'] + n) + state['V'] == (d + h) * n,
                    'Wrong sentinel quotient/remainder',
                )
            else:
                q = (d + accepted) * n // d
                require(
                    state['D'] == q and q > n and state['E'] >= a * q,
                    'Wrong accepted value or reserve',
                )
                require(
                    all(state[c] == 0 for c in 'ZWQVBK')
                    and state['Y'] == m
                    and state['U'] == d - 1,
                    'Restart is not canonical',
                )


def crt(tests: list[tuple[int, int]]) -> tuple[int, int]:
    """Combine congruences on pairwise coprime prime supports."""
    residue, modulus = 0, 1
    for a, m in tests:
        residue += modulus * (((a - residue) * pow(modulus, -1, m)) % m)
        modulus *= m
    return residue, modulus


def compile_guard(
    primes: tuple[int, ...],
    bases: tuple[int, ...],
    guard: tuple[tuple[str, int], ...],
    fault: str,
) -> tuple[int, int]:
    """Compile a finite box using the specified exact-test congruence."""
    tests = []
    for p, b, (kind, t) in zip(primes, bases, guard):
        if kind == 'eq':
            modulus = b**t if fault == 'exact' else p * b**t
            tests.append((b**t % modulus, modulus))
        elif t:
            tests.append((0, b**t))
    return crt(tests)


def check_encoding(fault: str = '') -> None:
    """Probe signed residuals and CRT edges, using small prime families."""
    all_primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
    exponent = lcm(*(p - 1 for p in all_primes))
    require(
        all(pow(q, exponent, p) == 1 for p in all_primes for q in all_primes if p != q),
        'Eleven-prime cross congruences',
    )
    options = (('lo', 0), ('lo', 1), ('lo', 2), ('eq', 0), ('eq', 1), ('eq', 2))
    for primes in ((2, 3), (2, 3, 5), (3, 5, 7)):
        exponent = lcm(*(p - 1 for p in primes))
        bases = tuple(p**exponent for p in primes)
        for guard in product(options, repeat=len(primes)):
            r, modulus = compile_guard(primes, bases, guard, fault)
            delta = tuple(1 if i == 1 else -t for i, (_, t) in enumerate(guard))
            multiplier = prod(
                (Fraction(b) ** change for b, change in zip(bases, delta)),
                start=Fraction(1),
            )
            image_r, image_modulus = multiplier * r, multiplier * modulus
            require(
                image_r.denominator == image_modulus.denominator == 1,
                'Nonintegral target class',
            )
            image_r, image_modulus = int(image_r), int(image_modulus)
            require(0 <= image_r < image_modulus, 'Noncanonical target')
            for exponents in product(range(4), repeat=len(primes)):
                allowed = all(
                    c == t if kind == 'eq' else c >= t
                    for c, (kind, t) in zip(exponents, guard)
                )
                for residual in (-11, -7, -5, -3, -2, -1, 1, 2, 3, 5, 7, 11):
                    if any(residual % b == 0 for b in bases):
                        continue
                    payload = residual * prod(b**c for b, c in zip(bases, exponents))
                    selected = payload % modulus == r
                    require(
                        not selected or allowed,
                        f'Unsound exact test: {primes, guard, exponents, residual}',
                    )
                    if residual == 1:
                        require(selected == allowed, 'Residual-one incompleteness')
                    if selected:
                        target = multiplier * payload
                        expected = residual * prod(
                            b ** (c + change)
                            for b, c, change in zip(bases, exponents, delta)
                        )
                        require(
                            target.denominator == 1 and target == expected,
                            'Residual changed',
                        )
                        parameter = (payload - r) // modulus
                        require(
                            2 * image_r + 1 + 2 * image_modulus * parameter
                            == 2 * target + 1,
                            'Signed canonical parameter mismatch',
                        )
            require(
                (0 % modulus == r) == all(kind != 'eq' for kind, _ in guard),
                'Zero exact-test boundary',
            )


def check_padding() -> None:
    """Check the bridge partition on positive and negative payloads."""
    for count, payload in product(range(1, 17), range(-100, 101)):
        j = payload % count
        parameter = (payload - j) // count
        require(2 * j + 2 * count * parameter == 2 * payload, 'Bridge source')
        require(2 * j + 1 + 2 * count * parameter == 2 * payload + 1, 'Bridge target')
        require(
            sum(payload % count == r for r in range(count)) == 1, 'Bridge multiplicity'
        )


def main() -> int:
    """Run fresh finite checks, or one deliberately corrupted check leg."""
    parser = evidence_parser(__doc__)
    parser.add_argument(
        '--fault', choices=('floor', 'reserve', 'grow_sector', 'exact'), default=''
    )
    args = parser.parse_args()
    suites = {
        'binary instruction positions': lambda: check_bits(args.fault),
        'normalization and applicability': check_normalization,
        'row algebra and guard boundaries': lambda: check_rows(args.fault),
        'complete single macros': lambda: check_macros(args.quick),
        'signed residual CRT compilation': lambda: check_encoding(args.fault),
        'fixed-length bridge padding': check_padding,
    }
    faults = {
        'floor': 'binary instruction positions',
        'reserve': 'row algebra and guard boundaries',
        'grow_sector': 'row algebra and guard boundaries',
        'exact': 'signed residual CRT compilation',
    }
    checker = Checker()
    for name, run in suites.items():
        if args.fault and faults[args.fault] != name:
            continue
        try:
            run()
        except (ValueError, ArithmeticError) as exc:
            print(f'{name}: {exc}')
            checker.check(name, False)
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
