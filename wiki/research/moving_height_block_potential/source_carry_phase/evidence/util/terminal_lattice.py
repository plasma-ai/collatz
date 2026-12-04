"""Exact source/carry interval plus terminal odd-modulus reconstruction.

All inputs to a reconstruction are taken from one actual native word.
The deleted middle is used by the independent replay only, not by recover().
This verifies local transfer identities, not a population norm bound.
"""
from require import require
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys

def v2(n):
    require(n > 0, 'exact evidence obligation failed')
    return (n & -n).bit_length() - 1

def shortcut(n, a, sigma):
    return (a * n + sigma) // 2 if n & 1 else n // 2

def word(n, h, a, sigma):
    bits = []
    k = C = 0
    for i in range(h):
        b = n & 1
        bits.append(b)
        if b:
            C = a * C + sigma * (1 << i)
            k += 1
        n = shortcut(n, a, sigma)
    return (bits, k, n, C)

def affine_suffix(bits, a):
    d = C = 0
    for i, b in enumerate(bits):
        if b:
            C = a * C + (1 << i)
            d += 1
    return (d, C)

def carry_interval(M, e, a):
    require(0 <= e <= M, 'exact evidence obligation failed')
    base = (a ** e - 2 ** e) // (a - 2)
    require(base * (a - 2) == a ** e - 2 ** e, 'exact evidence obligation failed')
    return (F(base, 1 << M), F(base, 1 << e))

def ceilf(x):
    return -(-x.numerator // x.denominator)

def decode_carry(C, e, M, a):
    """Recognize sum a^(e-j)2^i_j by its successive lowest set positions."""
    positions = []
    for j in range(e):
        if C <= 0:
            return None
        i = v2(C)
        if i >= M or (positions and i <= positions[-1]):
            return None
        term = a ** (e - 1 - j) * (1 << i)
        if C < term:
            return None
        C -= term
        positions.append(i)
    return positions if C == 0 else None

def recognized_middle(start, h, total_k, prefix, suffix, endpoint, a=3, sigma=1):
    n = start
    for b in prefix:
        require(n & 1 == b, 'exact evidence obligation failed')
        n = shortcut(n, a, sigma)
    ell = len(suffix)
    d, C_s = affine_suffix(suffix, a)
    M = h - len(prefix) - ell
    e = total_k - sum(prefix) - d
    raw = (1 << ell) * endpoint - sigma * C_s
    if raw % a ** d:
        return (None, None)
    u = raw // a ** d
    required = sigma * ((1 << M) * u - a ** e * n)
    return (decode_carry(required, e, M, a), required)

def recover(start, h, total_k, prefix, suffix, a=3, sigma=1):
    """Do not consume the deleted middle, its endpoint or its carry."""
    m, ell = (len(prefix), len(suffix))
    require(m + ell <= h, 'exact evidence obligation failed')
    n = start
    for b in prefix:
        require(n & 1 == b, 'exact evidence obligation failed')
        n = shortcut(n, a, sigma)
    j = sum(prefix)
    d, C_s = affine_suffix(suffix, a)
    e = total_k - j - d
    M = h - m - ell
    lo, hi = carry_interval(M, e, a)
    modulus = a ** d
    base = F(a ** (e + d) * n + sigma * C_s * (1 << M), 1 << M + ell)
    qlo, qhi = sorted((base + sigma * F(modulus, 1 << ell) * lo, base + sigma * F(modulus, 1 << ell) * hi))
    residue = sigma * C_s * pow(1 << ell, -1, modulus) % modulus
    left = ceilf((qlo - residue) / modulus)
    right = ((qhi - residue) / modulus).__floor__()
    certified = hi - lo < 1 << ell
    if certified:
        require(0 <= right - left + 1 <= 1, 'exact evidence obligation failed')
    endpoint = residue + modulus * left if left == right else None
    return (endpoint, dict(m=m, ell=ell, M=M, e=e, d=d, certified=certified, normalized_width=str((hi - lo) / (1 << ell)), candidates=right - left + 1))

def least_suffix(bits, m, a):
    h = len(bits)
    tail_k = sum(bits[m:])
    d = 0
    for ell in range(h - m + 1):
        if ell:
            d += bits[h - ell]
        M = h - m - ell
        lo, hi = carry_interval(M, tail_k - d, a)
        if hi - lo < 1 << ell:
            return ell
    raise AssertionError('the full suffix always works')

def literal_block(n, a=3, sigma=1):
    if n == 1:
        return (1, 0, 0, 0)
    start, H = (n, n.bit_length() - 1)
    t = A = C = 0
    while A <= H and n != 1:
        value = a * n + sigma
        val = 0
        while value % 2 == 0:
            value //= 2
            val += 1
        require(val >= 1, 'exact evidence obligation failed')
        C = a * C + sigma * (1 << A)
        A += val
        t += 1
        n = value
        require(n << A == a ** t * start + C, 'exact evidence obligation failed')
    return (n, t, A, C)

def test_block(x, a, sigma, prefix_length=0):
    y, t, A, C = literal_block(x, a, sigma)
    if y == 1:
        return dict(absorbed=True, h=x.bit_length() - 1)
    h = x.bit_length() - 1
    bits, k, z, C_h = word(x, h, a, sigma)
    require(z << h == a ** k * x + C_h, 'exact evidence obligation failed')
    m = min(prefix_length, h)
    ell = least_suffix(bits, m, a)
    suffix = bits[h - ell:] if ell else []
    recovered, row = recover(x, h, k, bits[:m], suffix, a, sigma)
    require(recovered == z, 'exact evidence obligation failed')
    positions, required = recognized_middle(x, h, k, bits[:m], suffix, z, a, sigma)
    require(positions == [i for i, b in enumerate(bits[m:h - ell]) if b], 'exact evidence obligation failed')
    remaining = h - m
    uniform_ell = (3 * remaining + 7) // 8 if a == 3 else (3 * remaining + 4) // 5
    uniform_suffix = bits[h - uniform_ell:] if uniform_ell else []
    uniform_z, uniform_row = recover(x, h, k, bits[:m], uniform_suffix, a, sigma)
    require(uniform_row['certified'] and uniform_z == z, 'exact evidence obligation failed')
    recovered_C = (recovered << h) - a ** k * x
    require(recovered_C == C_h, 'exact evidence obligation failed')
    extra = recovered & 1
    raw = a * recovered + sigma if extra else recovered
    val = v2(raw)
    recovered_y = raw >> val
    recovered_t, recovered_A = (k + extra, h + val)
    recovered_block_C = a ** extra * recovered_C + sigma * extra * (1 << h)
    require((recovered_y, recovered_t, recovered_A, recovered_block_C) == (y, t, A, C), 'exact evidence obligation failed')
    row.update(h=h, k=k, t=t, A=A, absorbed=False, uniform_ell=uniform_ell)
    return row

def original_replays():
    originals = [1723519, 1224961663, 2081751768559, 6852539645233079741799, 7219136416377236271195, (1 << 3000) - 1, 4934522710657]
    cases = [(str(x) if x.bit_length() < 100 else '2^3000-1', x, 3, 1) for x in originals]
    cases += [(f'{a}x{sigma:+d}:{x}', x, a, sigma) for a, sigma, x in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17), (5, 1, 27)]]
    out = []
    for label, x, a, sigma in cases:
        n = x
        T = A = C = 0
        first = None
        rows = []
        for j in range(1, 33):
            if n == 1:
                break
            row = test_block(n, a, sigma)
            test_block(n, a, sigma, min(8, (n.bit_length() - 1) // 4))
            n, t, D, c = literal_block(n, a, sigma)
            C = a ** t * C + (1 << A) * c
            T += t
            A += D
            require(n << A == a ** T * x + C, 'exact evidence obligation failed')
            if n < x and first is None:
                first = j
            row.update(j=j, below_original=n < x)
            rows.append(row)
        out.append(dict(source=label, a=a, sigma=sigma, first=first, blocks=rows))
    require([r['first'] for r in out[:7]] == [7, 8, 12, 3, 3, 4, 14], 'exact evidence obligation failed')
    require(all((r['first'] is None for r in out[7:])), 'exact evidence obligation failed')
    return out

def periodic_family(m):
    h = 3 * m
    x = (1 << h + 1) - 5
    P = 9 ** m
    bits, k, z, C = word(x, h, 3, 1)
    require(bits == [1, 1, 0] * m and k == 2 * m and (z == 2 * P - 5), 'exact evidence obligation failed')
    s = (2 * m + 6) // 7
    ell = 3 * s
    require(9 ** (m - s) < 2 ** (2 * m + s), 'exact evidence obligation failed')
    restored, row = recover(x, h, k, [], bits[-ell:])
    require(row['certified'] and restored == z, 'exact evidence obligation failed')
    require(F(C, 1 << h) == 5 * (F(9, 8) ** m - 1), 'exact evidence obligation failed')
    y, t, A, c = literal_block(x)
    require((y, t, A) == ((3 * P - 7) // 4, 2 * m + 1, 3 * m + 3), 'exact evidence obligation failed')
    if m >= 24:
        require(h >= 71 and 100 * k < 99 * h, 'exact evidence obligation failed')
        require(((1 << 44) + 1) * 3 ** (k + 1) > 1 << h + 45, 'exact evidence obligation failed')
        require(y >= x, 'exact evidence obligation failed')
    row.update(m_parameter=m, h=h, k=k, deleted_bits=h - ell, first_survivor=y >= x)
    return row

def small_exhaustive():
    checked = certified = 0
    for a, sigma in [(3, 1), (3, -1), (5, 1)]:
        for h in range(1, 9):
            for x in range((1 << h) + 1, 1 << h + 1, 2):
                bits, k, z, _ = word(x, h, a, sigma)
                for m in range(h + 1):
                    for ell in range(h - m + 1):
                        suffix = bits[h - ell:] if ell else []
                        rz, row = recover(x, h, k, bits[:m], suffix, a, sigma)
                        checked += 1
                        if row['certified']:
                            require(rz == z, 'exact evidence obligation failed')
                            positions, _ = recognized_middle(x, h, k, bits[:m], suffix, rz, a, sigma)
                            require(positions == [i for i, b in enumerate(bits[m:h - ell]) if b], 'exact evidence obligation failed')
                            certified += 1
    return dict(checked=checked, certified=certified)

def relaxation_failure():
    """Exact count and actual prefix do not make a sealed suffix native."""
    for h in range(4, 11):
        for x in range((1 << h) + 1, 1 << h + 1, 2):
            bits, k, z, _ = word(x, h, 3, 1)
            m = 1
            ell = (3 * (h - m) + 7) // 8
            actual = bits[-ell:]
            for code in range(1 << ell):
                suffix = [code >> i & 1 for i in range(ell)]
                if suffix == actual:
                    continue
                e = k - sum(bits[:m]) - sum(suffix)
                if not 0 <= e <= h - m - ell:
                    continue
                candidate, row = recover(x, h, k, bits[:m], suffix)
                if candidate is not None and candidate != z:
                    positions, required = recognized_middle(x, h, k, bits[:m], suffix, candidate)
                    require(positions is None, 'exact evidence obligation failed')
                    return dict(h=h, x=x, k=k, actual_word=bits, actual_endpoint=z, candidate_suffix=suffix, false_endpoint=candidate, certificate=row, required_middle_carry=required, recognized=False)
    raise AssertionError('no relaxation failure in search range')

def false_candidate_filter():
    checked = sealed = accepted = 0
    for a, sigma in [(3, 1), (3, -1), (5, 1)]:
        for h in range(3, 9):
            for x in range((1 << h) + 1, 1 << h + 1, 2):
                bits, actual_k, z, _ = word(x, h, a, sigma)
                m = 1
                ell = (3 * (h - m) + 7) // 8 if a == 3 else (3 * (h - m) + 4) // 5
                for k in range(1, h + 1):
                    for code in range(1 << ell):
                        suffix = [code >> i & 1 for i in range(ell)]
                        e = k - sum(bits[:m]) - sum(suffix)
                        if not 0 <= e <= h - m - ell:
                            continue
                        checked += 1
                        candidate, row = recover(x, h, k, bits[:m], suffix, a, sigma)
                        if candidate is None:
                            continue
                        sealed += 1
                        positions, _ = recognized_middle(x, h, k, bits[:m], suffix, candidate, a, sigma)
                        if positions is None:
                            continue
                        accepted += 1
                        require(k == actual_k and candidate == z and (suffix == bits[-ell:]), 'exact evidence obligation failed')
    require(accepted == 3 * sum((1 << h - 1 for h in range(3, 9))), 'exact evidence obligation failed')
    return dict(checked=checked, sealed=sealed, accepted=accepted, rejected_phantoms=sealed - accepted)

def relaxed_count(h, k, ell):
    """Count all sealed candidates in a fixed prefix-1, suffix-1^ell class.

    The count ignores the native carry language. Exact odd source residues
    make the normalized lower-endpoint phases one full shifted dyadic grid.
    """
    M = h - 1 - ell
    e = k - 1 - ell
    lo, hi = carry_interval(M, e, 3)
    modulus = 3 ** ell
    C_s = modulus - (1 << ell)
    residue = C_s * pow(1 << ell, -1, modulus) % modulus
    n = 3 * (1 << h - 1) + 2
    base = F(3 ** (e + ell) * n + C_s * (1 << M), 1 << M + ell)
    beta = (base + F(modulus, 1 << ell) * lo - residue) / modulus
    w = (hi - lo) / (1 << ell)
    require(0 <= w < 1, 'exact evidence obligation failed')
    S = 1 << h - 1
    scaled = S * beta
    delta = scaled - scaled.__floor__()
    lower = ceilf(S * (1 - w) - delta)
    count = S - max(0, min(S, lower)) + (1 if delta == 0 else 0)
    require(count >= (S * w).__floor__(), 'exact evidence obligation failed')
    return (count, math.comb(M, e), w)

def cover_inflation():
    checks = 0
    for h in range(4, 10):
        ell = (3 * (h - 1) + 7) // 8
        for k in range(ell + 1, h + 1):
            exact, native, w = relaxed_count(h, k, ell)
            direct = 0
            for x in range((1 << h) + 1, 1 << h + 1, 2):
                rz, row = recover(x, h, k, [1], [1] * ell)
                direct += rz is not None
            require(direct == exact, (h, k, ell, direct, exact))
            checks += 1
    rows = []
    for q in (1, 2, 4):
        h = 400 * q + 1
        k = 392 * q
        ell = 150 * q
        count, native, w = relaxed_count(h, k, ell)
        require(100 * k < 99 * h, 'exact evidence obligation failed')
        require(count > 1 << 368 * q - 2, 'exact evidence obligation failed')
        require(native <= 1 << 250 * q, 'exact evidence obligation failed')
        require(count > native * (1 << 118 * q - 2), 'exact evidence obligation failed')
        rows.append(dict(q=q, h=h, k=k, ell=ell, log2_cover_floor=count.bit_length() - 1, log2_native_floor=native.bit_length() - 1, exact_cover_count=str(count), exact_native_count=str(native), proved_ratio_lower_power=118 * q - 2))
    return dict(direct_grid_checks=checks, family=rows)

def run():
    require(9 ** 5 < 2 ** 16, 'exact evidence obligation failed')
    require(3 ** 5 < 2 ** 8 and 5 ** 2 < 2 ** 5, 'exact evidence obligation failed')
    data = dict(exhaustive=small_exhaustive(), family=[periodic_family(m) for m in (3, 9, 24, 25, 50, 100, 1000)], originals_and_controls=original_replays(), relaxation_failure=relaxation_failure(), false_candidate_filter=false_candidate_filter(), cover_inflation=cover_inflation())
    Path(sys.argv[1]).write_text(json.dumps(data, indent=2))
    print(json.dumps(dict(exhaustive=data['exhaustive'], family=[(r['m_parameter'], r['ell'], r['deleted_bits']) for r in data['family']], descents=[(r['source'], r['first']) for r in data['originals_and_controls']]), indent=2))
    print(json.dumps(data['relaxation_failure'], indent=2))
    print(json.dumps(data['false_candidate_filter'], indent=2))
    print(json.dumps([dict(h=r['h'], k=r['k'], log2_cover_floor=r['log2_cover_floor'], log2_native_floor=r['log2_native_floor']) for r in data['cover_inflation']['family']], indent=2))
    print('PASS exact terminal-lattice transfer; no native population norm asserted')
if __name__ == '__main__':
    run()
