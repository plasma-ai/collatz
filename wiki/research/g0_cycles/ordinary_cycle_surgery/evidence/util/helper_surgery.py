"""Exact first tests of source-relative integer-offset surgeries.
No search result here asserts that a hypothetical positive 3x+1 source exists.
"""

from fractions import Fraction as F
from math import gcd

from .core import require
from .inputs import load_asset


def v2(x):
    x = F(x)
    require(x != 0 and x.denominator % 2, "nonzero odd-denominator valuation")
    n = abs(x.numerator)
    return (n & -n).bit_length() - 1


def numerator(word, g):
    c = b = 0
    for e in word:
        c = g * c + 2**b
        b += e
    return c


def cycle(word, g=3, c=1):
    A, K = sum(word), len(word)
    D = 2**A - g**K
    require(D != 0 and c * D > 0, "positive fixed point")
    x = F(c * numerator(word, g), D)
    xs = [x]
    for e in word:
        top = g * xs[-1] + c
        require(top > 0 and v2(top) == e, "exact closed word")
        xs.append(top / 2**e)
    require(xs[-1] == x, "cycle closes")
    return xs[:-1], D


def orbit(y, count, g=3, c=1):
    xs, ee = [F(y)], []
    for _ in range(count):
        n = g * xs[-1] + c
        require(n > 0, "positive trajectory")
        e = v2(n)
        require(e >= 1, "positive exponent")
        ee.append(e)
        xs.append(n / 2**e)
    return xs, ee


def offset_check(src, tgt, g=3, c=1):
    xs, D = cycle(src, g, c)
    ys, E = cycle(tgt, g, c)
    require(len(xs) == len(ys), "common phase length")
    hs = [(x - y) / 2 for x, y in zip(xs, ys)]
    integral = all(h.denominator == 1 for h in hs)
    crossings = []
    for i, (e, f, h) in enumerate(zip(src, tgt, hs)):
        j = (i + 1) % len(src)
        require(
            2 ** (f + 1) * hs[j] == (2**f - 2**e) * xs[j] + 2 * g * h,
            "pointwise offset recurrence",
        )
        if h:
            r = 1 + v2(h)
            require(f == min(e, r) if e != r else f > e, "valuation trichotomy")
            if h > 0 and hs[j] < 0:
                require(f < e, "downward offset crossing loses divisions")
                crossings.append([i, "positive_to_negative", e - f])
            if h < 0 and hs[j] > 0:
                require(f > e, "upward offset crossing gains divisions")
                crossings.append([i, "negative_to_positive", f - e])
        elif integral:
            require(ys[i] == xs[i], "zero offset")
    return dict(
        source=list(src),
        target=list(tgt),
        g=g,
        c=c,
        source_states=list(map(str, xs)),
        target_states=list(map(str, ys)),
        source_A=sum(src),
        target_A=sum(tgt),
        source_Delta=D,
        target_Delta=E,
        offsets=list(map(str, hs)),
        all_offsets_integral=integral,
        target_all_above_one=all(y > 1 for y in ys),
        crossings=crossings,
    )


def adjacent_move(word, i, d, g=3, c=1):
    require(0 <= i < len(word) - 1 and 1 <= d < word[i], "interior donor")
    target = list(word)
    target[i] -= d
    target[i + 1] += d
    data = offset_check(word, target, g, c)
    xs, D = cycle(word, g, c)
    ys, _ = cycle(target, g, c)
    K = len(word)
    B = sum(word[: i + 1])
    L = g ** (K - i - 2) * 2 ** (B - d) * (2**d - 1)
    require(xs[0] - ys[0] == F(c * L, D), "adjacent center drop")
    require(xs[0] > ys[0], "smaller center")
    require(
        data["all_offsets_integral"] == ((2**d - 1) % abs(D) == 0),
        "complete adjacent admission divisor",
    )
    for j, (x, y) in enumerate(zip(xs, ys)):
        require((y > x) if j == i + 1 else (y < x), "one exceptional crossing phase")
    data.update(donor=i, d=d, divisor_admits=(2**d - 1) % abs(D) == 0)
    return data


NATIVE = [
    (row["name"], tuple(row["word"]), row["g"], row["c"])
    for row in load_asset("helper_controls.json")["native_sources"]
]


def run():
    native_controls = {
        "plus5_transfer": adjacent_move((1, 3, 3), 1, 2, 5, 1),
        "plus5_unit_failure": adjacent_move((1, 3, 3), 1, 1, 5, 1),
        "minus3_changed_count": offset_check(
            (1, 1, 1, 2, 1, 1, 4) * 2, (1, 2) * 7, 3, -1
        ),
        "plus5_base_leak": offset_check((1, 1, 5) * 2, (4, 1) * 3, 5, 1),
    }
    require(
        native_controls["plus5_transfer"]["offsets"] == ["2", "5", "-28"],
        "native transfer",
    )
    require(
        not native_controls["plus5_unit_failure"]["all_offsets_integral"],
        "unit transfer fails",
    )
    require(
        native_controls["minus3_changed_count"]["all_offsets_integral"],
        "changed counts retain lattice",
    )
    require(
        native_controls["minus3_changed_count"]["target_A"] == 21,
        "changed target budget",
    )
    require(
        not native_controls["plus5_base_leak"]["target_all_above_one"],
        "base leak excluded",
    )

    single_site = []
    single_site_checks = 0
    for name, word, g, c in NATIVE + [("plus3_base", (2,) * 3, 3, 1)]:
        xs, D = cycle(word, g, c)
        for i, e in enumerate(word):
            for d in list(range(1, 7)) + list(range(1 - e, 0)):
                target = list(word)
                target[i] += d
                E = 2 ** sum(target) - g ** len(target)
                if not E or c * E < 0:
                    continue
                ys, _ = cycle(target, g, c)
                phase = (i + 1) % len(word)
                require(ys[phase] == F(D * xs[phase], E), "single edit phase ratio")
                Q = abs(E) // gcd(abs(E), abs(D))
                require(xs[phase].denominator == 1, "ordinary native source")
                admits = xs[phase].numerator % Q == 0
                require(
                    admits == all(y.denominator == 1 for y in ys), "single edit divisor"
                )
                if D > 0 and d > 0:
                    require(
                        Q > 2 ** sum(word), "new divisor exceeds source dyadic power"
                    )
                    require(
                        all(y < x for x, y in zip(xs, ys)),
                        "positive count addition shrinks all phases",
                    )
                if admits:
                    single_site.append(
                        dict(
                            source=name,
                            position=i,
                            d=d,
                            Q=Q,
                            source_phase=str(xs[phase]),
                            target=list(target),
                            target_states=list(map(str, ys)),
                            target_all_above_one=all(y > 1 for y in ys),
                        )
                    )
                single_site_checks += 1

    # The Mersenne statement is an exact first-divergence lemma, not an assertion
    # that these finite prefixes close. Include every smaller odd positive seed.
    first_gain_checks = 0
    for nu in range(2, 13):
        m = 2**nu - 1
        sx, se = orbit(m, nu - 1)
        require(se == [1] * (nu - 1), "Mersenne initial run")
        for y in range(1, m, 2):
            ys, fe = orbit(y, nu - 1)
            first = next(j for j, (a, b) in enumerate(zip(se, fe)) if a != b)
            require(fe[first] > se[first], "all lower Mersenne seeds first gain")
            require(first + 1 == v2(y + 1), "first gain position")
            first_gain_checks += 1

    # Counts only: a coarse obstruction to every adjacent transfer.
    # This box does not establish a universal exponential-gap bound.
    coarse_exceptions = []
    gpower = 1
    for K in range(1, 5001):
        gpower *= 3
        A = gpower.bit_length()
        D = 2**A - gpower
        if D < 2 ** (A - K):
            coarse_exceptions.append(dict(K=K, A=A, Delta=D))

    mixed_input = load_asset("helper_controls.json")["mixed_profile"]
    mixed_control = offset_check(
        tuple(mixed_input["source"]), tuple(mixed_input["target"])
    )
    charge = 0
    profile = []
    for e, f in zip(mixed_input["source"], mixed_input["target"]):
        charge += e - f
        profile.append(charge)
    require(
        profile == [0, -1, 1, 0], "accepted mixed-profile first gain and both signs"
    )
    mixed_control["cumulative_source_minus_target"] = profile

    result = dict(
        native_controls=native_controls,
        single_site_checks=single_site_checks,
        admitted_single_site_edits=single_site,
        Mersenne_first_gain_checks=first_gain_checks,
        coarse_count_box_K_max=5000,
        coarse_count_exceptions=coarse_exceptions,
        mixed_profile_rational_control=mixed_control,
        standing="Exact conditional constructions and finite first tests; ordinary source selection remains open.",
    )

    # Adjacent three-row gain/loss/gain repairs: check the signed local charge.
    three_pulses = []
    for name, word, g, c in NATIVE + [
        ("minus3_17_twice", (1, 1, 1, 2, 1, 1, 4) * 2, 3, -1),
        ("plus5_13_twice", (1, 1, 5) * 2, 5, 1),
    ]:
        xs, D = cycle(word, g, c)
        K = len(word)
        for i in range(K - 2):
            e = word[i + 1]
            B = sum(word[: i + 1])
            for r in range(1, e - 1):
                for s in range(1, e - r):
                    target = list(word)
                    target[i] += r
                    target[i + 1] -= r + s
                    target[i + 2] += s
                    ys, _ = cycle(target, g, c)
                    J = 2 ** (e - s) * (2**s - 1) - g * (2**r - 1)
                    L = g ** (K - i - 3) * 2**B
                    require(
                        xs[0] - ys[0] == F(c * L * J, D), "three-pulse center charge"
                    )
                    admits = J % abs(D) == 0
                    require(
                        admits == all(y.denominator == 1 for y in ys),
                        "ordinary three-pulse divisor",
                    )
                    three_pulses.append(
                        dict(
                            source=name,
                            positions=[i, i + 1, i + 2],
                            r=r,
                            s=s,
                            J=J,
                            Delta=D,
                            lowers=xs[0] > ys[0],
                            admits=admits,
                        )
                    )

    # Two changed sites with a net added division: actual-source arc charge.
    # First row gains s+1; the later row loses s. No word-only admission is used.
    two_site_plus_one = []
    for name, word, g, c in [n for n in NATIVE if n[3] == 1] + [
        ("plus3_base", (2,) * 3, 3, 1),
        ("plus5_13_twice", (1, 1, 5) * 2, 5, 1),
    ]:
        xs, D = cycle(word, g, c)
        K, A = len(word), sum(word)
        D1 = 2 ** (A + 1) - g**K
        for i in range(K - 1):
            for j in range(i + 1, K):
                E = sum(word[i + 1 : j + 1])
                ell = j - i
                CI = numerator(word[i + 1 : j + 1], g)
                u = xs[(i + 1) % K]
                v = xs[(j + 1) % K]
                require(2**E * v == g**ell * u + CI, "actual source arc")
                for s in range(1, word[j]):
                    target = list(word)
                    target[i] += s + 1
                    target[j] -= s
                    ys, _ = cycle(target, g, c)
                    N = g**ell * u - (2 ** (s + 1) - 2) * CI
                    require(
                        v - ys[(j + 1) % K] == F(2 ** (A - E) * N, D1),
                        "changed-clock arc charge",
                    )
                    require(
                        N.denominator == 1 and N.numerator % 2 == 1,
                        "odd nonzero charge",
                    )
                    admits = N.numerator % D1 == 0
                    require(
                        admits == all(y.denominator == 1 for y in ys),
                        "new-divisor admission",
                    )
                    two_site_plus_one.append(
                        dict(
                            source=name,
                            sites=[i, j],
                            s=s,
                            N=str(N),
                            new_Delta=D1,
                            admits=admits,
                            start_lowers=ys[0] < xs[0],
                            target_minimum=str(min(ys)),
                        )
                    )

    result["three_pulse_checks"] = len(three_pulses)
    result["three_pulses"] = three_pulses
    result["two_site_plus_one_checks"] = len(two_site_plus_one)
    result["two_site_plus_one"] = two_site_plus_one

    result.pop("standing", None)
    return result
