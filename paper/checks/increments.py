"""Check the finite inequalities for random increments.

Run python3 -I -B checks/increments.py from the paper directory.
All calculations use integers and the standard library. Allow a few
seconds and 20 MB. The proof explains why the intervals suffice for
separation and why the residue bounds imply a return-time estimate.
"""

from __future__ import annotations

_MODULUS = 1024
_Move = tuple[int, int, tuple[int, ...]]


def _moves(r: int, domain: set[int]) -> list[_Move]:
    """Keep a choice only if every lift returns to the domain."""
    choices = []
    for a in (1, 3):
        t = 3 * r + a
        q = t & -t
        if q > 16:
            continue
        targets = tuple((t // q + 3 * i * (_MODULUS // q)) % _MODULUS for i in range(q))
        if all(s in domain for s in targets):
            choices.append((a, q, targets))
    return choices


def _separation() -> None:
    """Check the potential and the intervals of common offsets."""
    domain = set(range(1, _MODULUS, 2)) - {1021, 1023}
    while True:
        moves = {r: _moves(r, domain) for r in domain}
        lost = {r for r in domain if not moves[r]}
        if not lost:
            break
        domain.difference_update(lost)
    assert 1 in domain
    assert len(domain) == 505
    assert set(range(1, _MODULUS, 2)) - domain == {149, 225, 339, 453, 681, 1021, 1023}

    v = dict.fromkeys(domain, 0)
    for i in range(28):
        next_v = {
            r: min(
                (a + q * max(v[s] for s in successors) + 2) // 3
                for a, q, successors in choices
            )
            for r, choices in moves.items()
        }
        if i == 27:
            assert v == next_v
        v = next_v
    assert min(v.values()) == 3
    assert max(v.values()) == 27

    # At depth i the interval endpoints are scaled by 3**i.
    intervals = dict.fromkeys(domain, (0, 32))
    for i in range(21):
        if i == 20:
            assert len(intervals) == 1
        following = {}
        for r, choices in moves.items():
            lower, upper = [], []
            for a, q, successors in choices:
                bounds = [intervals[s] for s in successors if s in intervals]
                if not bounds:
                    break
                lower.append(a * 3**i + q * min(low for low, _ in bounds))
                upper.append(a * 3**i + q * max(h for _, h in bounds))
            else:
                if max(lower) <= min(upper):
                    following[r] = max(lower), min(upper)
        intervals = following
    assert not intervals
    print('505 classes, potential range 3 to 27, no common offset at depth 21.')


def _return_bound(
    b: int, scale: int, increments: tuple[int, ...], v: tuple[int, ...]
) -> None:
    """Minimize the corrected division count over every possible successor."""
    modulus = 2**b
    odds = range(1, modulus, 2)
    assert len(v) == len(odds)
    totals = []
    for r in odds:
        total = 0
        for a in increments:
            t = 3 * r + a
            q = min(t & -t, modulus)
            w = q.bit_length() - 1
            least = min(v[u // 2] for u in odds if (q * u - t) % modulus == 0)
            total += scale * w + least - v[r // 2]
        totals.append(total)
    divisor = scale * len(increments)
    assert 5 * min(totals) == 8 * divisor
    print(
        f'Increments {increments}, minimum {min(totals)}/{divisor} on {len(odds)} classes.'
    )


def _main() -> None:
    """Check separation and both return estimates with assertions enabled."""
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    _separation()
    _return_bound(5, 10, (1, 3), (1, 3, 9, 4, 6, 0, 9, 11, 3, 5, 14, 6, 1, 3, 8, 19))
    _return_bound(4, 5, (1, 3, 5), (3, 0, 5, 1, 4, 0, 3, 3))


if __name__ == '__main__':
    _main()
