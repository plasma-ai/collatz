"""Compare actual integer images and their matching-index cyclic controls."""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

import main as pc
from flint import fmpz_mat


def image(
    pairs: list[tuple[int, int]], e: int, *, control: bool = False
) -> tuple[int, int]:
    """Certify the raw character minimum with an actual integer combination."""
    character_minimum = importlib.import_module('util.released').character_minimum
    matrix = fmpz_mat([[a, 243 * b] for a, b in pairs])
    h, tr = matrix.hnf(transform=True)
    keep = [i for i in range(len(pairs)) if h[i, 0] or h[i, 1]]
    pc.check('comparison image rank', len(keep) == 2)
    pc.check('comparison HNF witness', tr * matrix == h and abs(int(tr.det())) == 1)
    result = character_minimum(
        [[int(h[i, j]) for j in range(2)] for i in keep], pc.check
    )
    witness = [
        sum(result['coefficients'][i] * int(tr[keep[i], j]) for i in range(2))
        for j in range(len(pairs))
    ]
    pc.check(
        'comparison primitive-row combination',
        [sum(witness[i] * pairs[i][j] for i in range(len(pairs))) for j in range(2)]
        == [result['value'][0], result['value'][1] // 243],
    )
    determinant = result['determinant'] // 243
    if control:
        odd = determinant // 2**e
        pc.check('comparison odd control factor', odd % 2 == 1)
        cyclic = character_minimum([[2**e, 0], [-243 * odd, 243 * odd]], pc.check)
        pc.check(
            'cyclic control complete index',
            cyclic['determinant'] == result['determinant'],
        )
        pc.check('cyclic control blocks the generic bound', cyclic['norm'] == 2**e)
    return e - result['norm'].bit_length(), determinant.bit_length()


def main() -> None:
    """Run the finite comparison using L3440's retained exact minimizer."""
    root = Path(__file__).resolve().parents[5]
    shared = (
        root
        / 'wiki/research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/evidence'
    )
    sys.path.insert(0, str(shared))
    for n in (3, 4, 6, 8, 12):
        m = 2 * n
        bs = [pc.basis(n, m, t) for t in range(3)]
        p0 = pc.primitive(pc.evaluate(*pc.combine(bs[0], bs[2]), m))
        p1 = pc.primitive(pc.evaluate(*pc.combine(bs[1], bs[2]), m))
        v = pc.primitive(pc.scalar_pair(n, m))
        e = 112 * n * n - 4 * n - 9
        two = image([p0, p1], e)
        adjacent = image([v, p1], e)
        all_three = image([p0, p1, v], e, control=True)
        print(f'N={n}: pencil={two}, adjacent={adjacent}, all_three={all_three}')
    print(f'Actual-image comparison and cyclic-control checks passed: {pc.CHECKS}')


if __name__ == '__main__':
    main()
