"""Distinguish a late rank defect from a leading normal Hankel index."""

import json
import math
from fractions import Fraction
from pathlib import Path
from flint import fmpq_poly, fmpz_mat
from .common import Tape, seed_mod, rank_mod, need, P, Q, R

HERE = Path(__file__).resolve().parent


def run():
    retained = json.loads((HERE.parent / "assets/cyclic_periods.json").read_text())
    result = []
    for fixture in retained:
        m, period = (fixture["m"], fixture["period"])
        ones = sum(period)
        need(len(period) == m and set(period) == {0, 1}, "cyclic input domain")
        need((ones - 9 * m) % R == 0, "periodic coset invisibility")
        f = fmpq_poly(period)
        modulus = fmpq_poly([-1] + [0] * (m - 1) + [1])
        gcd, inv, _ = f.xgcd(modulus)
        need(gcd.degree() == 0, "cyclic invertibility")
        u = [Fraction(str(inv[j])) for j in range(m)]
        c = 1
        for x in [v - u[0] for v in u] + [ones * u[0]]:
            c = math.lcm(c, x.denominator)
        need(c == fixture["least_target_multiplier"], "exact cyclic target order")
        t = ones * (c * u[0] % 1)
        need(t.denominator == 1, "constant row lift")
        coefficients = [t / ones - c * x for x in u]
        need(all((x.denominator == 1 for x in coefficients)), "exact cyclic lift")
        n = 3 * m // 2
        for defect in (n + m - 1, 2 * m):
            bits = [period[j % m] for j in range(n + m)]
            bits[defect] = 1 - bits[defect]
            tape = Tape(bits, e0=-9, delta=1)
            out = tape.analyze(m, n)
            escapes = [
                d for d in out["_recs"] if (d["g"][-1] - 9 * sum(d["g"][:-1])) % R
            ]
            need(escapes, "finite modular escape exists")
            h = [[bits[i + j] for j in range(m + 1)] for i in range(m + 1)]
            leading = int(fmpz_mat(h).det())
            chosen = min(escapes, key=lambda d: d["W"])
            need(
                all(
                    (
                        sum((c * bits[i + s] for i, c in enumerate(chosen["g"][:-1])))
                        == chosen["g"][-1]
                        for s in range(m)
                    )
                ),
                "selected constant columns",
            )
            w = chosen["W"]
            content = math.gcd(chosen["A"], chosen["B"])
            even_content = (content & -content).bit_length() - 1
            primitive = [chosen["A"] // content, chosen["B"] // content]
            precision = 7 * (m + n) - even_content
            surplus = precision - math.log2(abs(primitive[0]) + abs(primitive[1]))
            least_seed = seed_mod([-9 + b for b in bits], P, Q, n + m)
            need(
                primitive[0] * least_seed + primitive[1] != 0,
                "selected nonzero at finite least realizer",
            )
            seed_basis = fmpz_mat([[1, -least_seed], [0, Q ** (n + m)]]).lll()
            prefix_nonzero_surpluses = []
            for j in range(2):
                aa, bb = (int(seed_basis[j, 0]), int(seed_basis[j, 1]))
                need(
                    (aa * least_seed + bb) % Q ** (n + m) == 0,
                    "ordinary prefix lattice",
                )
                if aa * least_seed + bb == 0:
                    continue
                cc = math.gcd(aa, bb)
                ev = (cc & -cc).bit_length() - 1
                prefix_nonzero_surpluses.append(
                    7 * (n + m) - ev - math.log2((abs(aa) + abs(bb)) // cc)
                )
            if defect == n + m - 1:
                need(leading == 0, "late defect is not a leading normal index")
                need(
                    all((d["g"][n] % c == 0 and d["g"][n] != 0 for d in escapes)),
                    "least target multiplier",
                )
                need(
                    R
                    * sum(
                        (
                            abs(a) * P**i * Q ** (n - i)
                            for i, a in enumerate(chosen["g"][:-1])
                        )
                    )
                    + abs(chosen["g"][-1] - 9 * sum(chosen["g"][:-1])) * Q**n
                    >= R * c * P**n,
                    "exact late weighted lower bound",
                )
            else:
                need(leading != 0, "moved defect produces leading normal index")
            row = dict(
                m=m,
                n=n,
                period=period,
                defect=defect,
                ones=ones,
                least_target_multiplier=c,
                multiplier_bits=math.log2(c),
                leading_hankel_nonzero=leading != 0,
                leading_rank_mod23=rank_mod(h, 23),
                escape_W_bits=math.log2(w),
                late_lower_W_bits=math.log2(R * c) + n * math.log2(P / Q),
                raw_threshold_bits=7 * m,
                content_bits=math.log2(content),
                even_content_bits=even_content,
                primitive_surplus=surplus,
                primitive_A_is_unit=abs(primitive[0]) == 1,
                prefix_least_realizer_bits=out["seed_min_bits"],
                ordinary_prefix_nonzero_surpluses=prefix_nonzero_surpluses,
            )
            result.append(row)
    return result
