"""Replay the held 01101001 fixture in each extra literal alphabet.

The least positive original of the nine-macro guard is reconstructed by the
same affine calculation as the retained filtered/probes/literal_blocks.py.
No source is optimized for a price and no digit beyond that guard is used.
"""

from checks import require
import json
from fractions import Fraction as Q
from arithmetic import Case, orbit
from growing_faces import run


def affine(word):
    a, c, b = (1, 0, 1)
    for bit in map(int, word):
        if bit:
            a, c = (3 * a, 3 * c + b)
        b *= 2
    return (a, c, b)


code = [0, 1, 1, 0, 1, 0, 0, 1]
for words, shift in ((("110", "101"), 5), (("11110111000", "11110110100"), 17)):
    a, c, b = affine(words[0])
    a1, c1, b1 = affine(words[1])
    div = c1 - c
    require(
        "a == a1 and b == b1 and (c == (a - b) * shift)",
        a == a1 and b == b1 and (c == (a - b) * shift),
    )
    literal = "".join((words[e] for e in code + [0]))
    aa, cc, bb = affine(literal)
    original = -cc * pow(aa, -1, bb) % bb
    state = original
    anchors = []
    for j, bit in enumerate(map(int, literal)):
        if j % len(words[0]) == 0:
            anchors.append(state)
        require("state % 2 == bit", state % 2 == bit)
        state = (3 * state + 1) // 2 if bit else state // 2
    normalized = [Q(z + shift, div) for z in anchors]
    require(
        "all((y.denominator == 1 for y in normalized))",
        all((y.denominator == 1 for y in normalized)),
    )
    y0 = int(normalized[0])
    ys, e = orbit(y0, a, b, 1, 8)
    require(
        "e == code and ys == list(map(int, normalized))",
        e == code and ys == list(map(int, normalized)),
    )
    C = Case("literal_" + str(a) + "_" + str(b), e, ys, a, b, 1, Q(y0) + Q(1, a - b))
    for D in (2, 3, 4):
        ans = run(C.name, e, 4, 3, D, C)
        ans.update(original=original, normalized_y=y0, code=code, guard_macros=9)
        print(json.dumps(ans), flush=True)
