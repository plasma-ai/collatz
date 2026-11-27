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

from weighted_points import point_matrix, digits, profile_pair


def lift(z, n, base):
    _, o, s = point_matrix(n, [0] * (9 * n + 2), base * base)
    R = [
        P([0] * o[k] + list(digits(z[k], s[k] - o[k], base * base).coeffs()))
        for k in range(2 * n + 1)
    ]
    require(window_ok(n, 0, R), "Full lifted windows")
    return R


def norm(z, o, s, b):
    return max(Fraction(abs(z[k]), b ** (s[k] - o[k])) for k in range(len(z)))


def descend(z, n, bits, base):
    b = base * base
    A, o, s = point_matrix(n, bits, b)
    require(A * fmpz_mat([[v] for v in z]) == fmpz_mat(n, 1), "Input full point kernel")
    pr = Pricer(n, 0, bits)
    R = lift(z, n, base)
    require(profile_pair(pr, R, base) == (0, 0), "Both original coordinates vanish")
    D = max(s)
    r = [8 ** o[k] * z[k] * b ** (D - s[k]) for k in range(2 * n + 1)]
    a = 2 ** (24 * n + 7)
    c = base ** (16 * n + 5)
    deg = max(k for k, v in enumerate(r) if v)
    require(deg >= 1, "A nonzero constant cannot vanish at the positive rational root")
    S = [0] * (2 * n + 1)
    for k in range(deg - 1, -1, -1):
        num = r[k + 1] + a * S[k + 1]
        require(num % c == 0, "Primitive integral root division")
        S[k] = num // c
    require(r[0] == -a * S[0], "Exact constant term of root division")
    require(
        all(r[k] == (c * S[k - 1] if k else 0) - a * S[k] for k in range(2 * n + 1)),
        "Every polynomial coefficient of common-factor division",
    )
    new = []
    for k in range(2 * n + 1):
        numerator = 2 ** (3 * n) * S[k] * b ** s[k]
        denominator = b**D * 8 ** o[k]
        require(
            numerator % denominator == 0,
            "All restored two-adic and native denominator profiles",
        )
        new.append(numerator // denominator)
    require(
        any(new) and A * fmpz_mat([[v] for v in new]) == fmpz_mat(n, 1),
        "Nonzero full point kernel after division",
    )
    f0 = norm(z, o, s, b)
    f1 = norm(new, o, s, b)
    tauq = Fraction(2 ** (21 * n + 7), base ** (14 * n + 5))
    contraction = Fraction(1, base ** (14 * n + 5)) / (1 - tauq)
    require(
        0 < contraction < 1 and f1 <= contraction * f0,
        "Exact strict weighted contraction",
    )
    Rnew = lift(new, n, base)
    pair = profile_pair(pr, Rnew, base)
    return new, dict(
        before_F=[f0.numerator, f0.denominator],
        after_F=[f1.numerator, f1.denominator],
        before_bits=math.log2(f0.numerator) - math.log2(f0.denominator),
        after_bits=math.log2(f1.numerator) - math.log2(f1.denominator),
        contraction=[contraction.numerator, contraction.denominator],
        contraction_bits=math.log2(contraction.numerator)
        - math.log2(contraction.denominator),
        degree_before=deg,
        degree_after=max(k for k, v in enumerate(new) if v),
        originals=list(pair),
        row=encode(Rnew),
    )


def run(name, n, base):
    tag = "" if base == 3 else str(base)
    data = json.loads((HERE / f"point{tag}_{name}_{n}_0.json").read_text())
    Z = fmpz_mat(data["point_rows"])
    pairs = fmpz_mat(data["originals"])
    H, U = pairs.hnf(transform=True)
    require(U * pairs == H and abs(U.det()) == 1, "Complete zero-original kernel")
    null = [i for i in range(H.nrows()) if not any(H[i, j] for j in range(2))]
    require(len(null) == n - 1, "Full zero-original rank")
    K = U * Z
    bits = data["prefix"]
    records = []
    for i in null:
        z = [int(K[i, k]) for k in range(K.ncols())]
        original = list(z)
        steps = []
        for step in range(2 * n):
            z, rec = descend(z, n, bits, base)
            steps.append(rec)
            if any(rec["originals"]):
                break
        else:
            raise RuntimeError("Degree descent did not terminate")
        records.append(dict(input_point=original, output_point=z, steps=steps))
    summary = dict(
        word=name,
        n=n,
        base=base,
        zero_directions=len(null),
        division_counts=[len(rec["steps"]) for rec in records],
        contraction_bits=records[0]["steps"][0]["contraction_bits"],
        max_observed_ratio=max(
            rec["steps"][-1]["after_bits"] - rec["steps"][0]["before_bits"]
            for rec in records
        ),
    )
    (OUTPUT / f"descent{tag}_{name}_{n}.json").write_text(
        json.dumps(dict(summary, prefix=bits, records=records))
    )
    print(json.dumps(summary), flush=True)


def zero_control(n):
    from edges import gauss

    def mono(e):
        return P([0] * e + [1])

    j = (n - 2) // 2
    h = n // 2
    W = [P([]) for _ in range(2 * n + 1)]
    for m, G in enumerate(gauss(n + 1)):
        W[j + m] = (-1) ** m * mono(n * n + j + 1 - (j + 1) * m) * G
    R = [-2 * mono(8 * n + 2) * p for p in W]
    for k in range(1, 2 * n + 1):
        R[k] += 3 * W[k - 1]
    for m, G in enumerate(gauss(n)):
        R[h + m] += P([-8, 9]) * (-1) ** m * mono(n * n - h * m) * G
    bits = [0] * (9 * n + 2)
    pr = Pricer(n, 0, bits)
    require(
        window_ok(n, 0, R) and profile_pair(pr, R, 3) == (0, 0),
        "Retained paid zero-original control",
    )
    A, o, s = point_matrix(n, bits)
    D = max(s)
    rv = pr.rv(R, 3, D)
    Z = []
    for k in range(2 * n + 1):
        num = rv[k] * 9 ** s[k]
        den = 9**D * 8 ** o[k]
        require(num % den == 0, "Exact point lift of retained polynomial control")
        Z.append(num // den)
    new, rec = descend(Z, n, bits, 3)
    require(any(rec["originals"]), "Common-zero repair escapes on the retained control")
    summary = dict(
        n=n,
        input_H=l1(R),
        before_F_bits=rec["before_bits"],
        after_F_bits=rec["after_bits"],
        contraction_bound=rec["contraction_bits"],
        original_nonzero=True,
    )
    (OUTPUT / f"descent_zero_control_{n}.json").write_text(
        json.dumps(
            dict(summary, prefix=bits, input_point=Z, output_point=new, result=rec)
        )
    )
    print(json.dumps(summary), flush=True)


if __name__ == "__main__":
    for spec in sys.argv[1:]:
        name, ns, bs = spec.split(":")
        if name == "zero_control":
            zero_control(int(ns))
        else:
            run(name, int(ns), int(bs))
