"""A shallow-burst word with a pure ternary toll and actual deep finite realizers."""

from checks import require
import json
import sys
from math import gcd
from pathlib import Path


from chain import chain, grouping_data, stretch_map, v2, v3, word_from_blocks


STRETCH = tuple(map(int, "0010011001001000000"))


def check(t, N, depth=7):
    M = (3**t << 39)-1
    ds = [7, 20, depth]
    sts = [STRETCH, (0, 0, 0)]
    ch = chain(ds, sts, M)
    require(N == t + 32, 'ternary_spike: N == t + 32')
    require(ch["banks"][1] == 3**(t+12), "ternary_spike: ch['banks'][1] == 3 ** (t + 12)")
    require(ch["banks"][2] == (3**N+7) >> (depth+3), "ternary_spike: ch['banks'][2] == 3 ** N + 7 >> depth + 3")
    require(v2(3**N-1) == 3, 'ternary_spike: v2(3 ** N - 1) == 3')
    require(v2(3**N+7) == depth+3, 'ternary_spike: v2(3 ** N + 7) == depth + 3')
    x = (M << 7)-1
    seed = x
    w = word_from_blocks(ds, sts+[(0,)])
    for bit in w:
        require((x & 1) == bit, 'ternary_spike: x & 1 == bit')
        x = (3*x+1)//2 if bit else x//2
    # Finite suffix-record check: these three anchors dominate all later
    # anchors in this finite word. No infinite pd or H1 claim is made.
    tnow = 0
    anchors = []
    while tnow < len(w):
        if w[tnow] == 0:
            tnow += 1
            continue
        start = tnow
        while tnow < len(w) and w[tnow] == 1:
            tnow += 1
        anchors.append((start, tnow-start))
    selected = [0, 26, 49]
    for c in selected:
        d = next(d for r, d in anchors if r == c)
        require(all(3*d-2*c >= 3*dd-2*r for r, dd in anchors if r > c), 'ternary_spike: all((3 * d - 2 * c >= 3 * dd - 2 * r for r, dd in anchors if r > c))')
    ys = [ch["terms"][0]+ch["terms"][1], ch["terms"][2]]
    C = gcd(*ys)
    require(C == 1 << 39, 'ternary_spike: C == 1 << 39')
    require([y//C for y in ys] == [3**N, 7], 'ternary_spike: [y // C for y in ys] == [3 ** N, 7]')
    Gamma = v3(ys[0])-ch["alpha"][0] + v3(ys[1])
    require(Gamma == t+12, 'ternary_spike: Gamma == t + 12')
    gd = grouping_data(ch["terms"], [[0,1], [2]])
    return dict(t=t, N=N, seed=seed, depths=ds, K=ch["K"],
                tolls=ch["A"], Gamma=Gamma, q=v2(C), residual=ch["K"]-v2(C), **gd)


if __name__ == "__main__":
    require(stretch_map(STRETCH) == (5, 3**12, 19), 'ternary_spike: stretch_map(STRETCH) == (5, 3 ** 12, 19)')
    # Solve exactly for the exponent class of a 3-even-step gap then depth 7.
    modulus = 1 << 11
    roots = [N for N in range(2, 512, 4)
             if pow(3, N, modulus) == (modulus//2-7) % modulus]
    require(len(roots) == 1, 'ternary_spike: len(roots) == 1')
    N0 = roots[0]
    while N0 <= 32:
        N0 += 512
    for N in [N0, N0+512, N0+1024]:
        print(json.dumps(check(N-32, N)), flush=True)
