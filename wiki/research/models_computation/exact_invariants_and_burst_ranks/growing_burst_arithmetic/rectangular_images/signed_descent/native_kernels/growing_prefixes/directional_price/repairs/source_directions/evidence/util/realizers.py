"""Exact finite arithmetic; every obligation remains active under python -O."""
from checks import require
from pathlib import Path
from math import gcd
import json
import random
from filters import data
from jets import dot, jet, congruence, threshold, rank_mod
from windows import window

def realize(bits, p, q):
    R = p - q
    bank, qt = (0, 1)
    for bit in bits:
        bank = p * bank + R * bit * qt
        qt *= q
    y0 = -bank * pow(p ** len(bits), -1, qt) % qt
    mod, res = (115, 106) if p == 243 else (139, 0) if p == 2187 else (1, 0)
    if mod > 1:
        y0 += qt * ((res - y0) * pow(qt, -1, mod) % mod)
    if y0 == 0:
        y0 = qt * mod
    if p == 9:
        recover = lambda y: 2 * y - 5
        words = ('110', '101')
    elif p == 243:
        recover = lambda y: (36 * y - 251) // 115
        words = ('1110110', '1101110')
    else:
        recover = lambda y: 128 * (y // 139) - 17
        words = ('11110111000', '11110110100')
    y, x0 = (y0, recover(y0))
    x = x0
    require(x > 0, 'x > 0')
    full_bank, S, clock = (0, 0, 0)
    for bit in bits:
        require((p * y + R * bit) % q == 0, '(p * y + R * bit) % q == 0')
        y = (p * y + R * bit) // q
        for letter in words[bit]:
            require(x % 2 == int(letter), 'x % 2 == int(letter)')
            if x % 2:
                full_bank = 3 * full_bank + 2 ** clock
                S += 1
                x = (3 * x + 1) // 2
            else:
                x //= 2
            clock += 1
            require(2 ** clock * x == 3 ** S * x0 + full_bank, '2 ** clock * x == 3 ** S * x0 + full_bank')
            require(x > 0, 'x > 0')
        require(x == recover(y), 'x == recover(y)')
    return dict(normalized_source=str(y0), ordinary_source=str(x0), terminal_source=str(x), original_bank=str(full_bank), original_clock=clock, original_odd_count=S)
