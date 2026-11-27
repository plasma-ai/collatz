"""First tests of depth deletion under finite original-minimum constraints.

All witnesses are ordinary positive integers. No witness is claimed divergent
or globally minimal in the divergent H2 set.
"""

from fractions import Fraction as F
import json
from pathlib import Path


def require(condition, message):
    """Keep mathematical checks active under python -O."""
    if not condition:
        raise ValueError(message)


def output_path(name):
    target = Path(__file__).resolve().parents[1] / "output" / name
    target.parent.mkdir(parents=True, exist_ok=True)
    return target


def step(n, q=3, c=1):
    return (q * n + c) // 2 if n % 2 else n // 2


def valuation(n, p):
    require(n, "n")
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def order(n):
    d = valuation(n + 1, 2)
    return ((n + 1) // 2**d, d)


def rough_order(n):
    u, d = order(n)
    a = valuation(u, 3)
    return (u // 3**a, d + a)


def merger_test():
    count = 0
    examples = []
    for n in range(3, 20000, 4):
        u, d = order(n)
        m = (n - 1) // 2
        require(order(m) == (u, d - 1), "order(m) == (u, d - 1)")
        x, y = (n, m)
        for _ in range(d - 1):
            x, y = (step(x), step(y))
        x = step(x)
        require(
            x == 3**d * u - 1 and y == 3 ** (d - 1) * u - 1,
            "x == 3 ** d * u - 1 and y == 3 ** (d - 1) * u - 1",
        )
        gap = valuation(x, 2)
        if gap >= 2:
            xx, yy = (step(step(x)), step(step(y)))
            require(xx == yy, "xx == yy")
            count += 1
            if len(examples) < 5:
                examples.append(
                    dict(
                        n=n,
                        m=m,
                        depth=d,
                        gap=gap,
                        input_clock=d + 2,
                        output_clock=d + 1,
                        endpoint=xx,
                    )
                )
    return dict(count=count, examples=examples)


def prefix_family():
    rows = []
    for nblocks in (3, 5, 7, 11, 21, 51, 101):
        n = 8**nblocks - 5
        m = (n - 1) // 2
        u, d = order(n)
        require(d == 2 and n % 3 == 0, "d == 2 and n % 3 == 0")
        require(order(m) == (u, 1), "order(m) == (u, 1)")
        x = n
        minimum_rough = rough_order(x)
        minimum_forward = order(x)
        depth_max = 0
        prefix = []
        for t in range(3 * nblocks + 1):
            if t < 3 * nblocks:
                r, j = divmod(t, 3)
                ur = 9**r * 2 ** (3 * (nblocks - r) - 2) - 1
                require(ur >= u and ur % 3, "ur >= u and ur % 3")
                expected = ((ur, 2), (3 * ur, 1), (9 * ur, 0))[j]
                require(order(x) == expected, "order(x) == expected")
                require(rough_order(x) == (ur, 2), "rough_order(x) == (ur, 2)")
                require(x % 2 == (1, 1, 0)[j], "x % 2 == (1, 1, 0)[j]")
            else:
                require(x == 9**nblocks - 5, "x == 9 ** nblocks - 5")
                require(
                    order(x)[0] >= u and order(x)[1] == 0,
                    "order(x)[0] >= u and order(x)[1] == 0",
                )
            require(order(x) >= (u, d), "order(x) >= (u, d)")
            require(rough_order(x) >= (u, d), "rough_order(x) >= (u, d)")
            minimum_forward = min(minimum_forward, order(x))
            minimum_rough = min(minimum_rough, rough_order(x))
            depth_max = max(depth_max, order(x)[1])
            prefix.append(x)
            x = step(x)
        require(depth_max == 2, "depth_max == 2")
        y = step(step(step(m)))
        output_depth = 3 * nblocks - 4
        require(y == 3 * 2**output_depth - 1, "y == 3 * 2 ** output_depth - 1")
        require(order(y)[1] == output_depth, "order(y)[1] == output_depth")
        require(y == F(prefix[4] - 2, 9), "y == F(prefix[4] - 2, 9)")
        for _ in range(output_depth):
            require(y % 2, "y % 2")
            y = step(y)
        require(y % 2 == 0, "y % 2 == 0")
        guard_failures = []
        for t, xx in enumerate(prefix):
            for a in range(25):
                candidate_order = rough_order(2**a * xx)
                if candidate_order < (u, d):
                    guard_failures.append(
                        dict(
                            t=t,
                            even_power=a,
                            candidate_order=list(map(str, candidate_order)),
                        )
                    )
        rows.append(
            dict(
                N=nblocks,
                n=str(n),
                m=str(m),
                input_prefix_length=3 * nblocks,
                minimum_forward=list(map(str, minimum_forward)),
                minimum_rough=list(map(str, minimum_rough)),
                input_max_depth=depth_max,
                output_time=3,
                output_depth=output_depth,
                output_long_run_endpoint=str(y),
                finite_ancestor_guards=dict(
                    even_powers=24,
                    failure_count=len(guard_failures),
                    first_failures=guard_failures[:8],
                ),
            )
        )
    return rows


def next_depth_inequality():
    rows = []
    for n in range(3, 20000, 4):
        u, d = order(n)
        x = 3**d * u - 1
        if x % 4 != 2:
            continue
        v = x // 2
        up, dp = order(v)
        require(
            2 ** (dp + 1) * up == 3**d * u + 1, "2 ** (dp + 1) * up == 3 ** d * u + 1"
        )
        if up >= u:
            require(
                2 ** (dp + 1) <= 3**d + F(1, u), "2 ** (dp + 1) <= 3 ** d + F(1, u)"
            )
            rows.append((n, d, dp))
    return dict(
        count=len(rows),
        depth_two_next_depths=sorted({dp for _, d, dp in rows if d == 2}),
    )


def controls():
    rows = []
    for q, c in ((3, 1), (3, -1), (5, 1)):
        n, m = (19, 9)
        x, y = (n, m)
        for _ in range(4):
            x = step(x, q, c)
        for _ in range(3):
            y = step(y, q, c)
        rows.append(dict(q=q, c=c, input_endpoint=x, output_endpoint=y, equal=x == y))
    require(
        [r["equal"] for r in rows] == [True, False, False],
        "[r['equal'] for r in rows] == [True, False, False]",
    )
    return rows


def main():
    result = dict(
        merger=merger_test(),
        prefix_family=prefix_family(),
        next_depth=next_depth_inequality(),
        controls=controls(),
    )
    target = output_path("minimum_half.json")
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            dict(
                merger=result["merger"],
                families=[
                    dict(
                        N=r["N"],
                        R=r["output_depth"],
                        guards=r["finite_ancestor_guards"],
                    )
                    for r in result["prefix_family"]
                ],
                next_depth=result["next_depth"],
                controls=result["controls"],
            ),
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
