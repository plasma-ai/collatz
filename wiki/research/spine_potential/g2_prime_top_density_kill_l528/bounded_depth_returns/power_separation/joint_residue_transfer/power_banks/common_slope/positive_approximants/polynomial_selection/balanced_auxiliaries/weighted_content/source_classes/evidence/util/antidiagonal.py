"""Saturation of a genuine Pade pair, split between quotient and double kernel."""

from checks import require
import json
from math import gcd
from fractions import Fraction as F
from flint import fmpz_mat
from lattice import orbit, Case, kernel_lattice, rows, dot, maxminor_gcd, trace_word
from fixtures import source_for_word


def check(C, h, mmax):
    L1 = kernel_lattice(C.contact(h, h), h + 1)
    require("normal seed has rank one", len(L1) == 1)
    B1 = L1[0]
    q1 = C.q(B1, h)
    u1 = dot(B1, C.src(h)) // C.b**h
    L2 = rows(fmpz_mat(kernel_lattice(C.contact(h + 1, h - 1), h + 2)).lll())
    B2 = None
    for v in L2:
        q2 = C.q(v, h + 1)
        u2 = dot(v, C.src(h + 1)) // C.b ** (h - 1)
        det = q1 * u2 - q2 * u1
        require("det % C.M == 0", det % C.M == 0)
        if det:
            B2 = v
            kap = -det // C.M
            break
    require("genuine pair found", B2 is not None)

    def A(B):
        return [sum((B[i] * C.e[j - i] for i in range(j + 1))) for j in range(len(B))]

    P = [0] * (2 * h + 2)
    for i, x in enumerate(A(B1)):
        for j, y in enumerate(B2):
            P[i + j] += x * y
    for i, x in enumerate(A(B2)):
        for j, y in enumerate(B1):
            P[i + j] -= x * y
    require("P == [0] * (2 * h + 1) + [kap]", P == [0] * (2 * h + 1) + [kap])
    for m in range(1, mmax + 1):
        hh, K = (h + m, h - m)
        if K < 0:
            break
        D = C.contact(hh, K)
        L = kernel_lattice(D, hh + 1)
        bank = []
        for B, degree in ((B1, m), (B2, m - 1)):
            for j in range(degree + 1):
                z = [0] * j + B + [0] * (hh + 1 - j - len(B))
                require(
                    "all((dot(z, d) == 0 for d in D))", all((dot(z, d) == 0 for d in D))
                )
                bank.append(z)
        require(
            "fmpz_mat(bank).rank() == len(L) == 2 * m + 1",
            fmpz_mat(bank).rank() == len(L) == 2 * m + 1,
        )
        full_index = maxminor_gcd(bank)
        s = C.src(hh)

        def im(L):
            return [[C.q(v, hh), dot(v, s) // C.b**K] for v in L]

        full = im(L)
        sub = im(bank)
        iq = maxminor_gcd(rows(fmpz_mat(full).transpose()))
        subq = maxminor_gcd(rows(fmpz_mat(sub).transpose()))
        require(
            "subq == C.M * abs(kap) and subq % iq == 0",
            subq == C.M * abs(kap) and subq % iq == 0,
        )
        quotient_factor = subq // iq
        require("full_index % quotient_factor == 0", full_index % quotient_factor == 0)
        eta = gcd(*(v[1] for v in full))
        source_sub = gcd(*(v[1] for v in sub))
        require(
            "source_sub % eta == 0 and full_index % (source_sub // eta) == 0",
            source_sub % eta == 0 and full_index % (source_sub // eta) == 0,
        )
        print(
            json.dumps(
                dict(
                    case=C.name,
                    h=h,
                    m=m,
                    kappa=kap,
                    bank_index=full_index,
                    quotient_index=iq,
                    quotient_content=quotient_factor,
                    double_zero_content=full_index // quotient_factor,
                    normalized_source_image=eta,
                    source_content=source_sub // eta,
                )
            ),
            flush=True,
        )


def main():
    ys, e = orbit(1, 3, 2, 1, 150)
    check(Case("T1_actual", e, ys, 3, 2, 1, F(2)), 32, 4)
    y0 = 2608289966896035103518189240573311
    ys, e = orbit(y0, 243, 128, 115, 30)
    require("len(e) == 18", len(e) == 18)
    check(Case("GE_actual", e, ys, 243, 128, 115, F(y0 + 1)), 7, 4)
    base = trace_word()
    target = [0, 1, 1] * 2 + [1]
    phase = next(
        (i for i in range(127) if [base[(i + j) % 127] for j in range(7)] == target)
    )
    e = [base[(phase + j) % 127] for j in range(254)]
    ys = source_for_word(e, 243, 128, 115, 106)
    check(Case("nested_GE", e, ys, 243, 128, 115, F(ys[0] + 1)), 126, 4)


if __name__ == "__main__":
    main()
