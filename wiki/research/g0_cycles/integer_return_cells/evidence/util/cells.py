"""Exact arithmetic checks for complete return cells; author evidence."""

from __future__ import annotations

from fractions import Fraction as F
from math import gcd

from .checks import require
from .exact import in_interval_count, middle_residue, orbit


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


def canonical(word):
    k, a = (len(word), sum(word))
    pref = 0
    disc = []
    for j, e in enumerate(word):
        disc.append(k * pref - j * a)
        pref += e
    at = min(range(k), key=disc.__getitem__)
    w = word[at:] + word[:at]
    xs, delta, _ = orbit(w)
    pref, clocks, cs = (0, [], [])
    for j, e in enumerate(w):
        l = pref - j * a // k
        clocks.append(l)
        cs.append(2**l * xs[j])
        pref += e
    order = sorted(range(k), key=lambda j: j * a % k)
    require(
        gcd(k, a) == 1 and 2 ** (a * k) <= 2 * 3 ** (k * k),
        'gcd(k, a) == 1 and 2 ** (a * k) <= 2 * 3 ** (k * k)',
    )
    require(
        [cs[j] for j in order] == sorted(cs), '[cs[j] for j in order] == sorted(cs)'
    )
    require(
        cs[0] == min(cs) and max(cs) < 2 * cs[0],
        'cs[0] == min(cs) and max(cs) < 2 * cs[0]',
    )
    require(
        min(clocks) == 0 and clocks.count(0) == 1,
        'min(clocks) == 0 and clocks.count(0) == 1',
    )
    return (w, xs, clocks, order, cs[0])


def cells(w, clocks, length):
    k = len(w)
    modulus = 3**length
    residue, _ = middle_residue([w[j % k] for j in range(-length, 0)], [])
    residue %= modulus
    out = []
    for j, e in enumerate(w):
        odd_r = residue if residue % 2 else residue + modulus
        out.append((2 ** clocks[j] * odd_r, 2 ** (clocks[j] + 1) * modulus))
        residue = (3 * residue + 1) * pow(2**e, -1, modulus) % modulus
    require(
        residue == out[0][0] // 2 ** clocks[0] % modulus,
        'residue == out[0][0] // 2 ** clocks[0] % modulus',
    )
    return out


def test_word(word, length):
    w, xs, clocks, order, anchor = canonical(word)
    cell = cells(w, clocks, length)
    k = len(w)
    layer_count, layer_cells = ({}, {})
    for j, l in enumerate(clocks):
        layer_count[l] = layer_count.get(l, 0) + 1
        layer_cells.setdefault(l, set()).add(cell[j])
    layer_cap = {
        l: sum(
            (in_interval_count(r, m, anchor, F(ceil(2 * anchor) - 1)) for r, m in cc)
        )
        for l, cc in layer_cells.items()
    }
    last = ceil(anchor) - 1
    greedy = []
    for j in order:
        r, m = cell[j]
        last = r + m * ceil(F(last + 1 - r, m))
        greedy.append(last)
    return dict(
        word=w,
        length=length,
        K=k,
        A=sum(w),
        clock_range=max(clocks),
        anchor_floor=floor(anchor),
        max_layer_width_floor=floor(anchor / 2 ** max(clocks)),
        counts=layer_count,
        capacities=layer_cap,
        individual_pass=all((layer_cap[l] >= n for l, n in layer_count.items())),
        maximum_layer_pass=layer_cap[max(clocks)] >= layer_count[max(clocks)],
        greedy_pass=greedy[-1] < 2 * anchor,
        greedy_last=greedy[-1],
        greedy=greedy,
        clocks=clocks,
        order=order,
    )
