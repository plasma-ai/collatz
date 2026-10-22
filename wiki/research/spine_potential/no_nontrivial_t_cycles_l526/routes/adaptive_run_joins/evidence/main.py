"""Exact evidence for adaptive run joins and their composition boundary.

Run from the repository root:
uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/adaptive_run_joins/evidence/main.py

The complete deterministic check takes a few seconds and writes no files.
All inputs are literals or the finite ranges below; arithmetic is exact.
The 81-class third-event boundary is exhaustive for its stated reduction.
Other universal conclusions rest on the written proofs, not finite samples.
No full-cycle exclusion or independent verification is claimed.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import gcd

from tools import Checker, evidence_parser


def require(condition: bool, message: str) -> None:
    """Reject a failed obligation, including under optimized Python."""
    if not condition:
        raise ValueError(message)


def valuation(value: int, prime: int) -> int:
    """Return the exact valuation of a positive integer."""
    require(value > 0, 'positive valuation input')
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def power(base: int, exponent: int) -> Fraction:
    """Evaluate a signed unit exponent without floating point."""
    return (
        Fraction(base**exponent) if exponent >= 0 else Fraction(1, base ** (-exponent))
    )


def step(value: int, forcing: int = 1) -> int:
    """Take one actual integer shortcut step with the stated forcing."""
    return (3 * value + forcing) // 2 if value % 2 else value // 2


def carry(word: str) -> int:
    """Build the complete chronological affine carry."""
    require(set(word) <= {'0', '1'}, 'binary input')
    result = 0
    for time, bit in enumerate(word):
        if bit == '1':
            result = 3 * result + 2**time
    return result


def replay(start: int, word: str, forcing: int = 1) -> list[int]:
    """Check every asserted parity and retain the entire integer path."""
    values = [start]
    for bit in word:
        require(values[-1] % 2 == int(bit), 'literal parity')
        values.append(step(values[-1], forcing))
    return values


def neighbor(value: int, forcing: int = 1) -> int:
    """Compute the normalized integer neighbor, retaining its forcing."""
    q = valuation(value + forcing, 3)
    shifted = power(2, q - 1) * Fraction(value + forcing, 3**q)
    require(shifted.denominator == 1, 'integer normalized state')
    return int(shifted) - forcing


def run_data(value: int, forcing: int = 1) -> tuple[int, int, int, int, int, int]:
    """Resolve both valuations and the actual maximal run endpoint."""
    require(value > 0 and value % 2 == 1, 'positive odd run start')
    d, q = valuation(value + forcing, 2), valuation(value + forcing, 3)
    h = d + q
    m = (value + forcing) // (2**d * 3**q)
    even = 3**h * m - forcing
    e = valuation(even, 2)
    return d, q, h, m, e, even // 2**e


def check_local() -> None:
    """Replay all local sources and both sides of the zero-gap split."""
    good = bad = 0
    for x in range(3, 4096, 2):
        d, q, h, m, e, target = run_data(x)
        j = neighbor(x)
        qnext = valuation(target + 1, 3)
        jnext = neighbor(target)
        source = replay(x, '1' * d + '0' * e)
        require(source[-1] == target, 'source endpoint')
        require(0 < j < x, 'canonical local size')
        require(all(neighbor(z) == j for z in source[:d]), 'odd-run invariance')
        require(qnext == valuation(3**h * m + 2**e - 1, 3), 'next valuation')
        multiplier = power(3, h - qnext) / power(2, h + e - qnext)
        offset = power(2, qnext - e - 1) * Fraction(2**e - 1, 3**qnext)
        require(multiplier * (j + 1) + offset == jnext + 1, 'full affine return')
        if qnext > h:
            require(valuation(2**e - 1, 3) == h, 'resonance necessity')
        ancestor = 2 * j + 1
        require(replay(ancestor, '1' * q)[-1] == x, 'odd ancestor normalization')
        if e >= 2:
            candidate = '1' * (h - 1) + '01' + '0' * (e - 2)
            require(replay(j, candidate)[-1] == target, 'actual local coalescence')
            require(len(candidate) - (d + e) == q - 1, 'changed clock')
            require(candidate.count('1') - d == q, 'changed count')
            good += 1
        else:
            endpoint = replay(j, '1' * (h - 1) + '00')[-1]
            require(qnext == 0 and jnext == 3 * endpoint > 0, 'factor-three transport')
            require(jnext % 3 == 0, 'ternary endpoint obstruction')
            require(
                (h == 1 and 4 * jnext == 3 * j) or (h >= 2 and jnext > j),
                'all-horizon non-connection cases',
            )
            ratio = Fraction(j, jnext)
            require(
                ratio.denominator != 1
                or ratio < 1
                or int(ratio) & (int(ratio) - 1) != 0,
                'source is not a doubling ancestor',
            )
            bad += 1
    require((good, bad) == (1024, 1023), 'complete local range coverage')


def two_event(a: int, b: int, c: int) -> tuple[str, str, int, int]:
    """Supply the two-event words and their full-prefix affine constant."""
    k = a + b
    source = '1' * a + '0' + '1' * b + '00' + '1' * c + '00'
    candidate = '1' * c + '01'
    constant = 3 ** (k - 1) + 2**a * 3 ** (b - 1) - 3 * 2 ** (k + 1)
    return source, candidate, k, constant


def check_two_event() -> None:
    """Check the two-event identity and both directions of its gain."""
    count = 0
    for a, b, c in product(range(1, 11), range(1, 11), range(1, 21)):
        source, candidate, k, constant = two_event(a, b, c)
        require(
            carry(source) - 2 ** (k + 3) * carry(candidate) == 3 ** (c + 1) * constant,
            'two-event full carry identity',
        )
        if k <= 7:
            require(3 ** (k - 1) < 2 ** (k + 3), 'contracting two-event multiplier')
            require(constant < 3 * (2 ** (k + 3) - 3 ** (k - 1)), 'gain for n >= 3')
        else:
            require(3 ** (k - 1) > 2 ** (k + 3) and constant > 0, 'gain reversal')
        count += 1
    require(count == 2000, 'complete two-event finite range')


def check_three_event() -> None:
    """Exhaust the two finite gain boundaries and replay each residue."""
    boundary = []
    count = 0
    for t in range(3, 13):
        for a in range(1, t - 1):
            for b in range(1, t - a):
                c = t - a - b
                prefix, _, _, _ = two_event(a, b, c)
                length = t + 5
                constant = (
                    3 ** (t - 1)
                    + 2**a * 3 ** (b + c - 1)
                    + 2 ** (a + b + 1) * 3**c
                    - 3 * 2 ** (t + 3)
                )
                require(
                    3 * constant == carry(prefix) - 2 ** (length + 1), 'third carry'
                )
                for f in (1, 2, 7):
                    source = prefix + '1' * f + '00'
                    candidate = '1' * f + '01'
                    require(
                        carry(source) - 2**length * carry(candidate)
                        == 3 ** (f + 1) * constant,
                        'third-event full endpoint identity',
                    )
                residue = (-carry(prefix) * pow(3**t, -1, 2**length)) % 2**length
                require(residue >= 3, 'least positive source residue')
                endpoint = replay(residue, prefix)[-1]
                require(endpoint % 9 == 2, 'exact ternary valuation at next event')
                margin = (2**length - 3 ** (t - 1)) * residue - constant
                if t <= 11:
                    require(3 ** (t - 1) < 2**length and margin > 0, 'third-event gain')
                else:
                    require(3 ** (t - 1) > 2**length and constant > 0, 'third reversal')
                if t in (10, 11):
                    boundary.append((margin, a, b, c, residue))
                count += 1
    require(count == 220 and len(boundary) == 81, 'complete triple and boundary ranges')
    require(min(boundary) == (2686976, 1, 6, 4, 425), 'sharp checked boundary witness')


def check_original_gain() -> None:
    """Check actual joining words against their fixed original seeds."""
    for a, b, c, n, expected, gain, endpoint in (
        (4, 2, 3, 1903, 903, True, 2288),
        (4, 4, 3, 61167, 65319, False, 165341),
    ):
        source, candidate, k, constant = two_event(a, b, c)
        seed = Fraction(3 ** (k - 1) * n + constant, 2 ** (k + 3))
        require(seed.denominator == 1 and seed == expected, 'displayed integer seed')
        source_values = replay(n, source)
        candidate_values = replay(int(seed), candidate)
        require(source_values[-1] == candidate_values[-1] == endpoint, 'displayed join')
        require((seed < n) == gain, 'original-seed bound direction')
        require(min(source_values) == n, 'source has not yet descended')
    require(neighbor(4819) == 2409 > 1903, 'first failed gain in success example')
    source = '1111011110011100100'
    source_values = replay(61167, source)
    candidate_values = replay(55113, '101')
    require(source_values[-1] == candidate_values[-1] == 62003, 'third-event repair')
    require(min(source_values) == 61167 > 55113, 'repair precedes source descent')
    require(candidate_values == [55113, 82670, 41335, 62003], 'complete repair path')
    require(
        source_values[16] == 165341 and neighbor(165341) == 55113, 'actual late cut'
    )


def check_unbounded_families() -> None:
    """Test the general signed-return and expanding-prefix formulas."""
    for qnext in range(2, 65):
        x = 16 * 3 ** (qnext - 1) - 3
        d, q, h, _, e, target = run_data(x)
        require((d, q, h, e) == (1, 0, 1, 2), 'fixed source word in resonance family')
        require(replay(x, '100')[-1] == target == 2 * 3**qnext - 1, 'resonant endpoint')
        require(valuation(target + 1, 3) == qnext, 'exact unbounded valuation')
        require(neighbor(target) + 1 == 2**qnext, 'resonant normalized endpoint')
        require((h - qnext, h + e - qnext) == (1 - qnext, 3 - qnext), 'signed costs')
    for r in range(1, 33):
        x = 6 * 8**r - 5
        for i in range(r):
            require(x == 6 * 9**i * 8 ** (r - i) - 5, 'expanding prefix formula')
            d, q, h, _, e, target = run_data(x)
            require((d, q, h, e) == (2, 0, 2, 1), 'single-zero source family')
            require(replay(x, '110')[-1] == target > x, 'actual expanding block')
            x = target
        require(x == 6 * 9**r - 5, 'complete expanding endpoint')


def affine_row(d: int, e: int, q: int, qnext: int) -> tuple[Fraction, Fraction]:
    """Return the exact normalized slope and its full additive carry."""
    h = d + q
    multiplier = power(3, h - qnext) / power(2, h + e - qnext)
    offset = power(2, qnext - e - 1) * Fraction(2**e - 1, 3**qnext)
    return multiplier, offset


def check_monodromy() -> None:
    """Compose complete paths and algebraic closed-decoration controls."""
    for start in range(3, 128, 2):
        x, word = start, ''
        slope, offset = Fraction(1), Fraction(0)
        q0 = valuation(start + 1, 3)
        for _ in range(4):
            if x == 1:
                break
            d, q, _, _, e, target = run_data(x)
            qnext = valuation(target + 1, 3)
            a, b = affine_row(d, e, q, qnext)
            slope, offset = a * slope, a * offset + b
            word += '1' * d + '0' * e
            x = target
        s0 = power(2, q0 - 1) / 3**q0
        qlast = valuation(x + 1, 3)
        slast = power(2, qlast - 1) / 3**qlast
        A, K = len(word), word.count('1')
        require(slope == slast / s0 * Fraction(3**K, 2**A), 'full path multiplier')
        require(
            offset == slast * Fraction(carry(word) + 2**A - 3**K, 2**A), 'full carry'
        )
        require(slope * (neighbor(start) + 1) + offset == neighbor(x) + 1, 'path image')
    controls = 0
    for runs in (1, 2):
        for entries in product(product(range(1, 4), repeat=2), repeat=runs):
            word = ''.join('1' * d + '0' * e for d, e in entries)
            A, K, C = len(word), word.count('1'), carry(word)
            delta = 2**A - 3**K
            for q0 in range(4):
                decorations = [q0] + [(q0 + entries[0][1]) % 4] * (runs - 1) + [q0]
                slope, offset = Fraction(1), Fraction(0)
                for i, (d, e) in enumerate(entries):
                    a, b = affine_row(d, e, decorations[i], decorations[i + 1])
                    slope, offset = a * slope, a * offset + b
                s0 = power(2, q0 - 1) / 3**q0
                require(slope == Fraction(3**K, 2**A), 'closed adjusted exponent sum')
                require(
                    offset == s0 * Fraction(C + delta, 2**A), 'complete closed carry'
                )
                cleared = 2**q0 * (C + delta)
                require(gcd(delta, cleared) == gcd(delta, C), 'original-gcd retention')
                require(
                    gcd(delta, cleared - 2 * 3**q0 * delta) == gcd(delta, C),
                    'J-coordinate original-gcd retention',
                )
                controls += 1
    require(controls == 360, 'complete algebraic-control range')


def first_cycle(start: int, forcing: int = 1) -> tuple[list[int], list[int]]:
    """Return an exact repeated-state certificate, refusing exhaustion."""
    values, positions = [], {}
    value = start
    for _ in range(1000):
        if value in positions:
            return values, values[positions[value] :]
        positions[value] = len(values)
        values.append(value)
        value = step(value, forcing)
    raise ValueError('bounded orbit computation exhausted before a proven repeat')


def check_first_join_27() -> None:
    """Certify the full smaller futures and the first joining endpoint."""
    smaller_future = set()
    for n in range(1, 27):
        values, cycle = first_cycle(n)
        require(set(cycle) == {1, 2}, 'complete smaller future reaches trivial cycle')
        smaller_future.update(values)
    values = [27]
    for _ in range(59):
        values.append(step(values[-1]))
    require(values[-1] == 23 and min(values[:-1]) == 27, 'first direct descent')
    require(
        not (set(values[:-1]) & smaller_future), 'all earlier endpoints unavailable'
    )
    require(values[-1] in smaller_future, 'first merger with smaller futures')
    x, seeds, length = 27, [], 0
    while x >= 27:
        d, _, _, _, e, target = run_data(x)
        if e >= 2:
            seeds.append(neighbor(x))
        length += d + e
        x = target
        require(length <= 59, 'run decomposition bounded by first descent')
    require(length == 59 and x == 23, 'complete run decomposition')
    require(seeds == [222, 159, 303, 162, 30], 'five exact failed canonical seeds')
    require(
        all(seed % 3 == 0 and seed >= 27 for seed in seeds), 'doubling-only ancestors'
    )
    require(replay(30, '01') == [30, 15, 23], 'candidate suffix is separately retained')


def check_forcing_five() -> None:
    """Check the attained comparison cycle and its entire basin minimum."""
    cycle = replay(23, '11010', 5)
    require(cycle == [23, 37, 58, 29, 46, 23], 'actual forcing-five cycle')
    for n in range(1, 23):
        values, periodic = first_cycle(n, 5)
        require(not (set(values) & set(cycle)), 'smaller source avoids target basin')
        require(
            set(periodic) in ({1, 2, 4}, {5, 10}, {19, 31, 49, 76, 38}),
            'complete smaller forcing-five future',
        )
    require(Fraction(25, 3) < 23, 'scaled tail-consumer gain threshold')
    require(
        neighbor(23, 5) + 5 == 14 and neighbor(29, 5) + 5 == 17, 'normalized states'
    )
    require(Fraction(9, 8) * 14 + Fraction(5, 4) == 17, 'first normalized edge')
    require(Fraction(3, 4) * 17 + Fraction(5, 4) == 14, 'second normalized edge')
    require(run_data(23, 5)[4] == run_data(29, 5)[4] == 1, 'no usable local event')
    C, delta = carry('11010'), 2**5 - 3**3
    require(
        (C, delta, gcd(C, delta)) == (23, 5, 1), 'unit-forcing domain excludes control'
    )


def main() -> int:
    """Run every declared evidence group and propagate any failure."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for name, check in (
        ('local integer joins and single-zero non-connection', check_local),
        ('two-event full carry and gain direction', check_two_event),
        ('third-event identity and exhaustive 81-class boundary', check_three_event),
        (
            'complete original-seed success, failure and adaptive repair',
            check_original_gain,
        ),
        (
            'signed-return and expanding-prefix formula controls',
            check_unbounded_families,
        ),
        ('full affine monodromy and original conductor', check_monodromy),
        ('all smaller futures and the first join from 27', check_first_join_27),
        ('forcing-five whole-basin and conductor control', check_forcing_five),
    ):
        try:
            check()
        except (ValueError, ArithmeticError) as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
