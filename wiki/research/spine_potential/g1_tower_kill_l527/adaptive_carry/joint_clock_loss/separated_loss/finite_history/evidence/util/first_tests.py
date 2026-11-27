"""Finite controls, not a uniform theorem. All edge membership is exact."""
import heapq
import json
import math
import sys
from pathlib import Path

from paths import HERE, ASSETS
from checks import require as need
from chain import chain, realizer, word_from_blocks, lg

OUT = HERE



def logcut(banks, r):
    """Minimum internal-cut cost among ALL partitions with edge lengths <=r."""
    k = len(banks) - 1
    dp, prev = [1] + [None] * k, [None] * (k+1)
    for j in range(1, k+1):
        w = 1 if j == k else banks[j]
        i = min(range(max(0, j-r), j), key=lambda i: dp[i])
        dp[j], prev[j] = dp[i] * w, i
    cuts, j = [], k
    while prev[j] != 0:
        j = prev[j]
        cuts.append(j)
    return lg(dp[k]), cuts[::-1]


def sbc():
    rows = []
    for k in (8, 16, 32):
        for kind in ('regular', 'burst'):
            ds = list(range(5, 6+k)) if kind == 'regular' else [7+6*i for i in range(k+1)]
            sts = [[0]]*k if kind == 'regular' else [[0] + [1,1,0]*((ds[i+1]-1)//3) for i in range(k)]
            w = word_from_blocks(ds, sts + [[0]])
            x = realizer(w)
            M = (x+1) >> ds[0]
            ch = chain(ds, sts, M)
            need(all(m % 3 for m in ch['banks'][1:]), 'every arriving bank prime to 3')
            rows.append(report_cut(kind, ch))
    # Reconstruct L3788 small terminating fixtures without changing its helper.
    from terminating import log2_mod_power3
    for theta, k in ((2,4), (3,3), (4,2)):
        a, b = 3**theta, 1 << (theta+1)
        E = sum(a**(k-1-i)*b**i for i in range(k))
        modulus = a**(k+1)
        target = (a*E*pow(b**k, -1, modulus)-1) % modulus
        G, order = log2_mod_power3(target, theta*(k+1))
        while G < 3 or b**k*((1 << G)+1) <= a*E:
            G += order
        M = (b**k*((1 << G)+1)-a*E)//modulus
        ch = chain([theta]*(k+1), [[0]]*k, M)
        need(3**theta*ch['banks'][-1]-1 == 1 << G, 'terminal halving tail')
        row = report_cut('terminating', ch)
        row.update(theta=theta, terminal_halvings=G)
        rows.append(row)
    (OUT/'sbc.json').write_text(json.dumps(rows, indent=2)+'\n')
    for row in rows:
        print(json.dumps(row), flush=True)


def report_cut(kind, ch):
    return dict(kind=kind, k=ch['k'], K=ch['K'], source_log=lg(ch['banks'][0]),
                end_log=lg(ch['banks'][-1]),
                cuts=[dict(r=r, min_cost=logcut(ch['banks'], r)[0],
                           ratio=logcut(ch['banks'], r)[0]/ch['K'],
                           indices=logcut(ch['banks'], r)[1]) for r in range(1,5)])


def edge_check(m, n, D, K, C, h):
    need(D >= h and K >= h and m > 0 and n > 0 and C > 0, 'positive separated edge')
    need(math.gcd(6, m*n*C) == 1, 'prime-to-six banks and tolls')
    need((n << K) == 3**D*m+C, 'exact edge identity')


def cycle_controls():
    for lam in (16,32,64,128):
        row = json.loads((ASSETS/f"beam_{lam}.json").read_text())
        cycle = row["cycle"]
        m, N, P = 1, 0, 1
        need(len(cycle) == 17 and row["h"] == 2, "cycle certificate domain")
        for edge in cycle:
            n, C, D, K = int(edge["n"]), int(edge["C"]), edge["D"], edge["K"]
            edge_check(m,n,D,K,C,2)
            m, N, P = n, N+K, P*C
        need(m == 1, "same-source cycle closes")
        num, den = map(int,row["exact_cycle_mean_lower"].split("/"))
        need(den == 10, "declared rational lower-bound denominator")
        need(1 << (99*N) > P**100 << (10*num*len(cycle)), "exact cycle mean lower bound")
        if lam == 64:
            need(num == 109 and N == 1790, "strict mean above 109/10 at total clock 1790")
        print(json.dumps(dict(lam=lam,N=N,edges=len(cycle),lower=f"{num}/{den}")), flush=True)


if __name__ == "__main__":
    sbc()
    cycle_controls()
