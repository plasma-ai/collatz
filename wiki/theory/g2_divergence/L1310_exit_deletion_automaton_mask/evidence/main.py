"""Exact finite checks for the natural residual-system transfer.

Run with uv run --no-sync python <this file>. Uses the repository evidence harness.
Checks the full 163-rule catalogue, two scalar removal stages, an explicit
33-dimensional monotone affine interpretation, guarded chain identities,
finite halt layers and genuine positive control cycles. No solver, random
sampling, asymptotic theorem check, or Lean replay is performed.
"""

from __future__ import annotations

import json
from collections import Counter
from collections.abc import Sequence
from itertools import pairwise, product
from typing import TypeAlias

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)

Symbol: TypeAlias = tuple[str, int | None]
LabelledWord: TypeAlias = list[Symbol]
RuleKey: TypeAlias = tuple[str, int]
Rule: TypeAlias = tuple[RuleKey, LabelledWord, LabelledWord]
Matrix: TypeAlias = dict[tuple[int, int], int]
MatrixFamily: TypeAlias = dict[Symbol, Matrix]


def require(condition: bool, message: object) -> None:
    """Record an exact check and stop immediately if it fails."""
    if not CHECKER.check(str(message), bool(condition)):
        raise RuntimeError(message)


DIGITS = {'f': (2, 0), 't': (2, 1), '0': (3, 0), '1': (3, 1), '2': (3, 2)}
A = [('f0', '0f'), ('f1', '0t'), ('f2', '1f'), ('t0', '1t'), ('t1', '2f'), ('t2', '2t')]
B = [('L0', 'Lt'), ('L1', 'Lff'), ('L2', 'Lft')]
D = [('fR', 'R'), ('fftR', '0tfR'), ('fttR', '1ftR'), ('tftR', '2ffR')]
EXIT = {('fR', 7), ('fR', 15)}
SECOND = {('fR', 14)} | {('fftR', q) for q in (1, 5, 9, 13)}


def labelled(word: str, q: int = 1) -> LabelledWord:
    """Attach incoming prefix residues to each digit and the right marker."""
    out: LabelledWord = []
    for s in word:
        if s == 'L':
            out.append((s, None))
            q = 1
        else:
            out.append((s, q))
            if s != 'R':
                a, b = DIGITS[s]
                q = (a * q + b) % 16
    return out


def catalogue() -> list[Rule]:
    """Expand the thirteen schemas into the complete labelled catalogue."""
    out: list[Rule] = []
    for left, right in A + D:
        for q in range(16):
            out.append(((left, q), labelled(left, q), labelled(right, q)))
    for left, right in B:
        out.append(((left, 1), labelled(left), labelled(right)))
    return out


def mul(a: Matrix, b: Matrix) -> Matrix:
    """Multiply sparse matrices over the nonnegative integers."""
    rows: dict[int, list[tuple[int, int]]] = {}
    for (k, j), value in b.items():
        rows.setdefault(k, []).append((j, value))
    out: Matrix = {}
    for (i, k), value in a.items():
        for j, other in rows.get(k, ()):
            out[i, j] = out.get((i, j), 0) + value * other
    return {key: value for key, value in out.items() if value}


def word_matrix(word: LabelledWord, matrices: MatrixFamily, size: int) -> Matrix:
    """Compose the homogeneous symbol matrices in written word order."""
    value = {(i, i): 1 for i in range(size)}
    for symbol in word:
        value = mul(value, matrices[symbol])
    return value


def leq(a: Matrix, b: Matrix) -> bool:
    """Compare sparse nonnegative matrices entrywise."""
    return all(value <= b.get(key, 0) for key, value in a.items())


def numeral(n: int) -> LabelledWord:
    """Return the canonical labelled binary numeral of a positive integer."""
    return labelled('L' + bin(n)[3:].translate(str.maketrans('01', 'ft')) + 'R')


def shortcut(n: int, multiplier: int = 3, offset: int = 1) -> int:
    """Apply one shortcut step of the selected odd affine map."""
    return (multiplier * n + offset) // 2 if n % 2 else n // 2


def scalar_stage(rules: Sequence[Rule], zero_residues: set[int]) -> set[RuleKey]:
    """Check weak scalar orientation and return exactly the strict rules."""
    strict = set()
    for key, left, right in rules:
        lv = sum(int(q not in zero_residues) for s, q in left if s == 'R')
        rv = sum(int(q not in zero_residues) for s, q in right if s == 'R')
        require(lv >= rv, ('scalar weak orientation', key, lv, rv))
        if lv > rv:
            strict.add(key)
    return strict


def witness_matrices() -> tuple[MatrixFamily, int]:
    """Construct the explicit monotone residual-system interpretation."""
    # Homogeneous size 34: source 0; 16 pairs (value,constant); sink 33.
    size, sink = 34, 33
    matrices: MatrixFamily = {}
    for s, (a, b) in DIGITS.items():
        for q in range(16):
            r = (a * q + b) % 16
            pv, pc, rv, rc = 1 + 2 * q, 2 + 2 * q, 1 + 2 * r, 2 + 2 * r
            matrix = {(0, 0): 1, (sink, sink): 1, (pv, rv): a, (pc, rc): 1}
            if b:
                matrix[pc, rv] = b
            matrices[s, q] = matrix
    matrices['L', None] = {(0, 0): 1, (sink, sink): 1, (0, 3): 1, (0, 4): 1}
    for q in range(16):
        matrix = {(0, 0): 1, (sink, sink): 1, (0, sink): 1}
        if q % 8 == 7:
            matrix[1 + 2 * q, sink] = 1
        matrices['R', q] = matrix
    return matrices, size


def check_matrix_system(rules: Sequence[Rule]) -> dict[str, int]:
    """Check every rule product and the explicit relevant expanding loop."""
    matrices, size = witness_matrices()
    sink = size - 1
    for symbol, matrix in matrices.items():
        require(matrix.get((0, 0)) == 1, ('monotonicity', symbol))
        require(
            {key: value for key, value in matrix.items() if key[0] == sink}
            == {(sink, sink): 1},
            ('homogeneous last row', symbol),
        )
    failures, equal = set(), 0
    for key, left, right in rules:
        lm = word_matrix(left, matrices, size)
        rm = word_matrix(right, matrices, size)
        if not leq(rm, lm):
            failures.add(key)
        elif key not in EXIT:
            require(lm == rm, ('residual equality', key))
            equal += 1
    require(failures == EXIT, ('exact failed rules', failures))
    for n in range(1, 2049):
        value = word_matrix(numeral(n), matrices, size).get((0, sink), 0)
        require(value == 1 + n * int(n % 8 == 7), ('canonical value', n, value))
    # Explicit relevant loop in the prefix/mod-3 lift: prefix 15, residue 2,
    # numeric coordinate of block 15. It is reached by 47 and exits at R_15.
    require(matrices['t', 15].get((31, 31)) == 2, 'diagonal loop weight')
    require((2 * 15 + 1) % 16 == 15 and (2 * 2 + 1) % 3 == 2, 'loop label state')
    for k in range(20):
        n = 48 * 2**k - 1
        value = word_matrix(numeral(n), matrices, size).get((0, sink), 0)
        require(
            n % 16 == 15 and n % 3 == 2 and value == 48 * 2**k,
            ('unmasked exponential family', k, value),
        )
    for n in range(9, 32769):
        if n % 8 == 7:
            continue
        y = shortcut(n)
        w_n, w_y = int(n % 8 != 7), int(y % 8 != 7)
        require(w_y <= w_n, ('masked guarded comparison', n))
        if ('fR', (n // 2) % 16) not in EXIT or n % 2:
            v_n = 1 + n * int(n % 8 == 7)
            v_y = 1 + y * int(y % 8 == 7)
            require(v_y <= v_n, ('residual scalar comparison', n))
    return {
        'affine_dimension': size - 1,
        'residual_equalities': equal,
        'canonical_values_checked': 2048,
        'raw_diagonal_loop_weight': 2,
    }


def halt_layer(n: int, k: int) -> bool:
    """Test whether the first k steps reach the original halt residue."""
    for _ in range(k + 1):
        if n % 8 == 7:
            return True
        n = shortcut(n)
    return False


def parity_affine(bits: str) -> tuple[int, int, int, int]:
    """Return the exact affine numerator and realizing parity residue."""
    a, c, denominator = 1, 0, 1
    for b in bits:
        if b == '1':
            a, c = 3 * a, 3 * c + denominator
        denominator *= 2
    residue = (-c * pow(a, -1, denominator)) % denominator
    end_constant = (a * residue + c) // denominator
    return a, denominator, residue, end_constant


def matched_segment(blocks: Sequence[str], prefix: Sequence[str]) -> list[int]:
    """Realize a positive parity segment with the prescribed endpoint prefix."""
    bits = ''.join(blocks)
    a, denominator, residue, end_constant = parity_affine(bits)
    _, prefix_modulus, prefix_residue, _ = parity_affine(''.join(prefix))
    residue_t = (
        (prefix_residue - end_constant) * pow(a, -1, prefix_modulus)
    ) % prefix_modulus
    t = denominator + (residue_t - denominator) % prefix_modulus
    n = residue + denominator * t
    points = [n]
    for b in bits:
        require(n % 2 == int(b), 'Terras parity realization')
        n = shortcut(n)
        points.append(n)
    require(
        n == end_constant + a * t and n % prefix_modulus == prefix_residue,
        'matched endpoints',
    )
    return points


def check_layers_and_families() -> dict[str, object]:
    """Check halt layers, all block-pair windows and finite matched segments."""
    for k in range(7):
        modulus = 2 ** (k + 3)
        for n in range(1, modulus + 1):
            require(
                halt_layer(n, k) == halt_layer(n + modulus, k),
                ('halt-layer period', k, n),
            )
            if n % 8 != 7 and halt_layer(n, k):
                require(halt_layer(shortcut(n), k), ('forward closure', k, n))
    U, W = '10110110', '10110110110'
    # Every seven-bit parity window meets at most two of these blocks.
    # This finite enumeration is exhaustive for all interior family inputs,
    # and also the final inputs when endpoint matching supplies seven bits.
    window_labels = set()
    windows = 0
    for first, following in product((U, W), repeat=2):
        joined = first + following
        for offset in range(len(first)):
            bits = joined[offset : offset + 7]
            _, _, residue, _ = parity_affine(bits)
            require(residue % 8 != 7, 'guard for every block-pair window')
            if residue % 2 == 0:
                key = ('fR', (residue // 2) % 16)
            else:
                key = (
                    {1: 'fftR', 3: 'fttR', 5: 'tftR'}[residue % 8],
                    (residue // 8) % 16,
                )
            window_labels.add(key)
            windows += 1
    prefix = [U, W]
    uses = Counter()
    steps = 0
    for length in range(1, 6):
        for tail in product((U, W), repeat=length):
            points = matched_segment(prefix + list(tail), prefix)
            for n in points:
                require(n >= 9 and not halt_layer(n, 12), 'family outside H_12')
            for n in points[:-1]:
                if n % 2 == 0:
                    key = ('fR', (n // 2) % 16)
                else:
                    key = ({1: 'fftR', 3: 'fttR', 5: 'tftR'}[n % 8], (n // 8) % 16)
                require(key not in EXIT | SECOND, ('family rule retained', key))
                uses[key] += 1
                steps += 1
    expected = {
        ('fR', 9),
        ('fR', 11),
        ('fftR', 4),
        ('fftR', 7),
        ('fftR', 15),
        ('fttR', 13),
        ('fttR', 15),
    }
    require(window_labels == expected, ('exhaustive block-pair labels', window_labels))
    require(set(uses) == expected, ('recurrent labels', set(uses)))
    return {
        'exhaustive_block_pair_windows': windows,
        'matched_segments': 62,
        'steps': steps,
        'dynamic_counts': {str(k): v for k, v in sorted(uses.items())},
    }


def check_guarded_chains() -> dict[str, int]:
    """Check the elementary backward and shrinking chain identities."""
    table = {1: 2, 2: 3, 4: 2, 5: 3, 7: 4, 8: 5}
    count = 0
    for y in range(9, 8193):
        if y % 3 == 0:
            continue
        j = table[y % 9]
        n = (2**j * y - 1) // 3
        require(
            3 * n + 1 == 2**j * y and n % 3 != 0 and n >= y, ('backward arithmetic', y)
        )
        x = n
        for _ in range(j):
            require(x >= y and x % 8 != 7 and x % 3 != 0, 'backward guard')
            x = shortcut(x)
        require(x == y, 'backward endpoint')
        count += 1
    shrinking = 0
    for j in range(1, 19):
        for z in range(3, 97, 3):
            n, endpoint = 8**j * z - 5, 9**j * z - 5
            x = n
            for _ in range(3 * j):
                require(x >= n and x % 8 != 7 and x % 3 != 0, 'shrinking guard')
                x = shortcut(x)
            require(x == endpoint, 'shrinking endpoint')
            e = (x & -x).bit_length() - 1
            y = x // 2**e
            for _ in range(e):
                require(x % 2 == 0, 'final halving')
                x //= 2
            require(x == y, 'shrinking final value')
            if j % 6 == 0:
                require(
                    (n.bit_length() - 1) + j // 6 <= (y.bit_length() - 1) + e + 1,
                    'integer length gain',
                )
            shrinking += 1
    return {
        'backward_steps_checked': count,
        'max_exponent': max(table.values()),
        'shrinking_chains': shrinking,
    }


def unlabelled_value(word: str, base: int = 3) -> int:
    """Evaluate a mixed-base control word from its left boundary."""
    n = 1
    for s in word:
        if s in 'LR':
            continue
        n = 2 * n + int(s == 't') if s in 'ft' else base * n + int(s)
    return n


def check_controls() -> dict[str, object]:
    """Check the positive control cycles and their boundary conventions."""
    minus = [5, 7, 10]
    five = [17, 43, 108, 54, 27, 68, 34]
    for cycle, a, c, halt in [(minus, 3, -1, 1), (five, 5, 1, 7)]:
        for n, expected in zip(cycle, cycle[1:] + cycle[:1]):
            require(
                shortcut(n, a, c) == expected and n % 8 != halt,
                ('sign-correct control cycle', n),
            )
    words = ['LftR', 'Lf1R', 'L0tR', 'LttR', 'Lt1R', 'L2fR', 'LftfR', 'LftR']
    require(
        [unlabelled_value(w) for w in words] == [5, 7, 7, 7, 10, 10, 10, 5],
        '3x-1 rewrite cycle values',
    )
    control_rules = A + B + [('fR', 'R'), ('tR', '1R')]
    for left, right in pairwise(words):
        matches = []
        for lhs, rhs in control_rules:
            for pos in range(len(left)):
                if (
                    left[pos : pos + len(lhs)] == lhs
                    and left[:pos] + rhs + left[pos + len(lhs) :] == right
                ):
                    q = unlabelled_value(left[:pos]) % 16
                    if lhs == 'tR':
                        require(q % 4 != 0, 'minus guard on odd label')
                    matches.append((lhs, q))
        require(len(matches) == 1, ('control rewrite step', left, right))
    for n in five:
        require(len(bin(n)[3:]) >= 3, '5x+1 small-numeral boundary')
        if n % 2:
            q, r = divmod(n, 8)
            d, b = divmod((5 * r + 1) // 2, 4)
            require(4 * (5 * q + d) + b == shortcut(n, 5, 1), '5x+1 triple suffix')
    return {'minus_cycle': minus, 'five_cycle': five, 'minus_rewrite_steps': 7}


def main() -> int:
    """Run the exact evidence and report its finite scope."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    rules = catalogue()
    require(len(rules) == 163, 'catalogue size')
    first = scalar_stage(rules, {7, 15})
    require(first == EXIT, ('first stage', first))
    residual = [r for r in rules if r[0] not in first]
    second = scalar_stage(residual, {7, 14, 15})
    require(second == SECOND, ('second stage', second))
    report: dict[str, object] = {
        'rules': len(rules),
        'after_first': len(residual),
        'after_second': len(residual) - len(second),
        'first_strict': sorted(first),
        'second_strict': sorted(second),
    }
    report['matrix_witness'] = check_matrix_system(rules)
    report['layers_and_families'] = check_layers_and_families()
    report['guarded_chains'] = check_guarded_chains()
    report['controls'] = check_controls()
    print(json.dumps(report, indent=2))
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
