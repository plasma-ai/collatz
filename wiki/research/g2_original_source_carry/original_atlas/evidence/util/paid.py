"""Recompute whole original prices, guarded return words and native identities."""

from fractions import Fraction as F

from arithmetic import (
    G, I, J, K, affine, compose, depth, edge, floor_check, full_depth,
    literal, price, require, walk,
)

CORE = (F(27, 4), F(27), I)
LOOP = (F(3, 4), F(11, 4), K)
LIMITS = {5: 61, 6: 76, 7: 92, 8: 108}


def bounds(k, r):
    a = F(45, 128) * G**k
    b = 4 * a + F(5, 64)
    return a**9 / 2 ** (24 * r - 40), (a + b / (6 * 8**k - 4))**9 / 2 ** (24 * r - 40)


def return_word(s):
    if s == 2:
        return "111111101000000111111"
    if s == 3:
        return "111111101000010001111111"
    return "111111101000010010" + I * (s - 4) + "101111111"


def check_paid(data):
    H = (F(5, 2), F(6))
    for u, v in ((I, I), (J, K)):
        require(compose(H, affine(u)) == compose(affine(v), H), "whole H graph identity")
    for r, last in LIMITS.items():
        for k in range(1, last + 1):
            require(bounds(k, r)[1] < 1, ("uniform original payment", k, r))
        require(bounds(last + 1, r)[0] > 1, ("sharp next delay failure", r))

    state, entry = walk((F(1, 4), F(0), I), [I] * 4)
    require(state == CORE and "111" + entry == "111011111111111", "quarter core entry")
    words = []
    for target, expected in (([I, I, K, I], "111100001111"), ([I, K, I], "101001111")):
        state, source = walk(CORE, target)
        require(state == CORE and source == expected, "short guarded return")
        require(compose(affine(source), CORE[:2]) == compose(CORE[:2], affine("".join(target))),
                "short return both coordinates")
        words.append(source)
    state, source = walk(CORE, [I] * 3 + [K] * 3, K)
    require(state == LOOP and source == "111111101000010010", "entry to constant K loop")
    state, source = walk(LOOP, [K], K)
    require(state == LOOP and source == I, "all-length K self-loop")
    state, source = walk(LOOP, [K, I, I])
    require(state == CORE and source == "101111111", "constant loop exit")
    for s in (2, 3, 4, 5, 17, 64):
        target = [I] * 3 + [K] * s + [I] * 2
        state, source = walk(CORE, target)
        require(state == CORE and source == return_word(s), ("return formula", s))
        require(compose(affine(source), CORE[:2]) == compose(CORE[:2], affine("".join(target))),
                "long return both coordinates")
        words.append(source)
    require(max(len(v) for a in words for b in words for v in (a + b).split("0")) == 14,
            "finite return and loop-boundary odd burst bound")
    for w in words:
        require(w.count("1") * 3 == len(w) * 2, "return has zero odd-count defect")

    require(len(data["deep_sources"]) == 15, "declared deep-source witness domain")
    for row in data["deep_sources"]:
        k, r, s = row["k"], row["r"], row["s"]
        Z, V, Q = (int(row[v]) for v in ("Z", "V", "Q"))
        blocks = [I] * r
        blocks += [K] * 4 + [I] + [K] * 2 if r <= 6 else [K] * s + [I] * 3 + [K] * 4 + [I] + [K] * 2
        state, source = walk((F(1, 4), F(0), I), blocks, K)
        require(state[:2] == affine(K[:2]), "exact uniform H merge")
        source = ("111" + source)[4:]
        target = "111" + "".join(blocks) + "01"
        require((source, target) == (row["source_word"], row["target_word"]), "retained native words")
        require(compose(affine(source), (F(27, 64), F(1, 2))) == affine(target),
                "fixed Q-to-V two-coordinate identity")
        head = I * k + J + "".join(J if b == K else I for b in blocks) + J + I
        literal(Z, head)
        require(Z % 3 == 1, "prescribed three-divisible native input")
        require(V == F(5, 6) * G**k * (Z + 4) - 1 and Q == F(27 * V + 32, 64),
                "original affine declarations")
        X0 = F(5 * literal(Z, I * k + J) + 12, 2)
        require(Q == (X0 + 4) / 8 and V == F(8, 27) * X0, "fixed original H cut")
        require(depth(Z) == 2 and depth(Q) == 3 * r - 3, "original full depth prices")
        a = F(45, 128) * G**k
        ratio = (a + (4 * a + F(5, 64)) / Z)**9 / 2 ** (24 * r - 40)
        require(F(price(Q), price(Z)) == ratio, "exact whole original price")
        require((ratio < 1) == (k <= LIMITS[r]), "paid and unpaid witness")
        require(literal(Q, source) == literal(V, target), "literal same-original common endpoint")
        hclock = 3 * (k + 1) + len(target) - 3
        require((len(source), hclock) == (row["source_clock"], row["H_clock"]), "both original clocks")
        require(full_depth(Z) == row["input_D"] == 6, "complete finite input D")
        require(full_depth(Q) == row["source_D"] == 9 * r - 9, "complete finite source D")
        require(floor_check(Z, head), "entire displayed original forward floor")
        # The unknown H tail has no odd run longer than four. This is the
        # worst possible boundary extension of this exact finite source word.
        extension = source + "11110"
        prefix_bound = max(3 * len(extension[t:].split("0")[0]) - 2 * t for t in range(len(source)))
        require(max(prefix_bound, 12 - 2 * len(source)) == 9 * r - 9,
                "complete initial D under every permitted H tail")

    rec = data["return_witness"]
    Z, N = int(rec["input_z"]), int(rec["source_z"])
    literal(Z, rec["input_head"])
    Y = literal(N, rec["source_word"])
    require(Y == int(rec["final_Y"]) == CORE[0] * int(rec["final_X"]) + CORE[1], "ordinary mixed-return endpoint")
    require(price(N) < price(Z) and depth(N) == 3, "quarter original payment")
    long = data["long_return_witness"]
    Z, N, s = int(long["Z"]), int(long["N"]), long["s"]
    literal(Z, long["head"])
    X0 = (5 * literal(Z, I * 18 + J) + 12) // 2
    X = literal(X0, I * 7 + K * s + I * 2)
    Y = literal(N, "111011111111111" + return_word(s))
    require(Y == CORE[0] * X + CORE[1] and price(N) < price(Z), "unchanged long-return original")

    expected = {3: (13, 13), 4: (40, 121), 5: (364, 121)}
    for j, ratios in expected.items():
        state = (F(2) ** (3 - j) / 27, F(0), I)
        for nxt, ratio in zip((I, K), ratios):
            ns, word = edge(state, nxt)
            require(ns[1] / ns[0] == ratio and ns[1] >= 9 * ns[0], "universal cone entrance")
            q, h = affine(word)
            c = state[1] - 9 * state[0]
            require(ns[1] - 9 * ns[0] == q * c + h + ns[0] * (F(9, 8) - F(1, 2)),
                    "cone recurrence identity")
    require(F(1, 27) * 4 + F(104, 27) == 4 and F(104, 27) >= F(9, 27),
            "positive cone alone allows a literal integer diagonal")
