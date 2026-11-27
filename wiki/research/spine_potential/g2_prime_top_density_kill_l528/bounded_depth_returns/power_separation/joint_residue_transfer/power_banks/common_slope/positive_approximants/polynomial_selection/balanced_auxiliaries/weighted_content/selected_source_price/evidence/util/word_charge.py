"""Exact word-only charge test for the q=0 full-tape construction.

CRT realizers below certify finite identities, never one infinite source.
The unchanged actual fixtures remain separately labelled and priced.
"""

from checks import require
import json
from fractions import Fraction as Q
from math import gcd
from flint import fmpz_mat
from arithmetic import dot, rows
from arithmetic import kernel_lattice


def tm_word(n):
    return [
        int(z)
        for k in range((n + 2) // 3)
        for z in ("101" if k.bit_count() % 2 else "110")
    ][:n]


def forced(word, y0, g=3, sign=1):
    ys = [Q(y0)]
    O = [0]
    for e in word:
        ys.append(((g if e else 1) * ys[-1] + sign * e) / 2)
        O.append(O[-1] + e)
    return (ys, O)


def finite_seed(word, g=3, sign=1):
    C = 0
    power = 1
    for t, e in enumerate(word):
        if e:
            C = g * C + sign * 2**t
            power *= g
    mod = 2 ** len(word)
    n = -C * pow(power, -1, mod) % mod
    return n if n else mod


def data(word, h, K, g=3, sign=1):
    O = [0]
    for e in word:
        O.append(O[-1] + e)
    times = [h + 1 - i for i in range(h + 1)]
    v = [2**i * g ** O[t] for i, t in enumerate(times)]
    W = [1] * (h + 1)
    D = []
    for j in range(K):
        W = [w * (1 if word[t + j] else g) for w, t in zip(W, times)]
        D.append([w * sign * word[t + j] for w, t in zip(W, times)])
    return (times, v, D)


def run(h, K):
    word = tm_word(h + K + 2)
    t, v, D = data(word, h, K)
    A = [v] + D
    A = [[x // gcd(*r) for x in r] if any(r) else r for r in A]
    L = rows(fmpz_mat(kernel_lattice(A, h + 1)).lll())
    n = finite_seed(word)
    real, O = forced(word, n)
    translated, _ = forced(word, n + 2 ** len(word))
    shadow, _ = forced(word, 1)
    require(
        "all((y.denominator == 1 and y > 0 for y in real + translated))",
        all((y.denominator == 1 and y > 0 for y in real + translated)),
    )
    require(
        "[int(y) % 2 for y in real[:-1]] == word",
        [int(y) % 2 for y in real[:-1]] == word,
    )
    require(
        "[int(y) % 2 for y in translated[:-1]] == word",
        [int(y) % 2 for y in translated[:-1]] == word,
    )
    inc = [Q(e * 2**j, 3 ** O[j + 1]) for j, e in enumerate(word)]
    records = []
    for beta in L:
        require(
            "gcd(*beta) == 1 and dot(beta, v) == 0",
            gcd(*beta) == 1 and dot(beta, v) == 0,
        )
        require(
            "all((dot(beta, r) == 0 for r in D))", all((dot(beta, r) == 0 for r in D))
        )
        charges = [
            sum((b * ys[j] for b, j in zip(beta, t))) / 2**K
            for ys in (real, translated, shadow)
        ]
        require(
            "charges[0] == charges[1] == charges[2]",
            charges[0] == charges[1] == charges[2],
        )
        u = charges[0]
        require("u.denominator == 1", u.denominator == 1)
        gamma = list(reversed([b * w for b, w in zip(beta, v)]))
        R = [sum(gamma[j:]) for j in range(1, h + 1)]
        terms = [r * inc[K + j] / 2 ** (h + K + 1) for j, r in enumerate(R, 1)]
        require("sum(terms) == u", sum(terms) == u)
        P = sum(map(abs, terms))
        require("P >= abs(u)", P >= abs(u))
        records.append(dict(u=str(u), price=str(P), nonzero=bool(u)))
    return dict(
        h=h,
        K=K,
        kernel_rank=len(L),
        normal=len(L) == 1 and bool(records[0]["nonzero"]) if K == h - 1 else None,
        prefix="".join(map(str, word)),
        finite_CRT_seed=str(n),
        shadow_nonintegral=any((y.denominator > 1 for y in shadow)),
        charges=records,
    )


if __name__ == "__main__":
    for h in range(1, 25):
        print(json.dumps(run(h, h - 1)), flush=True)
    for h, K in ((20, 12), (40, 30), (60, 40)):
        print(json.dumps(run(h, K)), flush=True)
