"""Grader's check that the case of finding F2 occurs on a plateau window.

Depth d = 11: M = 32 blocks, tabulated least degree m0 = 10, top degree
floor((M-1)/2) = 15. The words tried have spread at most 1 about slope 1/2:
b_0 = 1, then 15 pairs from {10, 01} whose choice sequence has period 5
except that choice 12 is flipped, then one free last letter. For each word
the convergents of every degree m <= 16 are enumerated by the grader's
Euclidean route (convergents_euclid.py, which certifies each degree). A
word is a witness when its convergent degrees in [m0, top] are exactly one
degree k and degree M/2 = 16 is also a convergent: then k and 16 are
consecutive convergents from the tabulated value on, while clause (iv)
needs 2*16 + 1 <= 32 and so says nothing about them.

For a witness, the least positive integer that follows the window at
d = 11 is computed from the composed block maps and checked by iterating T
step by step; every follower is congruent to it modulo 2^L. Its bit length
is compared with B = 3M + 2 = 98, the entering bound of the card's sentence.
"""

from fractions import Fraction

from convergents_euclid import convergents, deg, exact_contact, p_mul, p_sub

D, M, M0, TOP = 11, 32, 10, 15


def words():
    """Yield the candidate plateau words of 32 blocks."""
    for pattern in range(32):
        bits = [(pattern >> j) & 1 for j in range(5)]
        eps = [bits[t % 5] for t in range(15)]
        eps[12] ^= 1
        for last in (0, 1):
            yield pattern, last, [1] + [x for e in eps for x in ((1, 0) if e else (0, 1))] + [last]


def least_follower(word):
    """Return the least positive integer following the word at depth D, and L."""
    a = (3**D).bit_length() - 1 - 2
    c = 3**D - 2**D
    big_c, length = 0, 0
    for b in word:
        big_c = 3**D * big_c + c * 2**length
        length += a + b
    mod = 2**length
    y = (-big_c * pow(3 ** (D * len(word)), -1, mod)) % mod
    # literal check of the parity word 1^d 0^(G+b) per block
    x = y
    for b in word:
        for _ in range(D):
            assert x % 2 == 1
            x = (3 * x + 1) // 2
        for _ in range(a - D + b):
            assert x % 2 == 0
            x //= 2
    return y, length


def main():
    counts, bad = {}, {}

    def rec(name, ok):
        counts[name] = counts.get(name, 0) + 1
        bad[name] = bad.get(name, 0) + (not ok)

    stats = dict(windows=0, convergents=0, absent=0, degenerate_dim=0,
                 rank_m_no_conv=0, nonconsecutive_not_monomial=0)
    witnesses = []
    for pattern, last, word in words():
        assert len(word) == M
        s = [0]
        for b in word:
            s.append(s[-1] + b)
        e = [s[i] - Fraction(i, 2) for i in range(M + 1)]
        assert max(e) - min(e) <= 1
        c = [2**x for x in s]
        convs = convergents(c, M, rec, stats)
        degrees = [cv[0] for cv in convs]
        inside = [m for m in degrees if M0 <= m <= TOP]
        if len(inside) == 1 and M // 2 in degrees:
            witnesses.append((pattern, last, word, convs, c))
    print(f"words tried: {2 * 32}; witnesses: {len(witnesses)}")
    for name in counts:
        print(f"  {name}: {counts[name] - bad[name]}/{counts[name]} hold")
    if not witnesses:
        return 1
    pattern, last, word, convs, c = witnesses[0]
    degrees = [cv[0] for cv in convs]
    k = [m for m in degrees if M0 <= m <= TOP][0]
    pi_k = next(cv for cv in convs if cv[0] == k)
    pi_top = next(cv for cv in convs if cv[0] == M // 2)
    contact_k = exact_contact(pi_k[1], pi_k[2], c, M)
    det = p_sub(p_mul(pi_k[1], pi_top[2]), p_mul(pi_top[1], pi_k[2]))
    monomial = deg(det) == k + M // 2 and not any(det[: k + M // 2])
    y, length = least_follower(word)
    print(f"first witness: choice pattern {pattern:05b}, last letter {last}")
    print(f"  word: {''.join(map(str, word))}")
    print(f"  convergent degrees: {degrees}")
    print(f"  consecutive pair from m0 on: ({k}, {M // 2}); 2*{M // 2}+1 = {M + 1} > n = {M}")
    print(f"  exact contact of the degree-{k} convergent: {contact_k} (k + 16 = {k + 16}); "
          f"cross determinant a nonzero monomial of degree {k + 16}: {monomial}")
    print(f"  least follower at d = {D}: bit length {y.bit_length()}, window length L = {length}; "
          f"below 2^{3 * M + 2}: {y < 2 ** (3 * M + 2)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
