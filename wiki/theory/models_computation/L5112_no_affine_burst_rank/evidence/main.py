"""Replay the seven-burst affine-rank obstruction and its cycle controls.

From the repository root:
uv run --no-sync python wiki/theory/models_computation/L5112_no_affine_burst_rank/evidence/main.py

All inputs are embedded positive integers. Check each shortcut step, odd-run
length, even exit, subsequent halving count, and the two endpoint addresses.
The standard library and tools.Checker suffice; expected runtime is a few
seconds or less. The lower-bound contradiction is the accompanying proof,
not a numerical extrapolation. No solver, network, or cached output is used.
"""

from tools import Checker, evidence_parser


ROWS = ((41, 1, 62, 1, 31), (31, 5, 242, 1, 121),
        (121, 1, 182, 1, 91), (91, 2, 206, 1, 103),
        (103, 3, 350, 1, 175), (175, 4, 890, 1, 445),
        (445, 1, 668, 2, 167))


def burst(n, a=3, c=1):
    odd, even = 0, 0
    if n <= 0 or n % 2 == 0:
        raise ValueError('positive odd integer required')
    while n % 2:
        n = (a * n + c) // 2
        odd += 1
        if n <= 0 or odd > 1000:
            raise RuntimeError('invalid or unfinished odd run')
    exit_value = n
    while n % 2 == 0:
        n //= 2
        even += 1
        if even > 1000:
            raise RuntimeError('unfinished halving run')
    return odd, exit_value, even, n


def coordinates(n):
    x = n + 1
    k = (x & -x).bit_length() - 1
    u = v = x >> k
    s = 0
    while v % 3 == 0:
        v //= 3
        s += 1
    return (k, u), (k + s, v)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    for n, odd, exit_value, even, following in ROWS:
        check.check(f'complete displayed burst {n}',
                    burst(n) == (odd, exit_value, even, following))
        k, u = coordinates(n)[0]
        check.check(f'closed-form even exit {n}', odd == k and exit_value == 3**k * u - 1)
    check.check('seven bursts form one actual path',
                all(ROWS[i][-1] == ROWS[i + 1][0] for i in range(len(ROWS) - 1)))
    check.check('initial address in both systems', coordinates(41) == ((1, 21), (2, 7)))
    check.check('final address in both systems', coordinates(167) == ((3, 21), (4, 7)))
    controls = ((3, -1, (5, 5)), (3, -1, (17, 41, 17)),
                (5, 1, (13, 13)), (5, 1, (17, 27, 17)))
    for a, c, cycle in controls:
        for n, following in zip(cycle, cycle[1:]):
            check.check(f'control cycle edge {a},{c},{n}', burst(n, a, c)[-1] == following)
    print('Seven-burst path: fixed units 21 and 7, run-length increase two, unit charge seven.')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
