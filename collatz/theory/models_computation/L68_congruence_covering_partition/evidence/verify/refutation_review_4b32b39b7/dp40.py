#!/usr/bin/env python3
"""Reviewer leg 3: survivor counts from the parity-word definition.

A class mod 2^k is never-dipped through k iff its parity word
w_1..w_k has, for every prefix length j, m^{a_j} >= 2^j where a_j is the
number of ones among w_1..w_j.  Writing alpha_j for the least a with
m^a >= 2^j, that is a_j >= alpha_j for all j <= k.  Count words by the
ones-count DP W(j, a) with the floor alpha_j (exact Python ints).
Also g(j) = number of words alive through j-1 whose j-th letter makes
a_j < alpha_j (only a 0 can do it, since alpha_j - alpha_{j-1} <= 1).
Cross-checked against the brute-force residue enumeration for k <= 22
in the report; here it prints the table and N3(40).
"""


def alpha(m, j):
    a = 0
    while m ** a < (1 << j):
        a += 1
    return a


def survivors(m, K):
    W = {0: 1}  # a -> count of alive words of length j
    N = [1]
    g = [0]
    for j in range(1, K + 1):
        al = alpha(m, j)
        nxt = {}
        dead = 0
        for a, w in W.items():
            for letter in (0, 1):
                a1 = a + letter
                if a1 >= al:
                    nxt[a1] = nxt.get(a1, 0) + w
                else:
                    dead += w
        W = nxt
        N.append(sum(W.values()))
        g.append(dead)
    return N, g


def main():
    N, g = survivors(3, 40)
    print('N3(k) k=1..22:', N[1:23])
    print('g3(j) j=1..22:', g[1:23])
    print('N3(40) =', N[40], 'fraction =', N[40] / 2 ** 40)
    print('k=40 identity 2^40 - sum g(j) 2^(40-j) =',
          (1 << 40) - sum(g[j] << (40 - j) for j in range(1, 41)))
    print('alive levels with g>0 (j<=40):', [j for j in range(1, 41) if g[j]])
    print('staircase j<=40:', [j for j in range(1, 41)
                               if any((1 << (j - 1)) <= 3 ** a < (1 << j)
                                      for a in range(40))])
    N5, g5 = survivors(5, 12)
    print('N5(k) k=1..12:', N5[1:], 'g5:', g5[1:])
    print('L21 fractions: N3(20)/2^20 =', N[20] / 2 ** 20,
          'N3(40)/2^40 =', N[40] / 2 ** 40)


if __name__ == '__main__':
    main()
