"""Exact finite inputs and tests for the one-clock/local-surgery barrier."""
from pathlib import Path
HERE = Path(__file__).resolve().parents[1] / 'assets'
import json
from fractions import Fraction as Q
from pathlib import Path
from math import gcd
from carry_surgery import moves, carry, cycle, canon
from native_half import minimum_bound

def floor_check(N):
    good = {1}
    maximum = 1
    for start in range(3, N + 1, 2):
        x = start
        path = []
        seen = set()
        while x not in good:
            if x in seen or len(path) >= 100000:
                raise ValueError(('floor orbit did not reach 1', start))
            seen.add(x)
            path.append(x)
            y = 3 * x + 1
            x = y // (y & -y)
            maximum = max(maximum, x)
        good.update(path)
    return dict(odd_starts=(N + 1) // 2, maximum_seen=maximum)

def two_intervals(w, d):
    """Two disjoint +/-1 prefix-height intervals; exact modular matching."""
    K = len(w)
    C, D = carry(w)
    g = abs(D) // gcd(D, d)
    terms = []
    S = 0
    for j, e in enumerate(w):
        terms.append(3 ** (K - 1 - j) * 2 ** S)
        S += e
    partial = [0]
    for z in terms:
        partial.append(partial[-1] + z)
    intervals = []
    byresidue = {}
    for lo in range(1, K):
        for hi in range(lo, K):
            s = partial[hi + 1] - partial[lo]
            for h in (-1, 1):
                if w[lo - 1] + h < 1 or w[hi] - h < 1:
                    continue
                delta = s if h == 1 else -s // 2
                if not (h == 1 or s % 2 == 0):
                    raise ValueError('h == 1 or s % 2 == 0')
                rec = (lo, hi, h, delta)
                intervals.append(rec)
                byresidue.setdefault(delta % g, []).append(rec)
    targets = {}
    matches = 0
    for lo, hi, h, delta in intervals:
        for lo2, hi2, h2, delta2 in byresidue.get(-delta % g, []):
            if hi >= lo2:
                continue
            f = list(w)
            f[lo - 1] += h
            f[hi] -= h
            f[lo2 - 1] += h2
            f[hi2] -= h2
            if min(f) < 1:
                continue
            cf, Df = carry(f)
            if not (Df == D and cf - C == delta + delta2 and (d * cf % D == 0)):
                raise ValueError('Df == D and cf - C == delta + delta2 and (d * cf % D == 0)')
            ys, v = cycle(f, 3, d)
            matches += 1
            targets[canon(v)] = dict(word=v, maximum=max(ys), period=len(v))
    return dict(intervals=len(intervals), matched_pairs=matches, targets=list(targets.values()))

def arbitrary_transfer(w, m, d):
    C, D = carry(w, m)
    targets = {}
    tested = 0
    admitted = 0
    for i, e in enumerate(w):
        for h in range(1, e):
            for j in range(len(w)):
                if i == j:
                    continue
                f = list(w)
                f[i] -= h
                f[j] += h
                tested += 1
                cf, Df = carry(f, m)
                if not Df == D:
                    raise ValueError('Df == D')
                if d * cf % D:
                    continue
                ys, v = cycle(f, m, d)
                admitted += 1
                targets[canon(v)] = dict(word=v, maximum=max(ys), i=i, j=j, h=h)
    return dict(tested=tested, admitted=admitted, targets=list(targets.values()))

def main():
    bounds = []
    for k in range(1, 1024):
        a = (3 ** k).bit_length()
        B = minimum_bound(k, a, 1)
        bounds.append((B, k, a))
    B, k, a = max(bounds)
    tested = floor_check(max(B, 33000))
    log2_lower = 2 * sum((Q(1, (2 * j + 1) * 3 ** (2 * j + 1)) for j in range(3)))
    if not log2_lower > Q(69, 100):
        raise ValueError('log2_lower > Q(69, 100)')
    if not Q(133, 10) * Q(46057, 100000) < 9 * Q(69, 100):
        raise ValueError('Q(133, 10) * Q(46057, 100000) < 9 * Q(69, 100)')
    if not 3 ** 512 < 2 ** 874:
        raise ValueError('3 ** 512 < 2 ** 874')
    if not 3 * 1025 ** 28 < 4 * 1024 ** 28:
        raise ValueError('3 * 1025 ** 28 < 4 * 1024 ** 28')
    data = json.loads((HERE / 'half125.json').read_text())
    w = data['source']['word']
    d = 125
    C, D = carry(w)
    K = len(w)
    A = sum(w)
    g = D // gcd(D, d)
    short_bound = 2 ** (A - K) * 3 ** (K // 2)
    if not g > short_bound:
        raise ValueError('g > short_bound')
    one = moves(w, 3, d)
    if not one['admitted'] == 0:
        raise ValueError("one['admitted'] == 0")
    two = two_intervals(w, d)
    any_h = arbitrary_transfer(w, 3, d)
    if not any_h['admitted'] == 0:
        raise ValueError("any_h['admitted'] == 0")
    control = arbitrary_transfer([1, 1, 5], 5, 1)
    if not any((r['h'] == 2 and r['maximum'] == 43 for r in control['targets'])):
        raise ValueError("any((r['h'] == 2 and r['maximum'] == 43 for r in control['targets']))")
    old_control = moves([1, 1, 1, 1, 1, 4, 1, 1, 1, 1, 4, 4], 3, 4759)
    if not (old_control['modulus'] == 329 and old_control['maximum'] == 71219):
        raise ValueError("old_control['modulus'] == 329 and old_control['maximum'] == 71219")
    if not any((r['maximum'] == 49835 for r in old_control['improving'])):
        raise ValueError("any((r['maximum'] == 49835 for r in old_control['improving']))")
    B74 = minimum_bound(74, 118, 125)
    if not B74 == 6221:
        raise ValueError('B74 == 6221')
    full = {}
    for z in range(1, B74, 2):
        x = z
        word = []
        for _ in range(74):
            y = 3 * x + 125
            e = (y & -y).bit_length() - 1
            x = y >> e
            word.append(e)
        if x == z and sum(word) == 118:
            ys, v = cycle(word, 3, 125)
            full[canon(v)] = dict(word=v, minimum=min(ys), maximum=max(ys))
    if not (len(full) == 1 and canon(w) in full):
        raise ValueError('len(full) == 1 and canon(w) in full')
    out = dict(ordinary_small_period=dict(K_max=1023, minimum_bound=B, worst_cell=[k, a], floor_checked=max(B, 33000), check=tested), tail_constants=dict(cutoff=1024, log2_lower=str(log2_lower)), native125=dict(required_modulus=g, short_carry_bound=short_bound, single_transfers=one, two_intervals=two, arbitrary_transfer=any_h, same_count_cycles=list(full.values())))
    out['multiplier_five_arbitrary_transfer_control'] = control
    out['retained_L2786_control'] = old_control
    pass
    pass
    pass
    return out
