"""Refute a current-size repair whose positive lower bound is unconditional.

For 9/8, Xi_B=5*K_B^12*(|Delta^B K_0|+2^B)/8^B exceeds one
on every finite positive arc path. It nevertheless increases on the retained
literal source/image below. This tests payment, not a census.
"""

from __future__ import annotations

from fractions import Fraction as F

from util.newton import ceiling, differences, inverse_root
from util.normal_form import block, original, replay, require


def run():
    path = [
        (236860864, 0),
        (266468472, 0),
        (299777031, 0),
        (337249160, 1),
        (379405305, 1),
        (426830968, 0),
        (480184839, 0),
        (540207944, 1),
        (607733937, 1),
        (683700679, 0),
        (769163264, 1),
    ]
    for (K, e), (Kp, ep) in zip(path, path[1:]):
        require(8 * Kp - 9 * K == ep - e, 'compatible coupled bit')
    require(inverse_root(9, 8, *path[0]) == [path[0]], 'actual inverse root')
    originals = [original('nine', *v) for v in path]
    for j in range(len(path) - 1):
        require(
            replay(originals[j], block('nine', path[j][1])) == originals[j + 1],
            'literal halt and parity guards',
        )
    A = differences([v[0] for v in path])
    require(A[9:11] == [0, 2], 'retained high-order carry values')
    require(2 * 9**12 > 8**13, 'growth factor exceeds one')
    require(5 * 8**12 > 9**12, 'unconditional floor constant')
    vals = [
        5 * F(K**12 * (abs(a) + 2**j), 8**j)
        for j, ((K, e), a) in enumerate(zip(path, A))
    ]
    require(vals[10] > vals[9] > 1, 'positive current-size repair increases')
    require(ceiling(vals[10]) > ceiling(vals[9]), 'integer payment failure')
    return {
        'K_e_path': path,
        'original_path': originals,
        'carries': A,
        'failed_depth': 9,
        'failed_original_edge': originals[9:11],
        'exact_ratio': str(vals[10] / vals[9]),
        'source_rank': ceiling(vals[9]),
        'target_rank': ceiling(vals[10]),
        'scope': 'Counterexample to this paid reserve, not to termination.',
    }
