"""Exact positive-source cylinders for the commissioned binary macro grammar.

Enumerates every word through the specified finite depth. No finite census is
an exclusion of one positive integer realizing an infinite tape.
"""
import json
import math
from pathlib import Path
WORDS = ('1101110', '1110110')
CARRIES = (287, 251)
RESIDUES = (91, 39)
ROOT = Path(__file__).resolve().parent.parent / 'output'
ROOT.mkdir(exist_ok=True)

def replay(source, code, depth):
    x = source
    seen = {x}
    max_credit = 0
    for i in range(depth):
        symbol = code >> i & 1
        old = x
        for bit in WORDS[symbol]:
            if not x & 1 == int(bit):
                raise ValueError('failed exact obligation: x & 1 == int(bit)')
            max_credit = max(max_credit, (x + 1 & -(x + 1)).bit_length() - 1)
            x = (3 * x + 1) // 2 if x & 1 else x // 2
            if not x not in seen:
                raise ValueError('failed exact obligation: x not in seen')
            seen.add(x)
        if not x == (243 * old + CARRIES[symbol]) // 128:
            raise ValueError('failed exact obligation: x == (243 * old + CARRIES[symbol]) // 128')
        if not x > old:
            raise ValueError('failed exact obligation: x > old')
    if not max_credit <= 3:
        raise ValueError('failed exact obligation: max_credit <= 3')
    return x

def main(limit=16):
    rows = [(0, 0, 0)]
    A = M = 1
    table = []
    for depth in range(1, limit + 1):
        ai = pow(A, -1, 128)
        nxt = []
        for r, z, code in rows:
            for bit in (0, 1):
                t = (RESIDUES[bit] - z) * ai % 128
                rr = r + t * M
                zz = (243 * (z + t * A) + CARRIES[bit]) // 128
                nxt.append((rr, zz, code | bit << depth - 1))
        rows = nxt
        A *= 243
        M *= 128
        if not len(rows) == 2 ** depth:
            raise ValueError('failed exact obligation: len(rows) == 2 ** depth')
        if not len({r for r, z, code in rows}) == len(rows):
            raise ValueError('failed exact obligation: len({r for r, z, code in rows}) == len(rows)')
        r, z, code = min(rows)
        if not (r > 0 and replay(r, code, depth) == z):
            raise ValueError('failed exact obligation: r > 0 and replay(r, code, depth) == z')
        codes = ''.join((str(code >> i & 1) for i in range(depth)))
        item = dict(depth=depth, words=len(rows), minimum=r, image=z, code=codes, input_bits=r.bit_length(), ratio_log2_per_shortcut=math.log2(r) / (7 * depth))
        if table:
            item['gain'] = r / table[-1]['minimum']
        table.append(item)
    maps = []
    for word, b, r in zip(WORDS, CARRIES, RESIDUES):
        a0, b0, m0 = (1, 0, 1)
        for letter in word:
            bit = int(letter)
            a0, b0, m0 = (3 ** bit * a0, 3 ** bit * b0 + bit * m0, 2 * m0)
        if not (a0, b0, m0) == (243, b, 128):
            raise ValueError('failed exact obligation: (a0, b0, m0) == (243, b, 128)')
        if not -b * pow(243, -1, 128) % 128 == r:
            raise ValueError('failed exact obligation: -b * pow(243, -1, 128) % 128 == r')
        maps.append(dict(word=word, A=243, B=b, M=128, residue=r))
    result = dict(maps=maps, rate=(5 * math.log2(3) - 7) / 7, reciprocal_rate=7 / (5 * math.log2(3) - 7), finite=table)
    (ROOT / 'ge_bin.json').write_text(json.dumps(result, indent=2) + '\n')
    for row in table:
        print(json.dumps(row))
if __name__ == '__main__':
    main()
