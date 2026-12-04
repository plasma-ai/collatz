"""Primitive projection lattices: full span, source image and saturation cost."""
from kernel_support import CHECKER, OUT, need
import json
import sys
from functools import reduce
from math import gcd
from pathlib import Path
from flint import fmpz_mat
from kernel_tests import kernel
sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parents[1]
A, B, d = (3 ** 40, 2 ** 63, 3 ** 19)
M = A - B

def l1(c):
    return sum((abs(int(x)) for x in c))

def rows(mat):
    return [[int(mat[i, j]) for j in range(mat.ncols())] for i in range(mat.nrows())]

def source_filter(bits, Y, w, nonroot=True):
    D = 2 * w
    E = [[bits[i + j] for i in range(D + 1)] for j in range(w)]
    K, _ = kernel(E + [Y[:D + 1]])
    for c in sorted(rows(K), key=l1):
        p = max((i for i, x in enumerate(c) if x))
        value = sum((c[i] * A ** i * B ** (p - i) for i in range(p + 1)))
        if nonroot and (not value):
            continue
        bb = [sum((c[i] * bits[j + i] for i in range(p + 1))) for j in range(len(bits) - p)]
        q = next((i for i, x in enumerate(bb) if x), None)
        if q is not None and q + w <= len(bb):
            return (c[:p + 1], p, bb, q)
    return None

def check(source, w, nonroot=True):
    bits = source['digits']
    Y = [int(source['Y0'])]
    for bit in bits:
        need((A * Y[-1] + M * d * bit) % B == 0, 'projection_span.py: (A * Y[-1] + M * d * bit) % B == 0')
        Y.append((A * Y[-1] + M * d * bit) // B)
    name = source.get('code', 'fixed_multi_period')
    seed = source_filter(bits, Y, w, nonroot)
    if seed is None:
        return {'code': name, 'w': w, 'status': 'no_eligible_filter'}
    c, p, bb, q = seed
    D = q + p
    E = fmpz_mat([[bits[i + j] for i in range(D + 1)] for j in range(w)])
    J = fmpz_mat(D + 1, w)
    for col in range(w):
        for i, x in enumerate(c):
            J[q - w + 1 + col + i, col] = x
    T = E * J
    det = int(T.det())
    need(abs(det) == abs(bb[q]) ** w, 'projection_span.py: abs(det) == abs(bb[q]) ** w')
    adj = T.inv() * det
    adj = fmpz_mat([[int(adj[i, j]) for j in range(w)] for i in range(w)])
    I = fmpz_mat([[int(i == j) for j in range(D + 1)] for i in range(D + 1)])
    P = I * det - J * adj * E
    primitive = []
    Zvalues = []
    for col in range(D + 1):
        raw = [int(P[i, col]) for i in range(D + 1)]
        g = reduce(gcd, raw, 0)
        row = [x // g for x in raw]
        Z = sum((x * y for x, y in zip(row, Y)))
        need(Z == det * Y[col] // g != 0 and Z % B ** w == 0, 'projection_span.py: Z == det * Y[col] // g != 0 and Z % B ** w == 0')
        primitive.append(row)
        Zvalues.append(Z)
    rank = D + 1 - w
    chosen = []
    for row in sorted(primitive, key=l1):
        if fmpz_mat(chosen + [row]).rank() > len(chosen):
            chosen.append(row)
        if len(chosen) == rank:
            break
    need(len(chosen) == rank, 'projection_span.py: len(chosen) == rank')
    Ph = fmpz_mat(primitive).hnf()
    lattice = fmpz_mat([r for r in rows(Ph) if any(r)]).lll()
    need(lattice.nrows() == rank and lattice * E.transpose() == fmpz_mat(rank, w), 'projection_span.py: lattice.nrows() == rank and lattice * E.transpose() == fmpz_mat(rank, w)')
    lattice_rows = rows(lattice)
    G = reduce(gcd, Zvalues, 0)
    Zl = [sum((x * y for x, y in zip(r, Y))) for r in lattice_rows]
    need(reduce(gcd, Zl, 0) == G, 'projection_span.py: reduce(gcd, Zl, 0) == G')
    K, _ = kernel(rows(E))
    kr = rows(K)
    Zk = [sum((x * y for x, y in zip(r, Y))) for r in kr]
    Gsat = reduce(gcd, Zk, 0)
    need(Gsat and G % Gsat == 0, 'projection_span.py: Gsat and G % Gsat == 0')
    pivots = []
    for j in range(D + 1):
        cols = pivots + [j]
        if fmpz_mat([[r[z] for z in cols] for r in kr]).rank() > len(pivots):
            pivots.append(j)
        if len(pivots) == rank:
            break
    inverse = fmpz_mat([[r[z] for z in pivots] for r in kr]).inv()
    coords = fmpz_mat([[r[z] for z in pivots] for r in lattice_rows]) * inverse
    need(all((coords[i, j].denominator == 1 for i in range(rank) for j in range(rank))), 'projection_span.py: all((coords[i, j].denominator == 1 for i in range(rank) for j in range(rank)))')
    idx = abs(int(coords.det()))
    need(idx % (G // Gsat) == 0, 'projection_span.py: idx % (G // Gsat) == 0')
    result = {'code': name, 'w': w, 'D': D, 'rank': rank, 'nonroot': nonroot, 'filter_bits': l1(c).bit_length(), 'delta_bits': abs(bb[q]).bit_length(), 'min_primitive_bits': min(map(l1, primitive)).bit_length(), 'greedy_full_span_bits': max(map(l1, chosen)).bit_length(), 'integer_combination_full_span_bits': max(map(l1, lattice_rows)).bit_length(), 'integer_combination_detector_bits': min((l1(r) for r, z in zip(lattice_rows, Zl) if z)).bit_length(), 'source_image_gcd_bits': G.bit_length(), 'detecting_lower_bound_floor_bits': (G // max(Y[:D + 1])).bit_length(), 'lattice_index_bits': idx.bit_length(), 'source_image_index_bits': (G // Gsat).bit_length(), 'saturated_full_span_bits': max(map(l1, kr)).bit_length(), 'saturated_source_gcd_bits': Gsat.bit_length(), 'sat_detector_bits': min((l1(r) for r, z in zip(kr, Zk) if z)).bit_length()}
    return result

def main():
    sources = json.loads((HERE / 'assets/native_sources.json').read_text())['native']
    out = []
    for source in sources:
        for w in (3, 4, 6, 8):
            result = check(source, w, nonroot='--root' not in sys.argv)
            out.append(result)
            print(json.dumps(result), flush=True)
    suffix = '_root' if '--root' in sys.argv else ''
    (OUT / f'projection_span{suffix}.json').write_text(json.dumps(out, indent=2) + '\n')
