"""Exact native checks; no numerical optimizer or private input is used."""

from __future__ import annotations

from pathlib import Path

from util.energies import cd, exit_odd

HERE = Path(__file__).resolve().parents[1] / 'assets'
EV = HERE.parent


def check() -> dict[str, object]:
    """Replay every declared exact obligation for this component."""

    def raw(n: int) -> int:
        return n.bit_length() ** 2 * cd.model.valuation(n + 10)

    def rank(n: int) -> int:
        e, k = exit_odd(n)
        return raw(e) + k

    tested = 0
    smallest = None
    for k in range(3, 129):
        for u in range(1, 512, 2):
            n = (1 << k + 1) * u - 2
            if not n % 3:
                continue
            e, clock = exit_odd(n // 2)
            if e != 3**k * u - 1 or clock != k:
                raise ArithmeticError('literal creation')
            if cd.model.valuation(n + 10) != 3:
                raise ArithmeticError('source b10')
            H = n.bit_length()
            G = e.bit_length()
            if 3 * G > 5 * H:
                raise ArithmeticError('uniform height estimate')
            if cd.model.valuation(e + 10) == 1 and H >= 5:
                margin = raw(n) - raw(e) - k - 1
                if margin < 0 or rank(n) <= rank(n // 2):
                    raise ArithmeticError('creation-domain payment')
                tested += 1
                smallest = margin if smallest is None else min(smallest, margin)
    halvings = 0
    for n in range(8, 8193, 8):
        if n % 3:
            if raw(n) - raw(n // 2) != 2 * n.bit_length() - 1 or rank(n) <= rank(
                n // 2
            ):
                raise ArithmeticError('divisible-by-eight halving')
            halvings += 1
    if rank(14) != 48 or rank(7) != 53:
        raise ArithmeticError('native failure 14->7')
    if rank(20) != 25 or rank(10) != 32:
        raise ArithmeticError('native failure 20->10')
    controls = []
    for a, b, cycle in cd.model.CONTROL_CYCLES:
        ds = []
        for n, e in zip(cycle, cycle[1:] + cycle[:1]):
            if cd.model.step(n, a, b) != e:
                raise ArithmeticError('control edge')
            ds.append(rank(n) - rank(e))
        if sum(ds) != 0 or min(ds) >= 0:
            raise ArithmeticError('control obstruction')
        controls.append({'map': [a, b], 'start': cycle[0], 'drops': ds})
    out = {
        'creation_inputs': tested,
        'minimum_tested_creation_margin': smallest,
        'divisible_by_eight_halvings': halvings,
        'native_failures': [[14, 7, 48, 53], [20, 10, 25, 32]],
        'controls': controls,
    }
    cd.require(
        (tested, halvings) == (10773, 683), 'declared creation and halving domains'
    )
    return out
