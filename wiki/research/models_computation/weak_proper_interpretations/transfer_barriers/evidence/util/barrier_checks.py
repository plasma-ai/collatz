"""Exact counterexamples and bounded adversarial first tests for the proposed barrier."""
import json
from math import comb
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
import sys
ROOT = next((p for p in HERE.parents if (p / 'pyproject.toml').is_file()))
OUTPUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / 'output'
OUTPUT.mkdir(parents=True, exist_ok=True)

def shortcut(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2

def sgn_sqrt2(a, b):
    if not a:
        return (b > 0) - (b < 0)
    if not b:
        return (a > 0) - (a < 0)
    if a * b > 0:
        return (a > 0) - (a < 0)
    if a > 0:
        return 1 if a * a > 2 * b * b else -1
    return 1 if 2 * b * b > a * a else -1

def weight_partition():

    def value(n, sign):
        a = b = 0
        for bit in bin(n)[3:]:
            if bit == '0':
                a += 1
            else:
                b += sign
            if sgn_sqrt2(a, b) < 0:
                a = b = 0
        return (a, b)
    positive = {str(n): value(n, 1) for n in (5, 6, 7)}
    negative = {str(n): value(n, -1) for n in (5, 6, 7)}
    if not positive['5'] == positive['6'] != positive['7']:
        raise AssertionError('failed exact obligation')
    if not negative['5'] == negative['7'] != negative['6']:
        raise AssertionError('failed exact obligation')
    return dict(positive=positive, negative=negative)

def spectral_count():

    def step(p, b):
        x0, x1, y0, y1 = p
        return (2 * y0 + b * y1, y1, x0 if b == 0 else 0, x1 if b == 0 else 0)
    counts = []
    for r in range(1, 13):
        states = set()
        for bits in range(1 << r):
            p = (0, 1, 0, 0)
            for digit in range(r - 1, -1, -1):
                p = step(step(p, 0), bits >> digit & 1)
            if not p == (bits, 1, 0, 0):
                raise AssertionError('failed exact obligation')
            states.add(p)
        if not len(states) == 1 << r:
            raise AssertionError('failed exact obligation')
        counts.append([2 * r, len(states)])
    return dict(rho_sum=2, accepted_block='0b', state_counts=counts)

def residual_collision():
    s, i = (16, 11)
    r = s - i
    g = []
    for x in range(1 << s):
        y = x
        for _ in range(s):
            y = shortcut(y)
        g.append(y & 1)
    width = 1 << r
    seen = {}
    for high in range(1 << i):
        signature = bytes(g[high * width:(high + 1) * width])
        if signature in seen:
            other = seen[signature]
            difference = high - other
            valuation = (difference & -difference).bit_length() - 1
            if not all((g[(high << r) + z] == g[(other << r) + z] for z in range(width))):
                raise AssertionError('failed exact obligation')
            return dict(s=s, i=i, suffix_bits=r, high_parts=[other, high], valuation=valuation, first_divergence=r + valuation, final_parities=list(signature))
        seen[signature] = high
    raise AssertionError('no collision at declared cut')

def adversarial_set(nbits, suffix_bits=4):
    n = np.arange(1 << nbits - 1, 1 << nbits, dtype=np.int64)
    x, maxima = (n.copy(), n.copy())
    active = np.arange(len(n))
    rounds = 0
    while len(active):
        rounds += 1
        if not rounds <= 2000:
            raise AssertionError('failed exact obligation')
        a = x[active]
        if not int(a.max()) < ((1 << 63) - 2) // 3:
            raise AssertionError('failed exact obligation')
        b = np.where(a & 1, (3 * a + 1) // 2, a // 2)
        maxima[active] = np.maximum(maxima[active], b)
        x[active] = b
        active = active[b > 2]
    k = nbits - suffix_bits
    excess = k // 2
    threshold = 1 << nbits + excess
    peaks = maxima.reshape(-1, 1 << suffix_bits).max(axis=1)
    safe = peaks < threshold
    if not safe.any():
        raise AssertionError('failed exact obligation')
    return dict(total_bits=nbits, prefix_bits=k, suffix_bits=suffix_bits, excess_bits=excess, threshold=threshold, total_prefixes=len(peaks), safe_prefixes=int(safe.sum()), removed_prefixes=int((~safe).sum()), largest_safe_peak=int(peaks[safe].max()), all_orbits_finished_by=rounds, scope='The same safe A avoids the threshold for every one of its 16 suffix extensions; finite range only.')

def main():
    result = dict(generic_weights=weight_partition(), spectral_count=spectral_count(), residual_collision=residual_collision(), adversarial_sets=[])
    if result['residual_collision']['high_parts'] != [87, 183]:
        raise AssertionError('named residual collision changed')
    result['biased_parity_large_sets'] = []
    for m, width in ((64, 16), (512, 64), (4096, 256)):
        lo, hi = (m // 2 - width, m // 2 + width)
        uniform_num = sum((comb(m, k) for k in range(lo, hi + 1)))
        tilted_num = sum((comb(m, k) * 3 ** k for k in range(lo, hi + 1)))
        result['biased_parity_large_sets'].append(dict(bits=m, interval=[lo, hi], uniform_mass=uniform_num / 2 ** m, tilted_mass=tilted_num / 4 ** m))
        if m >= 512:
            if not uniform_num * 1000 > 999 * 2 ** m:
                raise AssertionError('failed exact obligation')
            if not tilted_num * 10 ** 8 < 4 ** m:
                raise AssertionError('failed exact obligation')
    result['singleton_target'] = dict(high_parts=256, states=2, planted_fibre=1, planted_mass='1/256', reciprocal_state_count='1/2')
    for nbits in (16, 18, 20):
        record = adversarial_set(nbits)
        if record['safe_prefixes'] != {16: 1883, 18: 7755, 20: 31838}[nbits]:
            raise AssertionError('adversarial set count changed')
        result['adversarial_sets'].append(record)
        print(json.dumps(record), flush=True)

    def affine(n, a, c):
        return n // 2 if n % 2 == 0 else (a * n + c) // 2
    cycles = ((3, -1, [5, 7, 10, 5]), (5, 1, [1, 3, 8, 4, 2, 1]))
    for a, c, cycle in cycles:
        if not all((affine(x, a, c) == y for x, y in zip(cycle, cycle[1:]))):
            raise AssertionError('failed exact obligation')
    transfers = 0
    for a, c in ((3, 1), (3, -1), (5, 1)):
        for r in range(1, 9):
            for u in range(1 << r):
                low, odd = (u, 0)
                for _ in range(r):
                    odd += low & 1
                    low = affine(low, a, c)
                for h in (1, 2, 7, 12):
                    x = (h << r) + u
                    for _ in range(r):
                        x = affine(x, a, c)
                    if not x == a ** odd * h + low:
                        raise AssertionError('failed exact obligation')
                    transfers += 1

    def farkas(n):
        return (n - 1) // 3 if n % 3 == 1 else affine(n, 3, 1)
    if not farkas(4) == 1 != 2:
        raise AssertionError('failed exact obligation')
    result['controls'] = dict(T3_at_3=affine(3, 3, 1), T5_at_3=affine(3, 5, 1), native_minus_cycle=cycles[0][2], native_plus5_cycle=cycles[1][2], affine_transfer_cases=transfers, farkas_terras_failure=dict(r=1, u=0, h=2, predicted=2, actual=farkas(4)))
    (OUTPUT / 'barrier_checks.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'adversarial_sets'}), flush=True)
if __name__ == '__main__':
    main()
