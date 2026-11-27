"""Exact actual-source checks for noncontracting join transport.

Run from the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6012_noncontracting_join_transport/evidence/main.py

Both modes run the full check. Recompute nine join fixtures, all
candidate glides for the inverse maxima at 122 and 767, and 20000
steps of the multiplier-five source-7 control. All arithmetic is
integer/rational, using the standard library and tools. Typically
under one minute, no output files. The 4096-step glide guard aborts;
it never treats an unfinished source as absent. Infinite transport
and eventual stabilization are proved in the accompanying text.
"""

import json
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def trajectory(n, steps, q=3):
    x, power, p, carry = n, 1, 0, 0
    rows = []
    for t in range(steps + 1):
        require((1 << t) * x == power * n + carry, "full affine source guard")
        rows.append((x, p, F(power, 1 << t), carry))
        bit = x & 1
        if bit:
            carry = q * carry + (1 << t)
            p += 1
            power *= q
        x = (q * x + 1) // 2 if bit else x // 2
    return rows


def glide(n):
    x, power = n, 1
    for t in range(4097):
        if power < 1 << t:
            return t
        bit = x & 1
        if bit:
            power *= 3
        x = (3 * x + 1) // 2 if bit else x // 2
    raise RuntimeError(("unfinished coefficient glide", n))


def check_fixture(row):
    n, t, y, m = (row[key] for key in ("n", "t", "y", "M"))
    sn, sy = glide(n), glide(y)
    root = trajectory(n, max(sn, t + 30, sy - m + t))
    other = trajectory(y, max(sy, m + 30))
    x, _, a, _ = root[t]
    z, p, k, _ = other[m]
    require(x == z == row["x"], "literal join endpoint")
    require(p == row["P"] and k / a == F(row["gain"]), "exact join counts and gain")
    require((sn, sy) == (row["S_n"], row["S_y"]), "first coefficient contractions")
    nc = all(r[2] >= 1 for r in other[:m + 1])
    premise = t < sn and k > a and nc
    require(premise == row["premise"], "noncontracting transport hypothesis")
    require(((1 << m) > 2 * y) == row["deep"], "exact binary depth comparison")
    if premise:
        gamma = k / a
        require(y < F(x) / a, "strict physical source ceiling")
        sigma = next(u for u in range(t, len(root)) if root[u][2] < 1 / gamma)
        require(sy == m + sigma - t and sy >= m + sn - t, "exact stopping transport")
        require(F(3, 2) ** p > a, "necessary odd-count growth")
        for v in range(31):
            require(other[m + v][0] == root[t + v][0], "same actual future")
            require(other[m + v][2] == gamma * root[t + v][2], "clock transport")
            require(F(other[m + v][0]) / other[m + v][2]
                    == F(root[t + v][0]) / root[t + v][2] / gamma,
                    "completion transport")
    return row["name"]


def check_maxima():
    maxima = {122: (F(1), 122, 0, 0), 767: (F(1), 767, 0, 0)}
    # Every clock >=1 has source <= its endpoint. Every attainer's
    # entire head is noncontracting. Complete all those source glides.
    for y in range(1, 768):
        for m, (x, p, clock, _) in enumerate(trajectory(y, glide(y))[:-1]):
            if x in maxima and clock > maxima[x][0]:
                maxima[x] = (clock, y, m, p)
    require(maxima[122] == (F(3**36, 2**55), 27, 55, 36), "attainer at 122")
    require(maxima[767] == (F(3**15, 2**23), 447, 23, 15), "attainer at 767")
    return True


def check_controls():
    x, power, least = 7, 1, None
    seen = set()
    for t in range(20001):
        require(power >= 1 << t and x * (1 << t) < 8 * power,
                "finite multiplier-five noncontraction and height control")
        if t:
            # Only comparisons require large integers; avoid unnecessary
            # rational reductions at all 20000 endpoints.
            if least is None or power * least[1] < least[0] * (1 << t):
                least = (power, 1 << t)
        seen.add(x)
        bit = x & 1
        if bit:
            power *= 5
        x = (5 * x + 1) // 2 if bit else x // 2
    require(F(*least) == F(5, 4), "smallest nonempty clock in the finite control")
    for y in range(1, 7):
        x, own = y, set()
        while x not in own:
            require(x not in seen, "completed smaller source is disjoint from control segment")
            own.add(x)
            require(len(own) <= 4096, "control cycle completion guard")
            x = (5 * x + 1) // 2 if x & 1 else x // 2
    require([(3 * z - 1) // 2 if z & 1 else z // 2 for z in (5, 7, 10)]
            == [7, 10, 5], "expanding minus-cycle control")
    require(F(3**2, 2**3) > 1, "minus-cycle inverse clocks are unbounded on repetition")
    return True


def main():
    evidence_parser("Full exact noncontracting-join checks in both modes.").parse_args()
    checker = Checker()
    for row in json.loads((HERE / "assets/witnesses.json").read_text()):
        checker.check(check_fixture(row), True)
    checker.check("all-length inverse maxima at 122 and 767", check_maxima())
    checker.check("scoped plus-five and minus controls", check_controls())
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
