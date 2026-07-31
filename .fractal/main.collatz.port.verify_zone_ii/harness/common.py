"""Fresh exact-arithmetic helpers for the Zone-II verifier harness.

This file is intentionally independent of the frozen author's Python modules.
Only constants and definitions stated on the frozen card are transcribed.
"""

from __future__ import annotations

import json
import math
from functools import lru_cache
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


SPINE = (
    (3, 2),
    (5, 3),
    (8, 5),
    (19, 12),
    (27, 17),
    (46, 29),
    (65, 41),
    (84, 53),
    (149, 94),
)

PERIODS = {
    3: 1_705,
    4: 1_001_140,
    5: 36_215_055_468,
    6: 3_433_941_554_912_820,
    7: 1_146_192_361_748_037_144_810,
    8: 2_972_579_209_075_347_833_611_109_660_239_857_759_816,
}

PERIOD_FACTORS = {
    3: {5: 1, 11: 1, 31: 1},
    4: {2: 2, 5: 1, 7: 1, 7_151: 1},
    5: {2: 2, 3: 2, 821: 1, 1_225_303: 1},
    6: {2: 2, 3: 2, 5: 1, 7: 3, 23: 1, 37: 1, 953: 1, 68_581: 1},
    7: {
        2: 1,
        3: 2,
        5: 1,
        137: 1,
        233: 1,
        379: 1,
        439: 1,
        2_397_920_509: 1,
    },
    8: {
        2: 3,
        3: 1,
        7: 2,
        17: 1,
        59: 1,
        97: 1,
        883: 1,
        3_851: 1,
        6_491: 1,
        7_621: 1,
        88_177: 1,
        1_751_621_773_151: 1,
    },
}

CONDUCTOR_FACTORS = {
    5: {39_409: 1, 44_110_909: 1},
    6: {19: 1, 29: 1, 17_021: 1, 44_835_377_399: 1},
    7: {11: 1, 467: 1, 11_979_433: 1, 657_030_219_467: 1},
    8: {
        7: 3,
        30_809: 1,
        1_765_553: 1,
        1_009_273_943: 1,
        353_617_911_534_038_093_791: 1,
    },
}

EXPECTED_Q = {
    3: [1, 5, 13, 139],
    4: [1, 5, 13, 139, 7_153],
    5: [1, 5, 13, 139, 7_153, 5_077_565],
    6: [1, 5, 13, 139, 7_153, 5_077_565, 1_738_366_812_781],
    7: [
        1,
        5,
        13,
        139,
        7_153,
        5_077_565,
        1_738_366_812_781,
        420_491_770_248_316_829,
    ],
    8: [
        1,
        5,
        13,
        139,
        7_153,
        5_077_565,
        1_738_366_812_781,
        420_491_770_248_316_829,
        40_432_553_845_953_101_497_907,
    ],
}

EXPECTED_RHO = {3: 17, 4: 36, 5: 63, 6: 100, 7: 134, 8: 218}


def conductor(k: int) -> int:
    a, b = SPINE[k]
    return abs((1 << a) - 3**b)


def ceil_log2(n: int) -> int:
    if n <= 0:
        raise ValueError(n)
    return (n - 1).bit_length()


def ceil_div(a: int, b: int) -> int:
    if a < 0 or b <= 0:
        raise ValueError((a, b))
    return (a + b - 1) // b


def cyclic_distance(a: int, b: int, period: int) -> int:
    d = (a - b) % period
    return min(d, period - d)


def primitive_constants(k: int) -> list[int]:
    values = {1}
    for i in range(1, k):
        d = conductor(i)
        if d > 1:
            values.add(d)
    for i in range(1, k + 1):
        da = SPINE[i][0] - SPINE[i - 1][0]
        db = SPINE[i][1] - SPINE[i - 1][1]
        q = abs((1 << da) - 3**db)
        if q > 1:
            values.add(q)
    return sorted(values)


def has_mediant_translate(k: int) -> bool:
    step = (
        SPINE[k][0] - SPINE[k - 1][0],
        SPINE[k][1] - SPINE[k - 1][1],
    )
    return step in SPINE[:k]


def factor_product(factors: dict[int, int]) -> int:
    product = 1
    for p, e in factors.items():
        product *= p**e
    return product


def is_prime_by_trial(n: int) -> bool:
    """Deterministic trial-division proof, used only for modest period factors."""

    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def certify_period(k: int) -> None:
    """Certify the exact order from a fully factored proposed order."""

    d = conductor(k)
    period = PERIODS[k]
    factors = PERIOD_FACTORS[k]
    assert factor_product(factors) == period
    assert all(is_prime_by_trial(q) for q in factors)
    assert pow(2, period, d) == 1
    assert all(pow(2, period // q, d) != 1 for q in factors)


@lru_cache(maxsize=6)
def raw_anchor_values(k: int) -> set[int]:
    """All unit raw anchor values, before the optional mediant translate."""

    d = conductor(k)
    K = SPINE[k][1]
    values: set[int] = set()
    for q in primitive_constants(k):
        if math.gcd(q, d) != 1:
            continue
        power3 = 1
        for _ in range(K):
            values.add(q * power3 % d)
            values.add((-q * power3) % d)
            power3 = power3 * 3 % d
    return values


@lru_cache(maxsize=6)
def anchor_values(k: int) -> set[int]:
    d = conductor(k)
    values = set(raw_anchor_values(k))
    if has_mediant_translate(k):
        shift = pow(2, -SPINE[k - 1][0], d)
        values |= {value * shift % d for value in tuple(values)}
    return values


@lru_cache(maxsize=4)
def zone_i_value_cover(k: int) -> set[int]:
    """Value-space cover, used only for the four finite S2 certificates."""

    d = conductor(k)
    rho = ceil_log2(d * conductor(k - 1))
    covered: set[int] = set()
    for anchor in anchor_values(k):
        value = anchor
        for _ in range(rho + 1):
            covered.add(value)
            value = value * 2 % d
        value = anchor
        inv2 = pow(2, -1, d)
        for _ in range(rho + 1):
            covered.add(value)
            value = value * inv2 % d
    return covered


@dataclass
class SmallCoset:
    key: int
    origin: int
    hover_labels: list[tuple[int, int]]
    values: list[int]
    anchors: set[int]
    zone_i: bytearray


@dataclass
class SmallCoordinate:
    k: int
    d: int
    period: int
    rho: int
    cosets: list[SmallCoset]


@lru_cache(maxsize=2)
def small_coordinate(k: int) -> SmallCoordinate:
    """Straightforward construction for k=3,4, for non-disjoint attack legs."""

    if k not in (3, 4):
        raise ValueError(k)
    d = conductor(k)
    certify_period(k)
    period = PERIODS[k]
    H: list[int] = []
    value = 1
    for _ in range(period):
        H.append(value)
        value = value * 2 % d
    assert value == 1 and len(set(H)) == period
    hlog = {value: t for t, value in enumerate(H)}

    # Least positive quotient representatives.
    phi = sum(1 for x in range(1, d) if math.gcd(x, d) == 1)
    quotient_index = phi // period
    keys: list[int] = []
    candidate = 1
    while len(keys) < quotient_index:
        if math.gcd(candidate, d) == 1 and all(
            candidate * pow(key, -1, d) % d not in hlog for key in keys
        ):
            keys.append(candidate)
        candidate += 1

    labels = {key: [] for key in keys}
    inv_prev = pow(conductor(k - 1), -1, d)
    for sign in (1, -1):
        for beta in range(SPINE[k][1]):
            hover = sign * pow(3, beta, d) * inv_prev % d
            matches = [
                key
                for key in keys
                if hover * pow(key, -1, d) % d in hlog
            ]
            assert len(matches) == 1
            labels[matches[0]].append((sign, beta))

    origins: dict[int, int] = {}
    for key in keys:
        if labels[key]:
            sign, beta = min(
                labels[key], key=lambda pair: (0 if pair[0] == 1 else 1, pair[1])
            )
            origins[key] = sign * pow(3, beta, d) * inv_prev % d
        else:
            origins[key] = key

    raw = raw_anchor_values(k)
    all_values = anchor_values(k)
    cosets: list[SmallCoset] = []
    rho = ceil_log2(d * conductor(k - 1))
    for key in keys:
        origin = origins[key]
        values = [origin * h % d for h in H]
        assert min(values) == key
        lookup = {value: t for t, value in enumerate(values)}
        anchors = {lookup[value] for value in all_values if value in lookup}
        assert anchors
        zone_i = bytearray(period)
        for anchor in anchors:
            for delta in range(-rho, rho + 1):
                zone_i[(anchor + delta) % period] = 1
        # Raw/translated cardinality is checked separately to catch a shift error.
        raw_offsets = {lookup[value] for value in raw if value in lookup}
        if has_mediant_translate(k):
            expected = raw_offsets | {
                (t - SPINE[k - 1][0]) % period for t in raw_offsets
            }
            assert anchors == expected
        else:
            assert anchors == raw_offsets
        cosets.append(
            SmallCoset(key, origin, labels[key], values, anchors, zone_i)
        )
    return SmallCoordinate(k, d, period, rho, cosets)


def inverse_doubling_stream(origin: int, d: int, max_steps: int) -> list[int]:
    """Sequential binary long-division stream, not a forward coset walk."""

    values: list[int] = []
    value = origin
    for _ in range(max_steps):
        assert 0 < value < d
        values.append(value)
        value = (value + (value & 1) * d) // 2
        if value == origin:
            break
    else:
        raise AssertionError(("inverse stream did not close", d, max_steps))
    assert len(values) == len(set(values))
    return values


class PohligHellman:
    """Complete Pohlig--Hellman/CRT dlog, with direct prime-order tables.

    This intentionally uses neither a baby/giant decomposition nor an orbit
    enumeration. A returned exponent is independently certified by modular
    exponentiation; ``None`` follows only after all complete prime-order
    tables and CRT reconstruction fail the final certificate.
    """

    def __init__(
        self, modulus: int, generator: int, order: int, factors: dict[int, int]
    ) -> None:
        self.modulus = modulus
        self.generator = generator
        self.order = order
        self.factors = factors
        assert factor_product(factors) == order
        assert pow(generator, order, modulus) == 1
        assert all(pow(generator, order // q, modulus) != 1 for q in factors)
        self.tables: dict[int, dict[int, int]] = {}
        for q in factors:
            gamma = pow(generator, order // q, modulus)
            table: dict[int, int] = {}
            value = 1
            for digit in range(q):
                if value in table:
                    raise AssertionError(("short prime-order table", q, digit))
                table[value] = digit
                value = value * gamma % modulus
            assert value == 1 and len(table) == q
            self.tables[q] = table

    def dlog(self, target: int) -> int | None:
        residues: list[tuple[int, int]] = []
        target %= self.modulus
        for q, exponent in self.factors.items():
            x = 0
            q_power = 1
            table = self.tables[q]
            for digit_index in range(exponent):
                adjusted = target * pow(self.generator, -x, self.modulus)
                adjusted %= self.modulus
                power = self.order // (q ** (digit_index + 1))
                digit_value = pow(adjusted, power, self.modulus)
                digit = table.get(digit_value)
                if digit is None:
                    return None
                x += digit * q_power
                q_power *= q
            residues.append((x, q_power))

        answer = 0
        for residue, modulus in residues:
            cofactor = self.order // modulus
            answer += residue * cofactor * pow(cofactor, -1, modulus)
        answer %= self.order
        if pow(self.generator, answer, self.modulus) != target:
            return None
        return answer


def verify_pocklington_fixture(path: Path) -> tuple[int, int]:
    """Verify all complete-factorization Pocklington certificates in a fixture."""

    data = json.loads(path.read_text())
    records = {int(n): record for n, record in data["records"].items()}
    proven: set[int] = set()

    def verify(n: int) -> None:
        if n in proven:
            return
        record = records[n]
        assert record["n"] == n
        if n == 2:
            assert record["factors"] == [] and record["witnesses"] == []
            proven.add(n)
            return
        product = 1
        prime_divisors: set[int] = set()
        for q, exponent in record["factors"]:
            verify(q)
            product *= q**exponent
            prime_divisors.add(q)
        assert product == n - 1
        assert product > math.isqrt(n)
        witnesses = dict(record["witnesses"])
        assert set(witnesses) == prime_divisors
        for q, witness in witnesses.items():
            assert pow(witness, n - 1, n) == 1
            assert (
                math.gcd(pow(witness, (n - 1) // q, n) - 1, n) == 1
            )
        proven.add(n)

    for root in data["roots"]:
        verify(root)
    return len(data["roots"]), len(proven)


def format_result(
    component: str,
    status: str,
    claim: str,
    detail: str,
    falsifier: str,
) -> str:
    if status not in {"CORROBORATED", "REFUTED"}:
        raise ValueError(status)
    return (
        f"{component} {status}: {claim}\n"
        f"  detail: {detail}\n"
        f"  failing input: {falsifier}"
    )


def nearest_distance(offset: int, anchors: Iterable[int], period: int) -> int:
    return min(cyclic_distance(offset, anchor, period) for anchor in anchors)
