"""Exact ordinary arithmetic, complete envelopes, and checker state."""

import json
import sys
from pathlib import Path

from tools import Checker

sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "output"
ASSETS = json.loads((HERE / "assets/words.json").read_text())
CHECKER = Checker(quiet=True)


def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise RuntimeError(label)


def trace(n):
    need(isinstance(n, int) and n > 0, "positive ordinary source")
    xs = [n]
    odds = [0]
    while xs[-1] != 1:
        if len(xs) >= 200000:
            need(False, "complete finite fixture trajectory ceiling")
        x = xs[-1]
        xs.append((3 * x + 1) // 2 if x % 2 else x // 2)
        odds.append(odds[-1] + x % 2)
    depths = [0] * len(xs)
    depths[-1] = 3
    for t in range(len(xs) - 2, -1, -1):
        z = xs[t] + 1
        d = (z & -z).bit_length() - 1
        depths[t] = max(3 * d, depths[t + 1] - 2)
    return xs, odds, depths


def data(word, q=3, sign=1):
    need(set(word) <= set("01"), "binary affine word")
    carry = 0
    for i, bit in enumerate(word):
        if bit == "1":
            carry = q * carry + sign * 2**i
    return len(word), word.count("1"), carry


def step(j, C, f):
    need(j >= 0 and f in (0, 1), "nonnegative exponent and literal bit")
    e = 1 - C % 2
    jp = j + f - e
    need(jp >= 0, "nonnegative exponent inside chosen excursion")
    numerator = 3**f * C + 206 * f - (1 - e) * 3 ** (j + f)
    need(numerator % 2 == 0, "binary residual guard")
    return jp, numerator // 2, e


def v2(n):
    need(n != 0, "finite valuation")
    return (abs(n) & -abs(n)).bit_length() - 1


def clear(j, C, powers, words=False):
    N = 0
    out = []
    while j:
        if C % 2 == 0:
            r = min(j, v2(C))
            C >>= r
            j -= r
            N += r
            if words:
                out.append("1" * r)
        else:
            r = v2(C + powers[j])
            C = ((C + powers[j]) >> r) - powers[j]
            N += r
            if words:
                out.append("0" * r)
    return N, -C - 207, "".join(out)
