"""Exact linear congruence/cap formulation of cumulative gap rounding."""
from .common import require
from itertools import product
from fractions import Fraction as F
from .common import data, phases, cycle, word_of
from .geometric import word, odd_phases, check
from .midpoint import gaps_of

def model(g, r):
    sums = [0]
    for i in range(len(g)):
        sums.append(sums[-1] + g[i] + g[(i + r) % len(g)])
    floors = [a // 2 for a in sums[:-1]]
    variable = [i for i, a in enumerate(sums[:-1]) if a % 2]
    k = len(g)
    base = sum((3 ** (k - 1 - i) * 2 ** f for i, f in enumerate(floors)))
    weights = {i: 3 ** (k - 1 - i) * 2 ** floors[i] for i in variable}
    return (floors, variable, base, weights)

def main():
    d = 233
    src = cycle(1663, d)
    g = gaps_of(word_of(src))
    r = 3
    p = sum(g)
    k = len(g)
    Q = 2 ** p
    D = Q - 3 ** k
    M = max(src)
    f, var, base, weights = model(g, r)
    counts = dict(cube=0, legal=0, cap_pass=0, divisor_pass=0, joint_pass=0)
    hits = []
    for bits in product((0, 1), repeat=len(var)):
        counts['cube'] += 1
        t = f[:]
        for i, b in zip(var, bits):
            t[i] += b
        b = [v - u for u, v in zip(t, t[1:] + [p])]
        if min(b) < 1:
            continue
        counts['legal'] += 1
        u = [2 ** x for x in t]
        S = base + sum((weights[i] * v for i, v in zip(var, bits)))
        require(S == data(word(b))[1], 'S == data(word(b))[1]')
        rows = []
        for i in range(k):
            L = Q * sum((3 ** (i - 1 - j) * u[j] for j in range(i)))
            L += sum((3 ** (k + i - 1 - j) * u[j] for j in range(i, k)))
            rows.append((2 * M - d) * D * u[i] - 3 * d * L)
            require(F(d * L, D * u[i]) == odd_phases(b, d)[i], 'F(d * L, D * u[i]) == odd_phases(b, d)[i]')
        cap = all((v > 0 for v in rows))
        require(cap == (max(phases(word(b), d)) < M), 'cap == (max(phases(word(b), d)) < M)')
        integral = d * S % D == 0
        counts['cap_pass'] += cap
        counts['divisor_pass'] += integral
        if cap and integral:
            counts['joint_pass'] += 1
            hits.append(dict(bits=bits, gaps=b, S=S, min_cap_slack=min(rows), full_divisor_residue=d * S % D, unit_residue=S % D))
    print('linear-rounding', dict(source_gaps=g, shift=r, p=p, k=k, D=D, d=d, floors=f, variables=var, base=base, weights=weights, counts=counts, hits=hits))
    sourceS = data(word(g))[1]
    rotS = data(word(g[r:] + g[:r]))[1]
    mean = F(sourceS + rotS, 2)
    print('discrete-intermediate-value-failure', dict(sourceS=sourceS, rotatedS=rotS, mean=str(mean), base=base, last=base + sum(weights.values()), all_candidate_residue_mod16=base % 16, mean_residue_mod16=mean % 16))
    require(mean.denominator == 1 and base < mean < base + sum(weights.values()), 'mean.denominator == 1 and base < mean < base + sum(weights.values())')
    require(all((w % 16 == 0 for w in weights.values())) and mean % 16 != base % 16, 'all((w % 16 == 0 for w in weights.values())) and mean % 16 != base % 16')
    for g in ([2], [1, 1, 3], [1, 3]):
        if len(g) == 1:
            print('terminal-control', dict(gaps=g, mean=g, changed=False))
            continue
        for r in range(1, len(g)):
            rec = check(g, r, 1, 3)
            rec['nonterminal_word'] = any((v != 2 for v in rec['new']))
            print('rational-unit-control', rec)
