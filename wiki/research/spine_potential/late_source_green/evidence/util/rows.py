"""Complete finite-source rows plus a rigorous infinite-source remainder.

This certifies only the stated finite endpoint set, never all endpoints.
The lookup acceleration is an exact affine parity identity. No trajectory
sample, floating root, or capped inverse search supplies the upper bound.
"""

import json
import math
import time
from fractions import Fraction

import numpy as np

from arithmetic import renewal, ratio_fourth, v3


BLOCK = 8
TABLE = 1 << BLOCK
MULT = np.empty(TABLE, dtype=np.int64)
END = np.empty(TABLE, dtype=np.int64)
ODD = np.empty(TABLE, dtype=np.int64)
for residue in range(TABLE):
    x, o = residue, 0
    for _ in range(BLOCK):
        o += x & 1
        x = (3*x+1)//2 if x & 1 else x//2
    MULT[residue], END[residue], ODD[residue] = 3**o, x, o


def rstep(x):
    # frexp gives the exponent exactly for powers of two; two integer
    # comparisons correct any float rounding near a power of two.
    if not (0 < int(x.min()) <= int(x.max()) < 2**62):
        raise AssertionError('Failed obligation: 0 < int(x.min()) <= int(x.max()) < 2 ** 62')
    k = np.frexp(x.astype(np.float64))[1].astype(np.int64)-1
    k -= np.left_shift(np.int64(1), k) > x
    k += np.left_shift(np.int64(1), k+1) <= x
    k = np.maximum(1, k)
    y, rem, odd = x.copy(), k.copy(), np.zeros_like(x)
    while np.any(rem >= BLOCK):
        pos = np.flatnonzero(rem >= BLOCK)
        z = y[pos]
        residue = z & (TABLE-1)
        quot = z >> BLOCK
        # The endpoint multiplication/addition is checked before execution.
        if not (np.all(quot <= (np.iinfo(np.int64).max-END[residue])//MULT[residue])):
            raise AssertionError('Failed obligation: np.all(quot <= (np.iinfo(np.int64).max - END[residue]) // MULT[residue])')
        y[pos] = MULT[residue]*quot + END[residue]
        odd[pos] += ODD[residue]
        rem[pos] -= BLOCK
    while np.any(rem > 0):
        pos = np.flatnonzero(rem > 0)
        z = y[pos]
        parity = z & 1
        if not (int(z.max()) <= (np.iinfo(np.int64).max-1)//3):
            raise AssertionError('Failed obligation: int(z.max()) <= (np.iinfo(np.int64).max - 1) // 3')
        y[pos] = np.where(parity, (3*z+1)//2, z//2)
        odd[pos] += parity
        rem[pos] -= 1
    return y, odd, k


def source_count(M):
    out, power, coeff = M, 3, 1
    while power <= M+1:
        out += coeff*((M+1)//power)
        power *= 3
        coeff *= 2
    return out


def upper_root(fourth, denominator):
    num, den = fourth.numerator, fourth.denominator
    low = math.isqrt(math.isqrt((num*denominator**4)//den))
    up = low if low**4*den == num*denominator**4 else low+1
    if not (up**4*den >= num*denominator**4):
        raise AssertionError('Failed obligation: up ** 4 * den >= num * denominator ** 4')
    return up


def verify_jump():
    values = list(range(1, 1025))
    values += [2**k+d for k in range(11, 37) for d in (-1, 0, 1)]
    values += [2**k+d for k in range(37, 62) for d in (0, 1)]
    values += [13, 20, 27, 31, 63728127]
    for lo in range(0, len(values), 64):
        vals = values[lo:lo+64]
        y, o, k = rstep(np.array(vals, dtype=np.int64))
        for m, yy, oo, kk in zip(vals, y, o, k, strict=True):
            if not (renewal(m) == (int(yy), int(oo), int(kk))):
                raise AssertionError('Failed obligation: renewal(m) == (int(yy), int(oo), int(kk))')
    return len(values)


def run():
    checked = verify_jump()
    M, root_M, depth, last_y = 9_000_000, 3000, 16, 40
    if not (root_M**2 == M):
        raise AssertionError('Failed obligation: root_M ** 2 == M')
    denominator = 2**48
    upper = {y: 0 for y in range(3, last_y+1)}
    counts = {y: 0 for y in upper}
    # Boundary term in Stieltjes partial summation is kept exactly.
    tail = Fraction(6*M+1-source_count(M), M*root_M)
    max_renewal_state = 0
    started = time.monotonic()
    for lo in range(3, M+1, 2**18):
        sources = np.arange(lo, min(lo+2**18, M+1), dtype=np.int64)
        x = sources.copy()
        total_o, total_t = np.zeros_like(x), np.zeros_like(x)
        for _ in range(depth):
            if not len(x):
                break
            x, oi, ti = rstep(x)
            total_o += oi
            total_t += ti
            max_renewal_state = max(max_renewal_state, int(x.max()))
            # Exactly D: the core cannot return to any exterior endpoint.
            keep = x > 2
            x, sources, total_o, total_t = [
                vec[keep] for vec in (x, sources, total_o, total_t)]
        for idx in np.flatnonzero(x <= last_y):
            m, y = int(sources[idx]), int(x[idx])
            o, t = int(total_o[idx]), int(total_t[idx])
            frac = ratio_fourth(m, y, o, t)
            upper[y] += upper_root(frac, denominator)
            counts[y] += 1
        print(json.dumps(dict(test="complete_row_progress", through=min(lo+2**18-1, M),
                              elapsed=time.monotonic()-started)), flush=True)
    rows = []
    for y in upper:
        scale4 = Fraction(y*(y+1)**5, 2**(4*v3(y+1)))
        scale_upper = Fraction(upper_root(scale4, denominator), denominator)
        finite = Fraction(upper[y], denominator)
        bound = finite+scale_upper*tail
        if not (bound < Fraction(1,2)):
            raise AssertionError((y, bound))
        row = dict(endpoint=y, contributing_sources=counts[y],
                   finite_upper_numerator=upper[y], finite_upper_denominator=denominator,
                   total_upper_numerator=bound.numerator, total_upper_denominator=bound.denominator,
                   diagnostic_upper=float(bound), below_half=True)
        rows.append(row)
        print(json.dumps(dict(test="complete_row_bound", **row)), flush=True)
    payload = dict(source_cutoff=M, cutoff_square_root=root_M, depth=depth,
                   endpoint_range=[3, last_y], checked_jump_sources=checked,
                   exact_A_M=source_count(M), tail_numerator=tail.numerator,
                   tail_denominator=tail.denominator, max_renewal_state=max_renewal_state,
                   rows=rows, scope="finite endpoints only; infinite source sums included")
    return payload
