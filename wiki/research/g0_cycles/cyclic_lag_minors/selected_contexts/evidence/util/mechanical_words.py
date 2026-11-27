"""Finite part of a conditional one-bit / gap-free exclusion.

For K>=32768 the proof uses the qualified L2921 minimum bound and the
linear factor complexity of the exact mechanical parity word.  Below
32768 the exact one-sided record ratios are exhausted here.
"""
import json
import math
from pathlib import Path
from paths import OUTPUT, EVIDENCE, require
from pairs import source
from coupled_links import max_ballot
HERE = OUTPUT

def main():
    best_b = 0
    best_power = 0
    power = 1
    records = []
    for k in range(1, 32768):
        power *= 3
        b = power.bit_length()
        better = not records or best_power << b - best_b < power
        if not better:
            continue
        best_b, best_power = (b, power)
        word = max_ballot(b, k)
        B = 0
        for t, e in enumerate(word):
            require(B == t * b // k, 'B == t * b // k')
            B += e
        ns, bits, d = source(word)
        require(len(bits) == b and sum(bits) == k, 'len(bits) == b and sum(bits) == k')
        require(math.gcd(b, k) == 1, 'math.gcd(b, k) == 1')
        expected = [((s + 1) * k + b - 1) // b - (s * k + b - 1) // b for s in range(b)]
        require(bits == expected, 'bits == expected')
        q = d // math.gcd(d, ns[0])
        require((q == 1) == (k == 1), '(q == 1) == (k == 1)')
        if b <= 100:
            ss = ''.join(map(str, bits)) * 2
            for L in range(1, b):
                require(len({ss[i:i + L] for i in range(b)}) <= L + 1, 'len({ss[i:i + L] for i in range(b)}) <= L + 1')
        r = {'A': b, 'K': k, 'conductor_bits': q.bit_length(), 'ordinary': q == 1}
        records.append(r)
        print(r, flush=True)
    for r in range(15, 100):
        require(18443 + 6 * r < 3 * 2 ** (r - 1), '18443 + 6 * r < 3 * 2 ** (r - 1)')
    out = {'K_limit_exclusive': 32768, 'records': records, 'finite_nontrivial_records': len(records) - 1, 'large_range': 'K >= 32768, using L2921 at its author standing'}
    width_two = json.loads((EVIDENCE / 'assets/inputs.json').read_text())['width_two']
    B = 0
    for t, e in enumerate(width_two['word'][:-1], 1):
        B += e
        require(2 ** B < 3 ** t < 2 ** (B + 2), '2 ** B < 3 ** t < 2 ** (B + 2)')
    _, bits, _ = source(width_two['word'])
    ss = ''.join(map(str, bits)) * 2
    counts = [len({ss[i:i + L] for i in range(len(bits))}) for L in range(1, 16)]
    require(counts == width_two['factor_counts'], "counts == width_two['factor_counts']")
    require(any((n > L + 1 for L, n in enumerate(counts, 1))), 'any((n > L + 1 for L, n in enumerate(counts, 1)))')
    out['width_two_factor_counts'] = counts
    (HERE / 'mechanical_words.json').write_text(json.dumps(out, indent=1))
if __name__ == '__main__':
    main()
