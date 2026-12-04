"""Exact evidence for overlapping source means and their stated controls.

Run from the repository root with:
uv run --no-sync python
wiki/research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/overlapping_means/evidence/main.py

Checks the explicit cyclic witnesses, polynomial peak identities, forced
unit residues, boundary automaton, and all three-phase entrances of the
offset-295 counterexample. Also checks all primitive source words of lengths
3..16 avoiding cyclic 00 and 111, with positive excess and 2K>N. These are
finite checks, not an unbounded occurrence theorem. Integers and Fraction
only; no external inputs. Default and --quick coincide. Runtime <10 seconds.
The written proofs establish the unbounded conditional statements. Every
obligation remains active under python -O.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations
from math import gcd

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)


def require(ok: bool, name: str) -> None:
    """Record an obligation and stop immediately on failure."""
    if not CHECK.check(name, bool(ok)):
        raise RuntimeError(name)


def carry(w: str, a: int = 3) -> int:
    """Compute the integer affine carry for the declared multiplier."""
    c = 0
    for i, b in enumerate(w):
        if b == '1':
            c = a * c + 2**i
    return c


def rows(x: int | F, w: str, q: int | F = 1, a: int = 3) -> list[F]:
    """Return all formal branch rows, including both endpoints."""
    out = [F(x)]
    for b in w:
        out.append((a * out[-1] + q) / 2 if b == '1' else out[-1] / 2)
    return out


def native(
    x: int | F, w: str, q: int = 1, a: int = 3, ordinary: bool = True
) -> list[F]:
    """Check positivity, native parities, integrality and cyclic closure."""
    out = rows(x, w, q, a)
    require(all(v > 0 for v in out), 'positive declared orbit')
    require(out[0] == out[-1], 'cyclic boundary')
    for v, b in zip(out, w):
        require(v.denominator % 2 == 1, 'odd denominator for symbolic parity')
        if ordinary:
            require(v.denominator == 1, 'ordinary original-offset row')
        require(v.numerator % 2 == int(b), 'native physical or rational parity')
    return out[:-1]


def source(w: str, q: int, a: int = 3) -> list[F]:
    """Reconstruct and validate the unique source fixed point."""
    d = 2 ** len(w) - a ** w.count('1')
    require(d != 0, 'nonzero source determinant')
    return native(F(q * carry(w, a), d), w, q, a)


def period(w: str) -> int:
    """Find the primitive period of a nonempty finite word."""
    return next(
        h
        for h in range(1, len(w) + 1)
        if len(w) % h == 0 and w == w[:h] * (len(w) // h)
    )


def mean_return(
    w: str,
    out: str,
    q: int,
    phases: tuple[int, ...],
    weights: tuple[int, ...],
    maxima: tuple[int, int],
    a: int = 3,
) -> tuple[list[F], list[F]]:
    """Check a complete actual-source mean and its stated whole maxima."""
    xs = source(w, q, a)
    n = len(w)
    require(len(out) == n and out.count('1') == w.count('1'), 'equal complete type')
    require(
        all(0 <= i < n for i in phases) and all(t > 0 for t in weights),
        'actual source phases and positive weights',
    )
    total = sum(weights)
    y = sum(t * xs[i] for i, t in zip(phases, weights)) / total
    ys = native(y, out, q, a)
    require(
        total * carry(out, a)
        == sum(t * carry(w[i:] + w[:i], a) for i, t in zip(phases, weights)),
        'full original-source carry identity',
    )
    require((max(xs), max(ys)) == tuple(map(F, maxima)), 'stated whole maxima')
    return xs, ys


RULES = [
    (('1100', '1001', '0101'), '0110'),
    (('11011010', '01111010', '01011110'), '10110101'),
    (('1101010101', '1010101101', '0110101011'), '0110101110'),
]


def symbolic_peaks() -> None:
    """Check every retained peak coefficient and forced unit residue."""
    for inputs, out in RULES:
        require(
            len({(len(w), w.count('1')) for w in (*inputs, out)}) == 1,
            'ternary block equal types',
        )
        require(sum(map(carry, inputs)) == 3 * carry(out), 'ternary carry identity')
    for a, b, c, q in [
        (F(1), 0, 0, 0),
        (0, F(1), 0, 0),
        (0, 0, F(1), 0),
        (0, 0, 0, F(1)),
    ]:
        y = (a + b + c) / 3
        p, z = rows(a, RULES[0][0][0], q)[2], rows(b, RULES[0][0][1], q)[1]
        require(
            rows(y, RULES[0][1], q)[3] == p / 6 + z / 4 + 3 * c / 8 + 11 * q / 12,
            'four-letter peak coefficients',
        )
        inp, out = RULES[1]
        p, z, r = rows(a, inp[0], q)[5], rows(b, inp[1], q)[5], rows(c, inp[2], q)[7]
        ys = rows(y, out, q)
        require(
            ys[1] == F(16, 81) * (p + z) + F(64, 243) * r - F(542, 243) * q,
            'no-00 first peak coefficients',
        )
        require(
            ys[4] == F(2, 9) * (p + z) + F(8, 27) * r - F(34, 27) * q,
            'no-00 second peak coefficients',
        )
        require(
            ys[6] == (p + z) / 6 + 2 * r / 9 - 4 * q / 9,
            'no-00 third peak coefficients',
        )
        inp, out = RULES[2]
        p, z, r = rows(a, inp[0], q)[2], rows(b, inp[1], q)[1], rows(c, inp[2], q)[3]
        ys = rows(y, out, q)
        require(
            ys[3] == p / 6 + z / 4 + r / 3 + q / 2,
            'bounded-run first peak coefficients',
        )
        require(
            ys[5] == p / 8 + 3 * z / 16 + r / 4 + 7 * q / 8,
            'bounded-run second peak coefficients',
        )
        require(
            ys[9] == F(27, 128) * p + F(81, 256) * z + F(27, 64) * r + F(493, 128) * q,
            'bounded-run last peak coefficients',
        )
    for w, expected in zip(RULES[2][0], (683, 897, 854)):
        residue = (-carry(w) * pow(3**6, -1, 1024)) % 1024
        require(residue == expected, 'forced original unit residue')
        rr = rows(residue, w)
        require(all(v.denominator == 1 for v in rr), 'native unit residue endpoints')
    require(
        rows(683, RULES[2][0][0])[2] == 1538 > F(986, 13),
        'ordinary unit height guard paid',
    )
    for j in range(1, 11):
        s, a, b = 2**j, 3**j, 2**j
        zero = ('1' + '0' * (2 * j), '0' * (2 * j) + '1', '0' * j + '1' + '0' * j)
        odd = ('1' * (2 * j) + '0', '0' + '1' * (2 * j), '1' * j + '0' + '1' * j)
        require(
            s * carry(zero[0]) + carry(zero[1]) == (s + 1) * carry(zero[2]),
            'zero-move carry coefficients',
        )
        require(
            a * carry(odd[0]) + b * carry(odd[1]) == (a + b) * carry(odd[2]),
            'odd-run carry coefficients',
        )
        for x, z, q in [(F(1), 0, 0), (0, F(1), 0), (0, 0, F(1))]:
            y = (s * x + z) / (s + 1)
            p, r = rows(x, zero[0], q)[1], rows(z, zero[1], q)[2 * j + 1]
            require(
                rows(y, zero[2], q)[j + 1] == (p + s * r) / (s + 1),
                'zero-move convex peak',
            )
            y = (a * x + b * z) / (a + b)
            p = rows(x, odd[0], q)[2 * j]
            require(
                rows(y, odd[2], q)[j] == (b * p + a * z) / (a + b),
                'odd-run convex peak',
            )


def allowed(w: str) -> bool:
    """Test the bounded-run source language."""
    return '00' not in w and '111' not in w


def boundary_obstruction() -> None:
    """Exhaust the finite suffix automaton for the displayed tile."""
    words = RULES[2][0]
    todo = [tuple(w[-2:] for w in words)]
    seen = set()
    while todo:
        state = todo.pop()
        if state in seen:
            continue
        seen.add(state)
        for order in permutations(w[:2] for w in words):
            require(
                not all(allowed(x + y) for x, y in zip(state, order)),
                'bounded-run tile cannot follow reachable boundary',
            )
        for b in '01':
            if all(allowed(x + b) for x in state):
                todo.append(tuple((x + b)[-2:] for x in state))
    require(
        seen == {('01', '01', '11'), ('10',) * 3, ('01',) * 3, ('11',) * 3},
        'complete reachable boundary states',
    )


def bounded_returns(xs: list[F], k: int, q: int, repeat: bool) -> tuple[int, int]:
    """Test every ternary entrance without an arbitrary clock limit."""
    triples = combinations_with_replacement if repeat else combinations
    n, maximum = len(xs), max(xs)
    entrances = hits = 0
    for ix in triples(range(n), 3):
        start = sum(xs[i] for i in ix) / 3
        if start.denominator != 1 or start >= maximum:
            continue
        entrances += 1
        y = int(start)
        seen = set()
        ones = 0
        while 0 < y < maximum and y not in seen:
            seen.add(y)
            b = y % 2
            ones += b
            y = (3 * y + q) // 2 if b else y // 2
        if y == start:
            hits += 1
            require(
                ones * n != k * len(seen), 'no same-density strict return in controls'
            )
    return entrances, hits


def finite_sources() -> None:
    """Exhaust the declared primitive bounded-run source domain."""
    totals = [0, 0, 0]
    for n in range(3, 17):
        for number in range(2**n):
            w = format(number, f'0{n}b')
            if not allowed(w + w[:2]) or period(w) != n:
                continue
            if min(w[i:] + w[:i] for i in range(n)) != w:
                continue
            k = w.count('1')
            d = 2**n - 3**k
            if d <= 0 or 2 * k <= n:
                continue
            q = d // gcd(carry(w), d)
            xs = source(w, q)
            distinct, hits = bounded_returns(xs, k, q, False)
            repeated, rhits = bounded_returns(xs, k, q, True)
            require(
                hits == rhits == 0, 'no strict cycle on any tested ternary entrance'
            )
            totals = [totals[0] + 1, totals[1] + distinct, totals[2] + repeated]
    require(totals == [22, 1554, 3495], 'complete stated bounded-source domain')


def minimal_schedule(
    word: str, shift: int, out: str, weights: tuple[int, int], a: int = 3
) -> list[int]:
    """Check the carry identity at every minimal synchronization cut."""
    other = word[shift:] + word[:shift]
    start = diff = 0
    cuts = []
    u, v = weights
    for end, (left, right) in enumerate(zip(word, other), 1):
        diff += int(left) - int(right)
        if diff:
            continue
        x, z, y = word[start:end], other[start:end], out[start:end]
        require(x.count('1') == z.count('1') == y.count('1'), 'minimal segment type')
        require(
            u * carry(x, a) + v * carry(z, a) == (u + v) * carry(y, a),
            'carry identity at each minimal cut',
        )
        cuts.append(end)
        start = end
    require(start == len(word), 'minimal partition covers whole source')
    return cuts


def explicit_cycles() -> None:
    """Reconstruct all retained ordinary-source and unpaid-divisor witnesses."""
    mean_return('11100', '11010', 5, (0, 1), (2, 1), (76, 58))
    mean_return('11010', '11001', 5, (0, 1), (3, 4), (58, 76))
    mean_return('11010', '01110', 5, (2, 0), (3, 4), (58, 76))
    require(
        minimal_schedule('01011', 3, '01110', (3, 4)) == [5],
        'balanced counterexample is genuinely minimal at the stated origin',
    )
    word = '11010'
    for length in range(1, len(word)):
        counts = [
            sum(int(word[(i + j) % len(word)]) for j in range(length))
            for i in range(len(word))
        ]
        require(max(counts) - min(counts) <= 1, 'balanced source cyclic factors')
    require(
        3 * carry('1010') + 4 * carry('0101') == 7 * carry('1001'),
        'balanced alternative merged-segment identity',
    )
    mean_return('11000000', '10001000', 247, (0, 1), (8, 1), (320, 152))
    mean_return('1100', '1010', 7, (0, 1), (2, 1), (20, 14))
    mean_return('100', '010', 5, (0, 1), (2, 1), (4, 4))
    mean_return('00101100111', '10101010011', 1319, (0, 8), (898, 1287), (7996, 6862))
    minimal_schedule('00101100111', 8, '10101010011', (898, 1287))
    mean_return('000011111', '110110001', 269, (4, 6), (1, 1), (3376, 2008))
    mean_return('00101100111', '11010100101', 1319, (2, 5), (1, 1), (7996, 7726))
    mean_return('00111101', '11010110', 13, (2, 3, 4), (1, 1, 1), (1202, 842))
    for i, common, q, maxima in [
        (0, '1', 13085, (296092, 151786)),
        (1, '10101', 267326277407, (10373981565502, 6726263502286)),
    ]:
        inputs, out = RULES[i]
        source_word = ''.join(w + common for w in inputs)
        h = len(inputs[0]) + len(common)
        xs, ys = mean_return(
            source_word, (out + common) * 3, q, (0, h, 2 * h), (1, 1, 1), maxima
        )
        require(
            period(source_word) == 3 * h and period((out + common) * 3) == h,
            'unequal primitive source and output clocks',
        )
        if i == 1:
            require('00' not in source_word + source_word[:1], 'complete no-00 source')
            require(ys[0] == 3698805703399, 'stated no-00 mean')
    xs, ys = mean_return(
        '0101011011', '0110101101', 295, (0, 3, 4, 6, 8), (4, 1, 1, 1, 2), (3854, 3422)
    )
    require(
        xs
        == list(map(F, (3854, 1927, 3038, 1519, 2426, 1213, 1967, 3098, 1549, 2471))),
        'exact unbalanced source',
    )
    require(min(xs) > 3 * 295 and ys[0] == 2714, 'source guard and nine-phase mean')
    require(bounded_returns(xs, 6, 295, True) == (75, 0), 'all ternary entrances fail')
    rr = rows(F(56, 5), '000101', 11)
    require(
        rr[-1] == rr[0] and max(rr[:-1]) == F(56, 5), 'unpaid odd-run closed output'
    )
    require(any(x.denominator != 1 for x in rr), 'residual divisor is not cleared')
    require(gcd(5, 2**6 - 3**2) == 5, 'unpaid determinant factor')


def controls_and_chart() -> None:
    """Check named controls and the failed negative-seven peak payment."""
    controls = [
        (3, -1, 5, '110'),
        (3, -1, 17, '11110111000'),
        (5, 1, 13, '1110000'),
        (5, 1, 17, '1100100'),
        (3, 1, F(19, 5), '11100'),
        (3, 1, F(5, 7), '1100'),
        (3, 1, 1, '10'),
    ]
    for a, q, start, word in controls:
        native(start, word, q, a, F(start).denominator == 1)
        for inputs, out in RULES:
            repeated = word * (2 * max(map(len, inputs)) // len(word) + 2)
            missing = any(u not in repeated for u in inputs)
            identity = sum(carry(u, a) for u in inputs) == 3 * carry(out, a)
            require(
                missing or not identity,
                'named control fails grammar or multiplier identity',
            )
    mean_return('0010011', '1100001', 1, (0, 5), (16, 75), (108, 208), a=5)
    minimal_schedule('0010011', 5, '1100001', (16, 75), a=5)
    for x, q in [(F(1), 0), (0, F(1))]:
        h = lambda z, offset=q: (17 * z + 7 * offset) / 16
        for u, v in [('101', '101'), ('10110011100', '11010100101')]:
            require(
                rows(h(x), v, q)[-1] == h(rows(x, u, q)[-1]),
                'negative-seven affine return',
            )
        src, out = rows(x, '10110011100', q), rows(h(x), '11010100101', q)
        require(
            src[9] - out[2] == (855 * q - 495 * x) / 512, 'negative-seven failed cap'
        )
        require(
            out[2] - src[4] == (45 * x + 27 * q) / 64, 'other source peak cannot pay'
        )
    for a, b, expected in [(13, 4, -8), (5, 44, 4)]:
        x, z, y = rows(a, '100'), rows(b, '001'), rows(F(2 * a + b, 3), '010')
        require(
            all(t.denominator == 1 for t in x + z + y),
            'literal unit local sum controls',
        )
        require(
            sum(y[:-1]) - (2 * sum(x[:-1]) + sum(z[:-1])) / 3 == expected,
            'opposite local sum signs',
        )


def main() -> int:
    """Run every declared check and return the harness status."""
    evidence_parser(__doc__).parse_args()
    symbolic_peaks()
    boundary_obstruction()
    explicit_cycles()
    controls_and_chart()
    finite_sources()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
