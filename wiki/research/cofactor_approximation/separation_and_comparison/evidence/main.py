"""Finite checks for separation and terminal-comparison repairs.

From the repository root:
  uv run --no-sync python wiki/research/cofactor_approximation/separation_and_comparison/evidence/main.py

Checks sixteen exact two-stage Pade approximants; a residue-only terminal
counterexample; 195 actual exponential-cofactor comparisons; five literal
later-tail witnesses; the ladder control; the central inverse endpoint census;
and both GE_bin guard cylinders.
Also checks 2046 normalized binary prefixes, exact rational-power windows,
run recursions, signed/quinary controls, 35 retained nonvanishing certificates,
the zero-line counterexample and finite sparse-height calibration.
Integers, Fraction and installed gmpy2 only. No external or cached inputs.
Normally under one minute. A resource cutoff fails, including under -O.
Finite tests prove no uniform separation, capture or GE_bin exclusion.
"""

from __future__ import annotations

from fractions import Fraction
from math import comb

from gmpy2 import bit_scan1, mpz

from tools import Checker, evidence_parser
from util.ge_bin_relations import relation_checks
from util.ge_bin_windows import window_checks


def require(condition: bool, message: str) -> None:
    """Reject an unmet finite obligation, including under optimization."""
    if not condition:
        raise ValueError(message)


def valuation(value: int | mpz) -> int:
    """Return the exact finite two-adic valuation."""
    value = abs(int(value))
    require(value != 0, 'unresolved valuation at retained precision')
    return (value & -value).bit_length() - 1


def center() -> tuple[int, int]:
    """Lift the exact limit and center without stored digit inputs."""
    modulus = 1 << 1024
    limit = 1
    for h in range(1022):
        limit = (limit + (limit * limit << (h + 2))) % modulus
    eta = 0
    for bits in range(1, 601):
        root_modulus = 1 << (bits + 2)
        if (pow(3, eta + 3, root_modulus) * limit + 1) % root_modulus:
            eta += 1 << (bits - 1)
        require(
            (pow(3, eta + 3, root_modulus) * limit + 1) % root_modulus == 0,
            'compatible root lift',
        )
    require(eta % (1 << 32) == 1120710636, 'independent small eta residue')
    return limit, eta


def log_pade(order: int, argument: Fraction) -> Fraction:
    """Evaluate the coefficient-checked diagonal logarithm approximant."""
    q = [comb(order, k) * comb(2 * order - k, order) for k in range(order + 1)]
    p = [
        sum(
            (Fraction(q[k] * (-1) ** (j - k + 1), j - k) for k in range(j)),
            Fraction(0),
        )
        for j in range(order + 1)
    ]
    for j in range(order + 1, 2 * order + 1):
        require(
            sum(Fraction(q[k] * (-1) ** (j - k + 1), j - k) for k in range(order + 1))
            == 0,
            'Pade coefficient cancellation',
        )
    numerator = sum((p[k] * argument**k for k in range(order + 1)), Fraction(0))
    denominator = sum((q[k] * argument**k for k in range(order + 1)), Fraction(0))
    require(denominator != 0, 'nonzero Pade denominator')
    return numerator / denominator


def approximation_checks() -> None:
    """Recompute every declared two-stage height fixture."""
    limit, eta = center()
    expected = {2: (15, 6), 4: (72, 14), 8: (284, 30), 16: (1261, 62)}
    for inner in (2, 4, 8, 16):
        approx_limit = log_pade(inner, Fraction(8)) / 8
        require(approx_limit.denominator % 2 == 1, 'integral logarithm approximant')
        inner_error = valuation(
            (approx_limit.denominator * limit - approx_limit.numerator) % (1 << 600)
        )
        require(inner_error == 6 * inner - 2, 'finite inner precision')
        for outer in (2, 4, 8, 16):
            value = -3 - log_pade(outer, approx_limit - 1) / (4 * approx_limit)
            a, b = value.numerator, value.denominator
            require(a < 0 and b % 2 == 1, 'signed integral center approximant')
            height_bits = max(abs(a), b).bit_length()
            precision = valuation((b * eta - a) % (1 << 600))
            require(precision < height_bits, 'tested signed interval is empty')
            if inner == outer:
                require((height_bits, precision) == expected[inner], 'diagonal row')


def single_step(x: int) -> tuple[int, int]:
    """Apply one literal index letter and return its binary cost."""
    if x % 2:
        return (3 * x + 1) // 2, 1
    if x % 4:
        return (x - 2) // 4, 2
    return 3 * x // 4, 2


def literal_until(
    x: int, target: int | None = None, cap: int = 2000000
) -> tuple[int, int]:
    """Stop at zero or the first boundary reaching the binary threshold."""
    clock = 0
    while x and (target is None or clock < target):
        require(clock < cap, 'literal binary-clock cap exhausted')
        x, increment = single_step(x)
        clock += increment
    return x, clock


def batched_until(
    x: int | mpz, target: int | None = None, cap: int = 2000000
) -> tuple[mpz, int]:
    """Evaluate guarded constant-letter runs without skipping a threshold."""
    x = mpz(x)
    clock = 0
    while x and (target is None or clock < target):
        require(clock < cap, 'batched binary-clock cap exhausted')
        if x % 2:
            count = int(bit_scan1(x + 1))
            if target is not None:
                count = min(count, target - clock)
            x = 3**count * ((x + 1) >> count) - 1
            increment = count
        elif x % 4:
            value = 3 * x + 2
            count = int(bit_scan1(value)) // 2
            if target is not None:
                count = min(count, (target - clock + 1) // 2)
            x = ((value >> (2 * count)) - 2) // 3
            increment = 2 * count
        else:
            count = int(bit_scan1(x)) // 2
            if target is not None:
                count = min(count, (target - clock + 1) // 2)
            x = 3**count * (x >> (2 * count))
            increment = 2 * count
        require(count >= 1, 'positive batched run')
        clock += increment
        require(clock <= cap, 'completed batch exceeds resource cap')
    return x, clock


def terminal_checks() -> None:
    """Check the generic failure and the declared actual-cofactor domain."""
    require(literal_until(1430) == (0, 19), 'completed generic companion')
    require(literal_until(4292, 19) == (4353, 19), 'generic comparison failure')
    for x in range(1, 513):
        for clock in range(25):
            require(
                literal_until(x, clock) == batched_until(x, clock),
                'batch/single-letter endpoint agreement',
            )
    for h, expected_nonzero in ((2, 3), (4, 3), (6, 2)):
        nonzero = 0
        for unit in range(1, 130, 2):
            r = (1 << h) * unit - 1
            cofactor = (mpz(9) ** (r + 1) - 1) >> (h + 3)
            original = (mpz(12) << (3 * r)) - 3
            companion = 3 ** (h + 1) * cofactor - 1
            target = 3 * companion + 2
            endpoint, clock = batched_until(companion)
            require(endpoint == 0, 'actual companion completed')
            endpoint, actual_clock = batched_until(target, clock)
            require(endpoint < original, 'actual original-price comparison')
            require(
                endpoint == 0 or actual_clock in (clock, clock + 1),
                'first completed letter boundary',
            )
            nonzero += endpoint != 0
        require(nonzero == expected_nonzero, 'nonzero paid endpoints')


def iterate(x: int, steps: int) -> int:
    """Replay a prescribed number of literal index letters."""
    for _ in range(steps):
        x, _ = single_step(x)
    return x


def tail_checks() -> None:
    """Replay the five ordinary donor witnesses at their stated clocks."""
    for h, target_time, donor_time in (
        (2, 25, 52),
        (4, 234, 264),
        (6, 725, 905),
        (8, 845, 840),
        (10, 2240, 2239),
    ):
        r = (1 << h) - 1
        original = 12 * 8**r - 3
        donor = 8 ** (r + 1) - 3
        require(0 < donor < original, 'unchanged ordinary original price')
        meeting = iterate(donor, donor_time)
        require(iterate(original, target_time) == meeting, 'literal tail meeting')
        require(target_time > 2 * r, 'meeting beyond initial packet')


def ladder_controls() -> None:
    """Keep algebraic ladder tests separate from native ordinary cycles."""

    def transform(x: int, multiplier: int = 3, sign: int = 1) -> int:
        return multiplier * x // 2 if x % 2 == 0 else (x + sign) // 2

    for sign in (1, -1):
        for w in range(1, 513):
            values = [w, 3 * w, 9 * w]
            for _ in range(valuation(w) + 2):
                values = [transform(x, sign=sign) for x in values]
            require(values[1] in (values[0], values[2]), 'signed three-map sandwich')
    values = [1, 5, 25]
    for _ in range(2):
        values = [transform(x, multiplier=5) for x in values]
    require(values == [1, 2, 7], 'five-map algebraic counterexample')
    require((20 - 1) % 3 != 0, 'five-map shadow is not an ordinary native input')
    for multiplier, sign, cycle in (
        (3, -1, (1,)),
        (3, -1, (5, 7)),
        (5, 1, (1, 3)),
        (5, 1, (13, 33, 83)),
    ):
        images = []
        for x in cycle:
            y = multiplier * x + sign
            images.append(y >> valuation(y))
        require(tuple(images) == cycle[1:] + cycle[:1], 'ordinary native cycle')


def central_endpoint_checks() -> None:
    """Resolve the finite endpoint reduction for the ternary center."""
    memo: dict[int, tuple[int, int] | None] = {14: (0, 0)}
    hits = maximum_a = 0
    least_slope = None
    for initial in range(150015):
        v = initial
        trail = []
        seen = set()
        while v not in memo and v not in seen:
            require(
                len(trail) < 10000 and v.bit_length() <= 4096,
                'unresolved finite central shadow',
            )
            seen.add(v)
            if v % 2 == 0:
                next_v, da, db = 3 * v // 2, 1, 1
            elif v % 4 == 3:
                next_v, da, db = (3 * v - 1) // 4, 1, 2
            else:
                next_v, da, db = (v - 1) // 4, 0, 2
            trail.append((v, da, db))
            v = next_v
        value = memo.get(v)
        for old_v, da, db in reversed(trail):
            if value is not None:
                value = (value[0] + da, value[1] + db)
            memo[old_v] = value
        counts = memo[initial]
        if initial != 14 and counts is not None:
            a, b = counts
            slope = Fraction(2**b, 3**a)
            require(slope >= 1, 'no contracting central ancestor in the domain')
            hits += 1
            maximum_a = max(maximum_a, a)
            least_slope = slope if least_slope is None else min(least_slope, slope)
    require(hits == 28340 and maximum_a == 125, 'complete central ancestor census')
    require(least_slope == Fraction(4, 3), 'minimum central inverse slope')


def block_checks() -> None:
    """Derive both block maps and exhaust their one-block guard classes."""
    for word, residue, constant in (('1101110', 91, 287), ('1110110', 39, 251)):
        slope, offset = Fraction(1), Fraction(0)
        for parity in word:
            if parity == '1':
                slope, offset = 3 * slope / 2, (3 * offset + 1) / 2
            else:
                slope, offset = slope / 2, offset / 2
        require(slope == Fraction(243, 128), 'exact block slope')
        require(offset == Fraction(constant, 128), 'exact block constant')
        guards = []
        for x in range(128):
            value = x
            parities = ''
            for _ in range(7):
                parities += str(value % 2)
                value = (3 * value + 1) // 2 if value % 2 else value // 2
            if parities == word:
                guards.append(x)
                require(value == (243 * x + constant) // 128, 'literal block value')
        require(guards == [residue], 'entire block guard cylinder')


def main() -> int:
    """Run the entire finite evidence domain."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for label, action in (
        ('sixteen two-stage signed-height tests', approximation_checks),
        ('residue counterexample and 195 actual-cofactor comparisons', terminal_checks),
        ('five original-preserving later-tail witnesses', tail_checks),
        ('algebraic ladder and ordinary native controls', ladder_controls),
        (
            'central inverse endpoints through a million ternary divisions',
            central_endpoint_checks,
        ),
        ('both GE_bin affine maps and complete guard cylinders', block_checks),
        ('GE_bin finite windows, runs, normalized guards and controls', window_checks),
        (
            'GE_bin retained nonvanishing relations and finite height calibration',
            relation_checks,
        ),
    ):
        try:
            action()
        except Exception as error:
            checker.check(label, False, f'{type(error).__name__}: {error}')
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
