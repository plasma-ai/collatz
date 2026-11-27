"""Exact source reconstruction and shared, optimization-safe obligations."""

from fractions import Fraction
from math import gcd
from pathlib import Path
import json
import sys

sys.set_int_max_str_digits(0)
EVIDENCE = Path(__file__).resolve().parent.parent
OWNER = EVIDENCE.parent
BASE = OWNER.parent
ASSETS = EVIDENCE / "assets"
OUTPUT = EVIDENCE / "output"
OUTPUT.mkdir(exist_ok=True)
DATA = BASE / "height_rotation/evidence/assets/sources.json"
TEMPLATES = BASE / "residue_circuit_selection/closed_source_images/evidence/assets/shift_saturation.json"


def require(condition, message="exact obligation"):
    if not condition:
        raise AssertionError(message)


def read(path):
    return json.loads(path.read_text())


def bits_to_word(bits):
    start = next(i for i, b in enumerate(bits) if b)
    bits = bits[start:] + bits[:start]
    starts = [i for i, b in enumerate(bits) if b]
    return tuple(starts[j + 1] - starts[j] for j in range(len(starts) - 1)) + (len(bits) - starts[-1],)


def numerator(word, mu=3):
    s = b = 0
    for a in word:
        require(type(a) is int and a >= 1, "positive integer exponent")
        s = mu * s + 2**b
        b += a
    return s


def label_numerators(word, mu=3, c=1):
    denominator = 2 ** sum(word) - mu ** len(word)
    require(denominator != 0, "nonzero closing denominator")
    n = c * numerator(word, mu)
    start = n
    labels = []
    for a in word:
        labels.append(n)
        value = mu * n + c * denominator
        require(value % 2**a == 0, "literal affine odd row")
        n = value // 2**a
    require(n == start, "closing seam")
    if denominator < 0:
        denominator = -denominator
        labels = [-x for x in labels]
    require(all(x % 2 for x in labels), "odd source numerators")
    return denominator, labels


def controls():
    data = read(DATA)
    rows = [(name, tuple(w), mu, c) for name, w, mu, c in data["sources"] if len(w) <= 10]
    rows += [(f"interleaving {i + 1}", bits_to_word(list(map(int, b))), 3, 1)
             for i, b in enumerate(data["controls"]["short_interleaved_words"])]
    high = data["controls"]["high_control"]
    rows.append(("offset 5077565", bits_to_word(list(map(int, high["word"]))), 3, high["c"]))
    require(len(rows) == 31, "complete control domain")
    cleared = []
    for name, w, mu, c in rows:
        d, labels = label_numerators(w, mu, c)
        q = d // gcd(d, labels[0])
        require(all((q * x) % d == 0 for x in labels), "all cleared ordinary labels")
        cleared.append((name, w, mu, c * q))
    return cleared


def unit_word(name):
    if name == "19/5":
        return (1, 1, 3)
    if name == "bounded range 94":
        return tuple(read(ASSETS / "range_word.json")["word"])
    data = read(DATA)
    words = {n: tuple(w) for n, w, mu, c in data["sources"] if (mu, c) == (3, 1)}
    words.update({"long trial " + str(r["trial"]): tuple(r["word"]) for r in data["long"]})
    require(name in words, "retained full unit source")
    return words[name]


def floor_log2(value):
    value = Fraction(value)
    require(value > 0, "positive logarithm argument")
    n, d = value.numerator, value.denominator
    k = n.bit_length() - d.bit_length()
    if (k >= 0 and n < d << k) or (k < 0 and n << -k < d):
        k -= 1
    return k
