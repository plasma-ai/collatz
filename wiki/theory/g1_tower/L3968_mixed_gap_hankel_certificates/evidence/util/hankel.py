"""Finite exact reconstruction of the polynomial specified in L3968."""

import math
import sys
from pathlib import Path

from flint import ctx, fmpq_mat, fmpq_poly
from flint import fmpq as Q

ROOT = Path(__file__).resolve().parents[6]
sys.path.insert(
    0, str(ROOT / "wiki/theory/g1_tower/L3966_periodic_source_quotient/evidence/util")
)
sys.path.insert(
    0, str(ROOT / "wiki/theory/g1_tower/L3967_mixed_gap_certificates/evidence/util")
)
import macro_theta as mt  # noqa: E402

ctx.threads = 1


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def vp_int(x, p):
    x = abs(int(x))
    require(x != 0, "finite valuation requires nonzero input")
    power, exponent = p, 1
    powers = []
    while x % power == 0:
        powers.append((power, exponent))
        power *= power
        exponent *= 2
    result = 0
    for power, exponent in reversed(powers):
        if x % power == 0:
            x //= power
            result += exponent
    return result


def vp(x, p):
    x = Q(x)
    return vp_int(x.p, p) - vp_int(x.q, p)


def terms(params, count, defect=False):
    values = mt.grouped_terms(params, count)
    total = 0
    for i in range(count):
        total += (i.bit_count() % 2) if defect else 0
        values[i] *= Q(2, params["multiplier"]) ** total
    return values


def interpolation(values):
    row = values[:]
    result = fmpq_poly([])
    basis = fmpq_poly([1])
    for j in range(len(values)):
        result += basis * row[0]
        row = [row[i + 1] - row[i] for i in range(len(row) - 1)]
        basis = basis * fmpq_poly([-j, 1]) / Q(j + 1)
    return result


def expected_tail(params, degree):
    nodes = []
    for ell in range(degree):
        for u in range(2):
            alpha = params["zs"][u] * params["q"] ** ell
            omega = (
                params["coeff"][u]
                * params["zs"][u] ** ell
                * params["q"] ** (ell * (ell - 1) // 2)
            )
            nodes.append((vp(alpha, 2), vp(omega, 2)))
    nodes.sort()
    require(
        all(nodes[i][0] < nodes[i + 1][0] for i in range(len(nodes) - 1)),
        "distinct ordered node valuations",
    )
    require(
        all(nodes[i][1] < nodes[i + 1][1] for i in range(len(nodes) - 1)),
        "increasing ordered weight valuations",
    )
    return sum(t[1] + 2 * (degree - 1 - j) * t[0] for j, t in enumerate(nodes[:degree]))


def construct(degree, h=6, defect=False, multiplier=3):
    params = mt.parameters(h=h, multiplier=multiplier)
    q = params["q"]
    values = terms(params, 2 * degree, defect)
    heads = [Q(0)]
    for value in values:
        heads.append(heads[-1] + value)
    scales = [q ** (-k * (k - 1) // 2) for k in range(2 * degree)]

    def determinant(X):
        sequence = [scale * (X - head) for scale, head in zip(scales, heads)]
        return fmpq_mat(
            degree,
            degree,
            [sequence[i + j] for i in range(degree) for j in range(degree)],
        ).det()

    poly = interpolation([determinant(Q(j)) for j in range(degree + 1)])
    require(poly.degree() == degree, "full polynomial degree")
    require(
        poly(Q(degree + 2)) == determinant(Q(degree + 2)), "extra interpolation point"
    )
    exponent2 = degree * (degree - 1) * (4 * degree - 5) // 6
    slope = params["beta"] + (1 if defect else 0) - params["lam"]
    intercept = 3 * params["n0"] - slope
    exponent_odd = (
        slope * degree * (degree - 1) + intercept * degree + max(-intercept, 0)
    )
    clear = 2 ** (params["kappa"] * exponent2) * multiplier**exponent_odd
    raw_q = [x * clear for x in poly]
    require(all(x.q == 1 for x in raw_q), "all coefficients cleared")
    raw = list(map(int, raw_q))
    content = math.gcd(*raw)
    require(
        content % 2 == 1 and raw[-1] % 2 == 1,
        "full content odd and odd leading coefficient",
    )
    primitive = fmpq_poly([x // content for x in raw])
    tail_prediction = expected_tail(params, degree)
    if multiplier == 3 and h == 6 and not defect:
        n = degree // 2
        require(degree == 2 * n, "even degree in the stated family")
        require(
            tail_prediction == (110 * n**3 + 981 * n**2 - 455 * n) // 6,
            "closed tail valuation formula",
        )
        require(
            exponent_odd == 22 * degree**2 - 29 * degree + 7,
            "closed odd denominator formula",
        )
        require(
            9 * exponent2 + exponent_odd == 48 * n**3 + 34 * n**2 - 43 * n + 7,
            "closed height exponent",
        )
        require(
            params["coeff"][1] / (1 - params["zs"][1]) < 27,
            "rational bound on the real source sum",
        )
        height_bound = (
            math.factorial(degree) * 28**degree * 3 ** (9 * exponent2 + exponent_odd)
        )
        require(sum(abs(x) for x in raw) <= height_bound, "raw coefficient norm bound")
    bits = params["kappa"] * exponent2 + tail_prediction + 40
    count = 2 * degree + 2
    while params["kappa"] * (count * (count - 1) // 2) + params["w"] * count < bits:
        count += 1
    source_terms = terms(params, count + 2, defect)
    modulus = 1 << bits
    F = sum(int(x.p) * pow(int(x.q), -1, modulus) for x in source_terms) % modulus
    value = primitive(F)
    require(value.q == 1 and value != 0, "nonzero integral polynomial evaluation")
    precision = vp_int(value.p, 2)
    if not defect:
        require(
            precision == params["kappa"] * exponent2 + tail_prediction,
            "exact source valuation",
        )
    ds, gs, _ = mt.word(
        count + 3, h=h, defect=(lambda i: i.bit_count() % 2) if defect else None
    )
    source = mt.pc.qh.source_residue(ds, gs, bits + params["d0"], multiplier=multiplier)
    state = (multiplier - 2) * source + 1
    require(state % (1 << params["d0"]) == 0, "original state depth")
    bank_F = (-(multiplier ** params["d0"]) * (state // (1 << params["d0"]))) % modulus
    require(bank_F == F, "independent ordinary-letter source")
    scale = Q(multiplier, 2) ** params["d0"]
    substitution = fmpq_poly([-scale, -(multiplier - 2) * scale])
    original = primitive(substitution) * 2 ** (params["d0"] * degree)
    require(all(x.q == 1 for x in original), "complete original-source clearing")
    integers = [int(x) for x in original]
    original_content = math.gcd(*integers)
    integers = [x // original_content for x in integers]
    px = fmpq_poly(integers)
    original_precision = precision + params["d0"] * degree - vp_int(original_content, 2)
    require(
        vp_int(px(source).p, 2) == original_precision, "exact primitive original value"
    )
    norm = sum(abs(x) for x in integers)
    result = dict(
        degree=degree,
        h=h,
        defect=defect,
        multiplier=multiplier,
        tail_valuation=precision - params["kappa"] * exponent2,
        predicted_tail_valuation=tail_prediction,
        clear2=params["kappa"] * exponent2,
        clear_odd=exponent_odd,
        content_bits=math.log2(content),
        original_content_bits=math.log2(original_content),
        original_content2=vp_int(original_content, 2),
        H=original_precision,
        norm_bits=math.log2(norm),
        gain=original_precision - math.log2(norm),
        gain_per_degree=(original_precision - math.log2(norm)) / degree,
    )
    if multiplier == 3:
        pulled = px(fmpq_poly([Q(19, 16), Q(27, 16)])) * 16**degree
        require(all(x.q == 1 for x in pulled), "complete prefix clearing")
        pull_ints = [int(x) for x in pulled]
        pull_content = math.gcd(*pull_ints)
        pull_ints = [x // pull_content for x in pull_ints]
        pull_bits = bits + params["d0"] + 4
        original_source = ((16 * source - 19) * pow(27, -1, 1 << pull_bits)) % (
            1 << pull_bits
        )
        pull_precision = original_precision + 4 * degree - vp_int(pull_content, 2)
        pull_value = fmpq_poly(pull_ints)(original_source)
        require(vp_int(pull_value.p, 2) == pull_precision, "prefix exact nonzero value")
        result["prefix_gain_per_degree"] = (
            pull_precision - math.log2(sum(abs(x) for x in pull_ints))
        ) / degree
        # Sign transport is checked on the very same full source chart.
        minus_source = mt.pc.qh.source_residue(ds, gs, bits + params["d0"], eta=-1)
        signed = px(fmpq_poly([0, -1]))
        require(
            vp_int(signed(minus_source).p, 2) == original_precision,
            "signed original polynomial value",
        )
    return result


def controls():
    require(
        mt.pc.qh.source_residue([4, 3] * 50, [1, 3] * 50, 180, eta=-1) == 17,
        "actual signed seventeen cycle",
    )
    require(
        mt.pc.qh.source_residue([2] * 100, [3] * 100, 180, multiplier=5) == 1,
        "actual multiplier-five cycle",
    )
    for seed in (1, 7, 9, 17):
        require(
            (Q(9, 4096) * (seed - 7) == 0) == (seed == 7),
            "actual seed-seven zero retained",
        )
