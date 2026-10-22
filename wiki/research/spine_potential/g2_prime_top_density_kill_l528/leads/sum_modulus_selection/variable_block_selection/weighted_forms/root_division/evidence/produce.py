"""Optional exact discovery of a whole integer order kernel.

Run from the repository root with uv run --no-sync python <this path>.
The default r=128 takes about two minutes. This is not the evidence
entry point: main.py checks the retained witness directly. Euclidean
one-row restriction and checked unimodular LLL transformations preserve
the whole integer kernel; no uniform output-height bound is asserted.
Only the selected output directory is written, by default evidence/output.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from flint import fmpz_mat, nmod_mat
from main import HERE, centered_data, require, source_prefix


def integer_kernel(rows: list[list[int]], reduce_every: int = 4) -> list[list[int]]:
    """Restrict a full lattice by one equation at a time, with exact checks."""
    require(reduce_every >= 1 and bool(rows), 'invalid kernel parameters')
    n = len(rows[0])
    basis = [[int(i == j) for i in range(n)] for j in range(n)]
    for stage, row in enumerate(rows):
        values = [sum(a * b for a, b in zip(row, v, strict=True)) for v in basis]
        while True:
            nonzero = [i for i, value in enumerate(values) if value]
            if not nonzero:
                break
            pivot = min(nonzero, key=lambda i: abs(values[i]))
            if len(nonzero) == 1:
                basis.pop(pivot)
                break
            for i in nonzero:
                if i == pivot:
                    continue
                quotient = (2 * values[i] + values[pivot]) // (2 * values[pivot])
                values[i] -= quotient * values[pivot]
                basis[i] = [
                    a - quotient * b
                    for a, b in zip(basis[i], basis[pivot], strict=True)
                ]
        if (stage + 1) % reduce_every == 0 or stage + 1 == len(rows):
            old = fmpz_mat(basis)
            reduced, transform = old.lll(transform=True)
            require(transform * old == reduced, 'incorrect reduction transform')
            require(abs(transform.det()) == 1, 'nonunimodular reduction transform')
            basis = [
                [int(reduced[i, j]) for j in range(n)] for i in range(reduced.nrows())
            ]
    result = fmpz_mat(basis)
    require(
        fmpz_mat(rows) * result.transpose() == fmpz_mat(len(rows), len(basis)),
        'nonzero order row',
    )
    require(
        result.rank() == len(basis) == n - fmpz_mat(rows).rank(),
        'incorrect kernel dimension',
    )
    return basis


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--r', type=int, default=128)
    parser.add_argument('--outdir', type=Path, default=HERE / 'output')
    args = parser.parse_args()
    data = centered_data(source_prefix(), args.r)
    s, _, _, rows, _, _, indices = data
    basis = integer_kernel(rows)
    payload = {'r': args.r, 'row_order': indices, 'basis': basis}
    payload['max_coordinate'] = max(abs(v) for row in basis for v in row)
    if args.r == 128:
        normal, prime = 192, 101
        ratio = 2 * pow(3, -1, prime) % prime
        hankel = nmod_mat(
            [
                [pow(ratio, s[i + j + 1], prime) for j in range(normal)]
                for i in range(normal)
            ],
            prime,
        )
        payload.update(
            normal_index=normal,
            normal_modulus=prime,
            normal_residue=int(hankel.det()),
            evaluation_indices=[0, 1],
        )
    args.outdir.mkdir(parents=True, exist_ok=True)
    target = args.outdir / 'centered_basis.json'
    target.write_text(json.dumps(payload, separators=(',', ':')) + '\n')
    print(
        f'Wrote candidate {target}; validate it with the evidence obligations before retention.'
    )


if __name__ == '__main__':
    main()
