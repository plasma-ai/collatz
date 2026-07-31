#!/usr/bin/env python3
"""Exact finite-word tools for the (H)-cap probes.

All verdict comparisons involving alpha = log_2(3) use a rigorous rational
interval obtained from the positive atanh series for logarithms.  Decimal
strings are reading aids only.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, getcontext
from fractions import Fraction
from functools import lru_cache
from math import ceil, log2
from pathlib import Path
from typing import Iterable


def ln_interval(x: int, terms: int = 90) -> tuple[Fraction, Fraction]:
    """Rigorous interval for ln(x), x > 0, by the atanh series."""
    y = Fraction(x - 1, x + 1)
    total = Fraction(0)
    power = y
    y2 = y * y
    for k in range(terms):
        total += 2 * power / (2 * k + 1)
        power *= y2
    # Remaining denominators are >= 2*terms+1.
    remainder = 2 * power / ((2 * terms + 1) * (1 - y2))
    return total, total + remainder


@lru_cache(maxsize=None)
def log2_3_interval(terms: int = 90) -> tuple[Fraction, Fraction]:
    l3, u3 = ln_interval(3, terms)
    l2, u2 = ln_interval(2, terms)
    return l3 / u2, u3 / l2


def sign_linear(a: int, b: int) -> int:
    """Sign of a*log_2(3) - b, exactly."""
    if a == 0:
        return (b < 0) - (b > 0)
    lo, hi = log2_3_interval()
    if a > 0:
        lower, upper = a * lo - b, a * hi - b
    else:
        lower, upper = a * hi - b, a * lo - b
    if lower > 0:
        return 1
    if upper < 0:
        return -1
    # This fallback is exact and handles a pathologically close comparison.
    left = pow(3, max(a, 0)) * pow(2, max(-b, 0))
    right = pow(3, max(-a, 0)) * pow(2, max(b, 0))
    return (left > right) - (left < right)


def compare_scores(x: tuple[int, int], y: tuple[int, int]) -> int:
    """Compare x[0]*alpha-x[1] with y[0]*alpha-y[1]."""
    return sign_linear(x[0] - y[0], x[1] - y[1])


@dataclass(frozen=True)
class Excess:
    ones: int
    length: int
    start: int
    end: int

    def interval(self) -> tuple[Fraction, Fraction]:
        lo, hi = log2_3_interval()
        return self.ones * lo - self.length, self.ones * hi - self.length

    def json(self) -> dict[str, object]:
        lo, hi = self.interval()
        getcontext().prec = 24
        dlo = Decimal(lo.numerator) / Decimal(lo.denominator)
        dhi = Decimal(hi.numerator) / Decimal(hi.denominator)
        return {
            "ones": self.ones,
            "length": self.length,
            "start": self.start,
            "end": self.end,
            "exact_form": f"{self.ones}*log2(3)-{self.length}",
            "lower_fraction": f"{lo.numerator}/{lo.denominator}",
            "upper_fraction": f"{hi.numerator}/{hi.denominator}",
            "decimal_interval": [str(dlo), str(dhi)],
        }


def max_window_excess(word: bytes, stop: int | None = None) -> Excess:
    """Maximum of ones*log2(3)-length over all windows in word[:stop]."""
    if stop is None:
        stop = len(word)
    stop = min(stop, len(word))
    min_score = (0, 0)
    min_index = 0
    ones = 0
    best = Excess(0, 0, 0, 0)
    for j, bit in enumerate(word[:stop], start=1):
        ones += bit
        current = (ones, j)
        cand = (current[0] - min_score[0], current[1] - min_score[1])
        if compare_scores(cand, (best.ones, best.length)) > 0:
            best = Excess(cand[0], cand[1], min_index, j)
        if compare_scores(current, min_score) < 0:
            min_score = current
            min_index = j
    return best


def de_bruijn_cycle(order: int) -> tuple[int, ...]:
    """Canonical binary de Bruijn cycle (FKM algorithm)."""
    if order < 1:
        raise ValueError("order must be positive")
    a = [0] * (2 * order + 1)
    sequence: list[int] = []

    def db(t: int, p: int) -> None:
        if t > order:
            if order % p == 0:
                sequence.extend(a[1 : p + 1])
            return
        a[t] = a[t - p]
        db(t + 1, p)
        for value in range(a[t - p] + 1, 2):
            a[t] = value
            db(t + 1, t)

    db(1, 1)
    assert len(sequence) == 1 << order
    return tuple(sequence)


def depth(i: int) -> int:
    return ceil(log2(i + 2)) + 20


def control_bit(i: int) -> int:
    d = depth(i)
    if d <= 22:
        return 0
    q = d - 22
    start = (1 << (d - 21)) - 1
    offset = i - start
    cycle = de_bruijn_cycle(q)
    return cycle[offset % len(cycle)]


@dataclass(frozen=True)
class Block:
    i: int
    start: int
    ones_before: int
    depth: int
    m: int
    control: int
    length: int
    boundary_num: int
    boundary_den: int


def greedy_word(min_length: int, coded: bool) -> tuple[bytes, list[Block]]:
    """Generate full greedy blocks until at least min_length letters exist."""
    letters = bytearray()
    records: list[Block] = []
    i = 0
    n = 0
    ones = 0
    # Exact P at the current boundary.
    num = 1
    den = 1
    while len(letters) < min_length:
        d = depth(i)
        # Ratio after 1^d and the leading zero.
        a = num * pow(3, d)
        b = den << (d + 1)
        m = 0
        while a * 3 >= b * 8:
            a *= 3
            b *= 8
            m += 1
        bit = control_bit(i) if coded else 0
        if m < 1:
            raise AssertionError((i, d, m))
        cell = b"\x01\x00\x00" if bit == 0 else b"\x00\x01\x00"
        block_word = b"\x01" * d + b"\x00" + cell + b"\x01\x00\x00" * (m - 1)
        block = Block(
            i=i,
            start=n,
            ones_before=ones,
            depth=d,
            m=m,
            control=bit,
            length=len(block_word),
            boundary_num=num,
            boundary_den=den,
        )
        records.append(block)
        letters.extend(block_word)
        n += len(block_word)
        ones += d + m
        num, den = a, b
        # Exact greedy boundary band 1 <= P < 8/3.
        assert den <= num and 3 * num < 8 * den
        i += 1
    return bytes(letters), records


def factor_first_occurrences(word: bytes, k: int) -> dict[bytes, int]:
    first: dict[bytes, int] = {}
    for start in range(len(word) - k + 1):
        factor = word[start : start + k]
        first.setdefault(factor, start)
    return first


def local_template_language(k: int, coded: bool) -> set[bytes]:
    """The complete K-language when K <= 16 (segments have length > K)."""
    bits = (0, 1) if coded else (0,)
    factors: set[bytes] = set()
    for bit in bits:
        cell = b"\x01\x00\x00" if bit == 0 else b"\x00\x01\x00"
        gap = b"\x00" + cell + b"\x01\x00\x00" * (k + 3)
        synthetic = b"\x01" * (2 * k + 2) + gap + b"\x01" * (2 * k + 2)
        factors.update(
            synthetic[s : s + k] for s in range(len(synthetic) - k + 1)
        )
    return factors


def plateau_word(k: int, q: int) -> tuple[bytes, int]:
    """(10)^q, a linear de Bruijn word of order k, then an L614 tail."""
    cycle = bytes(de_bruijn_cycle(k))
    rich = cycle + cycle[: k - 1]
    prefix = b"\x01\x00" * q + rich
    letters = bytearray(prefix)
    d = max(4, k + 4)
    target = len(prefix) + 8 * k + 100
    while len(letters) < target:
        letters.extend(b"\x01" * d)
        letters.append(0)
        d += 1
    return bytes(letters), len(prefix)


def ratio_interval(excess: Excess, multiplier: int, denominator: int) -> list[str]:
    lo, hi = excess.interval()
    lo *= Fraction(multiplier, denominator)
    hi *= Fraction(multiplier, denominator)
    getcontext().prec = 20
    dlo = Decimal(lo.numerator) / Decimal(lo.denominator)
    dhi = Decimal(hi.numerator) / Decimal(hi.denominator)
    return [str(dlo), str(dhi)]

