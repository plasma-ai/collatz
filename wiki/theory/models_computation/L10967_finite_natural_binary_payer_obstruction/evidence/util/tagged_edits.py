"""Direct unit-preserving junction edits, with the residue gate in the monoid.

The finite tests are exact checks of the unit-preserving construction, not
an independent review or an unbounded proof.
"""
from collections import deque
from itertools import product
import json
from pathlib import Path
import random
from junctions import Morphism, alive_inverse, bits, from_bits, period, run_u, runs, unit, v3

class ResidueTagged(Morphism):
    """Product with (LSB value mod 3, 2^length mod 3)."""

    def __init__(self, raw):
        start = (0, 0, 1)
        states = [start]
        index = {start: 0}
        transitions = []
        for state, r, power in states:
            row = []
            for digit in (0, 1):
                new = (raw.trans[state][digit], (r + power * digit) % 3, 2 * power % 3)
                if new not in index:
                    index[new] = len(states)
                    states.append(new)
                row.append(index[new])
            transitions.append(tuple(row))
        self.raw = raw
        self.trans = transitions
        self.states = states
        self.K = len(states)

def exhaustive_tag_check():
    transforms = list(product(range(2), repeat=2))
    specs = list(product(transforms, repeat=2))
    specs += [((0,) * d, tuple(((i + 1) % d for i in range(d)))) for d in (3, 4)]
    pairs = 0
    models = []
    for d0, d1 in specs:
        raw = Morphism(d0, d1)
        tagged = ResidueTagged(raw)
        for width in range(1, 10):
            buckets = {}
            for w in range(1 << width):
                buckets.setdefault(tagged.phi(w, width), []).append(w)
            for ws in buckets.values():
                first = ws[0]
                for w in ws[1:]:
                    if not (w - first) % 3 == 0:
                        raise AssertionError('failed predicate: (w - first) % 3 == 0')
                    if not raw.phi(w, width) == raw.phi(first, width):
                        raise AssertionError('failed predicate: raw.phi(w, width) == raw.phi(first, width)')
                    pairs += 1
        models.append({'raw_K': raw.K, 'tagged_K': tagged.K, 'rigid_states': tagged.rigid_dfa_size()})
    return {'morphisms': len(specs), 'fiber_comparisons': pairs, 'models': models}

def direct_collars():
    raw = Morphism((0, 0, 0), (1, 2, 0))
    tagged = ResidueTagged(raw)
    b, W = (32, 16)
    reps = tagged.alternatives(b)
    records = []
    H = 1
    while 2 * 3 ** (H - 1) <= tagged.K:
        H += 1
    for R in (20, 24, 40, 80, 160):
        for den in (1, 7):
            m = 2400
            while (3 ** R * 2 ** m - 1) % den:
                m += 1
            y = (3 ** R * 2 ** m - 1) // den
            if not unit(y):
                raise AssertionError('failed predicate: unit(y)')
            a, end, p = max(runs(bits(y), 6), key=lambda r: r[1] - r[0])
            if not (end - a > 2000 and end + W < y.bit_length()):
                raise AssertionError('failed predicate: end - a > 2000 and end + W < y.bit_length()')
            pos = end - W
            block = y >> pos & (1 << b) - 1
            rr = reps[tagged.phi(block, b)]
            if not len(rr) == 2:
                raise AssertionError('failed predicate: len(rr) == 2')
            replacement = next((w for w in rr if w != block))
            delta = replacement - block
            if not (delta % 3 == 0 and raw.phi(replacement, b) == raw.phi(block, b)):
                raise AssertionError('failed predicate: delta % 3 == 0 and raw.phi(replacement, b) == raw.phi(block, b)')
            yp = y + (delta << pos)
            if not (unit(yp) and yp % 3 == y % 3 and (yp.bit_length() == y.bit_length())):
                raise AssertionError('failed predicate: unit(yp) and yp % 3 == y % 3 and (yp.bit_length() == y.bit_length())')
            U, ell, beta = run_u(y, a, pos, p)
            Up, ellp, betap = run_u(yp, a, pos, p)
            if not (ell == ellp and beta == betap):
                raise AssertionError('failed predicate: ell == ellp and beta == betap')
            if not (v3(U) == R and v3(U) > v3(delta)):
                raise AssertionError('failed predicate: v3(U) == R and v3(U) > v3(delta)')
            if not Up - U == delta * 2 ** (pos - a - ell):
                raise AssertionError('failed predicate: Up - U == delta * 2 ** (pos - a - ell)')
            if not v3(Up) == v3(delta):
                raise AssertionError('failed predicate: v3(Up) == v3(delta)')
            V = b
            if not v3(delta) <= V:
                raise AssertionError('failed predicate: v3(delta) <= V')
            D = V + H
            full_chain, full_vals = alive_inverse(yp, D)
            if not full_chain[-1].bit_length() <= y.bit_length() + 4 * D:
                raise AssertionError('failed predicate: full_chain[-1].bit_length() <= y.bit_length() + 4 * D')
            short_D = v3(Up) + H
            chain, vals = alive_inverse(yp, short_D)
            A = sum(vals)
            P = period((Up / 3 ** short_D).denominator)
            if not P > tagged.K:
                raise AssertionError('failed predicate: P > tagged.K')
            lo, hi = (A + a + 2 * P + 4, A + a + ell - 4)
            region = bits(chain[-1])[lo:hi]
            if not len(region) >= 2 * P:
                raise AssertionError('failed predicate: len(region) >= 2 * P')
            if not all((region[j] == region[j + P] for j in range(len(region) - P))):
                raise AssertionError('failed predicate: all((region[j] == region[j + P] for j in range(len(region) - P)))')
            for q in range(1, P):
                if not any((region[j] != region[j + q] for j in range(len(region) - q))):
                    raise AssertionError('failed predicate: any((region[j] != region[j + q] for j in range(len(region) - q)))')
            records.append({'R': R, 'denominator': den, 'tagged_K': tagged.K, 'delta': delta, 'delta_v3': v3(delta), 'unit_class': y % 3, 'fixed_D': D, 'fixed_overhead': full_chain[-1].bit_length() - y.bit_length(), 'period_check_D': short_D, 'period': P})
    return records

def random_tagged_junctions():
    rng = random.Random(1096703)
    raw = Morphism((0, 0, 0), (1, 2, 0))
    tagged = ResidueTagged(raw)
    N = tagged.rigid_dfa_size()
    W = 8 * N + 4 * tagged.K + 4
    b = 2 * W
    reps = tagged.alternatives(b)
    count = 0
    for trial in range(3 * tagged.K):
        p = 1 + trial % tagged.K
        pat = [rng.randrange(2) for _ in range(p)]
        low = [1] + [rng.randrange(2) for _ in range(2 * W)]
        high = [rng.randrange(2) for _ in range(2 * W)] + [1]
        word = low + pat * ((5 * W + 100 + p - 1) // p) + high
        y = from_bits(word)
        if y % 3 == 0:
            word.append(1)
            y = from_bits(word)
        if not unit(y):
            raise AssertionError('failed predicate: unit(y)')
        for a, end, pp in runs(word, tagged.K):
            if end - a < 4 * W or end + W >= len(word):
                continue
            pos = end - W
            block = y >> pos & (1 << b) - 1
            rr = reps[tagged.phi(block, b)]
            if not len(rr) == 2:
                raise AssertionError('failed predicate: len(rr) == 2')
            alt = next((x for x in rr if x != block))
            delta = alt - block
            edited = y + (delta << pos)
            if not (delta % 3 == 0 and unit(edited)):
                raise AssertionError('failed predicate: delta % 3 == 0 and unit(edited)')
            if not edited.bit_length() == y.bit_length():
                raise AssertionError('failed predicate: edited.bit_length() == y.bit_length()')
            if not raw.phi(alt, b) == raw.phi(block, b):
                raise AssertionError('failed predicate: raw.phi(alt, b) == raw.phi(block, b)')
            count += 1
    return {'tagged_K': tagged.K, 'rigid_states': N, 'W': W, 'junctions': count}

def main():
    result = {'tag_fibers': exhaustive_tag_check(), 'direct_collars': direct_collars(), 'random_junctions': random_tagged_junctions()}
    (Path(__file__).resolve().parents[1] / 'output' / 'tagged_edits.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'tag_fiber_comparisons': result['tag_fibers']['fiber_comparisons'], 'direct_families': len(result['direct_collars']), 'random_junctions': result['random_junctions']['junctions'], 'all_checks': 'PASS'}))
if __name__ == '__main__':
    main()
