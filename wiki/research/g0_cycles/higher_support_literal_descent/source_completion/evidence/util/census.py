"""Complete bounded-period offset census using the proved return-root bound."""

from fractions import Fraction as F


def run(b, max_period, expected_rank):
    bounds = {}
    for d in range(1, max_period + 1):
        a = (3**d).bit_length()
        N = 3 ** (d - 1) + 2 ** (a - d + 1) * (3 ** (d - 1) - 2 ** (d - 1))
        bounds[d] = F(b * N, 2**a - 3**d)
    H = max(bounds.values())
    cap = H.numerator // H.denominator
    cycles = {}
    for n in range(1, cap + 1, 2):
        seen = {}
        path = []
        x = n
        for _ in range(max_period + 1):
            if x in seen:
                c = tuple(path[seen[x] :])
                c = min((c[t:] + c[:t] for t in range(len(c))))
                cycles[c] = tuple(
                    ((3 * y + b & -(3 * y + b)).bit_length() - 1 for y in c)
                )
                break
            seen[x] = len(path)
            path.append(x)
            z = 3 * x + b
            x = z // (z & -z)
    rows = [
        dict(values=c, word=w, rank=(len(c), max(c)))
        for c, w in sorted(cycles.items(), key=lambda row: (len(row[0]), max(row[0])))
    ]
    if not min((r["rank"] for r in rows if r["rank"][0] > 1)) == expected_rank:
        raise ArithmeticError("exact evidence obligation")
    return dict(
        b=b,
        max_period=max_period,
        bounds={d: str(v) for d, v in bounds.items()},
        tested_odd_starts=(cap + 1) // 2,
        cycles=rows,
    )
