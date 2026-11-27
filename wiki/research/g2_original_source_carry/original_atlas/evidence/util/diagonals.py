"""The retained finite first tests of literal diagonals and a cheaper core join."""

from fractions import Fraction as F
from itertools import product

from arithmetic import I, K, affine, edge, require, step, walk


def guarded(z, word):
    if z.denominator != 1 or z < 2:
        return False
    z = int(z)
    for bit in word:
        if (z % 2 == 0) != (bit == "1"):
            return False
        z = step(z)
    return True


def check_diagonals(_data):
    for j, expected in ((3, 502), (4, 578), (5, 760)):
        initial = F(2)**(3 - j) / 27
        front = [((initial, F(0), I), F(1), F(0), "", "")]
        positive, joins = 0, 0
        for _ in range(12):
            new = []
            for state, P, B, tw, sw in front:
                g, h = affine(state[2])
                NP, NB = g * P, g * B + h
                for nxt in (I, K):
                    ns, word = edge(state, nxt)
                    target, source = tw + state[2], sw + word
                    if ns[0] != 1:
                        endpoint = ns[1] / (1 - ns[0])
                        X0 = (endpoint - NB) / NP
                        if X0 > 0:
                            positive += 1
                            joins += guarded(X0, target + nxt) and guarded(initial * X0, source)
                    else:
                        require(ns[1] != 0, "no discarded uniform diagonal")
                    new.append((ns, NP, NB, target, source))
            front = new
        require(positive == expected and joins == 0, "twelve-block equal-clock diagonal domain")

    tiles = ([I, I, K, I], [I, K, I], [I] * 3 + [K] * 4 + [I] * 2,
             [I] * 3 + [K] * 5 + [I] * 2)
    core = F(27, 4), F(27)
    for j, expected in ((3, 5470), (4, 5263), (5, 3411)):
        state, _ = walk((F(2)**(3 - j) / 27, F(0), I), [I] * 4)
        front, seen, joins = {state}, {state}, 0
        for _ in range(8):
            new = set()
            for state in front:
                for tile in tiles:
                    ns, _ = walk(state, tile)
                    found = False
                    for bits in product("01", repeat=5 - j):
                        q, h = affine("".join(bits))
                        if (q * ns[0], q * ns[1] + h) == core:
                            found = True
                    joins += found
                    if not found and ns not in seen:
                        new.add(ns)
            seen.update(new)
            front = new
        require(len(seen) == expected and joins == 0, "eight-tile original-to-quarter identity test")
