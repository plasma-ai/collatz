"""Literal banks and finite permutation tests, independent of interpolation."""

import itertools

import deformation as gd


def literal_anchors(last, multiplier=3, eta=1):
    A, C, t, odd = 1, 0, 0, 0

    def step(letter):
        nonlocal A, C, t, odd
        if letter == "1":
            A *= multiplier
            C = multiplier * C + eta * (1 << t)
            odd += 1
        t += 1

    for letter in "1110":
        step(letter)
    out = []
    for blocks in range(2 * last + 1):
        if blocks % 2 == 0:
            k = blocks // 2
            O = 16 * k * k + 37 * k
            gd.check(odd == O + 3, "literal original odd count")
            gd.check(t == 20 * k * k + 57 * k + 4, "literal original full-letter count")
            slope = gd.Q((multiplier - 2) * A, multiplier**O)
            intercept = gd.Q((multiplier - 2) * C + eta * (1 << t), multiplier**O)
            gd.check(
                slope == (multiplier - 2) * multiplier**3, "fixed original-bank slope"
            )
            gd.check(
                gd.vq(intercept, multiplier) == -gd.b(k), "literal prime denominator"
            )
            out.append(intercept)
        if blocks == 2 * last:
            break
        word = "1" * (7 + 5 * blocks + gd.eps(blocks)) + "0" + "11010" * (5 + blocks)
        for letter in word:
            step(letter)
    return out


def tropical_test():
    count = 0
    for N in range(2, 7):
        permutations = list(itertools.permutations(range(N)))
        for a in range(1, 5):
            for w in (-4, -2, 1, 2, 3, 4, 5, 6, 7, 9, 10, 12):
                p = -5 * w
                costs = [
                    sum(
                        gd.nu(a + i + j) + p * gd.ch2(a + i + j)
                        for i, j in enumerate(perm)
                    )
                    for perm in permutations
                ]
                best = min(costs)
                gd.check(costs.count(best) == 1, "unique least source permutation")
                target = tuple(reversed(range(N))) if w < 8 else tuple(range(N))
                gd.check(
                    permutations[costs.index(best)] == target,
                    "correct least permutation",
                )
                count += 1
    return count
