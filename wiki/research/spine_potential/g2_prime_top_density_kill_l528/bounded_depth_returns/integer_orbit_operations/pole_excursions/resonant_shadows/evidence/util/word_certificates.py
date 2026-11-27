"""Check the owned words and the finite inequalities used for all parameters."""

import json
from fractions import Fraction as F

from util.arithmetic import ASSETS, need
from util.resonant_returns import data, evolve, tq
from util.resonance_failure import build, min_multiplier


def paired(w, z, exponent, pole):
    need(len(w) == len(z), "equal paired-word lengths")
    for e, f in zip(w, z):
        exponent, pole, actual = evolve(exponent, pole, int(f))
        need(e == actual, "owned word is the literal pole itinerary")
    return exponent, pole


def backward(w, depth, envelope):
    for bit in reversed(w):
        depth = depth + 1 if bit == "1" else 0
        envelope = max(3 * depth, envelope - 2)
    return depth, envelope


def main():
    words = json.loads((ASSETS / "words.json").read_text())
    e, f = words["entry_input"], words["entry_output"]
    w, z = words["negative_bridge_input"], words["negative_bridge_output"]
    c, g = words["negative_cycle"], words["negative_guard"]
    v, h = words["positive_cycle"], words["positive_guard"]
    p = words["positive_transient_input"]
    entry, ww, zz, cc, gg, pad, post = build()
    need(
        (e, f, w, z, c, g) == (entry["W"], entry["Z"], ww, zz, cc, gg),
        "reconstructed bridges equal the owned inputs",
    )
    need(
        (len(e), e.count("1"), f.count("1")) == (258, 137, 218),
        "entry lengths and weights",
    )
    need(f == "0" * 40 + "1" * 218, "specified zero-block entrance")
    need(paired(e, f, 0, F(-1)) == (81, F(-1)), "P0 to P81 endpoint")
    need(paired(w, z, 81, F(-1)) == (16, F(-61)), "negative-cycle entrance")
    need(
        pad == 148 and post["J"] == -6 and post["pole"] == "-1367",
        "whole-prefix payment and intermediate negative pole",
    )
    need(c == "11000111101" and g == "1100001", "negative cycle and guard")
    need(
        paired(c, "1" * 11, 16, F(-61)) == (20, F(-61)),
        "negative cycle exponent increment",
    )
    need(
        max(map(len, (c + c + g).split("0"))) <= 4,
        "every repeated negative-cycle tail has odd runs at most four",
    )
    need(
        backward(w[1:], 2, 12) == (4, 12),
        "all negative-cycle repetitions preserve full input depth twelve",
    )
    j, pole, bit = evolve(48, F(-61), 0)
    need(
        (j, pole, bit) == (47, F(-91) - F(16, 17 * 3**47), "1"),
        "nested post-burst transition",
    )
    need(
        paired(p, "1" * len(p), j, pole) == (113, F(10, 17)), "positive-cycle entrance"
    )
    need((len(p), p.count("1")) == (124, 58), "positive transient counts")
    need((v, h) == ("0100001", "010001"), "positive cycle and guard")
    need(
        paired(v, "1" * 7, 113, F(10, 17)) == (118, F(10, 17)),
        "positive cycle exponent increment",
    )
    need(
        max(map(len, (v + v + h).split("0"))) == 1,
        "every repeated positive-cycle tail has odd runs at most one",
    )
    prefix = e + w + c * 8 + bit + p
    need(
        backward(prefix[len(e) + 1 :], 0, 3) == (4, 12),
        "all nested repetitions preserve full input depth twelve",
    )
    low, head = min_multiplier(prefix)
    vg, vp = min_multiplier(v)
    hg, _ = min_multiplier(h)
    need(vp == F(9, 128) and hg == F(3, 32), "exact terminal padding factors")
    need(
        head * hg <= low and vp * hg <= vg,
        "all-parameter minimum is in the final guard",
    )
    root = -1 + F(32, 17 * 3**81)
    for bit in words["zero_root_81_input"]:
        need(int(bit) == root.numerator % 2, "owned zero-root input word")
        root = tq(root)
    need(root == F(31, 17), "owned zero-root endpoint")
    cycle = words["zero_root_cycle"]
    need((len(cycle), cycle.count("1")) == (31, 18), "zero-root cycle counts")
    for bit in cycle:
        need(int(bit) == root.numerator % 2, "owned zero-root cycle word")
        root = tq(root)
    need(root == F(31, 17) and 3**18 < 2**31, "zero-root cycle contraction")
    for word in (g, h):
        _, _, carry = data(word)
        need(carry % 3 != 0, "terminal words give ternary-unit completions")
    for center, word, residuals in (
        (F(-61), c, (F(0), F(-8479, 1024), F(-2292659, 1024))),
        (F(10, 17), v, (F(0), F(-35, 32), F(57, 544))),
    ):
        for (multiplier, sign), residual in zip(((3, 1), (3, -1), (5, 1)), residuals):
            value = center
            for bit in word:
                value = (multiplier * value + sign) / 2 if bit == "1" else value / 2
            need(value - center == residual, "unchanged cycle control residual")
    # Constant-offset closure on the two input blocks 110 and 1110.
    closed = []
    for k2 in range(3):
        for k3 in range(4):
            if (3 - k3) - (2 - k2) not in (0, 1):
                continue
            c2 = F(3**k2 - 2**k2, 2 ** (k2 + 1))
            c3 = F(3**k3 - 2**k3, 2 ** (k3 + 1))
            tau = (2 * c3 - 11 * c2) / 9
            alpha = 1 - 2 * tau
            gamma = -8 * (tau + c2)
            if 0 < alpha <= 1:
                need(gamma == -F(16, 11) * (tau + c3), "both fixed-offset equations")
                closed.append((alpha, gamma, k2, k3))
    need(
        closed == [(F(1), F(0), 0, 0), (F(8, 9), F(-4, 9), 0, 1)],
        "complete constant-offset contraction classification",
    )
