"""Unchanged nested trace and literal sources under the Pascal construction."""

from checks import require
import json
from fractions import Fraction as Q
from arithmetic import Case, orbit, trace_word
from pascal import run


def affine(word):
    a, c, b = (1, 0, 1)
    for bit in map(int, word):
        if bit:
            a, c = (3 * a, 3 * c + b)
        b *= 2
    return (a, c, b)


def literals():
    code = [0, 1, 1, 0, 1, 0, 0, 1]
    for words, shift in ((("110", "101"), 5), (("11110111000", "11110110100"), 17)):
        a, c, b = affine(words[0])
        a1, c1, b1 = affine(words[1])
        div = c1 - c
        require(
            "(a, b) == (a1, b1) and c == (a - b) * shift",
            (a, b) == (a1, b1) and c == (a - b) * shift,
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
        normalized = [Q(y + shift, div) for y in anchors]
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
        C = Case("added_literal_" + str(a), e, ys, a, b, 1, Q(y0) + Q(1, a - b))
        ans = run(C.name, e, 4, 3, 3, a, b, 1, C)
        ans.update(original=original, normalized_y0=y0, guard_macros=9)
        print(json.dumps(ans), flush=True)


def nested():
    base = trace_word()
    target = [0, 1, 1] * 2 + [1]
    phase = [i for i in range(127) if [base[(i + j) % 127] for j in range(7)] == target]
    require("len(phase) == 1", len(phase) == 1)
    e = [base[(phase[0] + j) % 127] for j in range(254)]
    a, b, M = (243, 128, 115)
    N = len(e)
    mod = b**N
    forcing = sum((d * a ** (N - 1 - j) * b**j for j, d in enumerate(e)))
    res = -M * forcing * pow(a, -N, mod) % mod
    y0 = res + mod * ((106 - res) * pow(mod, -1, 115) % 115)
    ys, actual = orbit(y0, a, b, M, N)
    require("actual == e", actual == e)
    C = Case("unchanged_nested_trace", e, ys, a, b, M, Q(y0 + 1))
    for h, K in ((2, 1), (126, 100), (126, 120), (127, 120)):
        print(json.dumps(run(C.name, e, h, K, min(h, 7), a, b, M, C)), flush=True)


if __name__ == "__main__":
    literals()
    nested()
    print(
        json.dumps(
            run("proper_face_branch", [0, 0, 0, 0, 0, 1, 1, 1, 1], 4, 3, 2, 9, 8, 1)
        ),
        flush=True,
    )
