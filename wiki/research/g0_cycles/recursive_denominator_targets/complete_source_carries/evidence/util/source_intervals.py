"""Discover complete rational binary cycles, then decide entire target cells."""
from pathlib import Path
from math import gcd
from fractions import Fraction as F
import json
import sys

ROOT = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
HERE = Path(__file__).resolve().parents[1]/'output'
sys.path.insert(0, str(ROOT / 'wiki/research/g0_cycles/recursive_denominator_targets/cyclic_anchors/evidence/util'))
from exact import data, values, root, require


def step(x, c, multiplier=3):
    z = multiplier*x+c
    if z <= 0:
        return None
    a = (z & -z).bit_length()-1
    return z >> a, a


def discover(c, ceiling):
    done = set()
    cycles = []
    for seed in range(1, ceiling+1, 2):
        x = seed
        index, states, letters = {}, [], []
        while x not in done and x not in index and x <= ceiling:
            index[x] = len(states)
            states.append(x)
            x, a = step(x, c)
            letters.append(a)
            if a > 2:
                break
        else:
            if x in index:
                start = index[x]
                cyc, w = states[start:], tuple(letters[start:])
                j = cyc.index(min(cyc))
                cyc, w = cyc[j:]+cyc[:j], w[j:]+w[:j]
                if 1 in w and data(w)[3] > 0:
                    cycles.append((cyc, w))
        done.update(states)
    return cycles


def exact_targets(k, a, c):
    d = 2**a-3**k
    # Product formula: log(2^a/3^k) < c*k/(3*m), and
    # log(2^a/3^k) >= d/2^a. Every target minimum is below this bound.
    limit = (c*k*2**a-1)//(3*d)
    require(limit <= 5000000, 'target interval too large; no verdict')
    cycles = []
    for seed in range(1, limit+1, 2):
        x, asum, w = seed, 0, []
        for _ in range(k):
            x, e = step(x, c)
            asum += e
            w.append(e)
            if x < seed or asum > a:
                break
        else:
            if x == seed and asum == a:
                cycles.append({'minimum_numerator': seed, 'word': w,
                               'reduced_denominator':c//gcd(c,seed), 'nonbinary':max(w)>2})
    return limit, cycles


def main():
    cmax = int(sys.argv[1]) if len(sys.argv)>1 else 501
    ceiling = int(sys.argv[2]) if len(sys.argv)>2 else 30000
    sources = {}
    for c in range(1, cmax+1, 2):
        if c % 3 == 0:
            continue
        for xs,w in discover(c, ceiling):
            g = gcd(c,xs[0])
            key = w
            if key not in sources:
                sources[key] = {'word':w,'c':c//g,'minimum_numerator':xs[0]//g,
                                'K':len(w),'A':sum(w)}
    print('discovery sources',len(sources),flush=True)
    decided = {}
    failures = []
    for row in sorted(sources.values(),key=lambda r:(r['K'],r['A'],r['c'],r['minimum_numerator'])):
        k,a,c = row['K'],row['A'],row['c']
        key = (k,a,c)
        if key not in decided:
            limit, targets = exact_targets(k,a,c)
            decided[key] = {'K':k,'A':a,'c':c,'limit':limit,'targets':targets}
        target_rows = decided[key]['targets']
        require(any(tuple(t['word'])==row['word'] for t in target_rows), 'source appears in exhaustive target interval')
        weaker = [t for t in target_rows if t['nonbinary']]
        exact = [t for t in weaker if t['reduced_denominator']==c]
        row['nonbinary_targets'] = len(weaker)
        row['exact_gcd_targets'] = len(exact)
        row['strict_minimum_targets'] = sum(t['minimum_numerator'] < row['minimum_numerator'] for t in target_rows)
        if not weaker:
            failures.append(row)
            print('RATIONAL SUPPLIER FAILURE',json.dumps(row),flush=True)
        elif not exact:
            print('EXACT GCD FAILURE',json.dumps(row),flush=True)
    out = {'discovery_c_max':cmax,'discovery_value_ceiling':ceiling,'sources':list(sources.values()),
           'complete_cells':list(decided.values()),'nonbinary_supplier_failures':failures}
    dest=(HERE/'source_intervals.json')
    dest.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'sources':len(sources),'complete_cells':len(decided),'failures':len(failures),
                      'max_K':max(r['K'] for r in sources.values()),
                      'largest_target_interval':max(r['limit'] for r in decided.values()),
                      'all_exact_gcd':all(r['exact_gcd_targets'] for r in sources.values())},indent=2))


if __name__ == '__main__':
    main()
