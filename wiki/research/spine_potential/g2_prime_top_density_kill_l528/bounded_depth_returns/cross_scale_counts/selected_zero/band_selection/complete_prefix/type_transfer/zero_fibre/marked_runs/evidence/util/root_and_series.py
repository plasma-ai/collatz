"Exact first tests for the fixed-root boundary and two-place criterion."

import os


def need(ok, message):
    if not ok:
        raise AssertionError(message)


from fractions import Fraction as Q
import json
from pathlib import Path

HERE = Path(os.environ["P5_MARKED_RUN_OUTPUT"])


def ceilq(x):
    return -(-x.numerator // x.denominator)


def floor_series():
    """A scoped countermodel: floor(3u/2), not the P5 grammar."""
    u, partial = (2, Q(0))
    digits, checks = ([], [])
    for n in range(80):
        digit = u % 2
        digits.append(digit)
        partial += digit * Q(2**n, 3 ** (n + 1))
        u = (3 * u - digit) // 2
        need(2 == partial + Q(2, 3) ** (n + 1) * u, "2 == partial + Q(2, 3) ** (n + 1) * u")
        modulus = 2 ** (n + 1)
        residue = partial.numerator * pow(partial.denominator, -1, modulus) % modulus
        need(residue == 2 % modulus, "residue == 2 % modulus")
        need(0 <= partial < 1, "0 <= partial < 1")
        if n in (7, 15, 31, 79):
            checks.append(
                dict(length=n + 1, partial=str(partial), tail_integer=u, dyadic_residue=residue)
            )
    return dict(
        digits=digits,
        checks=checks,
        real_value_interval=["0", "1"],
        dyadic_value=2,
        scope="Both digits are available; this does not obey P5's sparse grammar.",
    )


def source_boundary():
    rows = []
    for r in range(1, 13):
        A = Q(4, 3) ** r
        active = []
        for current in (2, 3):
            stack = [(current, 0, 0, ())]
            while stack:
                y, h, o, w = stack.pop()
                if o > r or h - o > r:
                    continue
                if h == 2 * r:
                    need(o == r, "o == r")
                    active.append((A * current - y, current, y, w))
                    continue
                stack.append((2 * y - 1, h + 1, o, w + (0,)))
                if y % 3 == 0 and 2 * y // 3 >= 2:
                    stack.append((2 * y // 3, h + 1, o + 1, w + (1,)))
        low, high = (min((t[0] for t in active)), max((t[0] for t in active)))
        core = (ceilq(2 * A - low), ceilq(4 * A - high) - 1)
        need(
            any((p == y == 2 for _, p, y, _ in active)),
            "any((p == y == 2 for _, p, y, _ in active))",
        )
        rows.append(
            dict(
                r=r,
                A=str(A),
                active_histories=len(active),
                carry_min=str(low),
                carry_max=str(high),
                core=list(core),
                root_in_core=core[0] <= 2 <= core[1],
                min_witness=dict(
                    current=min(active)[1], oldest=min(active)[2], word=min(active)[3]
                ),
            )
        )
    need(rows[1]["root_in_core"] is False, "rows[1]['root_in_core'] is False")
    counts = []
    for h in (2, 10, 100):
        values = {1 if t % 2 == 0 else 2 for t in range(h + 1)}
        pd_values = values & {1}
        need(pd_values == {1}, "pd_values == {1}")
        counts.append(
            dict(
                H=h, distinct_selected_count=len(pd_values), count_with_time_multiplicity=h // 2 + 1
            )
        )
    return dict(active_core=rows, rooted_count=counts)


def controls():
    cycles = []
    for q, c, cycle in (
        (3, -1, (5, 7, 10)),
        (5, 1, (1, 3, 8, 4, 2)),
        (5, 1, (13, 33, 83, 208, 104, 52, 26)),
    ):
        for x, y in zip(cycle, cycle[1:] + cycle[:1]):
            need(
                (x // 2 if x % 2 == 0 else (q * x + c) // 2) == y,
                "(x // 2 if x % 2 == 0 else (q * x + c) // 2) == y",
            )
        cycles.append(dict(q=q, c=c, cycle=cycle))
    blocks = []
    for q, c, z, d in ((3, 1, 60, 2), (3, -1, 4, 2), (5, 1, 28, 2), (5, 1, 280, 3)):
        end = Q(q**d * z + c * 2**d, 2 ** (d + 1))
        need(end.denominator == 1, "end.denominator == 1")
        need(Q(2**d * (2 * end - c), q**d) == z, "Q(2 ** d * (2 * end - c), q ** d) == z")
        blocks.append(dict(q=q, c=c, z=z, d=d, end=int(end)))
    return dict(cycles=cycles, blocks=blocks)


def main():
    data = dict(floor_series=floor_series(), root_boundary=source_boundary(), controls=controls())
    (HERE / "root_and_series.json").write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
