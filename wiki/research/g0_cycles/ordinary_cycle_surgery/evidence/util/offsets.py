"""Retained exact checks: offsets."""

from fractions import Fraction as F

from .core import require, v2
from .inputs import FIXTURES, load_asset


def cycle(word, g=3, c=1):
    n = b = 0
    for e in word:
        n = g * n + 2**b
        b += e
    d = 2**b - g ** len(word)
    require(d != 0, "nonzero defect")
    x = F(c * n, d)
    xs = [x]
    for e in word:
        top = g * xs[-1] + c
        require(top > 0 and v2(top) == e, "positive exact source word")
        xs.append(top / 2**e)
    require(xs[-1] == x and min(xs) > 0, "closed positive source")
    return xs[:-1]


def check(source, target, g=3, c=1):
    require(len(source) == len(target), "common phase length")
    xs, ys = cycle(source, g, c), cycle(target, g, c)
    h = [(x - y) / 2 for x, y in zip(xs, ys)]
    for i, (e, f) in enumerate(zip(source, target)):
        j = (i + 1) % len(source)
        require(
            2 ** (f + 1) * h[j] == (2**f - 2**e) * xs[j] + 2 * g * h[i],
            "actual-source signed-offset equation",
        )
        require(
            g * (xs[i] - 2 * h[i]) + c == 2**f * ys[j], "pointwise literal target row"
        )
    return dict(
        K=len(source),
        source_A=sum(source),
        target_A=sum(target),
        source_minimum=str(min(xs)),
        target_minimum=str(min(ys)),
        initial_offset=str(h[0]),
        integral_offsets=sum(z.denominator == 1 for z in h),
        all_offsets_integral=all(z.denominator == 1 for z in h),
        positive_offsets=sum(z > 0 for z in h),
        negative_offsets=sum(z < 0 for z in h),
        offsets=list(map(str, h)),
    )


def run():
    native = {
        "minus3_count_change": check((1, 1, 1, 2, 1, 1, 4) * 2, (1, 2) * 7, 3, -1),
        "plus5_crossing": check((1, 3, 3), (1, 1, 5), 5, 1),
        "plus5_base_leak": check((1, 1, 5) * 2, (1, 4) * 3, 5, 1),
    }
    require(
        native["minus3_count_change"]["all_offsets_integral"],
        "native count-changing integer offsets",
    )
    require(
        native["minus3_count_change"]["source_A"] == 22
        and native["minus3_count_change"]["target_A"] == 21,
        "formal clock restriction does not apply pointwise",
    )
    require(
        native["plus5_crossing"]["offsets"] == ["2", "5", "-28"],
        "integer offsets must allow both signs",
    )
    data = load_asset("affine_witnesses.json")
    rational = []
    for name, row in data.items():
        src = tuple(FIXTURES[name])
        for r in row["records"]:
            cut = r["cut"]
            result = check(src[cut:] + src[:cut], tuple(r["target"]))
            require(
                not result["all_offsets_integral"],
                "these rational repairs do not realize the ordinary offset lattice",
            )
            rational.append(
                dict(source=name, cut=cut, slope=r["slope"], alpha=r["alpha"], **result)
            )
    result = dict(
        native_controls=native,
        rational_controls=rational,
        standing="author first tests; source-conditioned cyclic integer selection open",
    )
    result.pop("standing", None)
    return result
