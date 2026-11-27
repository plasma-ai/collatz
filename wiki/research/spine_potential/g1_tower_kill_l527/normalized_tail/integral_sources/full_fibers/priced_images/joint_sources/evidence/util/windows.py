"""Exact finite checks of windows.

Uses the shared non-removable Checker. Finite tests do not prove cofinal price escape."""

from __future__ import annotations

from fractions import Fraction

from .checks import ck
from .lattice import evaluated_image, joint_kernel, positive_price, thue_components, v2


def orbit_cylinders(seed, offset, length=256):
    states = [seed]
    odd = [0]
    carries = [0]
    for k in range(length + 64):
        x = states[-1]
        if x % 2:
            states.append((3 * x + offset) // 2)
            odd.append(odd[-1] + 1)
            carries.append(3 * carries[-1] + offset * (1 << k))
        else:
            states.append(x // 2)
            odd.append(odd[-1])
            carries.append(carries[-1])
        ck(
            (1 << k + 1) * states[-1] == 3 ** odd[-1] * seed + carries[-1],
            "(1 << k + 1) * states[-1] == 3 ** odd[-1] * seed + carries[-1]",
        )
    depths = [v2(x + offset) for x in states]
    score = [3 * d - 2 * k for k, d in enumerate(depths)]
    future = []
    best = -(10**20)
    for s in reversed(score):
        best = max(best, s)
        future.append(best)
    future.reverse()
    records = [k for k in range(length) if score[k] == future[k]]
    max_precision = 0
    count = 0
    for k in range(length):
        d = depths[k]
        if d == 0:
            continue
        end = k + d
        ck(end < len(states), "end < len(states)")
        modulus = 1 << end
        peak = -(carries[k] + offset * (1 << k)) * pow(3, -odd[k], modulus) % modulus
        prefix = -carries[end] * pow(3, -odd[end], modulus) % modulus
        ck(peak == prefix == seed % modulus, "peak == prefix == seed % modulus")
        modulus2 = modulus * 2
        exact = (
            ((1 << end) - carries[k] - offset * (1 << k))
            * pow(3, -odd[k], modulus2)
            % modulus2
        )
        prefix2 = -carries[end + 1] * pow(3, -odd[end + 1], modulus2) % modulus2
        ck(exact == prefix2 == seed % modulus2, "exact == prefix2 == seed % modulus2")
        count += 1
        max_precision = max(max_precision, end + 1)
    for k, kp in zip(records, records[1:]):
        ck(2 * (kp - k - 1) <= 3 * depths[kp], "2 * (kp - k - 1) <= 3 * depths[kp]")
        ck(
            all((score[j] < score[kp] for j in range(k + 1, kp))),
            "all((score[j] < score[kp] for j in range(k + 1, kp)))",
        )
    return dict(
        seed=seed,
        offset=offset,
        cylinders=count,
        finite_record_pairs=max(0, len(records) - 1),
        max_precision=max_precision,
    )


def rational_ceilings():
    records = []
    for alpha in (
        Fraction(-8),
        Fraction(-28),
        Fraction(-8, 5),
        Fraction(1),
        Fraction(0),
    ):
        samples = []
        for w in (4, 8, 16, 32, 64):
            modulus = 1 << w
            residue = alpha.numerator * pow(alpha.denominator, -1, modulus) % modulus
            price, point = positive_price(residue, modulus)
            if alpha < 0:
                a, b = (-alpha.numerator, alpha.denominator)
                value = a * point[0] + b * point[1]
                ck(
                    value > 0 and value % modulus == 0,
                    "value > 0 and value % modulus == 0",
                )
                ck(
                    modulus <= value <= max(a, b) * price,
                    "modulus <= value <= max(a, b) * price",
                )
            else:
                ck(
                    price <= alpha.numerator + alpha.denominator,
                    "price <= alpha.numerator + alpha.denominator",
                )
            samples.append(dict(W=w, price=str(price), point=list(map(str, point))))
        records.append(dict(alpha=str(alpha), samples=samples))
    total = 0
    for y in range(1, 65):
        for w in range(1, 17):
            modulus = 1 << w
            if modulus >= y * y:
                price, _ = positive_price(-y % modulus, modulus)
                ck(
                    price == modulus // y + modulus % y,
                    "price == modulus // y + modulus % y",
                )
                total += 1
    return dict(controls=records, stabilised_integer_formula_cases=total)


def refinement_zero():
    out = []
    for degree, contact in ((32, 56), (64, 112), (187, 264)):
        blocks = 32
        parts, c = thue_components(contact, blocks)
        ck(
            all((sum((bool(a) for a in part)) <= 1 for part in parts)),
            "all((sum((bool(a) for a in part)) <= 1 for part in parts))",
        )
        support = [p for p, a in enumerate(c) if a]
        cover = [
            next((p for p in support if degree + 1 <= p + t < contact))
            for t in range(degree + 1)
        ]
        ck(len(cover) == degree + 1, "len(cover) == degree + 1")
        kernel = joint_kernel(parts, degree, contact)
        ck(kernel.nrows() == 0, "kernel.nrows() == 0")
        out.append(
            dict(
                D=degree,
                L=contact,
                blocks=blocks,
                support_size=len(support),
                isolated_coefficients=len(cover),
                source_rank=0,
            )
        )
    return out


def literal_seven_components():
    parts = [[0] * 256 for _ in range(2)]
    x, p, gclock, j = (7, 0, 0, 0)
    while p < 256:
        d = v2(x + 1)
        exit_value = 3**d * (x + 1 >> d) - 1
        g = v2(exit_value)
        next_x = exit_value >> g
        parts[j % 2][p] = ((1 << g) - 1) * (1 << gclock)
        p += v2(next_x + 1)
        gclock += g
        x = next_x
        j += 1
    ck(
        1 + sum(map(sum, parts)) == 1 << gclock,
        "1 + sum(map(sum, parts)) == 1 << gclock",
    )
    xi = Fraction(2, 3)
    values = [
        xi**3 * (1 + 56 * xi**2 + 128 * xi**4 / (1 - 4 * xi**2)),
        xi**3 * (6 * xi + 64 * xi**3 / (1 - 4 * xi**2)),
    ]
    ck(
        values == [Fraction(-1112, 567), Fraction(-3424, 567)],
        "values == [Fraction(-1112, 567), Fraction(-3424, 567)]",
    )
    ck(sum(values) == -8, "sum(values) == -8")
    records = []
    for part, alpha in zip(parts, values):
        record = evaluated_image([part], part, 8, 16, shift=3)
        ck(record["value_rank"] == 1, "record['value_rank'] == 1")
        k = joint_kernel([part], 8, 16)
        for row in k.tolist():
            u = 3**3 * sum((int(row[t]) * 2**t * 3 ** (8 - t) for t in range(9)))
            v = 2**3 * sum(
                (
                    int(row[t]) * part[p] * 2 ** (p + t) * 3 ** (8 - p - t)
                    for t in range(9)
                    for p in range(9 - t)
                )
            )
            ck(v == alpha * u, "v == alpha * u")
        records.append(dict(alpha=str(alpha), **record))
    return dict(
        seed=7,
        shift=3,
        components=records,
        full_compatible_bank=8,
        positive_component_cone_empty=True,
        root_retained=True,
    )


def run():
    out = dict(
        cylinders=[
            orbit_cylinders(seed, offset)
            for offset in (1, 5, 7)
            for seed in (7, 27, 837799)
        ],
        rational_ceilings=rational_ceilings(),
        binary_refinement=refinement_zero(),
        literal_seven=literal_seven_components(),
    )
    return out
