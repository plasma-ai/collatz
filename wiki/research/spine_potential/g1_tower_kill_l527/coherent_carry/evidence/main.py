"""Exact fixtures for full-height cells, depth potentials and failed payments.

Run from the repository root with uv run --no-sync python <this file>.
Default: 9900 adjacent full-height cells, two/three complete odd-bank
compositions, and all named exact counterexamples and controls. Quick:
2200 adjacent cells; the named witnesses are unchanged. Integer and
Fraction arithmetic only; no external inputs or scratch dependencies.
Both modes also run the canonical dual, virtual-phase, actual-word and
formal-word checks declared in util/depth_payment.py, and the complete-word
payment, quotient and relay panels in util/complete_word_checks.py.
Expected runtime is under one minute. The infinite conclusions are proved
in the owning pages, not inferred
from these finite samples. Dependencies: standard library and tools.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F

from util.complete_word_checks import run_checks as complete_word_checks
from util.depth_payment import run_checks as depth_payment_checks

from tools import Checker, evidence_parser


def require(condition: bool, label: str) -> None:
    """Reject a failed obligation even under optimized Python."""
    if not condition:
        raise RuntimeError(label)


def v2(n: int) -> int:
    """Return the valuation of a positive integer."""
    require(n > 0, 'valuation domain')
    return (n & -n).bit_length() - 1


def prefix(
    word: list[int], multiplier: int = 3, additive: int = 1
) -> tuple[list[int], list[int]]:
    """Compute complete affine prefix coefficients."""
    ss, ts = [0], [0]
    for n, a in enumerate(word):
        ss.append(ss[-1] + a)
        ts.append(multiplier**a * ts[-1] + additive * a * 2**n)
    return ss, ts


def residue(ss: list[int], ts: list[int], n: int, multiplier: int = 3) -> int:
    """Recover the least full-word source residue."""
    return -ts[n] * pow(multiplier, -ss[n], 2**n) % 2**n


def rational_orbit(
    source: int | F, clocks: int, multiplier: int = 3, additive: int = 1
) -> tuple[list[int], list[F]]:
    """Generate exact rational states with their native parities."""
    x = F(source)
    word, values = [], []
    for _ in range(clocks):
        require(x.denominator % 2 == 1, 'odd rational denominator')
        values.append(x)
        a = x.numerator & 1
        word.append(a)
        x = (multiplier * x + additive) / 2 if a else x / 2
    values.append(x)
    return word, values


def formal_word(kind: str, clocks: int) -> list[int]:
    """Build a finite prefix of a named formal test word."""
    word, i = [], 0 if kind == 'reset_burst' else 1
    while len(word) < clocks:
        if kind == 'unit_reset':
            block = [1] * i + [0] * v2(3**i - 1)
        elif kind == 'alternating':
            block = [1] * i + [0] * (1 if i % 2 else 2)
        elif kind == 'reset_burst':
            block = [1] * (15 * i + 3) + [0] + [1, 1, 0] * (7 * i)
        elif kind == 'unit_burst':
            block = [1] * (4 * i) + [0] + [1, 0] * (2 * i)
        elif kind == 'slow_burst':
            block = [1] * i + [0] + [1, 0] * (i // 2)
        elif kind == 'subcritical':
            block = [1] * i + [0] * (7 * i // 5 + 1)
        else:
            raise ValueError(kind)
        word.extend(block)
        i += 1
    return word[:clocks]


def suffix_residue(ss: list[int], ts: list[int], start: int, end: int) -> int:
    """Recover the residue of the whole intervening suffix."""
    q = ss[end] - ss[start]
    carry, rem = divmod(ts[end] - 3**q * ts[start], 2**start)
    require(rem == 0, 'complete suffix carry is integral')
    return -carry * pow(3, -q, 2 ** (end - start)) % 2 ** (end - start)


def cell(ss: list[int], ts: list[int], n: int, ceiling: int) -> tuple[int, int, F]:
    """Check one full-height cell and return its precision and candidate."""
    s, t = ss[n], ts[n]
    c = 3**s * ceiling + t + 2**n
    length = (c - 1).bit_length()
    require(n < length < len(ss), 'full suffix is present')
    ell = length - n
    rho = suffix_residue(ss, ts, n, length)
    original = residue(ss, ts, length)
    value, rem = divmod(3**s * original + t, 2**n)
    require(rem == 0, 'prefix quotient is integral')
    quotient, rem = divmod(value, 2**ell)
    require(rem == rho and quotient >= 0, 'exact local quotient')
    candidate = F(2**n * rho - t, 3**s)
    require(
        candidate == original - F(2**length * quotient, 3**s),
        'complete source relation',
    )
    require(
        (candidate.denominator == 1 and 1 <= candidate <= ceiling)
        == (1 <= original <= ceiling),
        'integer equivalence',
    )
    return length, rho, candidate


def boundary_checks(words: list[list[int]], clocks: int) -> int:
    """Check exact adjacent-cell laws across the declared finite grid."""
    checked = 0
    for word in words:
        ss, ts = prefix(word)
        for ceiling in (3, 7, 31, 255, 1048575):
            for n in range(clocks):
                length, rho, candidate = cell(ss, ts, n, ceiling)
                nl, nr, nf = cell(ss, ts, n + 1, ceiling)
                delta, a = nl - length, word[n]
                require(delta in ((1, 2) if a else (0, 1)), 'precision increment')
                ext = suffix_residue(ss, ts, n, nl)
                digit, rem = divmod(ext - rho, 2 ** (length - n))
                require(rem == 0 and 0 <= digit < 2**delta, 'extension digit')
                image, rem = divmod(3**a * ext + a, 2)
                require(rem == 0, 'extended suffix first parity')
                quotient, rem = divmod(image, 2 ** (nl - n - 1))
                require(
                    rem == nr and quotient in ((0, 1, 2) if a else (0,)),
                    'discarded quotient',
                )
                change = F(2**length * digit, 3 ** ss[n])
                change -= F(2**nl * quotient, 3 ** ss[n + 1])
                require(nf - candidate == change, 'boundary law')
                if change:
                    require(
                        abs(change) >= F(2**length, 3 ** ss[n + 1]),
                        'discrete jump size',
                    )
                if 1 <= candidate <= ceiling and 1 <= nf <= ceiling:
                    if change:
                        require(a == 1 and quotient in (1, 2), 'surviving odd event')
                        require(
                            nf.denominator == 3 ** ss[n + 1]
                            and nf.denominator > candidate.denominator,
                            'new reduced denominator',
                        )
                    else:
                        require(digit == quotient == 0, 'zero boundary digits')
                checked += 1
    require(checked == len(words) * 5 * clocks, 'boundary coverage')
    return checked


def bank_compositions(words: list[list[int]]) -> int:
    """Compose two and three complete odd-bank blocks."""
    checked = 0
    for word in words:
        ss, ts = prefix(word)
        banks = [n for n, a in enumerate(word[:100]) if a]
        rows = []
        for n in banks:
            r = residue(ss, ts, n + 1)
            b, rem = divmod(3 ** ss[n] * r + ts[n], 2**n)
            require(rem == 0 and b % 2 == 1, 'extra odd bank bit')
            rows.append((n, r, b))
        for memory in (2, 3):
            for j in range(len(rows) - memory):
                n0, r0, b0 = rows[j]
                ksum = dsum = carry = digit = 0
                for offset in range(memory):
                    n, r, b = rows[j + offset]
                    nn, rr, bb = rows[j + offset + 1]
                    k, d = nn - n, ss[nn] - ss[n]
                    local, rem = divmod(ts[nn] - 3**d * ts[n], 2**n)
                    require(rem == 0, 'block carry')
                    lift, rem = divmod(rr - r, 2 ** (n + 1))
                    require(rem == 0 and 0 <= lift < 2**k, 'bank lift')
                    require(
                        2**k * bb == 3**d * b + local + 2 * 3 ** ss[nn] * lift,
                        'complete bank identity',
                    )
                    carry = 3**d * carry + 2**ksum * local
                    digit += 2**ksum * lift
                    ksum += k
                    dsum += d
                nn, rr, bb = rows[j + memory]
                require(rr == r0 + 2 ** (n0 + 1) * digit, 'composed source digit')
                require(
                    2**ksum * bb == 3**dsum * b0 + carry + 2 * 3 ** ss[nn] * digit,
                    'two/three block identity',
                )
                checked += 1
    return checked


def full_integer_orbit(
    source: int,
) -> tuple[list[int], list[int], list[int], list[int], list[int]]:
    """Recover full future pd flags for a named witness reaching one."""
    x, values = source, [source]
    for _ in range(10000):
        if x == 1:
            break
        x = (3 * x + 1) // 2 if x & 1 else x // 2
        values.append(x)
    else:
        raise RuntimeError('named integer witness did not reach 1 within cap')
    for _ in range(80):
        x = (3 * x + 1) // 2 if x & 1 else x // 2
        values.append(x)
    require(values[-1] == 1, 'exact future boundary')
    word = [x & 1 for x in values[:-1]]
    depths = [v2(x + 1) for x in values]
    envelope = [0] * len(values)
    envelope[-1] = 3
    for n in range(len(values) - 2, -1, -1):
        envelope[n] = max(3 * depths[n], envelope[n + 1] - 2)
    banks = [
        n
        for n, a in enumerate(word)
        if a and (n == 0 or not word[n - 1]) and envelope[n] == 3 * depths[n]
    ]
    return values, word, depths, envelope, banks


def floor_counterexamples() -> None:
    """Reconstruct the exact source-27 upward-variation failures."""
    source = 27
    values, word, _, _, banks = full_integer_orbit(source)
    ss, ts = prefix(word)
    expected = {
        1: (26, F(126313889723, 387420489)),
        2: (50, F(5979447221143249, 205891132094649)),
        3: (50, F(4052555153018976267, 5979447221143249)),
    }
    one_rows = []
    for memory in (1, 2, 3):
        previous = product = F(1)
        found = False
        for j in range(len(banks) - memory):
            n = banks[j]
            if n < source.bit_length():
                continue
            end = banks[j + memory] + 1
            rho = suffix_residue(ss, ts, n, end)
            ell = end - n
            quotient, rem = divmod(values[n], 2**ell)
            require(rem == rho, 'countercell actual quotient')
            floor = F(2**n * rho - ts[n], 3 ** ss[n])
            require(
                floor == source - F(2 ** (n + ell) * quotient, 3 ** ss[n]),
                'countercell source floor',
            )
            require(residue(ss, ts, n + 1) == source, 'stabilized source')
            current = max(F(1), floor)
            product *= max(F(1), current / previous)
            previous = current
            if memory == 1:
                one_rows.append((n, ell, current))
            if product > source:
                require((n, product) == expected[memory], 'named upward product')
                found = True
                break
        require(found, 'all memory witnesses are present')
    require(
        one_rows
        == [
            (9, 3, F(1)),
            (11, 4, F(13307, 6561)),
            (14, 5, F(1)),
            (18, 6, F(9492289, 1594323)),
            (23, 4, F(1)),
            (26, 8, F(27)),
        ],
        'one-block witness rows',
    )


def rational_completions() -> None:
    """Verify finite prefixes and integer entries of both rational witnesses."""
    for source, ceiling, entry, entry_value in (
        (F(25, 9), 3, 3, 4),
        (F(234349595, 3**16), 7, 20, 298),
    ):
        word, values = rational_orbit(source, 480)
        ss, ts = prefix(word)
        require(values[entry] == entry_value, 'rational integer entry')
        candidates = [cell(ss, ts, n, ceiling)[2] for n in range(entry + 30)]
        require(all(1 <= f <= ceiling for f in candidates), 'real interval survival')
        require(all(f == source for f in candidates[entry:]), 'constant completed tail')
        if ceiling == 3:
            require(candidates[:3] == [1, 1, 1], '25/9 initial candidates')
            require(
                values[:6] == [F(25, 9), F(14, 3), F(7, 3), F(4), F(2), F(1)],
                '25/9 rational prefix',
            )
        else:
            require(
                source.denominator == 3**16 and ceiling.bit_length() < 16,
                'original-height denominator counterexample',
            )


def controls() -> None:
    """Check affine cycles, a rational cycle, and the source-seven zero."""
    for multiplier, additive, source, period, states in (
        (3, -1, 5, [1, 1, 0], [5, 7, 10]),
        (5, 1, 1, [1, 1, 0, 0, 0], [1, 3, 8, 4, 2]),
    ):
        word, values = rational_orbit(source, 400, multiplier, additive)
        require(
            word[: len(period)] == period and values[: len(period)] == states,
            'control cycle prefix',
        )
        require(values[len(period)] == source, 'control cycle closes')
        ss, ts = prefix(word, multiplier, additive)
        require(
            2 ** len(period) * source
            == multiplier ** ss[len(period)] * source + ts[len(period)],
            'control return equation',
        )
        for n in range(5, 100):
            require(residue(ss, ts, n, multiplier) == source, 'control stable lift')
            length = (multiplier ** ss[n] * source + ts[n] + 2**n - 1).bit_length()
            sub_s, sub_t = prefix(word[n:length], multiplier, additive)
            rho = residue(sub_s, sub_t, length - n, multiplier)
            require(
                F(2**n * rho - ts[n], multiplier ** ss[n]) == source,
                'control full-height candidate',
            )
    word, values = rational_orbit(F(-1, 11), 100)
    require(
        word == ([1, 0, 0] + [1, 1, 0, 0, 0, 0] * 17)[:100], 'minus-one-eleventh word'
    )
    require(
        values[1:7] == [F(4, 11), F(2, 11), F(1, 11), F(7, 11), F(16, 11), F(8, 11)],
        'rational cycle',
    )
    require((values[3] + 1) / 4 == F(3, 11), 'rational unit below one')
    forms = [(1, 1, 8), (27, 35, 32), (81, 201, 256), (243, 2395, 4096)]
    weights = [9 * 629, -963, 295, 195]
    slope = sum(F(w * a, c) for w, (a, _, c) in zip(weights, forms))
    intercept = sum(F(w * b, c) for w, (_, b, c) in zip(weights, forms))
    require((slope, intercept) == (F(9, 4096), F(-63, 4096)), 'source-seven polynomial')
    word, values = rational_orbit(7, 20)
    units = []
    for n, (a, b, c) in zip((0, 4, 7, 11), forms):
        y = int(values[n] + 1)
        unit = F(y, 2 ** v2(y))
        require(unit == F(a * 7 + b, c), 'original-source coordinate conversion')
        units.append(unit)
    require(units == [1, 7, 3, 1] and slope * 7 + intercept == 0, 'source-seven zero')
    require(
        F(1, 7) + F(1, 3) + 1 <= 1 + F(1, 2) + F(1, 3) and F(1, 3) < 1,
        'global harmonic slack and local failure',
    )


def relay_fixture() -> None:
    """Verify the retained eligible cell between consecutive pd heads."""
    values, word, depths, _, banks = full_integer_orbit(2**9 * 73 - 1)
    require(
        banks[:2] == [0, 20] and depths[0] == depths[20] == 9,
        'full-future consecutive pd heads',
    )
    require((values[20] + 1) // 2**9 == 37, 'relay endpoint unit')
    subword = word[9:20]
    require(subword == [int(a) for a in '01001100000'], 'complete relay word')
    ss, ts = prefix(subword)
    h = 2**11 - 3 ** ss[-1] + ts[-1]
    require(
        h == 2119 and 3 ** (ss[-1] + 9) * 73 + h == 2**20 * 37, 'exact relay equation'
    )
    require(2 * 11 < 3 * 9 and 3 * 9 <= 5 * 9 + 2 * 11, 'relay pd geometry')


def height_law_fixtures() -> None:
    """Reconstruct the two proposed height-bound counterexamples."""
    for source, cutoff, expected in ((2553, 5, 19), (5673, 1, 47)):
        _, _, depths, envelope, _ = full_integer_orbit(source)
        first = next(
            n for n, d in enumerate(depths) if d <= cutoff and envelope[n] == 3 * d
        )
        require(first == expected, 'first shallow pd witness')
    require(
        (2553).bit_length() + 5 < 19 and 5 * (5673).bit_length() < 2 * 47,
        'source bitlength payment failures',
    )


def main() -> int:
    """Run all named obligations and return the aggregate status."""
    args = evidence_parser(
        'Check exact coherent-carry cells and counterexamples.'
    ).parse_args()
    check = Checker()
    words = [rational_orbit(m, 480)[0] for m in (1, 7, 27, 2553, 5673)]
    words += [
        formal_word(kind, 480)
        for kind in (
            'unit_reset',
            'alternating',
            'reset_burst',
            'unit_burst',
            'slow_burst',
            'subcritical',
        )
    ]
    count = boundary_checks(words, 40 if args.quick else 180)
    check.check(f'exact adjacent full-height cells ({count})', True)
    count = bank_compositions(words)
    check.check(f'two/three complete odd-bank compositions ({count})', count > 0)
    floor_counterexamples()
    check.check('source-27 countercells for one, two, and three pd blocks', True)
    rational_completions()
    check.check('25/9 and 234349595/3^16 rational completions', True)
    controls()
    check.check('affine cycles, rational control, and source-seven zero', True)
    relay_fixture()
    check.check('exact eligible saturated relay with full future pd flags', True)
    height_law_fixtures()
    check.check('first-shallow-pd height-law counterexamples', True)
    depth_payment_checks(check, full_integer_orbit)
    complete_word_checks(check)
    check.check(
        'source-height and formal multiplier integer certificates',
        60**40 < 2 * 59**40
        and 3**5 < 2**8
        and 3**29 > 2**36
        and 3**6 > 2**8
        and 3**3 > 2**4
        and 27 * 16**2 < 32 * 15**2,
    )
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
