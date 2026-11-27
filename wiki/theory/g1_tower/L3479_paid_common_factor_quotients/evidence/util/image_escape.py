"""Reconstruct projection, saturation and source-warranted image escape.

All tests use the original complete prefix and exact integer/rational
certificates. Decimal logarithms in reports are descriptive only.
"""

from __future__ import annotations

import json

from .bank_gcd import run as bank_gcd
from .coarea_capture import run as coarea_capture
from .integral_phases import run as integral_phase
from .prefix_saturation import saturated
from .projected_layers import layer, lib
from .projective_transfer import run as projective
from .saturated_layers import run as saturated_layer
from .saturated_phases import run as saturated_phase
from .saturation_witness import witness
from .support_comparison import test as support


def emit(kind: str, result: dict) -> None:
    """Print a reproducible summary, never an input to another check."""
    print(json.dumps({'kind': kind, 'result': result}), flush=True)


def run(quick: bool = False) -> int:
    """Check the stated finite domain; quick omits all order-ten results."""
    lib.ck(coarea_capture() == 0, 'coarea and capture evidence completed')
    lib.ck(bank_gcd() == 0, 'bank gcd evidence completed')
    emit('strict_prefix_containment', witness())
    for n, s, tape in [(4, 0, 'zero'), (4, 1, 'prefix'), (4, 1, 'alternating')]:
        emit('prefix_saturation', saturated(n, s, tape))
    for n in [4] if quick else [4, 6, 8, 10]:
        for tape in ('zero', 'central'):
            for t in range(n // 5, n // 2 + 1):
                emit('termwise_layer', layer(n, t, tape))
    if not quick:
        emit('prefix_saturation', saturated(6, 1, 'central'))
        for tape in ('zero', 'central'):
            for count in (13, 14):
                emit('supported_comparison', support(10, 2, tape, count))
            emit('termwise_phase', integral_phase(tape))
            emit('projective_escape', projective(tape))
            emit('saturated_phase', saturated_phase(tape))
            for t in (2, 3, 4, 5):
                emit('saturated_layer', saturated_layer(10, 2, t, tape))
    return lib.CHECKER.finish()
