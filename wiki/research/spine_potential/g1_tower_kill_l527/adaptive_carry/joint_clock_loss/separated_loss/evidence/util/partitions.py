"""Complete primitive charges on 12/16-term regular and shallow-burst rows.

Each ramp uses one least positive integer source for all its tested prefixes.
All positive 2/3 partitions at 12 terms; all positive 2 partitions at 16.
At 12 terms also test all 3^11 signed two-output column assignments and
every one-pair signed shear of every three-output partition. This explicitly
bounded signed class is not all rational or unbounded integer matrices.
"""
import bootstrap
from checks import require
import json
import math
import sys
from pathlib import Path
from chain import chain, lg, out, realizer, v2, v3, word_from_blocks
from normalized_source import normalize

def normal_row(ch, ds):
    stack, _ = normalize(ch, ds)
    source = ch['terms'][0]
    p = v3(source)
    high = [x for x in stack if v3(x[2]) >= p]
    J = high[-1][1] + 1 if high else 0
    q = sum(ch['Kl'][:J])
    row = [source + sum((x[2] for x in high)) >> q]
    row += [x[2] >> q for x in stack[len(high):]]
    require(sum(row) == ch['X'] >> q, "sum(row) == ch['X'] >> q")
    return (row, ch['K'] - q)

def examine(name, ds, sts, M, k):
    ch = chain(ds[:k + 1], sts[:k], M)
    row, N = normal_row(ch, ds[:k + 1])
    X = sum(row)
    n = len(row)
    powers = [3]
    while powers[-1].bit_length() < X.bit_length() + 3:
        powers.append(powers[-1] ** 2)

    def content(x):
        x = abs(x)
        a = v2(x)
        x >>= a
        b = 0
        for i in range(len(powers) - 1, -1, -1):
            if x % powers[i] == 0:
                x //= powers[i]
                b += 1 << i
        return (x, a, b)
    best = {}
    counts = {}
    zeros = {}

    def record(kind, ys, witness):
        counts[kind] = counts.get(kind, 0) + 1
        if any((y == 0 for y in ys)) or (len(ys) == 3 and any((X - y == 0 for y in ys))):
            zeros[kind] = zeros.get(kind, 0) + 1
            return
        require(sum(ys) == X, 'sum(ys) == X')
        g = math.gcd(*ys)
        og, ag, bg = content(g)
        cs = [content(y) for y in ys]
        lo = lg(og)
        lc = [lg(c) - lo for c, a, b in cs]
        phi = N - ag - sum(lc)
        hy = lg(max((abs(y) for y in ys)) // g)
        score = phi - 0.01 * hy
        if kind not in best or score > best[kind]['loss']:
            hu = max((a - ag + math.log2(3) * (b - bg) for c, a, b in cs))
            best[kind] = dict(loss=score, phi=phi, primitive_height=hy, smooth_point_height=hu, max_coefficient_height=max(lc), residual_clock=N - ag, outside_gcd_bits=lo, witness=witness)
    subs = [0] * (1 << n - 1)
    for mask in range(1, len(subs)):
        lsb = mask & -mask
        subs[mask] = subs[mask ^ lsb] + row[lsb.bit_length()]
    for mask in range(len(subs) - 1):
        u = row[0] + subs[mask]
        record('positive2', [u, X - u], mask)
    if n <= 12:

        def signed2(i, u, digits):
            if i == n:
                record('signed2', [u, X - u], digits)
                return
            for z in [-1, 0, 1]:
                signed2(i + 1, u + z * row[i], digits + [z])
        signed2(1, row[0], [])

        def positive3(i, ys, labels, seen):
            if i == n:
                if seen < 2:
                    return
                record('positive3', ys, labels)
                for r in range(3):
                    for t in range(3):
                        if r == t:
                            continue
                        zs = ys[:]
                        zs[r] -= ys[t]
                        zs[t] *= 2
                        record('signed3_shear', zs, [labels, r, t])
                return
            for j in range(min(seen + 1, 2) + 1):
                zs = ys[:]
                zs[j] += row[i]
                positive3(i + 1, zs, labels + [j], max(seen, j))
        positive3(1, [row[0], 0, 0], [0], 0)
    for rec in best.values():
        for key, value in rec.items():
            if isinstance(value, float):
                rec[key] = round(value, 6)
    print(json.dumps(dict(name=name, k=k, N=N, terms=n, source_bits=M.bit_length(), original_toll_charge=sum((lg(A) for A in ch['A'])), ungrouped_loss=N - sum((lg(out(t)) for t in row)) - 0.01 * lg(X), counts=counts, zeros=zeros, best=best)), flush=True)
if __name__ == '__main__':
    for name in ['regular', 'burst']:
        ds = [7 + 6 * i for i in range(16)]
        if name == 'regular':
            sts = [[0]] * 15
        else:
            sts = []
            for i in range(15):
                G = (3 * ds[i + 1] - ds[i]) // 2
                require((G - 1) % 3 == 0, '(G - 1) % 3 == 0')
                sts.append([0] + [1, 1, 0] * ((G - 1) // 3))
        M = realizer(word_from_blocks(ds, sts + [[0]])) + 1 >> ds[0]
        for k in [11, 15]:
            examine(name, ds, sts, M, k)
