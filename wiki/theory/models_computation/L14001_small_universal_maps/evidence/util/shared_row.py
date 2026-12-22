"""The 22-class table, its shared return at 11 and its halt progression."""

from __future__ import annotations

import csv
from collections.abc import Callable
from pathlib import Path

_Row = tuple[int, int, int, int, str, str, int | str, int | str]
_Check = Callable[[str, bool], bool]

ETA = 233
NSTAR = 145 * 22**10
PARAMETERS = ('L', 'P', 'Q', 'K', 'A0', 'B0', 'T')


def _offsets(ell: int) -> dict[str, int]:
    g = 2**ell * ETA**5
    return {
        'H': -4,
        'A': -2,
        'B': -3,
        'F': -1,
        'D': 4 - 33 * 2**18 * ETA**5,
        'C': 145 - 4 * 2**40 * 11**22 * g,
        'E': NSTAR - 3 * 2**18 * g,
        'U': NSTAR - 2 * 2**18 * g,
        '0': 0,
        'Nstar': NSTAR,
    }


def _table(
    ell: int, p: int, q: int, k: int, a0: int, b0: int, tau: int
) -> tuple[dict[int, _Row], dict[str, tuple[int, int]]]:
    # The two entries in each scale are its exponents of 2 and 11.
    scales = {
        'H': (0, -422),
        'A': (0, -a0),
        'B': (0, 0),
        'F': (0, 1),
        'D': (0, 1),
        'C': (ell - 35, 0),
        'E': (ell, 0),
        'U': (ell - p, 0),
    }
    j = 1000 * ell
    # Source, destination and increments of X, Y, marker.
    moves = {
        1: ('C', 'H', -225, 1200, j + 5),
        2: ('E', 'E', 1, -1, j),
        3: ('C', 'F', 0, 0, j),
        4: ('D', 'D', -2 * k, k, j),
        5: ('C', 'B', -111, 3 * b0, j + 3),
        6: ('U', 'D', 0, 0, j),
        7: ('H', 'E', 0, 0, j),
        8: ('B', 'U', 18 * q, 0, j + 5),
        9: ('A', 'E', 0, 0, j + 5),
        10: ('F', 'C', 0, 0, j),
        12: ('E', 'D', 0, 0, 0),
        13: ('C', 'C', 3, -16, j + 6),
        14: ('E', 'H', -225, 1200, j + 5),
        15: ('D', 'E', 0, 0, 0),
        16: ('U', 'U', tau, -1, j),
        17: ('C', 'A', -57, 3 * a0, j + 7),
        18: ('H', 'H', -75, 400, j + 5),
        19: ('B', 'B', -31, b0, j),
        20: ('A', 'A', -19, a0, j),
        21: ('F', 'F', -400, 16, j),
    }
    rows: dict[int, _Row] = {11: (ell + 18, 0, 5, 18, '0', 'Nstar', '', '')}
    for r, (s, t, dx, dy, c) in moves.items():
        m = {12: ell, 15: 1}.get(r, 100 * ell)
        i, h = scales[s]
        u, v = scales[t]
        rows[r] = (m + u - i + dx, m + v - h + dy, c, m, s, t, dx, dy)
    return rows, scales


def _expression(b: int | str, *values: int | str) -> str:
    # Each exponent is affine, so the origin and the seven unit vectors
    # determine it. Render the resulting expression in the CSV notation.
    if isinstance(b, str):
        return b
    terms = []
    for name, value in zip(PARAMETERS, values):
        n = int(value) - b
        if n:
            terms.append(
                ('+' if n > 0 else '-') + (str(abs(n)) if abs(n) > 1 else '') + name
            )
    if b:
        terms.append(f'{b:+}')
    return ''.join(terms).lstrip('+') or '0'


def _certificate(check: _Check) -> bool:
    origin, *axes = [_table(*(int(i == j) for i in range(7)))[0] for j in range(-1, 7)]
    expected = [
        ['r', 'a', 'b', 'c', 'm', 's', 't', 'dx', 'dy'],
        ['0', '', '', '', '', 'divide by 22', '', '', ''],
    ]
    bounded = True
    for r in range(1, 22):
        row = origin[r]
        columns = zip(row, *(axis[r] for axis in axes))
        expected.append([str(r), *(_expression(*col) for col in columns)])
        if r in (11, 12, 15):
            continue
        # Bound the exponents before padding by 10L in absolute value.
        # Each parameter other than L is below L/110, and 1200 < L.
        for i in (0, 1):
            const = row[i] - row[3]
            slopes = [axis[r][i] - axis[r][3] - const for axis in axes]
            bounded &= abs(const) <= 1200
            bounded &= 110 * (abs(slopes[0]) + 1) + sum(map(abs, slopes[1:])) < 1100
    check('22 unpadded exponent bounds on the 18 ordinary large rows', bounded)
    # After 100L-d divisions the net powers of 2 vanish. Up to the
    # common Y of the destination, the excess power of 11 determines
    # how many divisions follow row 11. Test these affine identities
    # in every parameter direction, including the constant term.
    ok = True
    for j in range(-1, 7):
        params = [int(i == j) for i in range(7)]
        ell, p, _, _, a0, _, _ = params
        rows, scales = _table(*params)
        for r, x, d, surplus, t, new, m in [
            (18, 25, 50, 400, 'C', 25, 28),
            (20, 1, 18, a0, 'U', p, 18),
            (19, 13, 18, 0, 'E', 0, 18),
        ]:
            _, _, _, _, s, _, dx, _ = rows[r]
            ok &= x + int(dx) == -d and scales[s][1] + d + surplus == m
            ok &= scales[t][0] + new + m == ell + 18
    check('22 exponents at all three returns through row 11', ok)
    path = Path(__file__).resolve().parents[1] / 'assets' / 'table22.csv'
    with path.open(newline='') as f:
        return check(
            '22 rows, all coefficient expressions and control changes',
            list(csv.reader(f)) == expected,
        )


def _samples(check: _Check) -> None:
    # Substitute local parameters preserving the marker and residue tests.
    # Replace the common marker increment 1000L by 200 on the large rows.
    ell = 225
    rows, scales = _table(ell, 5, 3, 5, 2, 3, 1)
    off = _offsets(ell)

    def encode(s: str, x: int, y: int, marker: int) -> int:
        i, h = scales[s]
        return 2 ** (i + x) * 11 ** (h + y) * ETA**marker + off[s]

    def step(z: int) -> int:
        r = z % 22
        if not r:
            return z // 22
        a, b, c, m, s, t, _, _ = rows[r]
        if c >= 1000 * ell:
            c += 200 - 1000 * ell
        return 2**a * 11**b * ETA**c * (z - off[s]) + 22**m * off[t]

    # One input for each ordinary transition and both ways into row 14.
    # Last column is the marker expected on arrival, modulo ten.
    samples = [
        (1, 505, 0, 100, 5),
        (2, 0, 5, 100, 0),
        (3, 500, 0, 100, 0),
        (4, 20, 0, 100, 0),
        (5, 506, 0, 102, 5),
        (6, 500, 0, 100, 0),
        (7, 0, 1200, 105, 5),
        (8, 0, 9, 105, 0),
        (9, 0, 6, 105, 0),
        (10, 0, 1600, 100, 0),
        (12, 500, 0, 100, 0),
        (13, 0, 32, 100, 6),
        (14, 505, 0, 100, 5),
        (14, 500, 0, 105, 0),
        (15, 0, 50, 100, 0),
        (16, 5, 5, 100, 0),
        (17, 504, 0, 108, 5),
        (18, 150, 1200, 105, 0),
        (19, 62, 9, 105, 5),
        (20, 38, 6, 105, 5),
        (21, 800, 0, 100, 0),
    ]
    ok = {r for r, *_ in samples} == set(rows) - {11}
    for r, x, y, marker, phase in samples:
        _, _, c, m, s, t, dx, dy = rows[r]
        z = encode(s, x, y, marker)
        new = marker + (c - 1000 * ell + 200 if c else 0)
        dest = encode(t, x + int(dx), y + int(dy), new)
        ok &= z > 0 and z % 22 == r and new % 10 == phase
        ok &= dest > 0 and dest % 22 != 0 and step(z) == 22**m * dest
    check('22 ordinary residue tests, markers and scalar moves', ok)
    check(
        '22 all nondivision rows increase their least input to a multiple of 22',
        all(step(r) > r and step(r) % 22 == 0 for r in rows),
    )

    # In all three cases the input quotient is four. A negative formal
    # exponent shortens the division run by d. Row 11 then gives 22^m
    # times the desired control. Both intermediate residues must be nonzero.
    for s, x, y, marker, d, m, t, u, v in [
        ('H', 25, 1600, 100, 50, 28, 'C', 25, 1600),
        ('A', 1, 8, 105, 18, 18, 'U', 5, 8),
        ('B', 13, 9, 105, 18, 18, 'E', 0, 12),
    ]:
        z = encode(s, x, y, marker)
        w, rem = divmod(step(z), 22 ** (100 * ell - d))
        target = encode(t, u, v, 310)
        check(
            f'22 subtraction past zero at {s} returns through 11 to {t}',
            rem == 0
            and w % 22 == 11
            and target > 0
            and target % 22 != 0
            and step(w) == 22**m * target,
        )

    # An ordinary D exit also uses row 15. Its E control still has Y>0,
    # so the next nondivision row is 2, unlike a halt on 235 modulo 242.
    ordinary = encode('D', 0, 50, 100)
    check(
        '22 ordinary halving misses the stop progression',
        ordinary % 22 == 15
        and ordinary % 242 != 235
        and step(step(ordinary)) % 22 == 2,
    )

    # Check the entire division tail of each halt cycle. Only the start
    # has residue 15, so none of these cycles can have a shorter period.
    for x in (127, 237, 347, 457):
        z = encode('C', x, 0, 2 * x)
        power = z - off['C']
        recovered = (power & -power).bit_length() - 1 - ell + 35
        current = z
        residues = []
        for _ in range(ell + 3):
            residues.append(current % 22)
            current = step(current)
        check(
            f'22 halt cycle at X={x} for L={ell}',
            recovered == x
            and z % 242 == 235
            and residues == [15, 0, 12] + [0] * ell
            and current == z,
        )


def check_shared_row(check: _Check) -> None:
    """Reconstruct the symbolic rows and run reduced scalar examples."""
    if not _certificate(check):
        return
    check(
        '22 failure remainders',
        all(pow(16, 45, p) == pow(3, 90, p) == 1 for p in (19, 31))
        and pow(31, 6, 19) == pow(19, 30, 31) == 1
        and 16**51 * 31**2 % 19 == 1
        and 16**51 * 19**5 % 31 == 18,
    )
    check(
        '22 stop exponents and residue 235 modulo 242',
        pow(19, 30, 110) == pow(3, 20, 110) == 1
        and 19**7 * 3 % 110 == 17
        and ETA % 11 == 2
        and pow(ETA, 10, 121) == pow(2, 110, 121) == 1
        and (2**97 * ETA**4 + 145) % 121 == 114
        and 235 % 121 == 114,
    )
    # The offset identities are affine in G. Two distinct values suffice.
    for ell in (225, 335):
        off = _offsets(ell)
        g = 2**ell * ETA**5
        check(
            f'22 shared row and inverse offsets at L={ell}',
            all(
                g * 22**d * off[s] + 11**18 * NSTAR == 11**18 * 22**extra * off[t]
                for s, d, extra, t in [
                    ('H', 50, 10, 'C'),
                    ('A', 18, 0, 'U'),
                    ('B', 18, 0, 'E'),
                ]
            )
            and 2**ell * (off['D'] - 4) == 11 * (off['E'] - NSTAR),
        )
    _samples(check)
