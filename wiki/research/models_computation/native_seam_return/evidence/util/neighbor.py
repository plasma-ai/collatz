"""Native binary-neighbor branches, whole heights and lost source closure."""

import json
from fractions import Fraction as F

from .checks import require
from .domains import v2, word_labels, word_point
from .fixtures import CONTROLS, cycle_data, order2
from .repairs import bits_from_exponents, follow_bits


def main():
    rows = []
    for name, labels, m, c, _ in CONTROLS:
        xs, aa = cycle_data(labels, m, c)
        n, E = (len(xs), sum(aa))
        D = (1 << E) - m**n
        b = order2(D)
        for j in range(n):
            rot, aw = (xs[j:] + xs[:j], aa[j:] + aa[:j])
            a = aw[-1]
            q = E - a
            Q = 1 << q
            v = v2(rot[0] + c)
            if v >= q:
                rows.append(
                    {
                        "source": name,
                        "seam": j,
                        "eligible": False,
                        "reason": "v >= q",
                        "v": v,
                        "q": q,
                    }
                )
                continue
            k = (E + b - 1) // b
            beta = k * b
            s = F(c * ((1 << beta) - 1), D)
            require(s.denominator == 1, "neighbor: s.denominator == 1")
            z = rot[0] + s * Q
            xstar = (rot[0] + c) / (1 << v)
            Qstar = Q // (1 << v)
            sstar = s - c * (1 << beta - E)
            require(
                sstar.denominator == 1 and sstar > 0,
                "neighbor: sstar.denominator == 1 and sstar > 0",
            )
            require(
                D * sstar + c == c * m**n * (1 << beta - E),
                "neighbor: D * sstar + c == c * m ** n * (1 << beta - E)",
            )
            awstar = aw[:-2] + [aw[-2] + aw[-1], v]
            endpoint, peak = follow_bits(z, bits_from_exponents(awstar), m, c)
            require(
                endpoint == xstar + Qstar * sstar,
                "neighbor: endpoint == xstar + Qstar * sstar",
            )
            require(endpoint > 0, "neighbor: endpoint > 0")
            require(c != 1 or endpoint < z, "neighbor: c != 1 or endpoint < z")
            require(c != 1 or sstar < s, "neighbor: c != 1 or sstar < s")
            require(c != -1 or sstar > s, "neighbor: c != -1 or sstar > s")
            theta, Snew, _Dnew = word_point(awstar, m, c)
            require(
                c * Snew == D * rot[0] + c * ((1 << E) - Q),
                "neighbor: c * Snew == D * rot[0] + c * ((1 << E) - Q)",
            )
            candidate_positive = theta > 0
            if c == 1:
                require(
                    theta < rot[0] and candidate_positive,
                    "neighbor: theta < rot[0] and candidate_positive",
                )
                yy, _, _ = word_labels(awstar, m, c)
                require(
                    all((y < old for y, old in zip(yy, rot))),
                    "neighbor: all((y < old for y, old in zip(yy, rot)))",
                )
                require(
                    max(m * y + c for y in yy) < max(m * y + c for y in rot),
                    "neighbor: max((m * y + c for y in yy)) < max((m * y + c for y in rot))",
                )
                if m == 3:
                    require(
                        any(a != 2 for a in awstar),
                        "neighbor: any((a != 2 for a in awstar))",
                    )
                    require(set(yy) != {F(1)}, "neighbor: set(yy) != {F(1)}")
            defect = D * xstar - c * word_point(aw, m, c)[1]
            require(
                defect == D * (xstar - rot[0]),
                "neighbor: defect == D * (xstar - rot[0])",
            )
            require(
                (defect == 0) == (xstar == rot[0]),
                "neighbor: (defect == 0) == (xstar == rot[0])",
            )
            rows.append(
                {
                    "source": name,
                    "seam": j,
                    "eligible": True,
                    "beta": beta,
                    "v": v,
                    "q": q,
                    "x_star": str(xstar),
                    "Q_star": Qstar,
                    "s_star_bits": sstar.numerator.bit_length(),
                    "parameter_decreases": sstar < s,
                    "endpoint_decreases": endpoint < z,
                    "peak_bits": peak.numerator.bit_length(),
                    "candidate_word": awstar,
                    "candidate": str(theta),
                    "candidate_integral": theta.denominator == 1,
                    "old_closure_defect": str(defect),
                }
            )
    print(json.dumps(rows, indent=2))
