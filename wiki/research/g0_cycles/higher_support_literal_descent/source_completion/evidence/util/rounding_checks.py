"""Exact incident identity for bounded arithmetic-center rounding."""

from completion_common import F, neighbors, odd_step


def check_window(xs, aa, size, i, m=3, b=1):
    cyclic = len(aa) == len(xs)
    at = lambda j: xs[j % len(xs)] if cyclic else xs[j]
    exp = lambda j: aa[j % len(aa)] if cyclic else aa[j]
    first = [at(i + j) for j in range(size)]
    second = [at(i + j + 1) for j in range(size)]
    exps = [exp(i + j) for j in range(size)]
    c = sum(first, F(0)) / size
    cn = sum(second, F(0)) / size
    choices = neighbors(c, 1)
    next_choices = neighbors(cn, 1)
    comparisons = []
    for y in choices:
        z, e = odd_step(y, m, b)
        for yn in next_choices:
            r = sum(first) - size * y
            rn = sum(second) - size * yn
            lhs = sum(((2**a - 2**e) * v for a, v in zip(exps, second)))
            rhs = m * r - 2**e * rn
            if (lhs == rhs) != (z == yn):
                raise ArithmeticError("incident rounding equivalence")
            comparisons.append(
                dict(
                    y=str(y),
                    yn=str(yn),
                    image=str(z),
                    exponent=e,
                    r=str(r),
                    rn=str(rn),
                    lhs=str(lhs),
                    rhs=str(rhs),
                )
            )
    levels = set(exps)
    applies = (
        len(levels) == 2
        and max(levels) == min(levels) + 1
        and (min(second) > size * (m + 4))
    )
    if applies and any((v["lhs"] == v["rhs"] for v in comparisons)):
        raise ArithmeticError("adjacent-level bounded-rounding obstruction")
    return dict(
        size=size,
        start=i,
        source=first,
        successors=second,
        exponents=exps,
        center=str(c),
        next_center=str(cn),
        obstruction_applies=applies,
        comparisons=comparisons,
    )
