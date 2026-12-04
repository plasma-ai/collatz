"""Reconstruct the two selected certificates, without their discovery searches."""

from math import gcd

from .checks import require
from .exact import (
    F,
    P,
    Q,
    T,
    affine,
    compose,
    cycle,
    data,
    dominates,
    fixed,
    inverse,
    productions,
    six_core,
    value,
    word,
)


def common(a, b, h, g, u, e, r, v):
    c = fixed(a)
    require(0 < affine(a)[0] < 1 < affine(b)[0], "contracting and expanding source")
    require(fixed(b) < 0, "expanding source fixed point negative")
    for source, target, before, after in (
        (a, u, h, h),
        (b, e, h, g),
        (a, r, g, h),
        (b, v, g, g),
    ):
        require(data(source)[:2] == data(target)[:2], "row preserves both counts")
        require(
            compose(affine(target), before) == compose(after, affine(source)),
            "exact row identity",
        )
        require(
            compose(affine(target, 5), before) != compose(after, affine(source, 5)),
            "coefficient-five row fails",
        )
    for state in (h, g):
        require(state[0] > 0 and value(state, c) > 0, "positive state on half-line")
        require(
            all(six_core(x.denominator) == 1 for x in state),
            "coefficient denominators supported at two and three",
        )
    for source in (a, b):
        envelope = compose(T, affine(source))
        require(envelope in productions(source), "source endpoint maximum attained")
        dominates(envelope, productions(source), c, "all source productions")
    return c


def replay(letters, a, b, h, g, u, e, r, v, envelope=None, entry=None):
    source = sum(((a, b)[letter] for letter in letters), ())
    target = sum(
        (((u, e), (r, v))[letters[j - 1]][letter] for j, letter in enumerate(letters)),
        (),
    )
    x = fixed(source)
    require(x > 0, "positive rational fixture")
    require(data(source)[:2] == data(target)[:2], "fixture preserves both counts")
    require(
        fixed(target) == value((h, g)[letters[-1]], x) > 0,
        "fixture target cut and positivity",
    )
    cuts, entrances, current = [], [], x
    for j, letter in enumerate(letters):
        cuts.append(current)
        if letter == 1 and letters[j - 1] == 0:
            entrances.append(current)
        current = value(affine((a, b)[letter]), current)
    require(current == x, "macro closure")
    _, maximum = cycle(source)
    _, target_maximum = cycle(target)
    require(maximum == value(T, max(cuts)), "fixture source complete maximum")
    require(target_maximum < maximum, "fixture strict full-height decrease")
    if entry is not None:
        require(value(entry, max(entrances)) < maximum, "fixture exact entry criterion")
    if envelope is not None:
        bound = value(envelope, max(cuts))
        require(target_maximum <= bound, "fixture contracted envelope")
        if (a, b) == (P, Q):
            require(
                target_maximum == max(bound, value(entry, max(entrances))),
                "fixture exact two-line maximum",
            )
    return data(source)[:4]


def first():
    h = (F(777397, 629856), F(-1294807, 629856))
    g = (h[0], F(-1901335, 629856))
    u, e, r, v = map(word, ("12212", "1121132", "31112", "2121212"))
    c = common(P, Q, h, g, u, e, r, v)
    require(c == F(319, 13) and value(T, c) == F(1684, 13), "first reference values")
    require(affine(P)[0] * affine(Q)[0] > 1, "maximum must precede two P letters")
    kappa = F(777397, 786432)
    bound = (T[0] * kappa, value(T, c) + kappa * (T[1] - value(T, c)))
    require(bound == (F(777397, 147456), F(25097, 147456)), "A0 coefficients")
    groups = (
        productions(r, g),
        productions(u, compose(h, affine(P))),
        productions(v, compose(g, inverse(affine(Q)))),
    )
    for group in groups:
        dominates(bound, group, c, "non-entry target envelope")
    require(bound == groups[1][1], "second-P production attains A0")
    entry_lines = productions(e, h)
    entry = entry_lines[5]
    require(entry == (F(777397, 55296), F(-588919, 55296)), "B0 coefficients")
    require(
        entry == tuple(2 * x for x in compose(T, compose(g, affine(Q)))),
        "B0 endpoint formula",
    )
    dominates(entry, entry_lines, c, "entry exact maximum")
    require(
        T[0] * 55296 == 294912 and (entry[1] - T[1]) * 55296 == -515191,
        "exact profile inequality",
    )
    dominates(compose(bound, affine(Q * 15)), [entry], c, "length-fifteen envelope")
    require(
        compose(bound, affine(Q * 14))[0] < entry[0],
        "length-fourteen envelope fails slope",
    )
    require(
        affine(Q)[0] ** 14 > F(16384, 6561) > affine(Q)[0] ** 13, "exact run threshold"
    )
    isolated = tuple(2 * x for x in compose(T, g))
    require(
        isolated[0] > T[0] and value(isolated, c) > value(T, c),
        "isolated-Q height increase",
    )
    require(0 < kappa < 1, "first strict contraction")
    replay(
        (1,) * 15 + (0,) * 19 + (1,) * 16 + (0,) * 21,
        P,
        Q,
        h,
        g,
        u,
        e,
        r,
        v,
        bound,
        entry,
    )
    n, total, _, conductor = replay(
        (1,) * 15 + (0,) * 23 + (1, 0), P, Q, h, g, u, e, r, v, bound, entry
    )
    require(
        (n, total) == (232, 368) and gcd(conductor, 4235) == 35,
        "short-run resonant fixture",
    )


def second():
    a, b = P + P + Q, P + Q
    numerator, denominator = 16628004660076039, 15617223649253376
    h = (F(numerator, denominator), F(37416555208575395, denominator))
    g = (h[0], F(20227532542445987, denominator))
    u, e, r, v = map(
        word, ("12212121221212212", "121121212132", "12311212121212212", "121221212212")
    )
    c = common(a, b, h, g, u, e, r, v)
    require(c == F(595002959, 5077565), "second reference cut")
    groups = (
        productions(r, g),
        productions(u, compose(h, affine(a))),
        productions(v, compose(g, inverse(affine(b)))),
    )
    thresholds = []
    for group in groups:
        require(
            all(line[0] < T[0] for line in group),
            "non-entry slopes strictly below source",
        )
        dominates(T, group, c, "non-entry strict half-line bound")
        thresholds.append(max((line[1] - T[1]) / (T[0] - line[0]) for line in group))
    require(
        thresholds
        == [
            F(105355367503085987, 1632169057952249),
            c,
            F(10466767761662627, 941371945334009),
        ],
        "exact three thresholds",
    )
    entry_lines = productions(e, h)
    entry = entry_lines[-2]
    require(
        entry
        == (F(numerator, 1444408272617472), F(68105205899674019, 1444408272617472)),
        "B1 coefficients",
    )
    require(
        entry == tuple(2 * x for x in compose(T, compose(g, affine(b)))),
        "B1 endpoint formula",
    )
    dominates(entry, entry_lines, c, "B1 entry maximum")
    last_group = productions(e, compose(h, inverse(affine(b * 57))))
    kappa = F(16628004660076039, 16677181699666569)
    envelope = (kappa * T[0], value(T, c) + kappa * (T[1] - value(T, c)))
    for group in (*groups, last_group):
        dominates(envelope, group, c, "length-fifty-seven envelope")
    require(0 < kappa < 1, "second strict contraction")
    n, total, *_ = replay(
        (1,) * 57 + (0,) + (1,) * 58 + (0,) * 40,
        a,
        b,
        h,
        g,
        u,
        e,
        r,
        v,
        envelope,
        entry,
    )
    require((n, total) == (2077, 3292), "isolated-Q fixture type")


def run():
    first()
    second()
