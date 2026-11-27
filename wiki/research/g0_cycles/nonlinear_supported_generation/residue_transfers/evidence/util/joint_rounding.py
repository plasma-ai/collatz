"""First test of joint residue-rounded blocks after single-tile rejection."""

from audit import need, OUT
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json


def carry(w):
    c, p = (0, 1)
    for a in w:
        c = 3 * c + p
        p *= 2**a
    return c


def decode(c, k, A):
    aa = []
    for i in range(k - 1):
        c -= 3 ** (k - i - 1)
        if c <= 0 or c % 2:
            return None
        a = (c & -c).bit_length() - 1
        aa.append(a)
        c >>= a
    return tuple(aa + [A - sum(aa)]) if c == 1 and A > sum(aa) else None


def evenlift(j):
    j %= 59
    return j if j % 2 == 0 else j + 59


def tile(b):
    return (1, 1, 3, 1, 1, b)


def jnext(j, b):
    return evenlift(j * pow(2, 3 - b, 59))


def rounded(w, j, jp):
    numerator = 35 * carry(w) + 2 ** sum(w) * jp - 3 ** len(w) * j
    need(numerator % 59 == 0, 'numerator % 59 == 0')
    return decode(numerator // 59, len(w), sum(w))


def affines(w, alpha=Q(1), beta=Q(0)):
    out = []
    for a in w:
        out.append((alpha, beta))
        alpha, beta = (3 * alpha / 2**a, (3 * beta + 1) / 2**a)
    return out


def comparison(w, t, j):
    ss = affines(w)
    tt = affines(t, Q(35, 59), Q(j, 59))
    witnesses = []
    for alpha, beta in ss:
        options = [
            i
            for i, (a, b) in enumerate(tt)
            if a <= alpha and 7 * a + b < 7 * alpha + beta
        ]
        if not options:
            return None
        witnesses.append(options[0])
    return witnesses


def realize(w, j):
    A, K = (sum(w), len(w))
    modulus = 2 ** (A + 1)
    residue = (2**A - carry(w)) * pow(3**K, -1, modulus) % modulus
    residue59 = -j * pow(35, -1, 59) % 59
    n = residue + modulus * ((residue59 - residue) * pow(modulus, -1, 59) % 59)
    while n < 7 or n % 3 == 0 or (35 * n + j) // 59 % 3 == 0:
        n += 59 * modulus
    return n


def follow(n, w):
    ns = [n]
    for a in w:
        v = 3 * n + 1
        need(v % 2**a == 0, 'v % 2 ** a == 0')
        n = v // 2**a
        need(n % 2, 'n % 2')
        ns.append(n)
    return ns


def main():
    counts = dict(tested=0, decoded=0, repairs=0, repair_and_comparison=0)
    first = None
    all_repair_pairs = []
    for b, c in product(range(1, 7), repeat=2):
        w = tile(b) + tile(c)
        for j in range(0, 118, 2):
            counts['tested'] += 1
            jm = jnext(j, b)
            jp = jnext(jm, c)
            t = rounded(w, j, jp)
            if t is None:
                continue
            counts['decoded'] += 1
            short = (rounded(tile(b), j, jm), rounded(tile(c), jm, jp))
            if all((z is not None for z in short)):
                continue
            counts['repairs'] += 1
            comparison_indices = comparison(w, t, j)
            all_repair_pairs.append((b, c, j, comparison_indices is not None))
            if comparison_indices is None:
                continue
            counts['repair_and_comparison'] += 1
            if (
                first is None
                and 3 ** len(w) < 2 ** sum(w)
                and (2 ** sum(w) * 3 ** len(w) <= 10 ** len(w))
            ):
                n = realize(w, j)
                src = follow(n, w)
                y = (35 * n + j) // 59
                tgt = follow(y, t)
                need(all((x % 3 for x in src + tgt)), 'all((x % 3 for x in src + tgt))')
                need(
                    59 * tgt[-1] == 35 * src[-1] + jp,
                    '59 * tgt[-1] == 35 * src[-1] + jp',
                )
                need(min(tgt[:-1]) < min(src[:-1]), 'min(tgt[:-1]) < min(src[:-1])')
                first = dict(
                    bs=(b, c),
                    j=j,
                    j_middle=jm,
                    j_end=jp,
                    source_word=w,
                    target_word=t,
                    short_targets=short,
                    comparison_indices=comparison_indices,
                    source=src,
                    target=tgt,
                )
    result = dict(counts=counts, first=first, repair_pairs=all_repair_pairs)
    need(
        counts == dict(tested=2124, decoded=147, repairs=70, repair_and_comparison=65),
        'counts == dict(tested=2124, decoded=147, repairs=70, repair_and_comparison=65)',
    )
    need(first is not None, 'first is not None')
    (OUT / 'joint_rounding.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(dict(counts=counts, first=first), indent=2))
