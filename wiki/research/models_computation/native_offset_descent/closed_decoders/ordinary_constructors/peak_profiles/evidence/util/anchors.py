"""The explicit fifteen-cycle and every rotation's charged production."""

from .checks import require
from .exact import F, P, Q, cycle, data, fixed, word


def run():
    w = word("111311111212125")
    labels = (
        131,
        203,
        311,
        473,
        179,
        275,
        419,
        635,
        959,
        1445,
        1087,
        1637,
        1231,
        1853,
        1393,
    )
    require((len(w), sum(w)) == (15, 24), "distinct anchor type")
    require(tuple(cycle(w, constant=13)[0]) == labels, "explicit 3u+13 cycle")
    require(any(w[j] != w[j + 5] for j in range(10)), "not a repeated five-letter word")
    c, cq = fixed(P), fixed(Q)
    slopes = []
    for shift in range(15):
        rotation = w[shift:] + w[:shift]
        anchor = fixed(rotation)
        points, _ = cycle(rotation)
        peak_index = points.index(F(1853, 13))
        slope, offset = data(rotation)[6][peak_index]
        require(slope * anchor + offset == F(5572, 13), "anchor charged production")
        lower_slope = slope * anchor / (c - cq)
        require(lower_slope > F(16, 3), "full-pass slope obstruction")
        slopes.append(lower_slope)
    require(
        min(slopes) == F(3811160241, 536870912), "exact minimum over fifteen phases"
    )
    require(F(5572 - 1684, 13) == F(3888, 13) > 0, "positive intercept margin")
