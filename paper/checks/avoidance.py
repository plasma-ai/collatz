"""Check the inverse walks avoiding 4 modulo 13.

Run python3 -I -B checks/avoidance.py from the paper directory.
With integer arithmetic, construct a set of classes modulo 13 * 3**12.
Check membership of 5, both counts and the move condition independently
of the deletion rule. This tests no infinite sequence. Allow a few seconds
and 50 MB with standard Python.
"""

from __future__ import annotations

from array import array

# retain the residue modulo thirteen and twelve ternary digits
_MODULUS = 13 * 3**12
# use one bit for each available move
_DOUBLE, _ODD = 1, 2


def _survivors(modulus: int) -> bytearray:
    """Remove a move as soon as one of its possible destinations is lost."""
    half = (modulus + 1) // 2
    # permit the odd move only at 2 modulo 3
    moves = bytearray((_DOUBLE, _DOUBLE, _DOUBLE | _ODD)) * (modulus // 3)
    lost = array('I')
    for y in range(modulus):
        if y % 3 == 0 or y % 13 in (0, 4):
            moves[y] = 0
            lost.append(y)

    while lost:
        y = lost.pop()
        # remove the doubling from x with 2x = y modulo the odd modulus
        x = half * y % modulus
        if moves[x] & _DOUBLE:
            moves[x] -= _DOUBLE
            if not moves[x]:
                lost.append(x)

        # remove the odd move from x with 2x = 3y + 1
        x = half * (3 * y + 1) % modulus
        if moves[x] & _ODD:
            moves[x] -= _ODD
            if not moves[x]:
                lost.append(x)
    return moves


def _main() -> None:
    """Check the move condition on every surviving residue."""
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    modulus = _MODULUS
    good = _survivors(modulus)
    assert good[5]

    # count the classes on which every integer must use an odd step
    size = forced = 0
    for x, moves in enumerate(good):
        if not moves:
            continue
        size += 1
        assert x % 3 and x % 13 not in (0, 4)
        if good[2 * x % modulus]:
            continue
        forced += 1
        # test all lifts modulo three times the modulus
        for j in range(3):
            y, remainder = divmod(2 * (x + j * modulus) - 1, 3)
            assert not remainder and good[y % modulus]
    assert size == 2_340_691 and 3 * size > modulus
    assert forced == 345_572
    print(f'{size} classes modulo {modulus}, {forced} requiring an odd move.')


if __name__ == '__main__':
    _main()
