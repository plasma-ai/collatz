"""Independent ordinary-letter replay of every newly priced polynomial."""

from __future__ import annotations

from digit_price import gd

check = gd.check
from pathlib import Path

import digit_price as dp

HERE = Path(__file__).resolve().parent


def letters():
    yield from (1, 1, 1, 0)
    i = 0
    while True:
        for _ in range(7 + 5 * i + dp.gd.eps(i)):
            yield 1
        yield 0
        for _ in range(5 + i):
            yield from (1, 1, 0, 1, 0)
        i += 1


def literal(bits):
    C = 0
    odd = 0
    mask = (1 << bits) - 1
    for t, parity in enumerate(letters()):
        if t == bits:
            break
        if parity:
            C = 3 * C + (1 << t)
            odd += 1
        if t % 128 == 127:
            C &= mask
    modulus = 1 << bits
    return -C * pow(pow(3, odd, modulus), -1, modulus) % modulus
