"""Literal bottom bits and current-run valuation data."""

from util import dominance as cd


def odd_bottoms(n: int, min_height: int = 3) -> int:
    total = 0
    while n:
        if n.bit_length() >= min_height:
            total += n % 2
        n //= 3
    return total


def bottom_energy(n: int, p: int = 0) -> int:
    tab = cd.table(n, 2)
    total = 0
    for h in range(2, len(tab)):
        nxt = tab[h + 1] if h + 1 < len(tab) else [0] * 4
        d = tab[h][1] + tab[h][3] - nxt[2] - nxt[3]
        cd.require(d in (0, 1), "literal bottom boundary is an indicator")
        total += h**p * d * d
    if p == 0:
        cd.require(
            total == odd_bottoms(n), "bottom indicator square equals odd-row count"
        )
    return total


def macro(n: int) -> tuple[int, int, int, int]:
    cd.require(n > 2 and n % 4 == 2 and n % 3, "macro source and unit guard")
    k = cd.model.valuation(n + 2) - 1
    u = (n + 2) >> (k + 1)
    m = 3**k * u - 1
    s = cd.model.valuation(m)
    target = m >> (s - 1)
    x = n
    word = [0] + [1] * k + [0] * (s - 1)
    for parity in word:
        cd.require(x > 1 and x % 3 and x % 2 == parity, "macro interior guards")
        x = cd.model.step(x)
    cd.require(x == target and x % 4 == 2, "macro target")
    return target, k, s, u


def data(n: int) -> dict:
    if n == 2:
        return {"H": 2, "k": 0, "s": 0, "d": 0, "e": 0, "expand": False, "target": 1}
    t, k, s, u = macro(n)
    a, b, c = 3**k, 2 ** (k + s), 2**s - 1
    D = (a - b) * u + c
    cd.require(D != 0, "a nontrivial one-run cycle would need separate treatment")
    d = cd.model.valuation(D)
    return {
        "H": n.bit_length(),
        "k": k,
        "s": s,
        "d": d,
        "e": max(0, d - k - s) if a > b else 0,
        "expand": a > b,
        "target": t,
    }


def reserve(n: int, co=(1, 4, 2)) -> int:
    if n == 2:
        return 0
    r = data(n)
    return co[0] * r["H"] + co[1] * r["k"] + co[2] * r["e"]
