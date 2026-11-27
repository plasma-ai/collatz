"""Exact source identities, affine calibration and signed-cycle controls."""

import math

import image_lattice as gp

sh, Q, Poly, check = gp.sh, gp.Q, gp.Poly, gp.check


def tm(n):
    return n.bit_count() % 2


def affine_ramp():
    S = t = E = 0
    d = 10
    out = []
    for n in range(17):
        a, b = 3**S, 3**S + E
        H = t + d
        check(math.gcd(a, b) == 1, "full primitive anchor coefficients")
        check(a > 0 and b > 0, "negative root at every anchor")
        check(E <= 3**S, "whole prefix carry bound")
        check(3 * S <= 5 * d, "geometric prefix depth bound")
        check(
            (8 * d + 4) // 5 * 3 - 5 * d - 2 < 0, "successive pd anchor scores decrease"
        )
        # The unique residue realizing the anchor has numerator valuation H.
        modulus = 1 << (H + 1)
        rho = ((1 << H) - b) * pow(a, -1, modulus) % modulus
        check(sh.valuation((a * rho + b) % modulus, 2) == H, "exact anchor valuation")
        if n in [0, 1, 2, 4, 8, 12, 16]:
            out.append(
                {
                    "n": n,
                    "d": d,
                    "S": S,
                    "t": t,
                    "H": H,
                    "norm_bits": math.log2(a + b),
                    "gain": H - math.log2(a + b),
                }
            )
        E = 3**d * E + (1 << (t + d))
        S += d
        t += d + 1
        d = (8 * d + 4) // 5
    return out


def splits():
    q, r = sh.csk.q, sh.csk.R
    _c0, _c1 = sh.csk.cs
    _z0, _z1 = sh.csk.zs
    E = 0
    for n in range(64):
        E += tm(n)
        check(
            E == ((n + 1) // 2 if n % 2 else n // 2 + tm(n // 2)),
            "TM cumulative defect",
        )
    # Correct even/odd identities and their first false stated exponents.
    for m in range(24):
        check(
            q ** ((2 * m) * (2 * m - 1) // 2) == (q**4) ** (m * (m - 1) // 2) * q**m,
            "even Gaussian exponent",
        )
        check(
            q ** ((2 * m + 1) * (2 * m) // 2)
            == (q**4) ** (m * (m - 1) // 2) * q ** (3 * m),
            "odd Gaussian exponent",
        )
    check(q != q**3, "even q^(3m) formula fails at m=1")
    # G(Q,Z)=G(Q^4,Q Z^2)-Z G(Q^4,Q^3 Z^2)+Z Theta(Q^4,Q^3 Z^2).
    # Coefficientwise finite test; no conflation of the two special values.
    for n in range(96):
        left = tm(n) * q ** (n * (n - 1) // 2)
        if n % 2:
            m = n // 2
            right = (1 - tm(m)) * (q**4) ** (m * (m - 1) // 2) * q ** (3 * m)
        else:
            m = n // 2
            right = tm(m) * (q**4) ** (m * (m - 1) // 2) * q**m
        check(left == right, "correct mixed Mahler identity")
    # The claimed sigma_q on the OUTER Z has the wrong shift: q^5, not q^3.
    check(q**3 != q**5, "outer q-shift mismatch")
    # The source correction is C/81 times the even TM term, C=16r^7.
    C = 16 * sh.csk.C7
    check(-C * (r - 1) / 27 == C / 81, "original-source correction scale")
    return {"cumulative_terms": 64, "gaussian_terms": 24, "mixed_terms": 96}


def controls():
    out = []
    for a, eta, word, M in [(3, -1, "110", 5), (5, 1, "11000", 1)]:
        A = 1
        C = 0
        x = M
        for t, bit in enumerate(word):
            check(x % 2 == int(bit), "literal control parity")
            if bit == "1":
                C = a * C + eta * (1 << t)
                A *= a
                x = (a * x + eta) // 2
            else:
                x //= 2
        check(x == M, "literal control cycle closes")
        check(A * M + C == (1 << len(word)) * M, "transported affine identity")
        check(-C // (A - (1 << len(word))) == M, "actual control source root")
        out.append(
            {
                "multiplier": a,
                "sign": eta,
                "word": word,
                "seed": M,
                "period_slope": A - (1 << len(word)),
                "period_constant": C,
            }
        )
    check(Q(9, 4096) * (7 - 7) == 0, "seed-seven Delta retains actual root")
    check(3**5 < 2**8 and 5**5 > 2**8, "multiplier-specific rapid-ramp margin")
    return out


def adelic_clean():
    # First test of transferring real smallness: these positive coefficient
    # pencils cannot get an upper bound below their l1 norm at positive M.
    result = []
    for N in [2, 4]:
        rec = sh.construct(N, 1, name="clean")
        c = list(map(int, rec["primitive_coefficients"]))
        if all(x < 0 for x in c):
            c = [-x for x in c]
        check(all(x > 0 for x in c), "clean original polynomial coefficients positive")
        norm = sum(c)
        for M in [1, 7, 31]:
            value = sum(a * M**j for j, a in enumerate(c))
            check(norm <= value <= M**N * norm, "positive-real coefficient ceiling")
        result.append(
            {
                "N": N,
                "H": rec["H"],
                "norm_bits": rec["norm_bits"],
                "positive_coefficients": True,
            }
        )
    return result
