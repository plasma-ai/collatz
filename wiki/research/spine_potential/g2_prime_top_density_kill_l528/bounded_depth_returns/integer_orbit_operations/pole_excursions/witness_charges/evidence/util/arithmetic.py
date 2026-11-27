"""Exact words, ordinary histories and finite full-depth certificates."""

import json
from fractions import Fraction as F
from pathlib import Path

from tools import Checker

HERE = Path(__file__).resolve().parents[1]
WORDS = HERE.parents[1] / "complete_excursions/evidence/assets/words.json"
ASSETS = json.loads(WORDS.read_text())
W = ASSETS["words"]
Q = next(r for r in ASSETS["links"] if r["c0"] == -208)
R = next(r for r in ASSETS["links"] if r["c0"] == -200)
CHECKER = Checker(quiet=True)


def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise RuntimeError(label)


def data(word, q=3, sign=1):
    carry = 0
    for i, bit in enumerate(word):
        if bit == "1":
            carry = q * carry + sign * 2**i
    return len(word), word.count("1"), carry


def coefficients(iw, ow, c0, c1, q=3, sign=1):
    li, oi, ci = data(iw, q, sign)
    lo, oo, co = data(ow, q, sign)
    need(li == lo, "equal word lengths")
    pi, po = F(q**oi, 2**li), F(q**oo, 2**lo)
    return (po - pi) / 206, po * (-F(c0, 206) - 1) + F(co, 2**lo) - F(
        ci, 206 * 2**li
    ) + F(c1, 206) + 1


def link(row, q):
    return row["input"] + W["U"] * q + row["close"], row["output"] + W[
        "U"
    ] * q + "0" * len(row["close"])


def whole(p, closed=()):
    iw = (
        W["B"] + W["U"] * (65 + p) + W["EI"] + W["U"] * 12 + W["I"] + W["W19"] + W["Wz"]
    )
    ow = W["U"] * (65 + p) + W["EO"] + W["U"] * 12 + W["ZI"] + W["Z19"] + "0" * 47
    for row, q in [(R, 0)] + [(Q, k) for k in closed]:
        a, b = link(row, q)
        iw += a
        ow += b
    need(len(iw) == len(ow) + 36, "original clock stagger")
    return iw, ow


def burst(c, h):
    j, carry = 0, -c - 207
    iw, ow = "", ""

    def step(j, carry, f):
        e = 1 - carry % 2
        jp = j + f - e
        numerator = 3**f * carry + 206 * f - (1 - e) * 3 ** (j + f)
        need(jp >= 0 and numerator % 2 == 0, "actual residual transition guard")
        return jp, numerator // 2, str(e)

    for _ in range(h):
        j, carry, e = step(j, carry, 1)
        iw += e
        ow += "1"
    while j:
        j, carry, e = step(j, carry, 0)
        iw += e
        ow += "0"
        need(len(ow) < 20000, "finite clearing ceiling")
    return iw, ow, -carry - 207


def shadow(c, h):
    word = ""
    for _ in range(h + 1):
        word += str(c % 2)
        c = (3 * c + 1) // 2 if c % 2 else c // 2
    return word + str(1 - c % 2) + "1"


def envelopes(word):
    d, depth = 0, 0
    result = [0] * (len(word) + 1)
    for s in range(len(word) - 1, -1, -1):
        d = d + 1 if word[s] == "1" else 0
        depth = max(3 * d, depth - 2)
        result[s] = depth
    return result


def certified_prefix(n, length):
    need(isinstance(n, int) and n > 0, "ordinary positive source")
    xs, odds = [n], [0]
    for _ in range(length):
        z = xs[-1]
        xs.append((3 * z + 1) // 2 if z % 2 else z // 2)
        odds.append(odds[-1] + z % 2)
    z, elapsed, best = xs[-1], 0, 0
    while True:
        v = z + 1
        d = (v & -v).bit_length() - 1
        best = max(best, 3 * d - 2 * elapsed)
        exponent, upper_bits = 2 * elapsed + best, 3 * v.bit_length()
        certified = upper_bits <= exponent
        if not certified and upper_bits - 3 <= exponent:
            certified = v**3 <= 2**exponent
        if certified or z == 1:
            break
        z = (3 * z + 1) // 2 if z % 2 else z // 2
        elapsed += 1
        need(elapsed < 1000000, "finite height-certificate ceiling")
    depths = [0] * (length + 1)
    depths[-1] = best
    for s in range(length - 1, -1, -1):
        v = xs[s] + 1
        d = (v & -v).bit_length() - 1
        depths[s] = max(3 * d, depths[s + 1] - 2)
    return (
        xs,
        odds,
        depths,
        dict(tail_steps=elapsed, terminal_bits=z.bit_length(), full_D=best),
    )
