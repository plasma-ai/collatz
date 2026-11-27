"""Exact source words, rational closure and gap-free total pairs."""

from paths import OUTPUT, REPOSITORY, require
import json
import math
from fractions import Fraction as F
from pathlib import Path

ROOT = REPOSITORY
WIKI = ROOT / "wiki"
R = WIKI / "research/g0_cycles/cyclic_lag_minors"


def word_of(path, keys=("word", "exponents", "a")):
    d = json.loads(path.read_text())
    for k in keys:
        if isinstance(d, dict) and k in d:
            return list(d[k])
    raise KeyError(path)


def cycle(word, mu, c):
    K, A = len(word), sum(word)
    D = 2**A - mu**K
    S, B = 0, 0
    for t, e in enumerate(word):
        S += mu ** (K - 1 - t) * 2**B
        B += e
    x = [F(c * S, D)]
    for e in word[:-1]:
        x.append((mu * x[-1] + c) / 2**e)
    require(((mu * x[-1] + c) / 2 ** word[-1] == x[0]), 'sources: (mu * x[-1] + c) / 2 ** word[-1] == x[0]')
    return D, S, x


def rotate_to_min(word, mu, c):
    _, _, x = cycle(word, mu, c)
    key = (lambda i: x[i]) if x[0] > 0 else (lambda i: -x[i])
    i = min(range(len(word)), key=key)
    return word[i:] + word[:i]


def best_upper(A, K, mu=3):
    """Is there 0<l<K, b with 0 < b log2 - l log mu < A log2 - K log mu? (exact)."""
    for l in range(1, K):
        b = math.floor(l * math.log(mu) / math.log(2)) + 1
        while 2**b <= mu**l:
            b += 1
        while 2 ** (b - 1) > mu**l:
            b -= 1
        # smallest b with 2^b > mu^l; compare 2^b/mu^l < 2^A/mu^K exactly
        if 2**b * mu**K < 2**A * mu**l:
            return False, (b, l)
    return True, None


SOURCES = [
    ("trivial 1", [2], 3, 1),
    ("unit 19/5", [1, 1, 3], 3, 1),
    ("unit 5/7", [1, 3], 3, 1),
    ("offset 3x+5 at 19", [1, 1, 3], 3, 5),
    ("offset 3x+7 at 5", [1, 3], 3, 7),
    ("native 3x-1 at 5", [1, 2], 3, -1),
    ("native 3x-1 at 17", [1, 1, 1, 2, 1, 1, 4], 3, -1),
    ("negative 3x+1 at -5", [1, 2], 3, 1),
    ("negative 3x+1 at -17", [1, 1, 1, 2, 1, 1, 4], 3, 1),
    ("5x+1 at 13", [1, 1, 5], 5, 1),
    ("5x+1 at 17", [1, 3, 3], 5, 1),
    ("original 306", word_of(WIKI / "theory/g0_cycles/L2171_bounded_combination_hybrid_obstruction/evidence/assets/fixture.json"), 3, 1),
    ("modified 306", word_of(R / "minimum_rooted_repairs/evidence/assets/modified_cycle.json"), 3, 1),
    ("third 306", word_of(R / "sparse_green_minors/evidence/assets/third_cycle.json"), 3, 1),
]
for w in json.loads((R / "minimum_rooted_repairs/evidence/assets/interior_witnesses.json").read_text()):
    SOURCES.append((f"interior c={w['c']} m={w['m']}", w["word"], 3, w["c"]))
