"""Finite support classification for the low-readout auxiliary reduction."""
from collections import deque
from itertools import product
import json
from pathlib import Path
import random
from lane_checks import apply, permutation_kinds, require
HERE = Path(__file__).resolve().parent
import sys
ROOT = next((p for p in HERE.parents if (p / 'pyproject.toml').is_file()))
OUTPUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / 'output'
OUTPUT.mkdir(parents=True, exist_ok=True)
DATA = ROOT / 'wiki/theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/evidence/assets/necessary_formula.json'

def bit_map(profile, b):
    out = []
    for x in range(8):
        y = 0
        for i, mask in enumerate(profile[b]):
            present = x & mask == mask if (b, i) == (1, 0) else bool(x & mask)
            y |= int(present) << i
        out.append(y)
    return tuple(out)

def order_word(profile):
    generators = [bit_map(profile, b) for b in (0, 1)]
    identity = tuple(range(8))
    queue = deque([(identity, [])])
    seen = {identity}
    while queue:
        f, word = queue.popleft()
        if all((not x & 1 or x & 6 == 6 for x in f)):
            return word
        for b, g in enumerate(generators):
            h = tuple((g[x] for x in f))
            if h not in seen:
                seen.add(h)
                queue.append((h, word + [b]))
    return None

def aux_sync_word(profile):
    mats = [[(profile[b][i] & 6) >> 1 for i in (1, 2)] for b in (0, 1)]
    if any((not mask for mat in mats for mask in mat)):
        return None
    queue = deque([((1, 2), [])])
    seen = {(1, 2)}
    while queue:
        f, word = queue.popleft()
        if f[0] == f[1]:
            return word
        for b, g in enumerate(mats):
            h = tuple(((f[0] if mask & 1 else 0) | (f[1] if mask & 2 else 0) for mask in g))
            if h not in seen:
                seen.add(h)
                queue.append((h, word + [b]))
    return None

def main():
    profiles = json.loads(DATA.read_text())['profiles']
    rows = []
    for idx, p in enumerate(profiles):
        if p[0][0] != 1:
            kind = 'zero_readout_has_auxiliary'
            order = sync = None
        elif any((not p[b][i] & 6 for b in (0, 1) for i in (1, 2))):
            kind = 'empty_auxiliary_row'
            order = sync = None
        else:
            order = order_word(p)
            sync = aux_sync_word(p)
            if order is None:
                kind = 'no_order_word'
            elif permutation_kinds(p) is not None:
                kind = 'permutation'
            elif sync is not None:
                kind = 'synchronizing'
            else:
                kind = 'reducible_auxiliary'
        rows.append(dict(index=idx, profile=p, kind=kind, order_word=order, sync_word=sync))
    rng = random.Random(9055)
    tests = 0
    zeros = [[[0] * 3 for _ in range(3)] for _ in (0, 1)]
    for row in rows:
        if row['kind'] not in ('permutation', 'synchronizing'):
            continue
        p = row['profile']
        for start in product((-10, 0, 10), repeat=3):
            y = list(start)
            for b in row['order_word']:
                y = apply(p, zeros, y, b, False)
            require(y[0] <= min(y[1:]), ('order witness', row, start, y))
        if row['kind'] == 'synchronizing':
            for _ in range(500):
                weights = [[[rng.randint(-9, 9) for _ in range(3)] for _ in range(3)] for _ in (0, 1)]
                bound = max((abs(w) for a in weights for r in a for w in r))
                start = [rng.randint(-200, 200) for _ in range(3)]
                for floor in (False, True):
                    x = [max(0, v) for v in start] if floor else start
                    excess = max(0, x[0] - min(x[1:]))
                    y = x[:]
                    for b in row['sync_word']:
                        y = apply(p, weights, y, b, floor)
                    require(abs(y[1] - y[2]) <= 2 * (excess + len(row['sync_word']) * bound), ('sync with low readout', row, x, y))
                    tests += 1
    counts = {k: sum((r['kind'] == k for r in rows)) for k in sorted({r['kind'] for r in rows})}
    require(counts == {'empty_auxiliary_row': 91, 'no_order_word': 36,
                      'permutation': 180, 'reducible_auxiliary': 30,
                      'zero_readout_has_auxiliary': 48}, 'complete support census')
    require(len(profiles) == 385, 'declared input support count')
    result = dict(counts=counts, profiles=rows, weighted_sync_tests=tests, scope='Support classification and finite interface tests; no solver or asymptotic verdict.')
    (OUTPUT / 'support_census.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'profiles'}))
    print(json.dumps(dict(examples={k: [r for r in rows if r['kind'] == k][:2] for k in counts if k != 'permutation'})))
    print(json.dumps(dict(reducible=[dict(index=r['index'], profile=r['profile'], order_word=r['order_word']) for r in rows if r['kind'] == 'reducible_auxiliary'])))
if __name__ == '__main__':
    main()
