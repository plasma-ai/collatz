"""Paid h-separated ternary coarsening, with the original source retained.

The elementary proof is recorded in L3786. Exact guards check
the quantitative source-clock and toll-product accounts, not a loss supplier.
"""
import bootstrap
from checks import require
import json
import math
import random
import sys
from pathlib import Path
from chain import chain, out, realizer, v2, v3, word_from_blocks
from orbit import anchors_stretches, orbit_chain, select_chain

def separated(ch, ds, h):
    s = min(ds[1:])
    z = h - 1
    require(s >= 2 and h >= 1 and (3 ** (s - z) > 2 ** s), 's >= 2 and h >= 1 and (3 ** (s - z) > 2 ** s)')
    stack = []
    merges = 0
    denominator = 3 ** s - 2 ** (s + 1)
    require(denominator > 0, 'denominator > 0')
    for i, term in enumerate(ch['terms'][1:]):
        stack.append([i, i, term])
        while len(stack) >= 2 and v3(stack[-2][2]) - v3(stack[-1][2]) < h:
            right = stack.pop()
            left = stack.pop()
            item = [left[0], right[1], left[2] + right[2]]
            stack.append(item)
            merges += 1
    require(all((v3(x[2]) - v3(y[2]) >= h for x, y in zip(stack, stack[1:]))), 'all((v3(x[2]) - v3(y[2]) >= h for x, y in zip(stack, stack[1:])))')
    for l, r, total in stack:
        require(v2(total) == ch['beta'][l], "v2(total) == ch['beta'][l]")
        require(v3(total) >= ch['alpha'][l] - z * (r - l), "v3(total) >= ch['alpha'][l] - z * (r - l)")
        require(denominator * out(total) <= 3 ** (s + z * (r - l)) * math.prod(ch['A'][l:r + 1]), "denominator * out(total) <= 3 ** (s + z * (r - l)) * math.prod(ch['A'][l:r + 1])")
    M = ch['banks'][0]
    c = out(M)
    P = ch['D'] + v3(M)
    source = ch['terms'][0]
    swallowed = 0
    J = 0
    for l, r, total in stack:
        if v3(source) - v3(total) >= h:
            break
        source += total
        swallowed += 1
        J = r + 1
        require(v3(source) >= P - z * swallowed, 'v3(source) >= P - z * swallowed')
    q = sum(ch['Kl'][:J])
    require(v2(source) == q, 'v2(source) == q')
    require(3 ** ((s - z) * q) <= c ** s << s * q, '3 ** ((s - z) * q) <= c ** s << s * q')
    require(out(ch['banks'][J]) <= c, "out(ch['banks'][J]) <= c")
    row = [source >> q] + [total >> q for l, r, total in stack[swallowed:]]
    require(all((v3(x) - v3(y) >= h for x, y in zip(row, row[1:]))), 'all((v3(x) - v3(y) >= h for x, y in zip(row, row[1:])))')
    require(sum(row) == ch['X'] >> q, "sum(row) == ch['X'] >> q")
    require(out(row[0]) <= c, 'out(row[0]) <= c')
    N = ch['K'] - q
    if len(row) > 1:
        bs = [v2(x) for x in row[1:]] + [N]
        require(bs[0] == 0, 'bs[0] == 0')
        require(all((y - x >= s for x, y in zip(bs, bs[1:]))), 'all((y - x >= s for x, y in zip(bs, bs[1:])))')
        prefix = row[0]
        for term in row[1:]:
            require(v2(prefix) == v2(term), 'v2(prefix) == v2(term)')
            prefix += term
    else:
        require(N == 0, 'N == 0')
    coefficient_product = math.prod((out(x) for x in row))
    t_all = len(stack)
    require(denominator ** t_all * coefficient_product <= c * 3 ** (s * t_all + z * (ch['k'] - t_all)) * math.prod(ch['A']), "denominator ** t_all * coefficient_product <= c * 3 ** (s * t_all + z * (ch['k'] - t_all)) * math.prod(ch['A'])")
    return dict(s=s, h=h, k=ch['k'], N=N, clock=ch['K'], absorbed_clock=q, swallowed_blocks=swallowed, remaining_tolls=len(row) - 1, merges=merges, source_out_bits=c.bit_length(), output_source_out_bits=out(row[0]).bit_length())

def fixture(ds, sts):
    M = realizer(word_from_blocks(ds, sts + [[0]])) + 1 >> ds[0]
    return chain(ds, sts, M)
if __name__ == '__main__':
    records = []
    ds = [3, 3]
    ch = fixture(ds, [[0] * 18])
    rec = separated(ch, ds, 2)
    require(rec['remaining_tolls'] == 0 and rec['N'] == 0, "rec['remaining_tolls'] == 0 and rec['N'] == 0")
    records.append(dict(name='entire_prefix_absorbed', **rec))
    ds = [6, 6, 6]
    sts = [[0] * 162, [0]]
    ch = fixture(ds, sts)
    rec = separated(ch, ds, 2)
    require(rec['swallowed_blocks'] > 0 and rec['absorbed_clock'] == 168, "rec['swallowed_blocks'] > 0 and rec['absorbed_clock'] == 168")
    records.append(dict(name='source_gap_one', **rec))
    ds = [6, 6, 6]
    ch = fixture(ds, [[0], [0] * 54])
    merged = ch['terms'][1] + ch['terms'][2]
    require(v3(ch['terms'][1]) - v3(ch['terms'][2]) == 2, "v3(ch['terms'][1]) - v3(ch['terms'][2]) == 2")
    require((3 ** 6 - 2 ** 7) * out(merged) > 3 ** 6 * math.prod(ch['A']), "(3 ** 6 - 2 ** 7) * out(merged) > 3 ** 6 * math.prod(ch['A'])")
    records.append(dict(name='near_drop_needs_charge', **separated(ch, ds, 3)))
    ds = [3, 3, 3, 3]
    ch = fixture(ds, [[0], [0] * 6, [0] * 54])
    require([v3(x) for x in ch['terms'][1:]] == [6, 5, 4], "[v3(x) for x in ch['terms'][1:]] == [6, 5, 4]")
    records.append(dict(name='successive_near_drops', **separated(ch, ds, 2)))
    for D, shift in [(6, 0), (6, 1), (9, 0)]:
        G = 2 * 3 ** (D + shift - 1)
        H = (2 * G + D) // 3
        ds = [D, D, H]
        ch = fixture(ds, [[0], [0] * G])
        records.append(dict(name='phase_inversion', D=D, shift=shift, **separated(ch, ds, 2)))
    for name in ['regular', 'burst']:
        ds = [7 + 6 * i for i in range(16)]
        sts = []
        for i in range(15):
            G = (3 * ds[i + 1] - ds[i]) // 2
            sts.append([0] if name == 'regular' else [0] + [1, 1, 0] * ((G - 1) // 3))
        M = fixture(ds, sts)['banks'][0]
        for k in [3, 7, 11, 15]:
            ch = chain(ds[:k + 1], sts[:k], M)
            for h in [1, 2, 4]:
                records.append(dict(name=name, **separated(ch, ds[:k + 1], h)))
    rng = random.Random(3786)
    totals = dict(cases=0, merges=0, absorptions=0, max_absorbed_clock=0)
    for _ in range(400):
        k = rng.randrange(2, 12)
        s = rng.randrange(4, 20)
        ds = [rng.randrange(s, s + 10) for _ in range(k + 1)]
        sts = []
        for _ in range(k):
            G = rng.randrange(1, 45)
            sts.append([0] if G == 1 else [0] + [rng.randrange(2) for _ in range(G - 2)] + [0])
        ch = fixture(ds, sts)
        for h in [1, max(1, s // 4)]:
            rec = separated(ch, ds, h)
            totals['cases'] += 1
            totals['merges'] += rec['merges']
            totals['absorptions'] += bool(rec['absorbed_clock'])
            totals['max_absorbed_clock'] = max(totals['max_absorbed_clock'], rec['absorbed_clock'])
    ch = chain([3, 1], [[0]], 1)
    require(ch['banks'] == [1, 7], "ch['banks'] == [1, 7]")
    w = orbit_chain((1 << 17) - 1) + [1, 0] * 4
    anchors = anchors_stretches(w)
    selected = [i for i, (c, d) in enumerate(anchors) if d >= 3]
    ds, sts, _ = select_chain(w, selected)
    ch = chain(ds, sts, 1)
    rec = separated(ch, ds, 2)
    require(rec['absorbed_clock'] == 0, "rec['absorbed_clock'] == 0")
    records.append(dict(name='smooth_original_source', **rec))
    for rec in records:
        print(json.dumps(rec), flush=True)
    print(json.dumps(totals), flush=True)
