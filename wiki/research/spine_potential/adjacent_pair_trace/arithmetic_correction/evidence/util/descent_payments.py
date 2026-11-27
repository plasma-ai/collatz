"""Finite exact checks for descent_stopped_payments.md.

Called by the owning evidence/main.py; no input files or output products.
"""

from fractions import Fraction as F


def step(x, mult=3, offset=1):
    return (mult * x + offset) // 2 if x % 2 else x // 2


def a(x):
    return ((x + 1) & -(x + 1)).bit_length() - 1


def q2(x, y, d):
    r = a(x) - a(y)
    return 2 * d * d + 2 * d * r + r * r


def run_end(x):
    return 3**a(x) * ((x + 1) // 2**a(x))


def window(n, stopped=False, extra=0):
    x, y, d = n, n + 1, 0
    rows = []
    for t in range(20000):
        killed = stopped and y < n + 1
        rows.append((x, y, d, 0 if killed else q2(x, y, d),
                     2 * max(x, y).bit_length() + extra * abs(d)))
        if killed or x == y or (x <= 2 and y <= 2):
            break
        d += x % 2 - y % 2
        x, y = step(x), step(y)
    else:
        raise ValueError("finite window witness exceeded trace limit")
    scores = [row[3] - 2 * t for t, row in enumerate(rows)]
    maxima = [max(scores[t:min(len(rows), t + row[4] + 1)])
              for t, row in enumerate(rows)]
    return rows, maxima


def orbit(x):
    out = []
    odds = 0
    terminal_at = None
    for t in range(20000):
        out.append((x, odds))
        if x <= 2 and terminal_at is None:
            terminal_at = t
        if terminal_at is not None and t >= terminal_at + 2:
            return out
        odds += x % 2
        x = step(x)
    raise ValueError("finite orbit witness exceeded trace limit")


def stopped_annulus(n):
    sums = []
    for lower in range(n, 2 * n):
        x, y, d = lower, lower + 1, 0
        for t in range(20000):
            if t and y < lower + 1:
                break
            if t == len(sums):
                sums.append(0)
            sums[t] += q2(x, y, d)
            d += x % 2 - y % 2
            x, y = step(x), step(y)
        else:
            raise ValueError("finite annulus failed to finish")
    return [F(value, 2 * n) for value in sums] + [F(0)]


def run(check):
    for n, t, stopped, extra, before, after in (
        (156977263, 506, False, 0, F(3351), F(7301, 2)),
        (844995354, 178, False, 0, F(2723, 2), F(2137)),
        (364357862, 6, True, 2, F(258), F(873)),
    ):
        rows, maxima = window(n, stopped, extra)
        check.check(f"window witness {n}",
                    F(maxima[t], 2) + t == before
                    and F(maxima[t + 1], 2) + t + 1 == after)
        if stopped:
            check.check("stopped witness first descent", len(rows) - 1 == 164)

    for n, end in ((156977262, 51), (156977263, 1)):
        rows, _ = window(n, True, 2)
        check.check(f"fixed gate censored {n}", len(rows) - 1 == end)
    gate_rows = []
    for m in range(2, 234):
        rows, _ = window(m - 1, True, 2)
        gate_rows.extend((m, t, x, d) for t, (x, y, d, _, _) in enumerate(rows) if y == 233)
    check.check("surviving upper gate finite census",
                len(gate_rows) == 8 and max(abs(row[3]) for row in gate_rows) == 6)
    check.check("terminal lower gate rows", [row for row in gate_rows if row[2] <= 2] ==
                [(27, 16, 1, -6), (31, 13, 1, -5), (47, 12, 1, -5), (71, 11, 1, -5)])

    for k in (6, 8, 16, 32, 64, 128, 256, 512):
        n = 2**k - 6
        x, y, d = n, n + 1, 0
        rows = []
        for _ in range(5):
            rows.append((x, y, d))
            d += x % 2 - y % 2
            x, y = step(x), step(y)
        check.check(f"active reset exact states {k}",
                    all(row[1] >= n + 1 for row in rows)
                    and rows[3] == (3 * 2**(k - 3) - 2, 9 * 2**(k - 3) - 5, -1)
                    and rows[4] == (3 * 2**(k - 4) - 1, 27 * 2**(k - 4) - 7, -2))
        check.check(f"active reset energy and height {k}",
                    q2(*rows[3]) == 10
                    and q2(*rows[4]) - q2(*rows[3]) == k * k - 14 * k + 43
                    and run_end(rows[4][0]) > run_end(rows[3][0])
                    and run_end(rows[4][1]) == run_end(rows[3][1]))
        _, maxima = window(n, True, 2)
        check.check(f"active reset anticipated in finite window {k}",
                    all(v <= u for u, v in zip(maxima, maxima[1:])))
    for j in (1, 2, 4, 8, 16, 32, 64):
        n = 2**(j + 1) - 2
        x, y, d = n, n + 1, 0
        good = q2(x, y, d) == (j + 1)**2
        for _ in range(j + 1):
            d += x % 2 - y % 2
            x, y = step(x), step(y)
            good = good and q2(x, y, d) == 2 and y >= n + 1
        check.check(f"common odd first test {j}", good)

    for u in (0, 1, 2, 7, 31):
        ends = []
        for base in (311291, 311295):
            m = base + 2**56 * u
            x, odds, good = m, 0, True
            for t in range(57):
                good = good and x >= m and 3**odds >= 2**t
                if t == 56:
                    break
                odds += x % 2
                x = step(x)
            check.check(f"surviving collision trajectory {base} {u}",
                        good and odds == 36 and x == 648425 + 3**36 * u)
            ends.append(m)
        check.check(f"collision lies in one annulus {u}", ends[0].bit_length() == ends[1].bit_length())

    images = list(range(33))
    odds = [0] * 33
    active = [True] * 33
    unmerged = [True] * 33
    means = []
    for t in range(31):
        seen = set()
        for m in range(1, 33):
            if images[m] < m:
                active[m] = unmerged[m] = False
            if images[m] in seen:
                unmerged[m] = False
            seen.add(images[m])
        if t in (29, 30):
            totals = [sum(q2(images[n], images[n + 1], odds[n] - odds[n + 1])
                          for n in range(16, 32) if flags[n + 1])
                      for flags in (active, unmerged)]
            check.check(f"coalescence does not repair mean jump {t}", totals[0] == totals[1])
            means.append(F(totals[0], 32))
        for m in range(1, 33):
            odds[m] += images[m] % 2
            images[m] = step(images[m])
    check.check("exact one-step annular failure", means == [F(241, 32), F(363, 32)]
                and means[1] - means[0] == F(61, 16))

    peak_slope = F(0)
    peak_location = None
    for k in range(1, 17):
        n = 2**k
        energy = stopped_annulus(n)
        initial = F(3) - F(2, n)
        check.check(f"finite all-time ZA test {n}", energy[0] == initial
                    and all(value <= initial + t for t, value in enumerate(energy)))
        if n == 2:
            check.check("stopped calibration", energy == [F(2), F(1, 2), F(1, 2), F(1, 4), F(0)])
        for t, value in enumerate(energy[1:], 1):
            slope = (value - initial) / t
            if slope > peak_slope:
                peak_slope, peak_location = slope, (n, t)
    check.check("finite maximum initial slope", peak_slope == F(185, 528) and peak_location == (16, 33))

    control_cycles = ((3, -1, [1]), (3, -1, [5, 7, 10]),
                      (5, 1, [1, 3, 8, 4, 2]), (5, 1, [13, 33, 83, 208, 104, 52, 26]))
    for mult, offset, cycle in control_cycles:
        check.check(f"exact cyclic control {mult} {offset} {cycle[0]}",
                    all(step(x, mult, offset) == cycle[(j + 1) % len(cycle)]
                        for j, x in enumerate(cycle)))
    for mult, offset, n, length in ((3, -1, 4, 300), (5, 1, 12, 700)):
        x, y, d, good = n, n + 1, 0, True
        for _ in range(length):
            good = good and y >= n + 1
            d += x % 2 - y % 2
            x, y = step(x, mult, offset), step(y, mult, offset)
        check.check(f"control upper endpoint survives {mult}", good and y >= n + 1 and d != 0)

    special = orbit(63728127)
    us = [max(odds - ((t + 1) // 2 if phase == 1 else t // 2)
              for t, (_, odds) in enumerate(special)) for phase in (1, 2)]
    check.check("logarithmic coefficient 7/2 fails",
                us == [65, 65] and 63728127 < 2**26 and F(7, 2) * 26 * F(7, 10) < 65)
    for n in (2, 26, 27, 233, 156977263, 364357862, 10**9):
        values = []
        for original in (n, n + 1):
            rows = orbit(original)
            u = max(odds - t // 2 for t, (_, odds) in enumerate(rows))
            values.append(u)
        bound = max(values) + F((n + 1).bit_length(), 2)
        x, y, ax, ay, good = n, n + 1, 0, 0, True
        for t in range(20000):
            good = good and F(q2(x, y, ax - ay), 2) <= 2 * bound**2
            for original, now, count, u in ((n, x, ax, values[0]), (n + 1, y, ay, values[1])):
                good = good and F(2 * count - t + a(now), 2) <= u
                good = good and run_end(now) <= 1 + original * 4**u
            if x <= 2 and y <= 2:
                break
            ax, ay = ax + x % 2, ay + y % 2
            x, y = step(x), step(y)
        else:
            raise ValueError("budget fixture did not terminate")
        check.check(f"conditional surplus budget finite fixture {n}", good)
    print("Exact stopped-window, collision, surplus and finite annular checks completed.")
    print("L1408, Usharp, ZA and LOG-U remain open.")
