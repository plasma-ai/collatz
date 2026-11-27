"""Exact index of a degree-reduced polynomial module in the full kernel.

Both sources impose the identical uncompressed actual reset coefficients.
This identifies the saturation price without confusing rational span with
the full integral source, or a norm bound with a cofinal theorem.
"""

from checks import require
import json
from math import gcd, log2
from pathlib import Path
from flint import fmpq_mat, fmpz_mat
from source import check, kernel, reset_source, v2
from polynomial_basis import normal, position


def run(kind, h, D, L):
    c = reset_source(kind, h, 1, L + 2 * D + 100)
    pbase, events, det = normal(c, L)
    source = []
    for A, B in pbase:
        degree = position([A, B])[0]
        for shift in range(D - degree + 1):
            row = [0] * shift + list(map(int, B))
            source.append(row + [0] * (D + 1 - len(row)))
    S = fmpz_mat(source)
    K, w = kernel(c, D, L)
    K = fmpz_mat(K)
    check(S.nrows() == K.nrows(), 'same rational source dimension')
    R, rank = fmpq_mat(K).rref()
    cols = [next((j for j in range(R.ncols()) if R[i, j])) for i in range(rank)]
    kp = fmpq_mat([[K[i, j] for j in cols] for i in range(rank)])
    sp = fmpq_mat([[S[i, j] for j in cols] for i in range(rank)])
    transition = sp * kp.inv()
    check(transition * fmpq_mat(K) == fmpq_mat(S), 'full source-coordinate inclusion')
    check(
        all((x.denominator == 1 for x in transition)),
        'normal form is an integral sublattice',
    )
    raw_index = abs(transition.det())
    check(raw_index.denominator == 1, 'integral index')
    index = int(raw_index)
    inverse = transition.inv()
    max_den = max((int(x.denominator) for x in inverse))
    return dict(
        kind=kind,
        h=h,
        D=D,
        L=L,
        rank=rank,
        index=str(index),
        index_bits=index.bit_length(),
        index_v2=v2(index),
        odd_index_bits=(index >> v2(index)).bit_length(),
        inverse_denominator_bits=max_den.bit_length(),
        determinant_scalar_bits=abs(int(det)).bit_length(),
        transition=[[str(transition[i, j]) for j in range(rank)] for i in range(rank)],
        inverse=[[str(inverse[i, j]) for j in range(rank)] for i in range(rank)],
    )
