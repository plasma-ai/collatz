"""Integer induction bases, support bounds and broader donor families.

The ordinary support corollary is conditional on the minimum bounds and
small-period remainder cited by its mathematical owner. These checks
validate the finite bases, not those external premises."""

from __future__ import annotations

from itertools import product
from math import comb, gcd
from fractions import Fraction
from . import binary_shadow as shadow

from .core import require as need


def rigidity_bases():
    # n = 2K-A < (22/53)K follows from this exact comparison.
    need(3**53 > 2**84, "slope lower bound")
    need(2**132 > 64 * 3**79, "318-step exponential gain")
    bases = []
    for k in range(2900, 3218):
        n = (22 * k) // 53
        ell = (k - 1) // 6
        left = 1 << n
        right = 32 * ((1 << 35) * n * k + 3) * 3 ** (n - ell - 1)
        need(left > right, "finite exact rigidity base")
        need(
            (n + 132) * (k + 318) < 2 * n * k, "finite polynomial growth less than two"
        )
        bases.append(
            dict(K=k, N=n, L=ell, ratio_numerator=left, ratio_denominator=right)
        )
    # For q=floor(K/318), R=3^L/(3/2)^N > 2^(6q-133).
    # The global minimum bound needs R > 32*2^18433*K^6.
    q = 3297
    need(318 * (q + 1) < 2**21, "infinite-range base size")
    need(6 * q - 133 > 18438 + 126, "infinite-range exponent margin")
    # For later blocks, (q+2)^6/(q+1)^6 < 64, whereas the lower
    # exponential bound grows exactly by 64. No logarithm rounding.
    need((q + 2) ** 6 < 64 * (q + 1) ** 6, "infinite polynomial induction")
    need(2**20 >= 318 * q, "global induction covers large range")
    return dict(
        base_K=[2900, 3217],
        bases=len(bases),
        minimum_ratio=str(
            min(Fraction(v["ratio_numerator"], v["ratio_denominator"]) for v in bases)
        ),
        infinite_block_base=q,
        conclusion="No different same-count ordinary target within six changed positions of a binary source, conditional on cited minimum bounds and K>=2900.",
    )


def support_examples():
    # log2(3)<8/5. For K=2^t in the finite range, the held bound
    # gives log2(m+1)<35+2t. The geometric majorant is exact rational.
    rows = []
    for t in (12, 20, 40, 80, 160):
        k = 1 << t
        hbound = 35 + 2 * t
        geom = Fraction(1)
        term = Fraction(1)
        for support in range(1, 1000):
            term *= Fraction(8, 5)
            geom += term
            if k < (hbound + support) * geom:
                rows.append(
                    dict(
                        K_power_two=t,
                        source_log_height_bound=hbound,
                        necessary_support=max(7, support),
                    )
                )
                break
        else:
            raise RuntimeError("example support loop exhausted")
        need(
            support == 1
            or k
            >= (hbound + support - 1)
            * ((Fraction(8, 5) ** support - 1) / Fraction(3, 5)),
            "all smaller support counts excluded by exact majorant",
        )
    return rows


def heights(e, f):
    out = [0]
    for u, v in zip(e, f):
        out.append(out[-1] + v - u)
    need(out[-1] == 0, "cyclic height")
    return out


def check_target(e, f, g, delta, xs, forcing):
    k = len(e)
    ns = [shadow.num(f[i:] + f[:i]) for i in range(k)]
    h = heights(e, f)
    degree = sum(max(u - v, 0) for u, v in zip(e, f))
    need(max(h) - min(h) <= degree, "height oscillation")
    need(
        all(Fraction(forcing * n, delta) <= (1 << degree) * x for n, x in zip(ns, xs)),
        "positive source maximum comparison",
    )
    b = 0
    flux = Fraction(0)
    for i in range(1, k + 1):
        b += e[i - 1]
        vi = 3 ** (k - i) * (1 << b)
        flux += vi * xs[i % k] * (Fraction(2) ** h[i - 1] - Fraction(2) ** h[i])
    need(flux == forcing * (ns[0] - shadow.num(e)), "exact source boundary flux")
    if ns[0] % g:
        return None
    need(all(n % g == 0 for n in ns), "whole divisor at every cut")
    ys = [forcing * n // delta for n in ns]
    need(all(forcing * n % delta == 0 for n in ns), "integer changed-forcing target")
    need(
        all(3 * ys[i] + forcing == (1 << f[i]) * ys[(i + 1) % k] for i in range(k)),
        "literal changed-forcing target rows",
    )
    loss = sum(v > 1 for v in e) - sum(v > 1 for v in f)
    need((f == e) == (loss == 0), "identity is the only loss-zero target")
    return dict(
        word=f,
        numerator=ns[0],
        gcd=gcd(delta, ns[0]),
        loss=loss,
        minimum=str(Fraction(min(ns), delta)),
        normalized_minimum_smaller=min(ns) * forcing < min(xs) * delta,
        integer_states=ys,
    )


def compositions(total, parts, prefix=()):
    if parts == 1:
        yield prefix + (total,)
        return
    for first in range(total + 1):
        yield from compositions(total - first, parts - 1, prefix + (first,))


def broader_families(guard):
    e = guard["source"]
    delta, g, c, xs = shadow.rows(e)
    twos = [i for i, v in enumerate(e) if v == 2]
    b = len(twos)
    out = {}
    # First repair: changes -1,0,+1 at arbitrary source-two rows.
    # Second repair: all positive letters there, with fixed total 2b.
    for name, assignments in (
        ("ternary", (v for v in product((1, 2, 3), repeat=b) if sum(v) == 2 * b)),
        ("all_one_preserving", (tuple(1 + t for t in v) for v in compositions(b, b))),
    ):
        hist = {}
        count = 0
        admitted = 0
        witnesses = {}
        for values in assignments:
            f = e.copy()
            for i, v in zip(twos, values):
                f[i] = v
            count += 1
            n = shadow.num(f)
            if n % g:
                continue
            admitted += 1
            loss = sum(v == 1 for v in values)
            hist[loss] = hist.get(loss, 0) + 1
            if loss not in witnesses:
                witness = check_target(e, f, g, delta, xs, c)
                need(witness is not None, "selected family witness")
                witnesses[loss] = witness
        expected = (
            sum(comb(b, j) * comb(b - j, j) for j in range(b // 2 + 1))
            if name == "ternary"
            else comb(2 * b - 1, b - 1)
        )
        need(count == expected, "complete family cardinality")
        need(hist.get(0) == 1, "unique canonical source")
        out[name] = dict(
            choices=count, admitted=admitted, loss_histogram=hist, witnesses=witnesses
        )
    return dict(
        source=e,
        delta=delta,
        gcd=g,
        forcing=c,
        minimum=str(Fraction(min(xs), c)),
        families=out,
    )


def run(guard):
    return dict(
        rigidity=rigidity_bases(),
        support_examples=support_examples(),
        repair=broader_families(guard),
    )
