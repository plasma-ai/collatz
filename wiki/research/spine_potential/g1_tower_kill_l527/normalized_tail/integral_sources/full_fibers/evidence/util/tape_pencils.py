"""Tape pencils: exact finite evidence helpers."""

from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / 'evidence/util'))
sys.path.insert(0, str(BASE / 'escape_costs/evidence/util'))
from checks import require
from math import gcd, lcm
from flint import fmpq_mat, fmpq_poly
from tape import tape, seq, seed_mod, entry_val, perm_min, v2


def exact_seed(spec, precision):
    count = 32
    while True:
        ds = tape(spec, count)
        if count + sum(ds) >= precision:
            break
        count *= 2
    return (seed_mod(ds, precision), count + sum(ds), count)


def pencil_indices(aa, bb, indices):
    n = len(indices)
    A = fmpq_mat([[aa[t] for t in row] for row in indices])
    B = fmpq_mat([[bb[t] for t in row] for row in indices])
    da = A.det()
    if da:
        pp = (-A.solve(B)).charpoly() * da
    else:
        values = [(A * M + B).det() for M in range(n + 1)]
        pp = fmpq_poly(0)
        basis = fmpq_poly(1)
        X = fmpq_poly([0, 1])
        for k in range(n + 1):
            pp += values[0] * basis
            values = [y - x for x, y in zip(values, values[1:])]
            basis *= (X - k) / (k + 1)
    if not pp:
        return None
    den = lcm(*(int(c.denominator) for c in pp))
    coeff = [int(c * den) for c in pp]
    content = gcd(*coeff)
    return ([c // content for c in coeff], den, content)


def case(spec, n, row_stride=1, col_stride=1, shift=0, block=False):
    rows = [row_stride * i for i in range(n)]
    if block:
        rows = []
        i = 0
        while len(rows) < n:
            if i.bit_count() % 2 == 0:
                rows.append(row_stride * i)
            i += 1
    indices = [[shift + a + col_stride * j for j in range(n)] for a in rows]
    count = max(map(max, indices)) + 2
    ds = tape(spec, count)
    aa, bb = seq(ds, count)
    out = pencil_indices(aa, bb, indices)
    if out is None:
        return dict(spec=spec, n=n, zero=True)
    coeff, den, content = out
    H = sum(map(abs, coeff)).bit_length()
    precision = H + 8 * n * n + 2000
    seed, tail_order, terms = exact_seed(spec, precision)
    modulus = 2**precision
    value = 0
    for c in reversed(coeff):
        value = (value * seed + c) % modulus
    require(value, 'tape_pencils: exact obligation 72')
    V = v2(value)
    require(
        seed == seed_mod(tape(spec, 2 * terms), precision),
        'tape_pencils: exact obligation 75',
    )
    require(V < precision <= tail_order, 'tape_pencils: exact obligation 76')
    Vdet = V + v2(content) - v2(den)
    base = perm_min([[entry_val(ds, j) for j in row] for row in indices])
    require(Vdet >= base, 'tape_pencils: exact obligation 79')
    short_seed = (
        seed_mod(tape(spec, shift + (row_stride + col_stride) * n + 6), precision)
        if not block
        else seed_mod(tape(spec, count + 4), precision)
    )
    short_value = 0
    for c in reversed(coeff):
        short_value = (short_value * short_seed + c) % modulus
    short_V = v2(short_value) if short_value else None
    return dict(
        spec=spec,
        n=n,
        r=row_stride,
        s=col_stride,
        shift=shift,
        block=block,
        degree=len(coeff) - 1,
        H=H,
        V=V,
        margin=V - H,
        Vdet=Vdet,
        base=base,
        excess=Vdet - base,
        precision=precision,
        certified_tail=tail_order,
        short_V=short_V,
        short_agrees=short_V == V,
    )
