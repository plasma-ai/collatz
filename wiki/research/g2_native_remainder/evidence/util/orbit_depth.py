"""Finite, exact controls for the clock-cone and discounted-depth arguments."""

from .native import v2
from .obligations import require


def to_cycle(start, sign=1, multiplier=3, cap=100000):
    orbit, position = ([], {})
    z = start
    while z not in position:
        if len(orbit) >= cap:
            return None
        position[z] = len(orbit)
        orbit.append(z)
        if z % 2 == 0:
            z = multiplier * z // 2
        else:
            z = (z + sign) // 2
        if z <= 0:
            raise ValueError('Zero/negative shifted control leaves depth domain')
    return (orbit, position[z])


def discounted_depths(orbit, cycle_start):
    ds = [v2(z) for z in orbit]
    period = len(orbit) - cycle_start
    result = [0] * len(orbit)
    for j in range(cycle_start, len(orbit)):
        result[j] = max(
            (
                3 * ds[cycle_start + (j - cycle_start + t) % period] - 2 * t
                for t in range(period)
            )
        )
    for j in range(cycle_start - 1, -1, -1):
        result[j] = max(3 * ds[j], result[j + 1] - 2)
    for j, D in enumerate(result):
        nxt = j + 1 if j + 1 < len(orbit) else cycle_start
        require(
            D == max(3 * ds[j], result[nxt] - 2), 'D == max(3 * ds[j], result[nxt] - 2)'
        )
        require(result[nxt] >= D - 3, 'result[nxt] >= D - 3')
        if D > 3 * ds[j]:
            require(result[nxt] == D + 2, 'result[nxt] == D + 2')
    return (ds, result)


def odd_clock(orbit, cycle_start, returns=30):
    t, q, out = (0, 0, [0])
    while len(out) <= returns:
        j = (
            t
            if t < len(orbit)
            else cycle_start + (t - cycle_start) % (len(orbit) - cycle_start)
        )
        q += int(orbit[j] % 2 == 0)
        t += 1
        if q and q % 5 == 0 and (q == 5 * len(out)):
            out.append(t)
    return out
