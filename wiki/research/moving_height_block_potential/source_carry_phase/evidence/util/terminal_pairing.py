"""First test of unit native/reference pairing after an exact terminal split.

This is a deliberately stronger local comparison, not HIGH or OH. Both
native and reference use the same rational source proxy at both boundaries.
Signs reported as failures are replayed using integer square-root bounds.
"""
from require import require
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys
from reference_tail import orbit_terms
from terminal_lattice import word, affine_suffix

def ref_terms(h, k, suffix):
    P = 3 ** k
    ell = len(suffix)
    d, C_s = affine_suffix(suffix, 3)
    modulus = 3 ** d
    residue = C_s * pow(1 << ell, -1, modulus) % modulus
    first = P + (residue - P) % modulus
    for z in range(first, 2 * P, modulus):
        terms = orbit_terms(h, k, z, 1, 2)
        if len(terms) == 2:
            yield terms[-1]

def bounds(terms, bits=64):
    lower = upper = 0
    for T, A, *_ in terms:
        value = math.isqrt((3 ** T << 2 * bits) // (1 << A))
        lower += value
        upper += value + 1
    return (lower, upper)

def run_height(h):
    ell = (3 * (h - 1) + 7) // 8
    M = h - 1 - ell
    classes = defaultdict(list)
    class_counts = defaultdict(int)
    for x in range((1 << h) + 1, 1 << h + 1, 2):
        bits, k, z, _ = word(x, h, 3, 1)
        suffix = tuple(bits[-ell:])
        key = (k, suffix)
        class_counts[key] += 1
        terms = orbit_terms(h, k, z, 1, 2)
        if len(terms) == 2:
            classes[key].append((x, *terms[-1]))
    records = []
    for key, population in classes.items():
        k, suffix = key
        d = sum(suffix)
        e = k - 1 - d
        N = math.comb(M, e)
        require(N == class_counts[key], 'exact evidence obligation failed')
        grid = 3 ** (k - d)
        reference = list(ref_terms(h, k, suffix))
        Q = sum((math.sqrt(3.0 ** T / 2.0 ** A) for x, T, A, y in population))
        R = N / grid * sum((math.sqrt(3.0 ** T / 2.0 ** A) for T, A, y in reference))
        if Q > R:
            records.append((Q / R, key, population, reference, N, grid))
    require(records, 'exact evidence obligation failed')
    ratio, (k, suffix), pop, ref, N, grid = max(records, key=lambda r: r[0])
    qlo, qhi = bounds([p[1:] for p in pop])
    rlo, rhi = bounds(ref)
    require(qlo * grid > rhi * N, 'exact evidence obligation failed')
    lower_ratio = F(qlo * grid, rhi * N)
    expected = {
        8: (5, (0, 1, 0), 4, [335], F('5.7372450006')),
        10: (7, (1, 0, 0, 0), 1, [1407], F('12.8125528180')),
        12: (9, (1, 0, 1, 0, 0), 1, [6911], F('4.9084902607')),
    }
    if h in expected:
        want_k, want_suffix, want_N, want_xs, bound = expected[h]
        require((k, suffix, N, [p[0] for p in pop]) ==
                (want_k, want_suffix, want_N, want_xs) and lower_ratio > bound,
                'retained terminal-class radical certificate')
    return dict(h=h, k=k, m=1, ell=ell, suffix=list(suffix), population_count=N, reference_grid=grid, native_proxy_survivors=[p[0] for p in pop], reference_survivors=len(ref), sqrt_scale_bits=64, Q_lower_scaled=str(qlo), Q_upper_scaled=str(qhi), R_unscaled_lower=str(rlo), R_unscaled_upper=str(rhi), exact_ratio_lower=str(lower_ratio), ratio_lower_display=float(lower_ratio))
if __name__ == '__main__':
    result = [run_height(h) for h in (8, 10, 12)]
    Path(sys.argv[1]).write_text(json.dumps(result, indent=2))
    print(json.dumps(result, indent=2))
    print('PASS exact failures of unit terminal-class pairing; global allowance remains open')
