"""Finite ternary coverage and exact source-height checks, without float prices."""

from itertools import product

from .checks import require
from .histories import replay
from .words import actual, affine, witness, word_from_reverse


def finite_window():
    f = replay()["histories"][0]
    n = f["original"]
    T = f["entry_steps"] + 14
    tape, x = actual(n, T)
    o, c = affine(tape)
    K = 6
    binary = -c * pow(3**o, -1, 2**T) % 2**T
    killed = []
    for r in range(3**K):
        lift = (r - binary) * pow(2**T, -1, 3**K) % 3**K
        source = binary + 2**T * (lift + 3**K * 10**6)
        bits, endpoint = actual(source, T)
        require(
            bits == tape and source % 3**K == r,
            "unchanged binary and specified ternary cylinder",
        )
        w = witness(endpoint, o + K, o, T)
        killed.append(w is not None)
        if w:
            word = word_from_reverse(w["reverse_exponents"])
            k, cw = affine(word)
            m, rem = divmod(2 ** len(word) * endpoint - cw, 3**k)
            require(rem == 0 and m > 0, "ordinary paid source")
            require(
                actual(m, len(word)) == (word, endpoint),
                "literal complete inverse word",
            )
            require(3**k * 2**T > 3**o * 2 ** len(word), "full price")
    require(sum(killed) == 349, "complete 349-of-729 ternary coverage")
    require(
        not killed[0] and not killed[n % 3**K],
        "formal zero and actual source survive this finite window",
    )
    require(
        (witness(x, o + K, o, T) is not None) == killed[n % 3**K],
        "actual integer endpoint crosscheck",
    )
    return dict(
        original=n,
        T=T,
        tape=tape,
        odd=o,
        K=K,
        killed=sum(killed),
        total=len(killed),
        actual_residue=n % 3**K,
        actual_killed=killed[n % 3**K],
    )


def formal_and_height():
    formal = []
    for blocks in product(("1101110", "1110110"), repeat=3):
        tape = "".join(blocks)
        o, c = affine(tape)
        K = 8
        modulus = 3 ** (o + K)
        for N in (0, 1, 3):
            x = (3**o * N + c) * pow(2 ** len(tape), -1, modulus) % modulus
            w = witness(x, o + K, o, len(tape))
            require(
                w is None,
                "formal positive and zero survivors in all eight three-block words",
            )
            formal.append(dict(tape=tape, N=N, K=K))
    height = []
    for f in replay()["histories"]:
        n = f["original"]
        T = f["entry_steps"] + 7 * f["K"]
        tape, x = actual(n, T)
        o, c = affine(tape)
        least = -c * pow(3**o, -1, 2**T) % 2**T
        require(least == n and n < 2**T, "unique source at or below original height")
        height.append(
            dict(
                original=n,
                T=T,
                least_positive_binary_residue=least,
                original_ternary_residue=n % 729,
                endpoint=x,
            )
        )
    require(
        [r["original_ternary_residue"] for r in height] == [360, 264, 595],
        "originals are never substituted by new CRT representatives",
    )
    return dict(formal=formal, height=height)
