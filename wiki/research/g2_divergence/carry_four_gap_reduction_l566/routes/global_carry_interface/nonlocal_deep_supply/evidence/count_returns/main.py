"""Exact actual count-return and bounded-forward-context controls.

From the repository root: uv run --no-sync python <this path>.
Stdlib and tools only; no writes; full and --quick have the same scope.
Normally finishes in seconds to tens of seconds. Checks all ordered pairs
of binary words of equal length 1..7 for the carry/first-mismatch law;
24 positive closed-excursion completions and 16 forward-repair completions
with whole-future pd certificates; 33 mandatory positive old events,
six signed old events, and selections strictly beyond L886's exact halo.
The finite controls do not certify infinite recurrence, a lift ceiling on
one divergent orbit, a source theorem, or a DEEP exclusion. A convergence
cap is an exit-determining guard, not an absence certificate.
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import product
from pathlib import Path
from typing import NamedTuple

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def step(value: int) -> int:
    """Use the actual positive shortcut branch."""
    return (3 * value + 1) // 2 if value % 2 else value // 2


def orbit(seed: int, length: int) -> list[int]:
    """Include the endpoint of a literal finite orbit."""
    values = [seed]
    for _ in range(length):
        values.append(step(values[-1]))
    return values


def carry(word: tuple[int, ...]) -> int:
    """Compose independently of endpoint subtraction."""
    result = 0
    for i, bit in enumerate(word):
        result = 3**bit * result + bit * (1 << i)
    return result


def valuation(value: int) -> int:
    """Compute the finite 2-adic valuation of a nonzero signed integer."""
    if not value:
        raise ValueError('zero has no finite valuation')
    value = abs(value)
    return (value & -value).bit_length() - 1


def mechanical(length: int, weight: int) -> tuple[int, ...]:
    """Use the canonical one-position convention of the consumer."""
    positions = {i * length // weight for i in range(weight)}
    return tuple(int(i in positions) for i in range(length))


def completion(word: tuple[int, ...], extra: int) -> list[int]:
    """Construct a padded positive realization; guards are checked separately."""
    total = len(word) + 3 * sum(word) + extra
    seed = -carry(word) * pow(3 ** sum(word), -1, 1 << total) % (1 << total)
    return orbit(seed, total)


def completion_guards(values: list[int], word: tuple[int, ...]) -> bool:
    """Check every prescribed bit, the endpoint, and the positive domain."""
    total, weight = len(values) - 1, sum(word)
    return (
        total >= len(word) + 3 * weight
        and 0 < values[0] < 1 << total
        and min(values) > 0
        and tuple(x % 2 for x in values[:-1]) == word + (0,) * (total - len(word))
        and 1 <= values[-1] <= 3**weight
    )


def full_pd_zero(values: list[int], prefix_length: int) -> bool:
    """Certify the infinite future using the universal endpoint inequality."""
    total = len(values) - 1
    return (
        valuation(values[0] + 1) == 1
        and all(3 * valuation(x + 1) - 2 * t <= 3 for t, x in enumerate(values))
        and (values[-1] + 1) ** 3 < 1 << (2 * (total - prefix_length))
        and 27 < 32
    )


class Excursion(NamedTuple):
    """The first closed critical excursion after the specified lower time."""

    start: int
    end: int
    weight: int
    defect: int
    max_match: int
    gap_bits_minus_period: int
    transport: bool
    closed: bool


def select_excursion(
    values: list[int], after: int, period: int, lower_weight: int
) -> Excursion | None:
    """Select by actual counts only; no parity or value success is selected."""
    bits = [x % 2 for x in values[:-1]]
    prefix = [0]
    for bit in bits:
        prefix.append(prefix[-1] + bit)
    counts = [prefix[t + period] - prefix[t] for t in range(len(bits) - period + 1)]
    start = None
    for t in range(after, len(counts) - 1):
        if (
            start is None
            and counts[t] == lower_weight + 1
            and counts[t + 1] == lower_weight
        ):
            start = t
        elif (
            start is not None
            and counts[t] == lower_weight
            and counts[t + 1] == lower_weight + 1
        ):
            end = t + 1
            left = tuple(bits[start:end])
            right = tuple(bits[start + period : end + period])
            weight = sum(left)
            defect = carry(right) - carry(left)
            gaps = [values[s + period] - values[s] for s in range(start, end + 1)]
            if any(gap == 0 for gap in gaps):
                raise ValueError('a retained selected excursion has a repeated value')
            transport = (
                sum(right) == weight
                and (1 << (end - start)) * gaps[-1] == 3**weight * gaps[0] + defect
            )
            closed = (
                counts[start] == counts[end] == lower_weight + 1
                and all(counts[s] <= lower_weight for s in range(start + 1, end))
                and left[0] == 1
                and right[0] == 0
            )
            return Excursion(
                start,
                end,
                weight,
                defect,
                max(valuation(gap) for gap in gaps),
                min(abs(gap) for gap in gaps).bit_length() - period,
                transport,
                closed,
            )
    return None


def check_precision(checks: Checker) -> None:
    """Independent carries must encode the actual first differing bit."""
    good = True
    count = 0
    for length in range(1, 8):
        words = list(product((0, 1), repeat=length))
        data = [(word, sum(word), carry(word)) for word in words]
        for left, jl, cl in data:
            for right, jr, cr in data:
                difference = 3**jl * cr - 3**jr * cl
                if left == right:
                    good &= difference == 0
                else:
                    first = next(i for i in range(length) if left[i] != right[i])
                    good &= difference != 0 and valuation(difference) == first
                count += 1
    checks.check(
        '21844 ordered word pairs retain their first mismatch in normalized carry',
        good and count == 21844,
    )


def check_completed_excursions(checks: Checker, cases: dict) -> None:
    """Check the entire closed interval, not only its two crossings."""
    actual = pd = transport = large = unmatched = True
    count = 0
    for p, k in cases['excursion_cells']:
        j, zeros = k + 1, (3 * (k + 1) + 1) // 2
        actual &= k >= 2 and p - k >= 2 and 3**k < 1 << p < 3 ** (k + 1)
        body = (1,) * j + (0,) * (p - k)
        word = (1,) + (0,) * zeros + body * 2
        start, length = zeros + 1, j + 1
        for extra in cases['padding_extras']:
            values = completion(word, extra)
            actual &= completion_guards(values, word)
            pd &= full_pd_zero(values, len(word))
            selected = select_excursion(values, 0, p, k)
            if selected is None:
                transport = False
                continue
            transport &= (
                selected.start == start
                and selected.end == start + length
                and selected.weight == j
                and selected.defect == 3**j - 2**j
                and selected.transport
                and selected.closed
            )
            bits = [x % 2 for x in values[:-1]]
            for t in range(start, start + length + 1):
                gap = values[t + p] - values[t]
                large &= abs(gap) > 1 << p
                large &= (gap > 0) == (t in (start, start + length))
                if gap == 0:
                    unmatched = False
                    continue
                match = valuation(gap)
                unmatched &= match < p
                unmatched &= all(bits[t + i] == bits[t + p + i] for i in range(match))
                unmatched &= bits[t + match] != bits[t + p + match]
            count += 1
    checks.check(
        '24 clustered-word completions are literal positive actual prefixes',
        actual and count == 24,
    )
    checks.check('all 24 excursion controls have whole-future depth-one pd at zero', pd)
    checks.check(
        'the first closed excursion retains the exact nonzero carry defect', transport
    )
    checks.check(
        'every point in every completed excursion misses the bound-one scale', large
    )
    checks.check(
        'no point in those complete excursions has a physical P-match', unmatched
    )


def check_forward_repairs(checks: Checker, cases: dict) -> None:
    """Repair both winding and physical parity, while retaining the lost size."""
    actual = pd = retimed = lifts = phase = True
    count = 0
    for p, weight in cases['forward_cells']:
        word = mechanical(p, weight)
        actual &= 3 * weight < 2 * p < 4 * weight and word[-2:] == (1, 0)
        phase &= (1 << (40 * p - 1)) < 3 ** (40 * weight) < (1 << (40 * p + 1))
        prefix = (1, 0, 0, 0, 1, 0, 0) + word * 2
        for extra in cases['padding_extras']:
            values = completion(prefix, extra)
            actual &= completion_guards(values, prefix)
            pd &= full_pd_zero(values, len(prefix))
            u, v, s, t = 4, p + 5, 7, p + 7
            bits = [x % 2 for x in values[:-1]]
            numerator = ((1 << p) - 3**weight) * values[s] - carry(word)
            lift, remainder = divmod(numerator, 1 << (2 * p))
            retimed &= (
                values[u] % 2 == values[v] % 2 == 1
                and v - u == p + 1
                and sum(bits[u:v]) == weight
                and sum(bits[u:s]) == sum(bits[v:t]) == 1
                and valuation(values[u] - values[v]) == 2
                and bits[s : s + p] == bits[t : t + p] == list(word)
                and bits[s + 2 * p] == 0
                and valuation(values[s] - values[t]) == p
            )
            lifts &= (
                remainder == 0
                and lift % 2 == 1
                and abs(lift) > 1
                and (1 << p) * lift == values[s] - values[t]
                and (1 << (p + 3)) * lift == 3 * (values[u] - 2 * values[v]) - 1
                and (lift > 0) == ((1 << p) > 3**weight)
            )
            folded = Fraction(2 * values[v], values[u])
            phase &= abs(folded - 1) < Fraction(1, 50)
            count += 1
    phase &= all(
        (1 << lower) < 3**exponent < (1 << upper)
        for exponent, lower, upper in ((8, 9, 15), (16, 25, 31), (24, 33, 39))
    )
    checks.check(
        '16 forward-repair completions keep the actual 100 and mechanical square',
        actual and count == 16,
    )
    checks.check('all 16 forward-repair controls have whole-future depth-one pd', pd)
    checks.check(
        'forward offsets three and two repair winding one and the physical match',
        retimed,
    )
    checks.check(
        'the same signed lifts obey the folded-gap formula and exceed one', lifts
    )
    checks.check(
        'exact powers certify the near-critical and bounded-context error ranges', phase
    )

    seed = cases['explicit_forward']['seed']
    values = orbit(seed, 41)
    word = mechanical(19, 12)
    expected = cases['explicit_forward']
    checks.check(
        'the explicit forward repair has its pinned actual values and signed lift',
        tuple(x % 2 for x in values[:-1]) == (1, 0, 0) + word * 2
        and [values[3], values[20], values[22]] == expected['values_at_3_20_22']
        and Fraction(values[3] - values[22], 1 << 19) == expected['lift']
        and valuation(values[0] - values[20]) == 2
        and valuation(values[3] - values[22]) == 20,
    )


def convergent_trace(seed: int) -> list[int]:
    """The extra cycle points cover every tested window crossing cycle entry."""
    values = [seed]
    while values[-1] != 1 and len(values) <= 200000:
        values.append(step(values[-1]))
    if values[-1] != 1:
        raise RuntimeError('retained convergence cap exhausted')
    values.extend(orbit(1, 40)[1:])
    return values


def pin(data: Excursion | None) -> list[int] | None:
    """Small exact reading of a selected interval; identities are also checked."""
    if data is None:
        return None
    return [
        data.start,
        data.end,
        data.weight,
        data.max_match,
        data.gap_bits_minus_period,
    ]


def check_old_controls(checks: Checker, inherited: dict, cases: dict) -> None:
    """Consume every mandatory family without claiming independent samples."""
    examples = []
    for r in range(2, 9):
        for lift in range(1, 13):
            numerator = 23 + (1 << (5 * r)) * lift
            if numerator % 5 == 0:
                examples.append((f'small_{r}_{lift}', numerator // 5, 5 * r, False))
    checks.check(
        'all 17 inherited small positive events enter the new selector',
        len(examples) == 17,
    )
    for row in inherited['positive_return_census']:
        r = row['r']
        examples.append((f'maximal_{r}', (23 + (1 << (5 * r))) // 5, 5 * r, True))
    for r in (1, 5):
        for multiple in (1, 17, 10**6):
            lift = 1 + 10 * multiple
            examples.append(
                (
                    f'unbounded_{r}_{multiple}',
                    (23 + (1 << (5 * r)) * lift) // 5,
                    5 * r,
                    True,
                )
            )
    guards = identities = True
    pins = set(cases['positive_selected']) == {
        f'maximal_{row["r"]}' for row in inherited['positive_return_census']
    }
    count = 0
    for name, seed, end, maximal in examples:
        values = convergent_trace(seed)
        guards &= tuple(x % 2 for x in values[:end]) == (1, 1, 0, 1, 0) * (end // 5)
        if maximal:
            guards &= values[end] % 2 == 0 and valuation(5 * seed - 23) == end
        selected = []
        for p, k in cases['selected_lags']:
            data = select_excursion(values, end, p, k)
            if data is not None:
                identities &= data.transport and data.closed and data.defect % 2 == 1
            selected.append(pin(data))
            count += 1
        if name in cases['positive_selected']:
            pins &= selected == cases['positive_selected'][name]
    checks.check(
        '33 positive old-event controls keep their literal prefixes and maximality',
        guards and len(examples) == 33,
    )
    checks.check(
        '66 fixed-lag positive selections retain the whole carry transport',
        identities and count == 66,
    )
    checks.check(
        'all ten maximal positive controls match their selected interval pins', pins
    )

    guards = identities = pins = no_match = True
    for row, expected in zip(
        inherited['signed_parents'], cases['signed_selected'], strict=True
    ):
        r, lift = row['r'], row['lift']
        seed, rem = divmod(1568693 + (1 << (19 * r)) * lift, -7153)
        if rem or seed <= 0:
            raise ArithmeticError('invalid inherited signed control')
        values = convergent_trace(seed)
        guards &= len(values) - 41 == row['first_one']
        guards &= tuple(x % 2 for x in values[: 19 * r]) == mechanical(19, 12) * r
        selected = []
        for p, k in cases['selected_lags']:
            data = select_excursion(values, 19 * r, p, k)
            if data is None:
                identities = False
                continue
            identities &= data.transport and data.closed and data.defect % 2 == 1
            if p == 19:
                no_match &= data.max_match < p and data.gap_bits_minus_period > 5000
            selected.append(pin(data))
        pins &= selected == expected
    checks.check(
        'all six signed parents keep their actual words and certified terminal time',
        guards,
    )
    checks.check(
        'all twelve signed nonlocal selections preserve the actual transport',
        identities,
    )
    checks.check(
        'signed interval pins preserve the large gap and short physical match',
        pins and no_match,
    )

    a, k, r, halo = 1054, 665, 3, 131
    word = mechanical(a, k)
    cp, delta = carry(word), (1 << a) - 3**k
    modulus = 1 << (r * a)
    old_seed = cp * pow(delta, -1, modulus) % modulus + modulus
    right = r * a + 2 * halo
    values = orbit(old_seed << halo, right + 2000)
    exponent = a // 2 - 9 - 2 * halo
    certificate = (
        exponent >= 0
        and (1 << exponent) >= 2160 * 2 * (3 * (a + halo)) ** 15
        and (1 << (a - 2)) <= 3**k <= (1 << (a + 2))
        and tuple(x % 2 for x in values[halo : halo + r * a]) == word * r
        and abs((delta * old_seed - cp) // modulus) > 1
    )
    selected = []
    outside = True
    for p, lower in cases['selected_lags']:
        data = select_excursion(values, right + 1, p, lower)
        if data is None:
            outside = False
            continue
        outside &= data.start > right and data.end + p < len(values)
        outside &= data.transport and data.closed and data.defect % 2 == 1
        selected.append(pin(data))
    checks.check(
        'the large control retains the exact L886 halo certificate and lift range',
        certificate,
    )
    checks.check(
        'both new selected intervals lie wholly beyond the L886 halo',
        outside and selected == cases['halo_selected'],
    )


def run_checks(checks: Checker) -> None:
    """The owning entry point runs this same full probe."""
    inherited = json.loads((HERE.parent / 'assets/control_cases.json').read_text())
    cases = json.loads((HERE / 'assets/cases.json').read_text())
    check_precision(checks)
    check_completed_excursions(checks, cases)
    check_forward_repairs(checks, cases)
    check_old_controls(checks, inherited, cases)


def main() -> int:
    """Keep all theorem checks active under Python -O."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    run_checks(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
