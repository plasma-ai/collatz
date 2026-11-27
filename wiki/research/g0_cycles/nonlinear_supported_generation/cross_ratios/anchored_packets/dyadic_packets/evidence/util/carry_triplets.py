"""Construct symmetric carry triples using exact residue buckets, all phases."""
from .attack_tests import carry, words, rotations, F, OUT
from itertools import combinations
import json

def decode(C, l, A):
    out = []
    rem = A
    for k in range(l, 1, -1):
        n = C - 3 ** (k - 1)
        if n <= 0:
            return None
        a = (n & -n).bit_length() - 1
        if a < 1 or a > rem - (k - 1):
            return None
        out.append(a)
        rem -= a
        C = n >> a
    if C != 1 or rem < 1:
        return None
    return tuple(out + [rem])

def panel(l, A):
    D = 2 ** A - 3 ** l
    E = 2 ** A + 3 ** l
    vals = {carry(w) for w in words(l, A)}
    groups = {}
    for C in vals:
        r = C % E
        if r not in groups:
            groups[r] = C
        elif isinstance(groups[r], int):
            groups[r] = [groups[r], C]
        else:
            groups[r].append(C)
    pairs = hits = descent_min = descent_max = 0
    examples = []
    for bucket in groups.values():
        if isinstance(bucket, int):
            continue
        for lo, hi in combinations(sorted(bucket), 2):
            pairs += 1
            C = (lo + hi) // 2
            if (lo + hi) % 2 or C not in vals:
                continue
            if (hi - lo) % (2 * E):
                raise AssertionError('odd carry parity')
            t = (hi - lo) // (2 * E)
            if t % 6:
                raise AssertionError('symmetric shift must be multiple of six')
            w = decode(C, l, A)
            a = decode(hi, l, A)
            b = decode(lo, l, A)
            if any((u is None for u in (w, a, b))):
                raise AssertionError('decoder')
            if carry(a + b) != E * (C - D * t):
                raise AssertionError('target return')
            src = [F(carry(u), D) for u in rotations(w)]
            tar = [F(carry(u), D * E) for u in rotations(a + b)]
            hits += 1
            mi = min(tar) < min(src)
            ma = max(tar) < max(src)
            descent_min += mi
            descent_max += ma
            if len(examples) < 5 or (ma and (not any((r['smaller_max'] for r in examples)))):
                mod = 2 ** (A + 1)
                x = (2 ** A - C) * pow(3 ** l, -1, mod) % mod
                while x <= t or x % 3 == 0:
                    x += mod
                row = {'source': w, 'lower_word': a, 'upper_word': b, 't': t, 'D': D, 'E': E, 'Cw': C, 'source_min': str(min(src)), 'source_max': str(max(src)), 'target_min': str(min(tar)), 'target_max': str(max(tar)), 'smaller_min': mi, 'smaller_max': ma, 'ordinary_start': x}
                for z, u in [(x, w), (x - t, a), (x + t, b)]:
                    for e in u:
                        y = 3 * z + 1
                        ee = (y & -y).bit_length() - 1
                        if ee != e:
                            raise AssertionError('ordinary branch')
                        z = y >> e
                print('carry triple', json.dumps(row), flush=True)
                examples.append(row)
    row = {'l': l, 'A': A, 'words': len(vals), 'same_E_residue_pairs': pairs, 'triples': hits, 'smaller_min': descent_min, 'smaller_max': descent_max, 'examples': examples}
    print('carry panel', l, A, 'words', len(vals), 'pairs', pairs, 'triples', hits, 'min', descent_min, 'max', descent_max, flush=True)
    return row
if __name__ == '__main__':
    data = [panel(l, (3 ** l).bit_length()) for l in range(3, 16)]
    (OUT / 'carry_triplets.json').write_text(json.dumps(data, indent=2) + '\n')
