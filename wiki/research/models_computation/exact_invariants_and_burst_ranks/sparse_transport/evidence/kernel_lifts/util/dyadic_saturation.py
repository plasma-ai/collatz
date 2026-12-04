"""Aligned two-filter repair and exact prime-two saturation on fixed originals."""
from kernel_support import CHECKER, OUT, need
import json
import os
import sys
from functools import reduce
from math import gcd
from pathlib import Path
from flint import fmpz_mat
from kernel_tests import kernel
from projection_common import primitive_projection
from projection_span import A, B, d, M, l1, rows, source_filter
sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parents[1]

def v2(n):
    return (abs(n) & -abs(n)).bit_length() - 1

def index(mat):
    sn = mat.snf()
    answer = 1
    for i in range(mat.nrows()):
        answer *= abs(int(sn[i, i]))
    return answer

def dyadic_sat(mat, E, Y):
    """Unimodular integer row operations followed only by exact division by 2."""
    rr = rows(mat)
    r = len(rr)
    n = len(rr[0])
    total = 0
    passes = []
    while True:
        pivot = 0
        for j in range(n):
            chosen = next((i for i in range(pivot, r) if rr[i][j] % 2), None)
            if chosen is None:
                continue
            rr[pivot], rr[chosen] = (rr[chosen], rr[pivot])
            for i in range(pivot + 1, r):
                if rr[i][j] % 2:
                    rr[i] = [x - y for x, y in zip(rr[i], rr[pivot])]
            pivot += 1
            if pivot == r:
                break
        if pivot == r:
            break
        increment = 0
        for i in range(pivot, r):
            value = min((v2(x) for x in rr[i] if x))
            need(value >= 1, 'dyadic_saturation.py: value >= 1')
            rr[i] = [x // 2 ** value for x in rr[i]]
            increment += value
        total += increment
        mat = fmpz_mat(rr).lll()
        need(mat * E.transpose() == fmpz_mat(r, E.nrows()), 'dyadic_saturation.py: mat * E.transpose() == fmpz_mat(r, E.nrows())')
        rr = rows(mat)
        zz = [sum((x * y for x, y in zip(row, Y))) for row in rr]
        need(all((z % B ** E.nrows() == 0 for z in zz)), 'dyadic_saturation.py: all((z % B ** E.nrows() == 0 for z in zz))')
        passes.append({'divided_bits': increment, 'full_span_bits': max(map(l1, rr)).bit_length(), 'source_gcd_bits': reduce(gcd, zz, 0).bit_length()})
    return (fmpz_mat(rr).lll(), total, passes)

def panel(source, w):
    bits = source['digits']
    Y = [int(source['Y0'])]
    for bit in bits:
        need((A * Y[-1] + M * d * bit) % B == 0, 'dyadic_saturation.py: (A * Y[-1] + M * d * bit) % B == 0')
        Y.append((A * Y[-1] + M * d * bit) // B)
    seed = source_filter(bits, Y, w, True)
    if seed is None:
        return {'code': source.get('code', 'fixed_multi_period'), 'w': w, 'status': 'no_eligible_nonroot_filter'}
    f, p0, bb, q = seed
    pbase = 2 * w
    K, _ = kernel([[bits[i + j] for i in range(pbase + 1)] for j in range(q)] + [Y[:pbase + 1]])
    eligible = []
    for g in rows(K):
        pg = max((i for i, x in enumerate(g) if x))
        if sum((g[i] * A ** i * B ** (pg - i) for i in range(pg + 1))):
            continue
        bg = [sum((g[i] * bits[j + i] for i in range(pg + 1))) for j in range(len(bits) - pg)]
        qg = next((j for j, x in enumerate(bg) if x), None)
        if qg is not None and qg >= q:
            shift = qg - q
            p = max(p0, pg + shift)
            if p + q + w <= len(bits):
                eligible.append((p, l1(g), g[:pg + 1], shift, qg))
    if not eligible:
        return {'code': source.get('code', 'fixed_multi_period'), 'w': w, 'status': 'no_aligned_root_seed'}
    p, _, g, shift, qg = min(eligible, key=lambda x: (x[0], x[1]))
    g = [0] * shift + g
    g += [0] * (p + 1 - len(g))
    f += [0] * (p + 1 - len(f))
    delta_f = sum((f[i] * bits[q + i] for i in range(p + 1)))
    delta_g = sum((g[i] * bits[q + i] for i in range(p + 1)))
    need(delta_g, 'dyadic_saturation.py: delta_g')
    fplus = [x + y for x, y in zip(f, g)]
    if not delta_f + delta_g:
        fplus = [x - y for x, y in zip(f, g)]
    Pf, E = primitive_projection(bits, Y, f, p, q, w)
    Pplus, _ = primitive_projection(bits, Y, fplus, p, q, w)
    hh = fmpz_mat(Pf + Pplus).hnf()
    lat = fmpz_mat([r for r in rows(hh) if any(r)]).lll()
    initial = index(lat)
    sat, bits_divided, passes = dyadic_sat(lat, E, Y)
    final = index(sat)
    need(initial == final * 2 ** bits_divided and final % 2, 'dyadic_saturation.py: initial == final * 2 ** bits_divided and final % 2')
    common = gcd(delta_f, delta_g)
    sn = lat.snf()
    need(all((common ** w % abs(int(sn[i, i])) == 0 for i in range(lat.nrows()))), 'dyadic_saturation.py: all((common ** w % abs(int(sn[i, i])) == 0 for i in range(lat.nrows())))')
    if common & common - 1 == 0:
        need(final == 1, 'dyadic_saturation.py: final == 1')
    rr = rows(sat)
    zz = [sum((x * y for x, y in zip(r, Y))) for r in rr]
    need(any(zz), 'dyadic_saturation.py: any(zz)')
    result = {'code': source.get('code', 'fixed_multi_period'), 'w': w, 'D': p + q, 'source_Y_bits': Y[0].bit_length(), 'nonroot_filter_bits': l1(f).bit_length(), 'root_filter_bits': l1(g).bit_length(), 'root_alignment_shift': shift, 'root_first_discrepancy_before_shift': qg, 'common_delta_bits': common.bit_length(), 'common_delta_v2': v2(common), 'common_delta_odd_part': common // 2 ** v2(common), 'combined_full_span_bits': max(map(l1, rows(lat))).bit_length(), 'initial_index_bits': initial.bit_length(), 'dyadic_bits_removed': bits_divided, 'remaining_odd_index': final, 'number_of_passes': len(passes), 'largest_intermediate_span_bits': max([max(map(l1, rows(lat))).bit_length()] + [z['full_span_bits'] for z in passes]), 'dyadically_saturated_full_span_bits': max(map(l1, rr)).bit_length(), 'dyadically_saturated_detector_bits': min((l1(r) for r, z in zip(rr, zz) if z)).bit_length(), 'all_source_price_margins_nonpositive': all((l1(r) * A ** (p + q) * (Y[0] + d) >= B ** (w + p + q) for r, z in zip(rr, zz) if z)), 'passes': passes}
    print(json.dumps({k: v for k, v in result.items() if k != 'passes'}), flush=True)
    return result

def main():
    sources = json.loads((HERE / 'assets/native_sources.json').read_text())['native']
    out = []
    for source in sources:
        for w in (4, 6, 8):
            if source.get('code') not in ('random', 'thue_morse', 'runs') and 'code' in source:
                continue
            result = panel(source, w)
            if result is not None:
                out.append(result)
    (OUT / 'dyadic_saturation.json').write_text(json.dumps(out, indent=2) + '\n')
