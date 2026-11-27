"""Exact profile-lattice construction and checks; reductions are upper bounds."""

from __future__ import annotations
import contextlib
import io
import json
import math
import sys
from pathlib import Path
from fractions import Fraction
from flint import fmpq_mat, nmod_mat
from common import (
    ASSETS,
    OUTPUT,
    P,
    Pricer,
    fmpz_mat,
    l1,
    phi_bits,
    poly_kernel_ok,
    window_ok,
    system,
    require,
    credit,
    tail_cert,
    bits_for,
    from_vector,
    reduce_affine,
    encode,
    prefix_data,
    el,
)

HERE = ASSETS

from weighted_points import point_matrix, profile_pair


def decode(row):
    out = []
    for terms in row:
        coeffs = [0] * (max((int(e) for e, c in terms), default=-1) + 1)
        for e, c in terms:
            coeffs[int(e)] = int(c)
        out.append(P(coeffs))
    return out


def point_replay():
    count = 0
    cases = 0
    for path in sorted(HERE.glob("point*.json")):
        data = json.loads(path.read_text())
        if "point_rows" not in data or "metadata" not in data:
            continue
        n, t, base, bits = data["n"], data["t"], data["base"], data["prefix"]
        require(n >= 2 and t >= 0 and base in (3, 5), "Native fixture parameters")
        require(
            len(bits) >= 9 * n + 1 and set(bits) <= {0, 1},
            "Complete fixed binary prefix",
        )
        require(
            len(data["rows"])
            == len(data["metadata"])
            == len(data["originals"])
            == n + 1,
            "Every complete kernel direction has a lift and originals",
        )
        b = base * base
        A, o, s = point_matrix(n, bits, b)
        H, U = A.transpose().hnf(transform=True)
        require(
            U * A.transpose() == H and abs(U.det()) == 1, "Replay complete point kernel"
        )
        null = [i for i in range(H.nrows()) if not any(H[i, j] for j in range(n))]
        K = fmpz_mat([[U[i, k] for k in range(2 * n + 1)] for i in null])
        Z = fmpz_mat(data["point_rows"])
        require(
            K.hnf() == Z.hnf(), "Retained point rows span the saturated integer lattice"
        )
        require(A * Z.transpose() == fmpz_mat(n, n + 1), "Every point equation")
        pr = Pricer(n, t, bits)
        ph = phi_bits(n, bits)
        pairs = []
        for i, encoded in enumerate(data["rows"]):
            R = decode(encoded)
            D = max(p.degree() for p in R)
            require(window_ok(n, t, R), "Both literal coefficient windows")
            rv = pr.rv(R, base, D)
            for k in range(2 * n + 1):
                require(
                    rv[k] * b ** (s[k] + t) == 8 ** o[k] * int(Z[i, k]) * b**D,
                    "Exact integral specialization preimage",
                )
            for ii in range(1, n + 1):
                lows = min(ph[ii - k] for k in range(2 * n + 1))
                highs = max(ph[ii - k] for k in range(2 * n + 1))
                require(
                    sum(
                        rv[k] * 8 ** (ph[ii - k] - lows) * b ** (highs - ph[ii - k])
                        for k in range(2 * n + 1)
                    )
                    == 0,
                    "Direct native evaluated equation",
                )
            pair = profile_pair(pr, R, base)
            require(list(pair) == data["originals"][i], "Full original pair retained")
            md = data["metadata"][i]
            require(l1(R) == md["H"], "Complete coefficient height")
            F = max(
                Fraction(abs(int(Z[i, k])), b ** (s[k] - o[k] + t))
                for k in range(2 * n + 1)
            )
            require(F == Fraction(*md["F"]), "Complete weighted point norm")
            require(
                poly_kernel_ok(n, ph, R) == md["polynomial_kernel"],
                "Polynomial supplier distinction",
            )
            require(
                pr.native(R, base)[2] == md["native_surplus"],
                "Full native denominator price",
            )
            pairs.append(list(pair))
            count += 1
        require(fmpz_mat(pairs).rank() == 2, "Two independent original directions")
        for indices in (data["best_pair"], data["weighted_best_pair"]):
            a, c = [pairs[i] for i in indices]
            require(a[0] * c[1] - a[1] * c[0] != 0, "Recorded pair independence")
        cases += 1
    for base in (3, 5):
        tag = "" if base == 3 else str(base)
        d0 = json.loads((HERE / f"point{tag}_expensive_10_0.json").read_text())
        d2 = json.loads((HERE / f"point{tag}_expensive_10_2.json").read_text())
        require(
            d0["point_rows"] == d2["point_rows"],
            "Cutoff-independent complete point lattice",
        )
        require(
            d0["originals"] == d2["originals"],
            "Uniform original map cancels the cutoff homothety",
        )
    require(
        (cases, count) == (22, 210),
        "All 22 native lattices and 210 full lifts retained",
    )
    return cases, count


def residual_replay():
    count = 0
    for path in sorted(HERE.glob("residual_sections_*.json")):
        data = json.loads(path.read_text())
        n, t, bits = data["n"], data["t"], data["prefix"]
        pr = Pricer(n, t, bits)
        ph = phi_bits(n, bits)
        eff = Fraction(*data["effective_factor_sq"])
        for section in data["sections"]:
            R = decode(section["row"])
            require(
                window_ok(n, t, R) and poly_kernel_ok(n, ph, R),
                "Residual full polynomial equations",
            )
            require(l1(R) == section["H"], "Residual actual full lift height")
            require(
                [int(R[k][e]) for k, e in data["free_positions"]]
                == section["free_vector"],
                "Residual vector is the retained full preimage restriction",
            )
            F = max(abs(x) for x in section["free_vector"])
            require(
                F == section["F"] and section["H"] ** 2 <= eff * F * F,
                "Exact real conditioning price",
            )
            require(
                list(pr.profile_pair(R)) == section["originals"],
                "Residual complete original pair",
            )
            require(
                pr.native(R, 3)[2] == section["native3"]
                and pr.native(R, 5)[2] == section["native5"] < 0,
                "Residual native three and native five",
            )
            B = data["B"]
            chi = 0
            for k, p in enumerate(R):
                for e in range(p.degree() + 1):
                    m = 3 * (e + ph[n + 1 - k])
                    den = 2 ** max(0, B - m)
                    require(
                        int(p[e]) % den == 0, "Every weighted coefficient congruence"
                    )
                    if m <= B:
                        chi += int(p[e]) // den
            require(chi == section["chi"] and chi % 2, "Residual odd character")
            count += 1
    return count


if __name__ == "__main__":
    cases, points = point_replay()
    residuals = residual_replay()
    print(
        json.dumps(
            dict(
                point_lattices=cases,
                integral_point_rows=points,
                residual_coset_rows=residuals,
                cutoff_homotheties=2,
            )
        ),
        flush=True,
    )
