"""Exact limits and required controls, separate from the positive grammars."""

from exact import F, P, U, carry, comp, decode, expand, lm, native, phases, require


def limits(long_record, four_record, buffered, menus, controls):
    long_chart = tuple(map(F, long_record["T"]))
    four_chart = tuple(map(F, four_record["T"]))
    six_chart = tuple(map(F, buffered["T"]))
    for chart, j, expected in [(four_chart, 8, 14982905074673), (long_chart, 4, 1755006293)]:
        w = U * j + P
        value = chart[0] * carry(w) + chart[1] * (2**sum(w) - 3**len(w))
        require(value == expected and decode(value, len(w), sum(w)) is None, "mixed one-P charts have nonliteral cross-images")
    w = U * 7 + P
    value = six_chart[0] * carry(w) + six_chart[1] * (2**sum(w) - 3**len(w))
    require(value == F(3799753036997, 3), "second P buffer cannot be dropped")
    charts = [six_chart] + [tuple(map(F, buffered["selected_finite"][str(j)]["T"])) for j in (2, 3, 5)]
    for record, integer_count in zip(menus[:3], (40, 48, 40)):
        source = record["source"]
        w = expand(source)
        d, _, _, _, _ = native(w)
        cuts, index = [], 0
        for letter in source:
            index += 10 if letter == "P" else 2
            if letter == "P":
                cuts.append(index % len(w))
        integers, literals = 0, 0
        for cut in cuts:
            rotated = w[cut:] + w[:cut]
            for chart in charts:
                value = chart[0] * carry(rotated) + chart[1] * d
                integers += value.denominator == 1
                literals += decode(value, len(w), sum(w)) is not None
        require(len(cuts) * len(charts) == 84 and integers == integer_count and literals == 0, "all-cut whole-source buffered-chart first test")
    for record in controls:
        values = phases(tuple(record["word"]), record["b"], record["m"], positive=record["values"][0] > 0)
        require(values == record["values"], "control cycle survives all incident and seam checks")
        if record["m"] == 5:
            require(comp(six_chart, lm(P, 5)) != comp(lm(P, 5), six_chart), "multiplier-specific chart")
        elif record["name"].startswith("minus"):
            require(record["b"] < 0, "minus control outside positive forcing")
        elif record["name"].startswith("negative"):
            require(all(x < 0 for x in values), "negative control outside positive source")
    base = next(row for row in controls if row["name"] == "ordinary_base")
    require(base["word"] == [2] and base["values"] == [1], "ordinary base has no nonzero u run or P packet")
