"""Small exact rational counterexamples and native arithmetic controls."""

from fractions import Fraction as F
from math import lcm

from arithmetic import I, J, K, affine, rational_word, require, run_step


def check_formal(data):
    state = 0, F(-80), -4
    for r in (3, 6, 16, 8, 4):
        state = run_step(state, r)
    require(state == (1, F(-9), -6), "reachable universal merge state")
    for r in (1, 2, 17, 64):
        require(run_step(state, r) == (1, F(-6), -4), "first phase of universal merge")
        require(run_step((1, F(-6), -4), r) == state, "second phase of universal merge")
    state = run_step(run_step((0, F(-80), -4), 5), 16)
    require(state == (-12, F(1062883, 531441), -4), "same initial state has bad branch")
    Y = state[1] + F(3)**state[0] * (F(-84, 17) + 4) / 2
    require(Y == F(2007667, 1003833), "exact source periodic-shadow value")
    transient = "01000101101011001101"
    cycle = "0101110110100111101010111000110"
    z = rational_word(Y, transient)
    require(z == F(67, 17) and rational_word(z, cycle) == z, "native rational cycle in shifted coordinates")
    require(affine(cycle)[0] == F(3**18, 2**31) < 1, "contracting rational source cycle")

    require(len(data["zero_escapes"]) == 41, "declared zero-reference exponent domain")
    for row in data["zero_escapes"]:
        state = run_step(run_step((row["e0"], F(0), -4), row["r1"]), row["r2"])
        require(state == (row["e"], F(row["R"]), -4), "two-run escape retains conductor")
        require(9 * state[1] >= 8 * F(3)**state[0], "escape into invariant positive region")
        z = rational_word(state[1], row["clearing_and_transient"])
        require(z == F(row["cycle_native"]) + 1 and rational_word(z, row["cycle"]) == z,
                "actual reference transient and native cycle")
        require(affine(row["cycle"])[0] == F(row["gain"]) < 1, "contracting escaped reference")

    # A single exact periodic input tests all four halved-source coordinates.
    target = I + K
    a, b = affine(target)
    X = b / (1 - a)
    require(X == F(-108, 17), "negative rational target shadow")
    for j in range(2, 6):
        y = F(2)**(3 - j) * X / 27
        seen, word = {}, ""
        while y not in seen:
            require(len(word) < 1000, "finite rational-cycle certificate cap")
            seen[y] = len(word)
            bit = "1" if y.numerator % 2 == 0 else "0"
            word += bit
            y = 3 * y / 2 if bit == "1" else (y + 1) / 2
        cycle = word[seen[y]:]
        require(len(cycle) == 7 and cycle.count("1") == 2, "seven-cycle source shadow")
        require(rational_word(y, cycle) == y and affine(cycle)[0] == F(9, 128), "literal rational source closure")
        macro = lcm(len(target), len(cycle))
        require(macro // 3 == 14 and macro // len(cycle) * cycle.count("1") - 2 * macro // 3 == -16,
                "all four formal defects escape by minus sixteen")

    # Replay actual cycles; no change of sign or multiplier is hidden in z=x+1.
    gains = []
    for multiplier, constant, starts in ((3, -1, (1, 5, 17)), (5, 1, (1, 13, 17))):
        for original in starts:
            x, word, seen = original, "", {}
            while x not in seen:
                require(len(word) < 100, "native control cycle cap")
                seen[x] = len(word)
                word += str(x % 2)
                x = (multiplier * x + constant) // 2 if x % 2 else x // 2
            cyc = word[seen[x]:]
            a, b = affine(cyc, multiplier, constant)
            require(a * (x + 1) + b == x + 1, "native control in shifted coordinates")
            gains.append(a)
    require(gains == [F(3, 2), F(9, 8), F(2187, 2048), F(25, 32), F(125, 128), F(125, 128)],
            "native signed and quinary gains")

    identities = [
        ("111100001111", I + I + K + I, (F(27, 4), F(27))),
        ("101001111", I + K + I, (F(27, 4), F(27))),
        (I, K, (F(3, 4), F(11, 4))),
    ]
    expected = [(F(322915, 8192), F(23375489, 8192)),
                (F(28427, 1024), F(911233, 1024)), (F(5, 8), F(39, 8))]
    for (source, target, (a, b)), residuals in zip(identities, expected):
        for multiplier, constant, residual in ((3, 1, F(0)), (3, -1, residuals[0]), (5, 1, residuals[1])):
            q, h = affine(source, multiplier, constant)
            g, B = affine(target, multiplier, constant)
            require(a * (q - g) == 0 and q * b + h - a * B - b == residual, "literal return control residual")
    row = data["deep_sources"][0]
    for multiplier, constant, lin, const in (
        (3, 1, F(0), F(0)),
        (3, -1, F(0), F(-4236443047215, 1099511627776)),
        (5, 1, F(-14603137969970703125, 1099511627776), F(10733144124194957179, 1099511627776)),
    ):
        q, h = affine(row["source_word"], multiplier, constant)
        a, b = affine(row["target_word"], multiplier, constant)
        require(q * F(27, 64) - a == lin and q / 2 + h - b == const, "deep merger distinguishes native controls")
