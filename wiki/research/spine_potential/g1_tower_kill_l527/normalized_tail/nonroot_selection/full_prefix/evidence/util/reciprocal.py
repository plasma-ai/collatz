"""Exact original-bank comparison; contact and reciprocal lifts remain distinct."""

from fractions import Fraction as F
from math import gcd, lcm, prod
from contact import c, seed, emit, log, check


def vq(x):
    x = F(x)
    return c.v2(x.numerator) - c.v2(x.denominator)


def compare(name, f, clock, n, a, eta, Y, indices):
    d0 = c.v2(Y)
    M = Y // (1 << d0)
    uu, vv = (1, 2 * eta) if a == 3 else (5, 6 * eta)
    gu, gv = (uu * (1 << d0), vv)
    gc = gcd(gu, gv)
    gu //= gc
    gv //= gc
    check(gu * M + gv != 0, "gu * M + gv != 0")
    ker, im, metric, (al, be, ga) = c.lattice(f, n, a)
    rayval = al * vv - uu * be
    extra = max(0, c.v2(ga) - (c.v2(rayval) if rayval else c.v2(ga)))
    ray = al * (1 << extra)
    img = [ray * uu, ray * vv]
    pp = (
        c.qm([img])
        * im.inv()
        * c.qm([[int(ker[i, j]) for j in range(n + 1)] for i in range(2)])
    )
    p = [c.fq(pp[0, j]) for j in range(n + 1)]
    check(all((t.denominator % 2 for t in p)), "all((t.denominator % 2 for t in p))")
    cost = sum((abs(t) * 2**j * a ** (n - j) for j, t in enumerate(p)))
    E = 2 * n + clock[n - 1]
    value = img[0] * Y + img[1]
    check(value and vq(value) >= E, "value and vq(value) >= E")
    qs = [
        sum((F(f[j]) * F(2, a) ** j for j in range(i + 1))) / (1 << d0) for i in indices
    ]
    check(len(set(qs)) == len(qs), "len(set(qs)) == len(qs)")
    rr = [
        (gv - gu * q) / prod((qj - q for j, qj in enumerate(qs) if i != j))
        for i, q in enumerate(qs)
    ]
    L = lcm(*(x.denominator for x in rr))
    raw = [int(L * x) for x in rr]
    common = gcd(*raw)
    cc = [x // common for x in raw]
    check(gcd(*cc) == 1, "full reciprocal residue content removed")
    kappa = F(L, common)
    for j in range(len(qs) - 2):
        check(
            sum((ci * q**j for ci, q in zip(cc, qs))) == 0,
            "sum((ci * q ** j for ci, q in zip(cc, qs))) == 0",
        )
    image = sum((F(ci) / (M + q) for ci, q in zip(cc, qs)))
    check(
        image == kappa * (gu * M + gv) / prod((M + q for q in qs)),
        "image == kappa * (gu * M + gv) / prod((M + q for q in qs))",
    )
    for x in range(1, len(qs) + 2):
        polynomial = sum(
            (
                F(ci) * prod((F(x) + qj for j, qj in enumerate(qs) if i != j))
                for i, ci in enumerate(cc)
            )
        )
        check(
            polynomial == kappa * (gu * x + gv), "polynomial == kappa * (gu * x + gv)"
        )
    outside = image.denominator
    for prime in (2, a):
        while outside % prime == 0:
            outside //= prime
    emit(
        dict(
            name=name,
            n=n,
            a=a,
            eta=eta,
            Y=Y,
            d0=d0,
            M=M,
            E=E,
            source_indices=indices,
            pole_clocks=[vq(M + q) for q in qs],
            chart_direction=[uu, vv],
            reset_polynomial=[gv, gu],
            primitive_source_valuation=vq(gu * M + gv),
            contact_ray=ray,
            contact_ray_v2=c.v2(ray),
            contact_effective_uniform=E - c.v2(ray) - c.v2(gc),
            contact_exact_valuation=vq(value),
            contact_cost_log=log(cost),
            contact_primitive_cost_log=log(cost / F(ray * gc)),
            reciprocal_least_integer_multiplier=L,
            reciprocal_residue_content=common,
            reciprocal_primitive_multiplier=kappa,
            reciprocal_multiplier_v2=vq(kappa),
            reciprocal_residue_bits=max((abs(t).bit_length() for t in cc)),
            reciprocal_nonzero_support=[i for i, t in enumerate(cc) if t],
            reciprocal_image=image,
            reciprocal_image_valuation=vq(image),
            reciprocal_outside=outside,
            reciprocal_paid_log=log(max((abs(t) for t in cc)) * outside),
        )
    )


def run_all():
    for a, eta in [(3, 1), (3, -1), (5, 1)]:
        for n in (6, 12, 24):
            es = [0] * (2 * n + 3)
            es[1] = 2
            es[n] = es[n + 1] = es[2 * n + 1] = 1
            word = [bit for e in es for bit in [0] * e + [1]]
            Y, T = seed(word, a, eta)
            R = Y
            for bit in word:
                check(R > 0 and R % 2 == 1 - bit, "R > 0 and R % 2 == 1 - bit")
                R = a * R // 2 if bit else (R + eta) // 2
            f, clock = c.word_source(word, 2 * n + 1, eta)
            compare("packet", f, clock, n, a, eta, Y, [0, 1, n, n + 1])
    f, clock, _ = c.orbit_source(27, 64)
    for n in (8, 16, 24):
        indices = [0] + [j for j in range(1, 2 * n) if f[j]]
        compare("actual27", f, clock, n, 3, 1, 28, indices)
