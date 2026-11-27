"""Exact guarded incoming rows of the first information-window measure.

This tests a new first-return comparison on the leading-ternary-digit-one
section. Finite sums are lower approximations; rational tails enclose them.
"""

from functools import lru_cache
from fractions import Fraction
from math import comb, isqrt
import json


def section(y):
    power = 1
    odd = 0
    while 3 * power <= y:
        power *= 3
        odd += 1
    return (y < 2 * power, odd)


def predecessor(y):
    out = [(2 * y, 0)]
    if y % 3 == 2:
        out.append(((2 * y - 1) // 3, 1))
    return out


def incoming(y):
    rows = []
    for x, o in predecessor(y):
        if section(x)[0]:
            rows.append((x, 1, o))
        else:
            for n, p in predecessor(x):
                if not section(n)[0]:
                    raise RuntimeError("Failed obligation: section(n)[0]")
                rows.append((n, 2, o + p))
    return rows


def tail(y, count, stop):
    r = Fraction(9, 16)
    if not Fraction(9, 16) ** 6 > Fraction(1, 32):
        raise RuntimeError("Failed obligation: Fraction(9,16)**6 > Fraction(1,32)")
    q = r * Fraction(stop + 1, stop + 1 - count)
    if not q < 1:
        raise RuntimeError("Failed obligation: q<1")
    return 2**count * comb(stop, count) * r**stop / (1 - q)


@lru_cache(None)
def nu(y, stop=64, precision=60):
    allowed, count = section(y)
    if not allowed or y % 3 == 0:
        return (Fraction(0), Fraction(0), 0)
    grid = 2**precision
    low = high = terms = 0
    active = [(y, 0)]
    for depth in range(stop):
        following = []
        for n, o in active:
            if n.bit_length() - 1 < depth:
                continue
            if o == count and n.bit_length() - 1 == depth:
                m = n + 1
                a = 1
                while m % 3 == 0:
                    m //= 3
                    a *= 2
                numerator = a**4 * 3**o
                denominator = (n + 1) ** 5 * 2**depth
                fourth = numerator * grid**4 // denominator
                root = isqrt(isqrt(fourth))
                low += root
                high += root + (root**4 * denominator != numerator * grid**4)
                terms += 1
            following.append((2 * n, o))
            if o < count and n % 3 == 2:
                following.append(((2 * n - 1) // 3, o + 1))
        active = following
    return (Fraction(low, grid), Fraction(high, grid) + tail(y, count, stop), terms)


def fourth_bound(value, precision=80):
    grid = 2**precision
    root = isqrt(isqrt(value.numerator * grid**4 // value.denominator))
    return (Fraction(root, grid), Fraction(root + 1, grid))


def test(y, expected_failure):
    lo, hi, terms = nu(y)
    plo = phi = Fraction(0)
    rows = incoming(y)
    for n, d, o in rows:
        nl, nh, _ = nu(n)
        ql, qh = fourth_bound(Fraction(3**o, 2**d))
        plo += ql * nl
        phi += qh * nh
    if not (plo > hi if expected_failure else phi < lo):
        raise RuntimeError("Failed obligation: plo>hi if expected_failure else phi<lo")
    print(
        json.dumps(
            dict(
                y=y,
                nu_lower=float(lo),
                nu_upper=float(hi),
                source_terms=terms,
                incoming=rows,
                ratio_lower=float(plo / hi),
                ratio_upper=float(phi / lo),
                fails=plo > hi,
                rational_gap=str(plo - hi) if plo > hi else None,
            )
        ),
        flush=True,
    )


@lru_cache(None)
def renewal_nu(y, depth):
    if depth == 0:
        lo, hi, _ = nu(y)
        return (lo, hi)
    low = high = Fraction(0)
    for n, d, o in incoming(y):
        if n % 3 == 0:
            continue
        lo, hi = renewal_nu(n, depth - 1)
        ql, qh = fourth_bound(Fraction(3**o, 2**d))
        low += lo * ql
        high += hi * qh
    return (low, high)


def test_block(y, depth, expected_failure):
    lo, hi, _ = nu(y)
    low, high = renewal_nu(y, depth)
    if not (low > hi if expected_failure else high < lo):
        raise RuntimeError("Failed obligation: low>hi if expected_failure else high<lo")
    print(
        json.dumps(
            dict(
                test="block_comparison",
                y=y,
                depth=depth,
                ratio_lower=float(low / hi),
                ratio_upper=float(high / lo),
                fails=low > hi,
            )
        ),
        flush=True,
    )


def shortcut(n):
    return (3 * n + 1) // 2 if n & 1 else n // 2


def iterate(n, t):
    y = n
    o = 0
    for _ in range(t):
        o += y & 1
        y = shortcut(y)
    return (y, o)


def intertwining():
    inputs = list(range(1, 1025)) + [
        13,
        20,
        27,
        31,
        703,
        63728127,
        193750432677795965819,
    ]
    for j in [3, 35, 67, 99, 129, 131]:
        inputs.extend([2**j - 1, 3**j - 1])
    for n in inputs:
        h = n.bit_length() - 1
        z, o = iterate(n, h)
        e = 0
        u = n
        while u % 2 == 0:
            u //= 2
            e += 1
        w = (3 * u + 1) // 2
        hw = w.bit_length() - 1
        tau = e + 1 + hw - h
        if not tau in [1, 2]:
            raise RuntimeError("Failed obligation: tau in [1,2]")
        y, p = iterate(z, tau)
        other, q = iterate(w, hw)
        if not y == other:
            raise RuntimeError("Failed obligation: y==other")
        if not o + p == 1 + q:
            raise RuntimeError("Failed obligation: o+p==1+q")
        if not (section(z)[0] and section(y)[0]):
            raise RuntimeError("Failed obligation: section(z)[0] and section(y)[0]")
        if tau == 2:
            if not not section(shortcut(z))[0]:
                raise RuntimeError("Failed obligation: not section(shortcut(z))[0]")
        if not section(y)[1] == section(z)[1] + p - 1:
            raise RuntimeError("Failed obligation: section(y)[1]==section(z)[1]+p-1")
    print(
        json.dumps(
            dict(
                test="intertwining",
                cases=len(inputs),
                description="Exact source state, ordinary time, odd count, and first return.",
            )
        ),
        flush=True,
    )


def finite_core():
    core = [1, 4, 5, 10, 11, 13, 14, 16, 17]
    edges = []
    for n in core:
        y = shortcut(n)
        d = 1
        o = n & 1
        if not section(y)[0]:
            o += y & 1
            d += 1
            y = shortcut(y)
        if not y in core:
            raise RuntimeError("Failed obligation: y in core")
        edges.append([n, y, d, o])
    if not edges[0] == [1, 1, 2, 1]:
        raise RuntimeError("Failed obligation: edges[0]==[1,1,2,1]")
    print(
        json.dumps(dict(test="finite_core", edges=edges, only_cycle_coefficient="3/4")),
        flush=True,
    )


def power_comparison(y, theta, expected_failure):
    lo, hi, _ = nu(y)
    pl = ph = Fraction(0)
    for n, d, o in incoming(y):
        nl, nh, _ = nu(n)
        ql, qh = fourth_bound(Fraction(3**o, 2**d))
        factor = Fraction(y, n) ** theta
        pl += ql * nl * factor
        ph += qh * nh * factor
    if not (pl > hi if expected_failure else ph < lo):
        raise RuntimeError("Failed obligation: pl>hi if expected_failure else ph<lo")
    print(
        json.dumps(
            dict(
                test="power_comparison",
                y=y,
                theta=theta,
                ratio_lower=float(pl / hi),
                ratio_upper=float(ph / lo),
                fails=pl > hi,
            )
        ),
        flush=True,
    )


def global_power_refutation():
    l4, h4, _ = nu(4)
    l5, h5, _ = nu(5)
    l11, h11, _ = nu(11)
    l17, h17, _ = nu(17)
    ql, _ = fourth_bound(Fraction(3, 4))
    rl, _ = fourth_bound(Fraction(3, 2))
    if not ql * l5 * Fraction(4, 5) > h4:
        raise RuntimeError("Failed obligation: ql*l5*Fraction(4,5)>h4")
    if not rl * l11 * Fraction(17, 11) > h17:
        raise RuntimeError("Failed obligation: rl*l11*Fraction(17,11)>h17")
    print(
        json.dumps(
            dict(
                test="all_power_refutation",
                theta_split=1,
                low_theta_witness=[5, 4],
                high_theta_witness=[11, 17],
            )
        ),
        flush=True,
    )


def exterior_power_refutation():
    _, h28, _ = nu(28)
    _, h44, _ = nu(44)
    l29, _, _ = nu(29)
    lhs = Fraction(0)
    for n, d, o in incoming(28):
        if not n > 28:
            raise RuntimeError("Failed obligation: n>28")
        nl, _, _ = nu(n)
        ql, _ = fourth_bound(Fraction(3**o, 2**d) * Fraction(28, n) ** 3)
        lhs += nl * ql
    ql, _ = fourth_bound(Fraction(3, 2) * Fraction(44, 29) ** 3)
    if not lhs > h28:
        raise RuntimeError("Failed obligation: lhs>h28")
    if not ql * l29 > h44:
        raise RuntimeError("Failed obligation: ql*l29>h44")
    print(
        json.dumps(
            dict(
                test="exterior_all_power_refutation",
                theta_split="3/4",
                low_theta_ratio_lower=float(lhs / h28),
                high_theta_ratio_lower=float(ql * l29 / h44),
                low_theta_endpoint=28,
                high_theta_edge=[29, 44],
            )
        ),
        flush=True,
    )


def birth_witness(x):
    allowed, count = section(x)
    if not (allowed and x % 3):
        raise RuntimeError("Failed obligation: allowed and x%3")
    for lift in range(10):
        y = x
        d = 0
        for i in range(count):
            for e in range(6):
                wait = e + (6 * lift if i == 0 else 0)
                z = y * 2**wait
                if z % 3 == 2:
                    w = (2 * z - 1) // 3
                    if w % 3 or i + 1 == count:
                        y = w
                        d += wait + 1
                        break
            else:
                raise AssertionError("No inverse guard option")
        if y.bit_length() - 1 == d:
            if not iterate(y, d) == (x, count):
                raise RuntimeError("Failed obligation: iterate(y,d)==(x,count)")
            return (y, d, count)
    raise AssertionError("Birth witness not found")


def guaranteed_birth_witness(x):
    """Construct a birth using the strict ternary margin, with no search cap."""
    allowed, count = section(x)
    if not (allowed and x % 3):
        raise RuntimeError("Failed obligation: allowed and x%3")
    if count == 0:
        if not x == 1:
            raise RuntimeError("Failed obligation: x==1")
        return (1, 0, 0)
    ternary = 3**count
    lift = 0
    while 2 ** (6 * lift) * (x - ternary) <= ternary:
        lift += 1
    y = x
    depth = 0
    defect = Fraction(0)
    for i in range(count):
        for wait in range(6):
            steps = wait + (6 * lift if i == 0 else 0)
            z = y * 2**steps
            if z % 3 == 2:
                parent = (2 * z - 1) // 3
                if parent % 3 or i + 1 == count:
                    y = parent
                    depth += steps + 1
                    defect += Fraction(1, 3 ** (count - i) * 2**depth)
                    break
        else:
            raise AssertionError("The six guarded inverse choices were exhausted")
    if not Fraction(y, 2**depth) == Fraction(x, ternary) - defect:
        raise RuntimeError(
            "Failed obligation: Fraction(y,2**depth)==Fraction(x,ternary)-defect"
        )
    if not defect <= Fraction(1, 2 ** (6 * lift)) * (
        Fraction(1, 2**count) - Fraction(1, 3**count)
    ):
        raise RuntimeError(
            "Failed obligation: defect<=Fraction(1,2**(6*lift))*(Fraction(1,2**count)-Fraction(1,3**count))"
        )
    if not 2**depth <= y < 2 ** (depth + 1):
        raise RuntimeError("Failed obligation: 2**depth<=y<2**(depth+1)")
    if not iterate(y, depth) == (x, count):
        raise RuntimeError("Failed obligation: iterate(y,depth)==(x,count)")
    return (y, depth, count)


def complete_support_first_test():
    endpoints = [
        1,
        4,
        5,
        10,
        11,
        13,
        14,
        16,
        17,
        28,
        29,
        31,
        37,
        40,
        44,
        52,
        53,
        127,
        32767,
    ]
    for x in endpoints:
        guaranteed_birth_witness(x)
    print(
        json.dumps(
            dict(
                test="complete_support",
                selected_endpoints=len(endpoints),
                construction="Six inverse-guard choices and an explicit initial lift.",
            )
        ),
        flush=True,
    )
    for run in [1, 2, 3, 5, 7, 15, 35, 67, 99, 129, 131]:
        if run == 1:
            x = 5
        else:
            x = 3**run + (-1 - 3**run) % 2**run
            if x % 3 == 0:
                x += 2**run
        if not (section(x)[0] and x % 3 and ((x + 1) % 2**run == 0)):
            raise RuntimeError(
                "Failed obligation: section(x)[0] and x%3 and (x+1)%2**run==0"
            )
        n, depth, odds = guaranteed_birth_witness(x)
        final, count = iterate(x, run)
        if not count == run:
            raise RuntimeError("Failed obligation: count==run")
        if not final == 3**run * ((x + 1) // 2**run) - 1:
            raise RuntimeError("Failed obligation: final==3**run*((x+1)//2**run)-1")
        print(
            json.dumps(
                dict(
                    test="moving_all_odd_birth",
                    run=run,
                    source=n,
                    birth_time=depth,
                    birth_odds=odds,
                    section_endpoint=x,
                    next_endpoint=final,
                    next_coefficient=str(Fraction(3**run, 2**run)),
                )
            ),
            flush=True,
        )


def phase_balance():
    for start in [1, 4, 13, 31, 127, 703, 63728127]:
        if not section(start)[0]:
            start = iterate(start, start.bit_length() - 1)[0]
        x = start
        d = o = 0
        carry = Fraction(1)
        _, level0 = section(start)
        for j in range(1, 65):
            while True:
                if x & 1:
                    carry *= Fraction(3 * x + 1, 3 * x)
                    o += 1
                x = shortcut(x)
                d += 1
                if section(x)[0]:
                    break
            _, level = section(x)
            if not o == j + level - level0:
                raise RuntimeError("Failed obligation: o==j+level-level0")
            if (
                not Fraction(x, 3**level) / Fraction(start, 3**level0)
                == Fraction(3**j, 2**d) * carry
            ):
                raise RuntimeError(
                    "Failed obligation: Fraction(x,3**level)/Fraction(start,3**level0)==Fraction(3**j,2**d)*carry"
                )
            if not 3**j < 2 ** (d + 1):
                raise RuntimeError("Failed obligation: 3**j<2**(d+1)")
    if not 3**12 > 2**19:
        raise RuntimeError("Failed obligation: 3**12>2**19")
    print(
        json.dumps(
            dict(
                test="phase_balance",
                positive_sources=7,
                returns_each=64,
                minus_failure_at_returns=12,
                minus_ordinary_time=18,
            )
        ),
        flush=True,
    )
    for run in [5, 7, 15]:
        x = 2**run - 1
        n, d, o = birth_witness(x)
        final, p = iterate(x, run)
        if not (p == run and final == 3**run - 1):
            raise RuntimeError("Failed obligation: p==run and final==3**run-1")
        print(
            json.dumps(
                dict(
                    test="all_odd_birth",
                    run=run,
                    source=n,
                    birth_time=d,
                    birth_odds=o,
                    section_endpoint=x,
                    next_endpoint=final,
                    next_coefficient=str(Fraction(3**run, 2**run)),
                )
            ),
            flush=True,
        )


def run():
    for y in [1, 4, 5, 10, 11, 13, 14, 16, 17]:
        test(y, y in [1, 4, 10, 13, 16])
    for y in [1, 4, 5, 10, 11, 13, 14, 16, 17]:
        test_block(y, 2, y in [1, 10, 13])
    finite_core()
    for y in [28, 40, 52, 53]:
        test(y, y in [28, 40])
    global_power_refutation()
    exterior_power_refutation()
    for y in [28, 29, 31, 35, 37, 40, 44, 47, 50, 53]:
        power_comparison(y, 1, y == 44)
    intertwining()
    phase_balance()
    complete_support_first_test()
