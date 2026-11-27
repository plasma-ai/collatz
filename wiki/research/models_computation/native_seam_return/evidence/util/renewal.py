"""Same-type renewal failures, lower-exponent domains and tuned-order tests."""

import json
from fractions import Fraction as F

from .checks import require
from .decoder import normalize, peel
from .domains import v2, word_labels, word_point
from .fixtures import CONTROLS, cycle_data, odd_step, order2
from .repairs import bits_from_exponents, follow_bits


def same_type(aa, m, c):
    record = normalize(aa, m, c)
    if not record.get("family_match"):
        return None
    ap = record["word"]
    x, _S, D = word_point(aa, m, c)
    n, E, a = (len(aa), sum(aa), aa[-1])
    v = v2(x + c)
    q = E - a
    if v >= q:
        return None
    d = ap[-1] - a - v
    if d <= 0:
        return None
    b = order2(D)
    beta = (E + 1 + b - 1) // b * b
    s = F(c * ((1 << beta) - 1), D)
    sp = (m**n * s - c) / (1 << E)
    require(
        s.denominator == sp.denominator == 1,
        "renewal: s.denominator == sp.denominator == 1",
    )
    require(sp.numerator % 2, "renewal: sp.numerator % 2")
    xp = (x + c) / (1 << v)
    Qp = 1 << E - ap[-1]
    p = (1 << d) * sp
    require((D * p + c).numerator % 2, "renewal: (D * p + c).numerator % 2")
    W = aa[:-2] + [aa[-2] + aa[-1], v]
    start = x + (1 << q) * s
    z, peak = follow_bits(start, bits_from_exponents(W), m, c)
    require(z == xp + Qp * p, "renewal: z == xp + Qp * p")
    changed = ap[:-1] + [d]
    end, peak2 = follow_bits(z, bits_from_exponents(changed), m, c)
    require(
        end == (1 << a + v) * xp + m**n * sp,
        "renewal: end == (1 << a + v) * xp + m ** n * sp",
    )
    newlabels, _, _ = word_labels(ap, m, c)
    cursor = z
    failures = []
    for j in range(1, n):
        cursor, actual_a = odd_step(cursor, m, c)
        require(actual_a == ap[j - 1], "renewal: actual_a == ap[j - 1]")
        Qj = 1 << E - ap[j - 1]
        parameter = (cursor - newlabels[j]) / Qj
        predicted = F(m**j * p, 1 << ap[-1] + sum(ap[: j - 1]))
        require(parameter == predicted, "renewal: parameter == predicted")
        require(parameter.denominator != 1, "renewal: parameter.denominator != 1")
        failures.append(parameter.denominator.bit_length() - 1)
    repeated_parameter = p / (1 << E)
    require(
        repeated_parameter.denominator != 1,
        "renewal: repeated_parameter.denominator != 1",
    )
    return {
        "source_word": aa,
        "decoded_word": ap,
        "source": str(x),
        "decoded_anchor": str(xp),
        "d": d,
        "beta": beta,
        "new_parameter_v2": v2(p),
        "new_seam_unit_v2": 0,
        "native_second_word": changed,
        "endpoint": str(end),
        "start": str(start),
        "endpoint_decreases": end < start,
        "whole_two_block_charge": str(max(peak, peak2)),
        "rotated_parameter_denominator_exponents": failures,
        "repeat_two_parameter_is_integral": False,
    }


def lower_type(aa, m, c):
    x, _S, D = word_point(aa, m, c)
    n, E, a = (len(aa), sum(aa), aa[-1])
    v = v2(x + c)
    q = E - a
    if v >= q:
        return []
    xp = (x + c) / (1 << v)
    rows = []
    for r in range(1, min(E - n, a + v - 1) + 1):
        Ep = E - r
        Dp = (1 << Ep) - m**n
        if c * Dp <= 0:
            rows.append({"r": r, "failure": "wrong sign of cycle denominator"})
            continue
        numerator = Dp * xp / c
        if numerator.denominator != 1:
            decoded = None
            failure = "new affine numerator is nonintegral"
        else:
            decoded, failure = peel(numerator.numerator, n, Ep, m)
            if decoded is not None and decoded[-1] != a + v - r:
                failure = "decoded family width differs"
                decoded = None
        row = {"r": r, "target_type": [n, Ep], "decoded": decoded, "failure": failure}
        if m == 3 and c == 1:
            b = order2(D)
            beta = (E + Ep + 1 + b - 1) // b * b
            s = F((1 << beta) - 1, D)
            sp = (3**n * s - 1) / (1 << E)
            require(
                sp.denominator == 1 and sp.numerator % 2,
                "renewal: sp.denominator == 1 and sp.numerator % 2",
            )
            u = Dp * sp + 1
            require(v2(u) == Ep, "renewal: v2(u) == Ep")
            spp = (3**n * sp - 1) / (1 << Ep)
            require(
                spp.denominator == 1 and spp.numerator % 2 == 0,
                "renewal: spp.denominator == 1 and spp.numerator % 2 == 0",
            )
            require(
                (Dp * spp + 1).numerator % 2 == 1,
                "renewal: (Dp * spp + 1).numerator % 2 == 1",
            )
            require(
                Dp * spp + 1
                == 3**n * (3**n * (1 << beta - E - Ep) - ((1 << r) - 1) * sp),
                "renewal: Dp * spp + 1 == 3 ** n * (3 ** n * (1 << beta - E - Ep) - ((1 << r) - 1) * sp)",
            )
            row.update(
                {
                    "conditional_second_branch_parameter_is_even": True,
                    "available_new_domain_depth": Ep,
                    "beta": beta,
                }
            )
        rows.append(row)
    return rows


def main():
    same, lower, maxima = ([], [], [])
    for name, labels, m, c, _ in CONTROLS:
        xs, aa = cycle_data(labels, m, c)
        for j in range(len(aa)):
            aw = aa[j:] + aa[:j]
            row = same_type(aw, m, c)
            if row is not None:
                row.update({"control": name, "seam": j})
                same.append(row)
            rows = lower_type(aw, m, c)
            if rows:
                lower.append({"control": name, "seam": j, "rows": rows})
        if m == 3 and max(xs) > 1:
            j = xs.index(max(xs))
            v = v2(xs[j] + c)
            y = (xs[j] + c) / (1 << v)
            require(aa[(j - 1) % len(aa)] == 1, "renewal: aa[(j - 1) % len(aa)] == 1")
            require(v == 1, "renewal: v == 1")
            require(y.numerator % 3 == 0, "renewal: y.numerator % 3 == 0")
            maxima.append(
                {
                    "control": name,
                    "maximum": str(xs[j]),
                    "normalized_neighbor": str(y),
                    "incoming_exponent": 1,
                    "neighbor_divisible_by_three": True,
                }
            )
    for aa in [[1, 2, 1, 2, 3, 2], [1, 2, 1, 1, 1, 5, 2]]:
        same.append(same_type(aa, 3, 1))
        lower.append({"source_word": aa, "rows": lower_type(aa, 3, 1)})
    boundaries = {
        "n_range": [2, 32],
        "E_range": "n..2n with D>0",
        "beta_equals_E": [],
        "beta_equals_E_plus_lower_E": [],
        "types_tested": 0,
        "lower_types_tested": 0,
    }
    for n in range(2, 33):
        for E in range(n, 2 * n + 1):
            D = (1 << E) - 3**n
            if D <= 0:
                continue
            boundaries["types_tested"] += 1
            if ((1 << E) - 1) % D == 0:
                boundaries["beta_equals_E"].append([n, E, D])
            for Ep in range(n, E):
                Dp = (1 << Ep) - 3**n
                if Dp <= 0:
                    continue
                boundaries["lower_types_tested"] += 1
                if ((1 << E + Ep) - 1) % D == 0:
                    boundaries["beta_equals_E_plus_lower_E"].append([n, E, Ep, D])
    print(
        json.dumps(
            {
                "same_type_native_blocks": same,
                "lower_type_attempts": lower,
                "maximum_anchor_obstruction": maxima,
                "tuned_boundary_first_test": boundaries,
            },
            indent=2,
        )
    )
