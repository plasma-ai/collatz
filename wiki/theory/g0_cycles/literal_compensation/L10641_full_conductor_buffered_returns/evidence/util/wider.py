"""Whole-source and variable-interface repairs with their exact finite scopes."""

from exact import F, P, U, carry, decode, expand, native, phases, require, smooth


def whole_tests(record):
    charts = [tuple(map(F, row)) for row in record["native_charts"]]
    require(len(charts) == len(set(charts)) == 52, "52 distinct supplied smooth charts")
    source = U * 16 + P * 21
    d, n, _, b, xs = native(source)
    for chart in charts:
        require(all(smooth(x) for x in chart), "native chart smoothness")
        q = decode(chart[0] * n + chart[1] * d, len(source), sum(source))
        require(q is not None and max(phases(q, b)) < max(xs), "each supplied chart lowers the complete native242 source")
    for kind in ("global", "convex"):
        for row in record[kind]:
            source = row["source"]
            w = expand(source)
            d, _, _, b, xs = native(w)
            index, cuts = 0, []
            for letter in source:
                index += 10 if letter == "P" else 2
                if letter == "P":
                    cuts.append(index % len(w))
            stats = dict(candidates=0, literal=0, lower=0, equal=0, higher=0)
            int_key = "integer_carry" if kind == "global" else "integer"
            stats[int_key] = 0
            for cut in cuts:
                rotated = w[cut:] + w[:cut]
                n = carry(rotated)
                values = ([k * n + mu * d for k, mu in charts] if kind == "global" else
                          [F(n) + F(t * (6487 * n - 148813 * d), 3072 * 59049) for t in range(1, 3072)])
                for value in values:
                    stats["candidates"] += 1
                    if value.denominator != 1:
                        continue
                    stats[int_key] += 1
                    q = decode(value, len(w), sum(w))
                    if q is None:
                        continue
                    stats["literal"] += 1
                    maximum = max(phases(q, b))
                    stats["lower" if maximum < max(xs) else "equal" if maximum == max(xs) else "higher"] += 1
            require(stats == row["stats"], "all-cut whole-source chart census")


def variable_tests(record):
    for row in record["residue"]:
        source = row["source"]
        w = expand(source)
        _, _, _, b, xs = native(w)
        require(b % 59 != 0, "variable-interface inverse exists")
        maximum, index, cuts = max(xs), 0, []
        for letter in source:
            cuts.append(index)
            index += 10 if letter == "P" else 2
        seeds, successes = 0, 0
        for cut in cuts:
            c = 499 * xs[cut] + 135 * b
            require(c % 8 == 0, "actual P/u boundary pays the dyadic factor")
            residue = (c // 8) * pow(b, -1, 59) % 59
            lower, upper = (c - 472 * maximum) // (8 * b) + 1, (c - 1) // (8 * b)
            first = lower + (residue - lower) % 59
            for error in range(first, upper + 1, 59):
                numerator = c - 8 * error * b
                require(numerator % 472 == 0, "all allowed interface errors pay full seed admission")
                start = numerator // 472
                if not (0 < start < maximum and start % 2):
                    continue
                seeds += 1
                y, total = start, 0
                for _ in w:
                    if y >= maximum:
                        break
                    value = 3 * y + b
                    exponent = (value & -value).bit_length() - 1
                    y, total = value >> exponent, total + exponent
                    if total > sum(w):
                        break
                else:
                    successes += total == sum(w) and y == start
        require(seeds == row["stats"]["seeds"] and successes == row["stats"]["global_closed_lower"] == 0, "all admitted error starts below the source maximum exhausted")
