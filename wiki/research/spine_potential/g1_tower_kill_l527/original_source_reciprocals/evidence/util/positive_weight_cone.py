"""Floor-sum positive cone minima and finite ternary-content prefix lifts."""

from fractions import Fraction
from math import gcd, log2
from .checking import require
from .fixtures import base_fixtures, build, lower_fixtures
from .lower_moments import add, evaluate, primitive, vq
from .prefix_costs import full_lift, logq, power


def floorsum(n, modulus, a, b):
    total = 0
    while True:
        qa, a = divmod(a, modulus)
        qb, b = divmod(b, modulus)
        total += n * (n - 1) * qa // 2 + n * qb
        top = a * n + b
        if top < modulus:
            return total
        n, b = divmod(top, modulus)
        modulus, a = (a, modulus)


def interval(lo, hi, modulus, a, b):
    return 0 if lo > hi else floorsum(hi - lo + 1, modulus, a, a * lo + b)


def count(q, x, u, v, height, lo=1, hi=None):
    """Positive a,b, a=x*b mod q, u*a+v*b<=height."""
    end = (height - u) // v
    if hi is not None:
        end = min(end, hi)
    if end < lo:
        return 0
    return interval(lo, end, u * q, -(v + u * x), height) - interval(lo, end, q, -x, 0)


def minimum(q, x, u, v):
    x %= q
    first = x or q
    lo, hi = (0, u * first + v)
    require(count(q, x, u, v, hi) > 0, "finite positive upper witness")
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if count(q, x, u, v, mid):
            hi = mid
        else:
            lo = mid
    height = hi
    left, right = (1, (height - u) // v)
    while left < right:
        mid = (left + right) // 2
        if count(q, x, u, v, height, left, mid):
            right = mid
        else:
            left = mid + 1
    b = left
    a = x * b % q or q
    require(u * a + v * b == height, "recover minimizing weights")
    require(count(q, x, u, v, height - 1) == 0, "no lower weighted pair")
    return (a, b, height)


def val3(n):
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v


def selftest():
    checked = 0
    for q in range(1, 35):
        for x in range(q):
            for u, v in ((1, 1), (1, 3), (3, 1), (7, 11)):
                a, b, h = minimum(q, x, u, v)
                brute = min((u * (x * j % q or q) + v * j for j in range(1, q + 1)))
                require(h == brute, "small exhaustive positive weighted optimum")
                checked += 1
    q = 3**100
    a, b, h = minimum(q, q - 1, 1, 1)
    require(h == q, "positive cone need not have square-root height")
    return dict(small_optima=checked, cone_modulus=str(q), cone_minimum=str(h))


def run():
    controls = selftest()
    rows = []
    fixtures = lower_fixtures(base_fixtures())
    depths, words = ([], [])
    x = 27
    original_bank = None
    for j in range(7):
        y = x + 1
        depth = 0
        while y % 2 == 0:
            y //= 2
            depth += 1
        if original_bank is None:
            original_bank = y
        depths.append(depth)
        exit_value = 3**depth * y - 1
        gap = 0
        while exit_value % 2 == 0:
            exit_value //= 2
            gap += 1
        if j < 6:
            words.append("E" * gap)
        x = exit_value
    fixtures.append(build("seed27", tuple(depths), tuple(words), 3, original_bank))
    for f in fixtures:
        forms = [primitive([b, 3**s])[0] for b, s in zip(f["B"], f["S"])]
        k = len(forms) - 1
        for degree in sorted({2, 2 * (k // 2)}):
            for i in range(1, k):
                u, v = forms[i : i + 2]
                length = min(val3(u[1]), val3(v[1]))
                if length == 0 or u[0] % 3 == 0 or v[0] % 3 == 0:
                    continue
                q = 3**length
                x = -pow(v[0], degree, q) * pow(pow(u[0], degree, q), -1, q) % q
                hu, hv = (sum(u) ** degree, sum(v) ** degree)
                a, b, height = minimum(q, x, hu, hv)
                raw = add(
                    [a * z for z in power(u, degree)], [b * z for z in power(v, degree)]
                )
                g, content = primitive(raw)
                require(content % q == 0, "full polynomial ternary divisibility")
                require(height == sum(raw), "positive coefficients give exact norm")
                require(height // content == sum(g), "full primitive height")
                common = gcd(a, b)
                delta = u[1] * v[0] - v[1] * u[0]
                require(
                    degree * delta % (content // common) == 0,
                    "directional-derivative content bound",
                )
                value = evaluate(g, f["M"])
                require(value > 0, "actual positive source nonzero")
                nu = vq(value)
                cp, residues, image, kappa = full_lift(f, g)
                require(
                    sum((Fraction(c) / (f["M"] + p) for c, p in zip(residues, f["Q"])))
                    == image,
                    "full-pole actual reciprocal image",
                )
                row = dict(
                    fixture=f["name"],
                    degree=degree,
                    pair=i,
                    source=str(f["M"]),
                    L=length,
                    weights=[str(a), str(b)],
                    content=str(content),
                    primitive=[str(z) for z in g],
                    exact_norm=str(sum(g)),
                    source_value=str(value),
                    valuation=nu,
                    gain_bits=(nu - log2(sum(g))) / degree,
                    reciprocal_image=str(image),
                    reciprocal_bits=logq(image),
                    max_residue_bits=max((abs(c).bit_length() for c in residues)),
                    kappa=str(kappa),
                    source_bound_bits=log2(f["M"]),
                    full_multiplier=str(cp),
                    residues=[str(c) for c in residues],
                )
                rows.append(row)
    return dict(controls=controls, rows=rows)
