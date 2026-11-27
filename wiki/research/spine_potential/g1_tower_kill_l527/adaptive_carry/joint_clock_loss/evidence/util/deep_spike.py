"""All selected depths large, growing clearances, unbounded surplus: finite controls only."""

from checks import require
import json
import sys
from math import gcd
from pathlib import Path


from chain import chain, grouping_data, v2, v3, word_from_blocks
from grouping_charge import check as check_bound


def exponent(s, minimum):
    modulus = 1 << (s+4)
    period = 1 << (s+2)
    roots = [N for N in range(2, period, 4)
             if pow(3, N, modulus) == modulus//2-7]
    require(len(roots) == 1, 'deep_spike: len(roots) == 1')
    N = roots[0]
    while N <= minimum:
        N += period
    return N, period


def check(s, extra):
    G = 2*3**(s-1)
    H = 2*G//3+s
    K0 = G+H
    A = (1 << G)-1
    require(v3(A) == s, 'deep_spike: v3(A) == s')
    B = A//3**s
    N0, period = exponent(s, H+s)
    N = N0+extra*period
    t = N-H-s
    M = (3**t << K0)-B
    require(M > 0 and M & 1, 'deep_spike: M > 0 and M & 1')
    ds = [s,H,s]
    sts = [[0]*G, [0]*3]
    ch = chain(ds, sts, M)
    require(ch["banks"][1] == 3**(s+t), "deep_spike: ch['banks'][1] == 3 ** (s + t)")
    require(v2(3**N-1) == 3, 'deep_spike: v2(3 ** N - 1) == 3')
    require(v2(3**N+7) == s+3, 'deep_spike: v2(3 ** N + 7) == s + 3')
    require(ch["banks"][2] == (3**N+7) >> (s+3), "deep_spike: ch['banks'][2] == 3 ** N + 7 >> s + 3")
    # Verify the complete parity word at one original positive integer.
    x = (M << s)-1
    for bit in word_from_blocks(ds, sts+[[0]]):
        require(bit == (x & 1), 'deep_spike: bit == x & 1')
        x = (3*x+1)//2 if bit else x//2
    require(3*H-2*G == 3*s, 'deep_spike: 3 * H - 2 * G == 3 * s')
    require(3*s-6 > 0, 'deep_spike: 3 * s - 6 > 0')
    # Exact finite pd-score order and outgoing clearances.
    positions = [0, s+G, s+G+H+3]
    scores = [3*d-2*c for d,c in zip(ds,positions)]
    require(scores[0] > scores[1] > scores[2], 'deep_spike: scores[0] > scores[1] > scores[2]')
    ys = [ch["terms"][0]+ch["terms"][1], ch["terms"][2]]
    require(gcd(*ys) == 1 << K0, 'deep_spike: gcd(*ys) == 1 << K0')
    require([y >> K0 for y in ys] == [3**N,7], 'deep_spike: [y >> K0 for y in ys] == [3 ** N, 7]')
    Gamma = v3(ys[0])-H
    require(Gamma == s+t, 'deep_spike: Gamma == s + t')
    check_bound(ch, [[0,1],[2]])
    gd = grouping_data(ch["terms"], [[0,1],[2]])
    return dict(s=s, G=G, H=H, t=t, N=N, source_bits=M.bit_length(),
                K=ch["K"], q=K0, residual=s+3,
                clearances=[3*s,3*s-6], Gamma=Gamma, toll_valuation=s,
                residual_ratio=(s+3)/gd["hx"], **gd)


if __name__ == "__main__":
    for s in [3,4,5,6,8]:
        for extra in [0,3]:
            print(json.dumps(check(s, extra)), flush=True)
