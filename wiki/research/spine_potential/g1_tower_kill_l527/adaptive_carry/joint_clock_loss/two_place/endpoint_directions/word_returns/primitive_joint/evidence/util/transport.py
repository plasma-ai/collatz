"""Exact actual-word content and recoloring controls, with one source per row.

No floating-point comparison certifies a bound. Logs only label the exact data.
All generated products are disposable output.
"""
from local_checks import require, OUT
from pathlib import Path
import importlib.util
import json
import math
from fractions import Fraction
import partitions as ch
ex = ch.ex

def partitions(E, f):
    ms, N, S = ex.hist(E)
    X = ms[f] << N[f]
    terms = [3 ** (S[f] - S[i + 1]) * (1 << N[i]) * E[i]['C'] for i in range(f)]
    if f <= 13:
        masks = range(1, 1 << f)
    else:
        masks = set()
        for p in range(1, 8):
            for pat in range(1, 1 << p):
                masks.add(sum((1 << i for i in range(f) if pat >> i % p & 1)))
        masks.update(((1 << f) - 1 ^ (1 << k) - 1 for k in range(f)))
    rows = []
    for mask in sorted(masks):
        Y = sum((t for i, t in enumerate(terms) if mask >> i & 1))
        g = math.gcd(ms[f], Y)
        full = math.gcd(X, Y)
        budget = (1 << ex.v(full, 2)) * ex.out(Y // full) * ex.out((X - Y) // full)
        require(g == ex.out(full), 'transport.py:36')
        rows.append(dict(mask=mask, Y=Y, g=g, budget=budget))
    return (rows, terms)

def run():
    output = []
    for name, x, E in ch.histories():
        ms, N, S = ex.hist(E)
        _, letters = ex.word(x, 400000)
        xs, _ = ex.word(x, 400000)
        edges = len(E)
        block_count = 0
        for p in range(edges):
            for q in range(p + 1, edges + 1):
                L, T, B = ex.block(ms, N, S, p, q)
                last=E[q-1]
                require(B >= (1 << (L-last['K']))*last['C'], 'last carry in a complete block')
                last = E[q - 1]
                end_t = last['t'] + last['d'] + last['G']
                endpoint = xs[end_t] + 1
                d_end = ex.v(endpoint, 2)
                w_end = ex.v(endpoint, 3)
                zeta_end = d_end + w_end
                require(endpoint == (1 << d_end) * 3 ** w_end * ms[q], 'transport.py:60')
                require(L - zeta_end - 1 >= 0, 'transport.py:61')
                require(B <= 3 ** (L - zeta_end - 1), 'transport.py:62')
                require(B % math.gcd(ms[p], ms[q]) == 0, 'transport.py:63')
                start_t = E[p]['t'] + E[p]['d']
                word_seg = letters[start_t:end_t]
                G = len(word_seg)
                o = sum(word_seg)
                A = 0
                for k, bit in enumerate(word_seg):
                    A = 3 * A if bit else A + (1 << k)
                require(word_seg[0] == word_seg[-1] == 0, 'transport.py:72')
                require(G + d_end == L, 'transport.py:73')
                require(E[p]['zeta'] + o - w_end == T, 'transport.py:74')
                require(A == B * 3 ** w_end, 'transport.py:75')
                require(A <= 3 ** (G - 1), 'transport.py:76')
                block_count += 1
        f = min(edges, 12)
        rows, terms = partitions(E, f)
        bymask = {row['mask']: row for row in rows}
        tested_pairs = 0
        one_edits = 0
        complements = 0
        max_pair = None
        for row in rows:
            mask = row['mask']
            candidates = set()
            for i in range(f):
                if mask ^ 1 << i in bymask:
                    candidates.add(mask ^ 1 << i)
            for p in range(f):
                for length in (2, 3, 5):
                    q = min(f, p + length)
                    edit = (1 << q) - 1 ^ (1 << p) - 1
                    if mask ^ edit in bymask:
                        candidates.add(mask ^ edit)
            comp = (1 << f) - 1 ^ mask
            if comp in bymask:
                candidates.add(comp)
            for other in sorted(candidates):
                if other <= mask:
                    continue
                rr = bymask[other]
                diff = mask ^ other
                p, q = ((diff & -diff).bit_length() - 1, diff.bit_length())
                H = row['Y'] - rr['Y']
                require(H != 0, 'transport.py:111')
                overlap = math.gcd(row['g'], rr['g'])
                require(ex.out(H) % overlap == 0, 'transport.py:113')
                _, _, B = ex.block(ms, N, S, p, q)
                require(ex.out(H) <= B, 'transport.py:115')
                require(row['g'] * rr['g'] <= ms[f] * overlap, 'transport.py:116')
                if diff & diff - 1 == 0:
                    require(E[p]['C'] % overlap == 0, 'transport.py:118')
                    one_edits += 1
                if other == comp:
                    require(ms[0] % overlap == 0, 'transport.py:121')
                    require(row['g'] * rr['g'] <= ms[f] * math.gcd(row['g'], ms[0]), 'transport.py:122')
                    complements += 1
                tested_pairs += 1
                score = ex.lg(row['g']) + ex.lg(rr['g']) - ex.lg(ms[f])
                if max_pair is None or score > max_pair['overlap_required_bits']:
                    max_pair = dict(masks=[mask, other], edit_window=[p, q], clock=N[q] - N[p], overlap=str(overlap), gcds=[str(row['g']), str(rr['g'])], overlap_required_bits=score, signed_outside=str(ex.out(H)), block_toll=str(B))
        pack_count = 0
        worst_density = None
        for b in range(f):
            prefixes, _ = partitions(E, b + 1)
            for row in prefixes[:128]:
                A = (ms[b + 1] << N[b + 1]) - row['Y']
                R = ex.out(A)
                content = []
                for j in range(b + 1, min(f, b + 6) + 1):
                    Y0 = 3 ** (S[j] - S[b + 1]) * A
                    g = math.gcd(ms[j], Y0)
                    require(R % g == 0, 'transport.py:145')
                    content.append((j, g))
                    lc = math.lcm(*(g0 for _, g0 in content))
                    overlaps = math.prod((math.gcd(g0, g1) for i, (_, g0) in enumerate(content) for _, g1 in content[i + 1:]))
                    prod = math.prod((g0 for _, g0 in content))
                    require(prod <= lc * overlaps <= R * overlaps, 'transport.py:152')
                    for i, (j0, g0) in enumerate(content):
                        for j1, g1 in content[i + 1:]:
                            _, _, B = ex.block(ms, N, S, j0, j1)
                            require(B % math.gcd(g0, g1) == 0, 'transport.py:156')
                    pack_count += 1
        output.append(dict(history=name, source_x=str(x), source_bank=str(ms[0]), edges=edges, actual_blocks=block_count, endpoint_for_recoloring=f, partition_count=len(rows), recoloring_pairs=tested_pairs, single_edits=one_edits, complements=complements, maximal_pair=max_pair, packing_checks=pack_count))
        print(name, 'blocks', block_count, 'recolorings', tested_pairs, 'packing', pack_count, 'max overlap bits', round(max_pair['overlap_required_bits'], 3), flush=True)
    (OUT / 'transport.json').write_text(json.dumps(output, indent=2) + '\n')
if __name__ == '__main__':
    run()
