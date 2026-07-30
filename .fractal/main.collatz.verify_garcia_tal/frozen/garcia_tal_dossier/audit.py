#!/usr/bin/env python3
"""Exact finite audit harness for the Garcia--Tal -> FLOOR composition.

The infinite proof is in AUDIT.md.  This script checks its algebraic carrier,
the floor-vs-ceiling translation edge case, parity-word exactness, a bounded
instance of the internally minted Heppner census, and firing controls.
"""
from argparse import ArgumentParser


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def iterate(x: int, n: int) -> int:
    for _ in range(n):
        x = T(x)
    return x


def affine(n: int, N: int):
    """Return T^N(n), odd count q, carry c in 2^N*T^N=3^q*n+c."""
    x = n
    q = 0
    c = 0
    word = []
    for t in range(N):
        odd = x & 1
        word.append(odd)
        if odd:
            q += 1
            c = 3 * c + (1 << t)
        x = T(x)
        assert (1 << (t + 1)) * x == 3**q * n + c
        assert 0 <= c <= 3 ** (t + 1) - 2 ** (t + 1)
    return x, q, c, tuple(word)


def lemma1_check(max_n: int, max_depth: int, max_shift: int):
    checks = 0
    for k in range(max_depth + 1):
        for n in range(1, max_n + 1):
            x, q, _, _ = affine(n, k)
            for r in range(max_shift + 1):
                assert iterate(n + r * (1 << k), k) == x + r * 3**q
                checks += 1
    return checks


def parity_bijection(max_depth: int):
    rows = []
    for N in range(1, max_depth + 1):
        words = {affine(n, N)[3] for n in range(1 << N)}
        assert len(words) == 1 << N
        rows.append((N, len(words)))
    return rows


def floor_translation_check(max_k: int, max_x: int):
    checks = 0
    for k in range(1, max_k + 1):
        beta = 1 << (k.bit_length() - 1)  # 2^floor(log2 k), as in the paper
        for x in range(1, max_x + 1):
            z1 = (x - 1) // beta
            assert z1 * beta < x <= (z1 + 1) * beta
            for y in range(x, x + k):
                a = y - z1 * beta
                b = y - (z1 + 1) * beta
                assert (1 <= a <= k) or (1 <= b <= k)
                checks += 1

    # Mutation: replacing floor by ceiling makes the claimed two-translate
    # cover false.  Find and return the first exact witness.
    witness = None
    for k in range(2, max_k + 1):
        beta = 1 << ((k - 1).bit_length())  # 2^ceil(log2 k)
        if beta == k:
            continue
        for x in range(1, max_x + 1):
            z1 = (x - 1) // beta
            for y in range(x, x + k):
                a = y - z1 * beta
                b = y - (z1 + 1) * beta
                if not ((1 <= a <= k) or (1 <= b <= k)):
                    witness = (k, beta, x, y, a, b)
                    break
            if witness:
                break
        if witness:
            break
    assert witness is not None
    return checks, witness


def census(k: int) -> int:
    """g(k) for the explicit internal choice delta_1=1/20."""
    N = k.bit_length() - 1
    out = 0
    for n in range(1, k + 1):
        y = iterate(n, N)
        if y**20 * k >= n**20:
            out += 1
    return out


def census_checks(max_power: int):
    rows = []
    for N in range(4, max_power + 1):
        k = 1 << N
        g = census(k)
        # g <= 3*k^(199/200), checked without roots.
        assert g**200 <= 3**200 * k**199
        rows.append((N, k, g))
    return rows


def periodic_mutation():
    """Dropping 'infinite orbit' makes same-time collision freedom fail."""
    vals = [27]
    for _ in range(250):
        vals.append(T(vals[-1]))
    for i in range(len(vals)):
        for j in range(i + 1, len(vals)):
            if vals[i] == vals[j]:
                continue
            for k in range(1, 80):
                if iterate(vals[i], k) == iterate(vals[j], k):
                    return vals[i], vals[j], k, iterate(vals[i], k)
    raise AssertionError("periodic mutation did not fire")


def main():
    ap = ArgumentParser()
    ap.add_argument("--max-n", type=int, required=True)
    ap.add_argument("--max-depth", type=int, required=True)
    ap.add_argument("--max-shift", type=int, required=True)
    ap.add_argument("--max-k", type=int, required=True)
    ap.add_argument("--max-x", type=int, required=True)
    ap.add_argument("--census-power", type=int, required=True)
    ns = ap.parse_args()

    print("GARCIA--TAL -> FLOOR AUDIT HARNESS (exact integers)")
    lc = lemma1_check(ns.max_n, ns.max_depth, ns.max_shift)
    print(f"Lemma 1 affine-shift checks: {lc}")
    pb = parity_bijection(ns.max_depth)
    print(f"parity bijection: depths 1..{pb[-1][0]}, final {pb[-1][1]} words")
    tc, wit = floor_translation_check(ns.max_k, ns.max_x)
    print(f"floor-translation cover checks: {tc}")
    print("ceiling mutation fires: k,beta,x,y,residuals =", wit)
    rows = census_checks(ns.census_power)
    print("internal delta1=1/20 census rows (N,k,g):")
    for row in rows:
        print(" ", row)
    print("periodic-orbit mutation (u,v,k,common) =", periodic_mutation())

    # Rational/exponential certificates used in AUDIT.md.
    assert 3**5 < 2**8                    # log2 3 < 8/5
    assert 3**10 < 2**17                  # log2(3/2) < 7/10
    assert 7 * 29 > 200                   # .95N-2 > .88N at N>=29
    print("exponent certificates: 3^5<2^8 and 3^10<2^17")
    print("OVERALL PASS")


if __name__ == "__main__":
    main()
