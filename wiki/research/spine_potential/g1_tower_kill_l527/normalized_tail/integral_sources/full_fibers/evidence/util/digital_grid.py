"""Digital grid: exact finite evidence helpers."""

from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / 'evidence/util'))
sys.path.insert(0, str(BASE / 'escape_costs/evidence/util'))
from checks import require
from tape_pencils import exact_seed, pencil_indices
from tape import tape, seq, v2, perm_min, entry_val


def case(spec, n):
    even = []
    i = 0
    while len(even) < n:
        if i.bit_count() % 2 == 0:
            even.append(i)
        i += 1
    m = 1
    while m < max(even) + n + 2:
        m *= 2
    block = [[m * i + j for j in even] for i in even]
    require(
        all((x.bit_count() % 2 == 0 for row in block for x in row)),
        'digital_grid: exact obligation 23',
    )
    indices = [[2 * x for x in row] for row in block]
    count = max(map(max, indices)) + 3
    ds = tape(spec, count)
    aa, bb = seq(ds, count)
    aa = [-1] + aa
    bb = [0] + bb
    result = pencil_indices(aa, bb, indices)
    if result is None:
        return dict(spec=spec, n=n, m=m, zero=True)
    coeff, den, content = result
    height = sum((abs(x) for x in coeff)).bit_length()
    precision = height + 8 * n * n + 2000
    seed, tail, terms = exact_seed(spec, precision)
    value = 0
    for x in reversed(coeff):
        value = (value * seed + x) % 2**precision
    require(
        value and v2(value) < precision <= tail, 'digital_grid: exact obligation 37'
    )
    V = v2(value)
    base = perm_min(
        [[entry_val(ds, x - 1) if x else ds[0] for x in row] for row in indices]
    )
    raw = V + v2(content) - v2(den)
    return dict(
        spec=spec,
        n=n,
        m=m,
        positions=even,
        degree=len(coeff) - 1,
        H=height,
        V=V,
        margin=V - height,
        raw=raw,
        base=base,
        excess=raw - base,
        max_reset=max(map(max, indices)) - 1,
        certified_seed_terms=terms,
    )
