"""Exact native checks; no numerical optimizer or private input is used."""

from __future__ import annotations

import json
from pathlib import Path

from util.energies import cd, exit_odd

HERE = Path(__file__).resolve().parents[1] / 'assets'
EV = HERE.parent


def check() -> dict[str, object]:
    """Replay every declared exact obligation for this component."""
    data = json.loads((HERE / 'adjacent_profile_fit.json').read_text())
    coeff = {tuple(key): value for key, value in data['coefficients']}
    if len(coeff) != len(data['coefficients']) or any(
        type(v) is not int or v <= 0 for v in coeff.values()
    ):
        raise ArithmeticError('distinct positive integer coefficients')

    def reserve(n: int) -> int:
        if n == 1:
            return 0
        H = n.bit_length()
        f = cd.model.observations(n)[0]
        P = [a - b for a, b in cd.table(n, 1)]
        return coeff.get(('f', *f), 0) + sum(
            coeff.get(('pair', H, h, P[h], P[h + 1]), 0) for h in range(2, H)
        )

    def rank(n: int) -> int:
        e, k = exit_odd(n)
        return reserve(e) + k

    margins, native_count = ([], 0)
    for n in data['even_sources']:
        if n < 2 or n % 2 or (not n % 3):
            raise ArithmeticError('literal even unit source')
        e, k = exit_odd(n // 2)
        margins.append(reserve(n) - reserve(e) - k - 1)
        x = n
        for _ in range(k + 1):
            if x <= 1 or not x % 3 or rank(x) <= rank(cd.model.step(x)):
                raise ArithmeticError('native strict payment')
            x = cd.model.step(x)
            native_count += 1
        if x != e:
            raise ArithmeticError('native exit')
    if min(margins) != data['minimum_exact_margin'] or min(margins) < 0:
        raise ArithmeticError('exact margin')
    packet = json.loads((EV / 'assets/finite_sources.json').read_text())['packet']
    for n in [*packet, 514, 560, 517, 523]:
        if rank(n) <= rank(cd.model.step(n)):
            raise ArithmeticError('packet or initial witness')
    failure = data['global_failure']
    n, e = (failure['source'], failure['target'])
    if cd.model.step(n) != e or rank(n) != 0 or rank(e) != 0:
        raise ArithmeticError('global failure')
    controls = []
    for a, b, cycle in cd.model.CONTROL_CYCLES:
        ds = []
        for n, e in zip(cycle, cycle[1:] + cycle[:1]):
            if n <= 1 or cd.model.step(n, a, b) != e:
                raise ArithmeticError('control cycle')
            ds.append(rank(n) - rank(e))
        if sum(ds) != 0 or min(ds) > 0:
            raise ArithmeticError('control obstruction')
        controls.append({'multiplier': a, 'offset': b, 'start': cycle[0], 'drops': ds})
    out = {
        'exact_even_edges': len(margins),
        'native_steps_replayed': native_count,
        'minimum_even_margin': min(margins),
        'packet_edges': len(packet),
        'initial_four_paid': True,
        'sink_edge_paid': rank(2) > rank(1),
        'global_failure': failure,
        'controls': controls,
    }
    cd.require(
        (len(margins), native_count, len(packet)) == (2792, 6482, 191),
        'complete adjacent prototype domain',
    )
    cd.require(rank(2) > rank(1), 'halt edge is included')
    cd.require(
        len(coeff) == 2231 and len(set(data['even_sources'])) == 2792,
        'distinct coefficient and source coverage',
    )
    return out
