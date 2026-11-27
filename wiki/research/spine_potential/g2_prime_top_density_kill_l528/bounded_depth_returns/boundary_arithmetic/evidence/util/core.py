"""Exact P5 maps, words, and maximal inverse histories."""

from functools import lru_cache


def need(test, label):
    if not test:
        raise AssertionError(label)


def val(z, p):
    e = 0
    while z and z % p == 0:
        z //= p
        e += 1
    return e


def D(z):
    return z >= 4 and val(z, 2) in (2, 3)


def K(b):
    k = 0
    while 3**k <= 2 ** (b + 1):
        k += 1
    return k


def step(z):
    d = val(z, 2)
    need(D(z), "D at departure")
    return (3**d * z + 2**d) // 2 ** (d + 1)


def predecessors(z):
    return [
        (d, 2**d * ((2 * z - 1) // 3**d))
        for d in (2, 3)
        if (2 * z - 1) % 3**d == 0 and 2**d * ((2 * z - 1) // 3**d) >= 4
    ]


@lru_cache(None)
def past_exhaustive(z):
    return max([0] + [d + past_exhaustive(u) for d, u in predecessors(z)])


def greedy(z):
    odds = time = 0
    inverse = []
    current = z
    while True:
        ps = predecessors(current)
        if not ps:
            return odds, time, tuple(reversed(inverse)), current
        d, u = max(ps)
        need(u < current, "positive descent")
        if predecessors(u):
            need(u % 3 == 2, "continuing predecessor residue")
            need(
                current % (27 if d == 2 else 81) == (23 if d == 2 else 14),
                "continuing branch class",
            )
        odds += d
        time += d + 1
        inverse.append(d)
        current = u


def fut(z, stop=None):
    t = 0
    word = []
    for _ in range(10000):
        if stop is not None and t >= stop:
            return t, tuple(word), z
        y = step(z)
        if not D(y):
            return t, tuple(word), y
        d = val(z, 2)
        t += d + 1
        word.append(d)
        z = y
    raise RuntimeError("future iteration ceiling is not a proof")


def affine(word):
    j = k = c = 0
    for d in word:
        c = 3**d * c + 2 ** (j + d)
        j += d + 1
        k += d
    return j, k, c
