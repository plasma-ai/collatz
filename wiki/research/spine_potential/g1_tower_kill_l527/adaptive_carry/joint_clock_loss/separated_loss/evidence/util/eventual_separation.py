"""Exact tests of separation with a finite initial low-depth segment."""
import bootstrap
from checks import require
import json
import math
import sys
from pathlib import Path
from chain import chain, out, realizer, v2, v3, word_from_blocks

def check(ds, stretches, h, tail_depth, initial_count, source):
    s = min(ds[1:])
    z = h - 1
    require(s >= max(2, h), 's >= max(2, h)')
    require(min(ds[initial_count + 1:], default=tail_depth) >= tail_depth, 'min(ds[initial_count + 1:], default=tail_depth) >= tail_depth')
    require(3 ** (tail_depth - z) > 2 ** tail_depth, '3 ** (tail_depth - z) > 2 ** tail_depth')
    ch = chain(ds, stretches, source)
    work = []
    for i, term in enumerate(ch['terms'][1:]):
        work.append((i, i, term))
        while len(work) > 1 and v3(work[-2][2]) - v3(work[-1][2]) < h:
            right, left = (work.pop(), work.pop())
            work.append((left[0], right[1], left[2] + right[2]))
    denominator = 3 ** s - 2 ** (s + 1)
    for l, r, term in work:
        require(denominator * out(term) <= 3 ** (s + z * (r - l)) * math.prod(ch['A'][l:r + 1]), "denominator * out(term) <= 3 ** (s + z * (r - l)) * math.prod(ch['A'][l:r + 1])")
    source_sum = ch['terms'][0]
    swallowed = 0
    raw_count = 0
    for l, r, term in work:
        if v3(source_sum) - v3(term) >= h:
            break
        source_sum += term
        swallowed += 1
        raw_count = r + 1
    q = sum(ch['Kl'][:raw_count])
    require(v2(source_sum) == q, 'v2(source_sum) == q')
    c = out(source)
    c_bound = c * 3 ** (z * initial_count)
    require(3 ** ((tail_depth - z) * q) <= c_bound ** tail_depth << tail_depth * q, '3 ** ((tail_depth - z) * q) <= c_bound ** tail_depth << tail_depth * q')
    require(out(ch['banks'][raw_count]) <= c_bound, "out(ch['banks'][raw_count]) <= c_bound")
    row = [source_sum >> q] + [term >> q for _, _, term in work[swallowed:]]
    require(sum(row) == ch['X'] >> q, "sum(row) == ch['X'] >> q")
    require(all((v3(x) - v3(y) >= h for x, y in zip(row, row[1:]))), 'all((v3(x) - v3(y) >= h for x, y in zip(row, row[1:])))')
    if len(row) > 1:
        exponents = [v2(x) for x in row[1:]] + [ch['K'] - q]
        require(exponents[0] == 0, 'exponents[0] == 0')
        require(all((y - x >= h for x, y in zip(exponents, exponents[1:]))), 'all((y - x >= h for x, y in zip(exponents, exponents[1:])))')
    require(denominator ** len(work) * math.prod((out(x) for x in row)) <= c_bound * 3 ** (s * len(work) + z * (ch['k'] - len(work))) * math.prod(ch['A']), "denominator ** len(work) * math.prod((out(x) for x in row)) <= c_bound * 3 ** (s * len(work) + z * (ch['k'] - len(work))) * math.prod(ch['A'])")
    return dict(h=h, initial_count=initial_count, tail_depth=tail_depth, resets=ch['k'], source_bits=source.bit_length(), q=q, input_c_bits=c.bit_length(), output_c_bits=out(row[0]).bit_length(), bound_c_bits=c_bound.bit_length(), retained_terms=len(row))
if __name__ == '__main__':
    records = []
    for h in (2, 3, 5):
        tail_depth = 4 * h
        g = 2 * 3 ** (h - 1)
        ds = [h, h] + [tail_depth + 3 * j for j in range(1, 9)]
        stretches = [[0] * g] + [[0] for _ in range(len(ds) - 2)]
        x = realizer(word_from_blocks(ds, stretches + [[0]]))
        source = x + 1 >> ds[0]
        for length in (2, 4, 8, 9):
            records.append(check(ds[:length + 1], stretches[:length], h, tail_depth, 1, source))
    for record in records:
        print(json.dumps(record), flush=True)
