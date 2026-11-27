"""Exact complete-run swap consumer and scoped first tests.

The controls change forcing to obtain nonempty ordinary sources. The universal
implication is proved in the claim proof; no control is presented as an
ordinary unit-forcing cycle.
"""

from fractions import Fraction as F
from math import gcd
from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
P, Q, S, R, K = 3**12, 2**17, 3**10, 2**16, 111031013


def require(test, message):
    if not CHECKER.check(message, bool(test)):
        raise RuntimeError(message)


def affine(word, coord):
    maps = {'W': {'A': (P, K, Q), 'B': (S, 0, R)},
            'Y': {'A': (P, 607537, Q), 'B': (S, 70025, R)}}[coord]
    p, c, q = 1, 0, 1
    for letter in word:
        lp, lc, lq = maps[letter]
        p, c, q = lp*p, lp*c + lc*q, lq*q
    return p, c, q


def cycle(word, coord, forcing=1):
    p, c, q = affine(word, coord)
    require(q > p, 'positive conductor')
    start = F(forcing*c, q-p)
    values = [start]
    for letter in word:
        lp, lc, lq = affine(letter, coord)
        values.append((lp*values[-1] + forcing*lc)/lq)
    require(values[-1] == start and min(values) > 0, 'positive rational closure')
    return values[:-1]


def cut_at_preminimum(word, coord):
    values = cycle(word, coord)
    j = min(range(len(word)), key=lambda i: values[i])
    cut = (j-1) % len(word)
    require(word[cut] == 'B' and word[j] == 'A', 'minimum follows B and precedes A')
    word = word[cut:] + word[:cut]
    values = cycle(word, coord)
    require(values[1] == min(values), 'cut immediately before global minimum')
    return word


def run_blocks(word):
    blocks = []
    for i in range(len(word)-1):
        if word[i:i+2] != 'BA':
            continue
        j = i+1
        while j < len(word) and word[j] == 'A':
            j += 1
        blocks.append((i, j-i-1))
    require(blocks and blocks[0][0] == 0, 'first block contains distinguished B')
    require(all(i+k < j for (i,k),(j,ell) in zip(blocks, blocks[1:])), 'disjoint blocks')
    return blocks


def edit(word, blocks, mask):
    changed = list(word)
    for j, (i, k) in enumerate(blocks):
        if mask >> j & 1:
            changed[i:i+k+1] = ['A']*k + ['B']
    return ''.join(changed)


def inspect(runs, coord):
    original = ''.join('A'*k+'B'*ell for k, ell in runs)
    word = cut_at_preminimum(original, coord)
    blocks = run_blocks(word)
    p, c, q = affine(word, coord)
    D = q-p
    d = D//gcd(D, c)
    values = cycle(word, coord, d)
    require(all(v.denominator == 1 for v in values), 'ordinary changed-forcing source')
    full = (1 << len(blocks))-1
    require(edit(word, blocks, full) == word[1:]+word[:1], 'full edit is one-step rotation')
    cp = affine(word[1:]+word[:1], coord)[1]
    require(d*(c-cp) % D == 0 and d*F(c-cp, D) == values[0]-values[1],
            'full sum and exact decrease to actual minimum')
    defects = []
    for i, k in blocks:
        E = (P**k-Q**k)//(P-Q)
        kap = (R-S)*K if coord == 'W' else 288*K
        prefix = affine(word[:i], coord)
        suffix = affine(word[i+k+1:], coord)
        defects.append(kap * E * prefix[2] * suffix[0])
    passing, descended = [], []
    for mask in range(1, full+1):
        changed = edit(word, blocks, mask)
        pp, cc, qq = affine(changed, coord)
        require((p,q) == (pp,qq), 'counts preserved')
        defect = sum(x for j,x in enumerate(defects) if mask >> j & 1)
        require(c-cc == defect > 0, 'exact additive complete-run defect')
        if d*cc % D:
            continue
        passing.append(mask)
        if mask == full:
            continue
        selected = mask if not (mask & 1) else full ^ mask
        require(selected and not (selected & 1), 'proper subset or complement avoids first block')
        changed = edit(word, blocks, selected)
        newvalues = cycle(changed, coord, d)
        require(changed[0] == 'B', 'initial B retained')
        require(all(v.denominator == 1 for v in newvalues), 'edited ordinary cycle')
        require(newvalues[0] < values[0], 'starting value strictly decreases')
        require(newvalues[1] < values[1] and min(newvalues) < min(values),
                'global minimum strictly decreases')
        descended.append(dict(mask=mask, selected=selected,
                              old_min=int(min(values)), new_min=int(min(newvalues)),
                              new_A_runs=len(run_blocks(cut_at_preminimum(changed, coord)))))
    return dict(runs=runs, coordinate=coord, word=word, block_lengths=[k for _,k in blocks],
                D_bits=D.bit_length(), forcing=d, reduced_modulus=D//gcd(D,d*gcd(*defects)),
                passing=passing, descents=descended, full_mask=full)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    cases = [((1,13),(1,14)), ((1,12),(1,13),(1,14),(1,17)),
             ((2,26),(1,14),(2,28)), ((3,39),(2,28),(1,15)),
             ((1,1),(1,13),(1,14),(1,28)),
             ((1,15),(1,13),(1,12),(1,15),(1,14),(1,12))]
    rows = [inspect(case, coord) for coord in ['W','Y'] for case in cases]
    for row in rows:
        print(row['coordinate'], row['runs'], 'modulus', row['reduced_modulus'],
              'proper subsets', len(row['descents']), 'all minima decreased',
              'new run counts', sorted(set(x['new_A_runs'] for x in row['descents'])))
    require(rows[1]['passing'] == [rows[1]['full_mask']], 'known W mod-seven barrier retained')
    require(rows[7]['passing'] == [rows[7]['full_mask']], 'known Y mod-seven barrier retained')
    require(sum(len(row['descents']) for row in rows) == 72, 'declared proper-subset coverage')
    for row in (rows[5], rows[11]):
        require(row['reduced_modulus'] == 7 and len(row['descents']) == 8,
                'nontrivial modulus proper-subset control')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
