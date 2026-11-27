"""Positive even powers and joint source/content weights on complete prefixes."""

from fractions import Fraction as F
from math import gcd, log2, prod
from .checking import require
from .fixtures import base_fixtures, lower_fixtures
from .lower_moments import add, evaluate, primitive, vq
from .prefix_costs import full_lift, logq, power, scaled, vp


def test(f, degree, weight=1, aligned=False):
    k = len(f["Q"]) - 1
    s, t = (k - 1, k)
    forms = [primitive([b, f["multiplier"] ** ss])[0] for b, ss in zip(f["B"], f["S"])]
    u, v = (forms[s], forms[t])
    delta = u[1] * v[0] - v[1] * u[0]
    shift = (f["N"][t] - f["N"][s]) * degree if aligned else 0
    raw = add(scaled(power(u, degree), 2**shift), scaled(power(v, degree), weight))
    g, content = primitive(raw)
    require(degree * delta % content == 0, "coprime-weight derivative content divisor")
    cp, cc, image, kappa = full_lift(f, g)
    nu = vq(evaluate(g, f["M"]))
    height = sum((abs(x) for x in g))
    if weight == 1 and (not aligned):
        require(vq(content) == 1, "unweighted binary content")
        require(content % 3 != 0, "unweighted ternary content absent")
        require(nu == degree * f["N"][s] - 1, "unweighted source precision")
        require(
            F(2**nu, height)
            <= F(
                f["M"] ** degree * degree * f["A"][s],
                2 ** (degree * (f["N"][t] - f["N"][s])),
            ),
            "uniform adjacent-power gain bound",
        )
        expected_pole = [
            degree * f["N"][j] if j < s else degree * f["N"][s] - 1
            for j in range(k + 1)
        ]
        require(
            [vq(evaluate(g, -q)) for q in f["Q"]] == expected_pole,
            "original-pole binary valuations",
        )
        weights = [sum(f["N"][:i]) + (k - i) * f["N"][i] for i in range(k + 1)]
        require(
            vq(cp) == max(0, *(x - y for x, y in zip(weights, expected_pole))),
            "exact binary residue price",
        )
        if degree >= k - 1:
            require(vq(cp) == 0, "largest-even-degree binary price removed")
        mandatory = []
        for p in range(3, 1000, 2):
            if any((p % q == 0 for q in range(3, int(p**0.5) + 1, 2))) or p == 3:
                continue
            if (p - 1) // gcd(degree, p - 1) % 2:
                require(vp(content, p) == 0, "inert prime absent from content")
                predicted = []
                for i, q in enumerate(f["Q"]):
                    ng = degree * min(vp(evaluate(u, -q), p), vp(evaluate(v, -q), p))
                    require(
                        vp(evaluate(g, -q), p) == ng, "inert prime exact pole valuation"
                    )
                    w = sum((vp(q - qq, p) for j, qq in enumerate(f["Q"]) if i != j))
                    predicted.append(w - ng)
                price = max(0, *predicted)
                require(vp(cp, p) == price, "inert prime exact residue price")
                if price:
                    mandatory.append((p, price))
        forced = prod((p**a for p, a in mandatory))
    else:
        mandatory = []
        forced = 1
    return dict(
        name=f["name"],
        source=f["M"],
        N=f["N"],
        degree=degree,
        weight=weight,
        aligned=aligned,
        primitive=g,
        content=content,
        determinant=delta,
        source_value=str(evaluate(g, f["M"])),
        valuation=nu,
        high_source=nu >= f["N"][-1],
        height=height,
        gain_log2=(nu - log2(height)) / degree,
        multiplier=cp,
        multiplier_v2=vq(cp),
        multiplier_bits=cp.bit_length(),
        kappa=str(kappa),
        residues=cc,
        residue_bits=max((abs(x).bit_length() for x in cc)),
        image=str(image),
        image_log2=logq(image),
        image_v2=vq(image),
        first_residue=cc[0],
        first_residue_bits=abs(cc[0]).bit_length(),
        mandatory_inert_factors_below_1000=mandatory,
        mandatory_inert_bits=forced.bit_length(),
        primitive_gain_ratio=str(F(2**nu, height)),
        individual_gains=[f["N"][j] - log2(sum(forms[j])) for j in (s, t)],
    )


def run():
    fixtures = lower_fixtures(base_fixtures())
    rows = []
    for f in fixtures:
        k = len(f["Q"]) - 1
        for degree in sorted({2, 2 * (k // 2)}):
            for weight, aligned in ((1, False), (7, False), (1, True), (7, True)):
                rows.append(test(f, degree, weight, aligned))
        degree = 2 * (k // 2)
        forms = [
            primitive([b, f["multiplier"] ** ss])[0] for b, ss in zip(f["B"], f["S"])
        ]
        u, v = forms[-2:]
        delta = u[1] * v[0] - v[1] * u[0]
        outside = abs(delta)
        for p in (2, 3):
            while outside % p == 0:
                outside //= p
        n_s, n_t = f["N"][-2:]
        su = int(evaluate(u, f["M"])) // 2**n_s
        sv = int(evaluate(v, f["M"])) // 2**n_t
        A = 2 ** (degree * (n_t - n_s))
        for J in (1, 8, 24):
            modulus = 2**J
            target2 = (
                -pow(su, degree, modulus)
                * pow(pow(sv, degree, modulus), -1, modulus)
                % modulus
            )
            targetodd = (
                -A
                * pow(u[1], degree, outside)
                * pow(pow(v[1], degree, outside), -1, outside)
                % outside
                if outside > 1
                else 0
            )
            weight = (
                target2
                + modulus
                * ((targetodd - target2) * pow(modulus, -1, outside) % outside)
                if outside > 1
                else target2
            )
            if weight == 0:
                weight = modulus * outside
            row = test(f, degree, weight, True)
            require(
                row["content"] % outside == 0, "CRT forced full outside-six content"
            )
            require(
                row["valuation"] >= degree * n_t + J - vq(row["content"]),
                "CRT forced source precision after content",
            )
            row.update(
                weight_selection="source_and_content_CRT",
                extra_source_bits=J,
                forced_odd_content=outside,
            )
            rows.append(row)
    return rows
