"""Exact checks for the carry escape and general depth-transfer arguments."""

import random
from fractions import Fraction as F

from .obligations import require
from .terminal import shadows


def S(z):
    return 3 * z // 2 if z % 2 == 0 else (z + 1) // 2


def binary_source(word):
    n = len(word)
    C = sum((243 ** (n - 1 - i) * 128**i * (172 - 36 * s) for i, s in enumerate(word)))
    mod = 128**n
    return -C * pow(243, -n, mod) % mod


def block_C(word):
    return sum(
        (
            243 ** (len(word) - 1 - i) * 128**i * (172 - 36 * s)
            for i, s in enumerate(word)
        )
    )


def binary(word):
    r = binary_source(word)
    zs = [r]
    for s in word:
        a, rem = divmod(243 * zs[-1] + 172 - 36 * s, 128)
        require(rem == 0, "rem == 0")
        zs.append(a)
    R0, rem = divmod(13 * r - (172 - 36 * word[0]), 128)
    require(rem == 0, "rem == 0")
    out = R0
    count = 0
    selected = []
    tested = 0
    for N in range(2, len(word) + 1):
        for _ in range(7):
            count += out % 2 == 0
            out = S(out)
        i = N - 1
        K = 5 * i - count
        R = F(13 * zs[i] - (172 - 36 * word[i]), 128)
        B = F(3) ** K * out - R
        vals = []
        for L in range(1, N + 1):
            j = N - L
            p = F(-block_C(word[j:N]), 243**L - 128**L)
            a = (128**j * p - block_C(word[:j])) / 243**j
            ai = (128 * p - (172 - 36 * word[i])) / 243
            di = (13 * ai - (172 - 36 * word[i])) / 128
            w = out - F(13 * 3**count * (zs[N] - zs[j]), 243**j * (243**L - 128**L))
            require(
                F(-172, 115) <= di <= F(-136, 115), "F(-172, 115) <= di <= F(-136, 115)"
            )
            require(w == (B + di) / F(3) ** K, "w == (B + di) / F(3) ** K")
            h = max(abs(w.numerator), w.denominator)
            vals.append((h, L, a, w))
            tested += 1
        selected.append((N, K, B, min(vals)))
    changes = 0
    for left, right in zip(selected, selected[1:]):
        N, K, B, (H, L, a, w) = left
        _, _, _, (Hn, Ln, an, wn) = right
        if a == an:
            continue
        changes += 1
        C = max(H, Hn)
        require(F(3) ** K <= F(4212, 115) * C * C, "F(3) ** K <= F(4212, 115) * C * C")
        require(
            B <= F(172, 115) + F(4212, 115) * C**3,
            "B <= F(172, 115) + F(4212, 115) * C ** 3",
        )
    return (tested, changes)


def ceil_log_fraction(base, value):
    p = F(1)
    j = 0
    while p < value:
        p *= base
        j += 1
    return j


def general_runs(r):
    rows, zs, ys, cs, co = shadows(r, 700)
    require(cs is not None and co is not None, "cs is not None and co is not None")
    stop = max(cs[1], co[1] + 1) + 4
    rows = rows[:stop]
    H = max((abs(k) for k, _, _ in rows))
    Bmax = max((abs(B) for _, B, _ in rows))
    J = ceil_log_fraction(F(3, 2), max(F(1), Bmax * 3**H))
    cap = 2 * H * (J + 1)
    tested = 0
    for start in range(stop - 1):
        if ys[start].numerator % 2:
            continue
        length = 0
        while ys[start + length].numerator % 2 == 0:
            length += 1
        source_zeros = [h for h in range(length) if zs[start + 1 + h].numerator % 2]
        require(len(source_zeros) <= 2 * H, "len(source_zeros) <= 2 * H")
        delta = 0 if not source_zeros else source_zeros[-1] + 1
        require(delta <= cap, "delta <= cap")
        require(
            all((zs[start + 1 + h].numerator % 2 == 0 for h in range(delta, length))),
            "all((zs[start + 1 + h].numerator % 2 == 0 for h in range(delta, length)))",
        )
        before = 0
        for zero in source_zeros:
            for h in range(before, zero + 1):
                require(rows[start + h][1] != 0, "rows[start + h][1] != 0")
            require(zero - before <= J, "zero - before <= J")
            before = zero + 1
        tested += 1
    return tested


def main():
    random.seed(873)
    word_bank = [
        [int(b) for b in w]
        for w in [
            "00111011",
            "000011101000",
            "01" * 20,
            "10" * 20,
            "0" * 20 + "1",
            "1" * 20 + "0",
        ]
    ]
    word_bank += [
        [random.randrange(2) for _ in range(n)]
        for n in (12, 20, 32, 48)
        for _ in range(10)
    ]
    total = changes = 0
    for w in word_bank:
        t, c = binary(w)
        total += t
        changes += c
    sources = [4, 6, 10, 28, 32, 54, 108]
    sources += [2 * random.randrange(2, 100000) for _ in range(80)]
    runs = sum((general_runs(r) for r in sources))
    result = dict(
        binary_words=len(word_bank),
        carry_shadow_checks=total,
        selected_shadow_changes=changes,
        general_sources=len(sources),
        checked_output_one_run_suffixes=runs,
    )
    return result
