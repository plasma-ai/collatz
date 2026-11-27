"""Complete original-source Gaussian deformations, with full integer content.

This first test prices determinants of lambda**binom(a+i+j,2) times
27*X+35+C*h[2*(a+i+j)], including every ordinary block after 1110.
No empirical bound on odd content or cofinal behavior is inferred.
"""

import math
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "pyproject.toml").is_file())
sys.path.insert(
    0, str(ROOT / "wiki/theory/g1_tower/L3979_guarded_image_value_rank/evidence/util")
)
import image_lattice as gp
from flint import fmpq_mat

sh, Q = gp.sh, gp.Q
check = gp.check
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


def ch2(n):
    return n * (n - 1) // 2


def eps(n):
    return n.bit_count() % 2


def nu(n):
    return 20 * n * n + 67 * n + 11 + eps(n)


def b(n):
    return 16 * n * n + 37 * n


def vq(x, prime):
    if not x:
        return 10**30
    return sh.valuation(int(x.p), prime) - sh.valuation(int(x.q), prime)


def heads(last):
    out = [Q(0)]
    E = 0
    for k in range(2 * last):
        E += eps(k)
        term = sh.csk.R**E * sh.csk.q ** ch2(k)
        term *= sum(c * z**k for c, z in zip(sh.csk.cs, sh.csk.zs))
        check(term > 0, "positive original block summand")
        out.append(out[-1] + term)
    C = 16 * sh.csk.C7
    alpha = [35 + C * out[2 * k] for k in range(last + 1)]
    check(all(vq(x, 2) == 0 for x in alpha), "head constants odd at two")
    check(all(vq(x, 3) == -b(k) for k, x in enumerate(alpha)), "exact head three face")
    return alpha


def guards():
    q = sh.csk.q
    c1, z1 = sh.csk.cs[1], sh.csk.zs[1]
    C = 16 * sh.csk.C7
    tail_bound = C * c1 * q * z1 * z1 / (1 - q * q * z1)
    rho_bound = Q(36, 35) * 2 * (Q(2, 5) + Q(2, 5) ** 4 / (1 - Q(2, 5) ** 5))
    phase_rho = Q(36, 35) * Q(3, 2) ** 4 * 2 * q * q / (1 - q * q)
    check(q < Q(4, 25), "Gaussian ratio bound")
    check(tail_bound < 1, "all heads from k>=1 within one of real limit")
    check(c1 / (1 - z1) < 29 and C < 1, "whole real sum bound")
    check(rho_bound < Q(9, 10), "strict diagonal dominance after symmetric scaling")
    check(phase_rho < Q(9, 10), "phase-compensated strict diagonal dominance")
    return {
        "tail_bound": str(tail_bound),
        "rho_bound": str(rho_bound),
        "phase_rho": str(phase_rho),
    }


def run(N, a, p, ell, gamma=0):
    start = time.monotonic()
    last = a + 2 * N - 2
    alpha = heads(last)
    lam = Q(2) ** p * Q(3) ** ell
    indices = [[a + i + j for j in range(N)] for i in range(N)]
    scale = [lam ** ch2(k) * sh.csk.R ** (-gamma * eps(k)) for k in range(last + 1)]

    def determinant(x):
        return fmpq_mat(
            N, N, [scale[k] * (27 * x + alpha[k]) for row in indices for k in row]
        ).det()

    poly = sh.interpolate([determinant(Q(j)) for j in range(N + 1)])
    check(poly.degree() == N, "nonzero Gaussian slope determinant")
    check(poly(Q(N + 3)) == determinant(Q(N + 3)), "off-node interpolation")
    k2 = min(vq(x, 2) for x in poly)
    k3 = min(vq(x, 3) for x in poly)
    diag = [a + 2 * i for i in range(N)]
    m = a + N - 1
    S = sum(ch2(k) for k in diag)
    delta = S - N * ch2(m)
    check(delta == N * (N * N - 1) // 6, "Gaussian moment spread")
    if p < 0 and not gamma:
        check(k2 == p * S, "exact two coefficient face")
    elif p > 0 and not gamma:
        check(k2 == p * N * ch2(m), "exact positive-p two coefficient face")
    if ell < 32 and not gamma:
        check(k3 == ell * S - sum(b(k) for k in diag), "exact concave three face")
    elif ell > 32 and not gamma:
        check(k3 == N * (ell * ch2(m) - b(m)), "exact convex three face")

    scaled = poly * (Q(2) ** (-k2) * Q(3) ** (-k3))
    check(all(x.q == 1 for x in scaled), "only two and three denominators")
    integers = [int(x) for x in scaled]
    odd_content = math.gcd(*integers)
    check(math.gcd(odd_content, 6) == 1, "remaining content coprime to six")
    coeff = [x // odd_content for x in integers]
    if coeff[-1] < 0:
        coeff = [-x for x in coeff]
    check(math.gcd(*coeff) == 1, "full primitive coefficients")
    pp, den, content = sh.primitive(poly)
    pp_coeff = [int(x) for x in pp]
    if pp_coeff[-1] < 0:
        pp_coeff = [-x for x in pp_coeff]
    check(pp_coeff == coeff, "independent denominator/content normalization")
    norm = sum(abs(x) for x in coeff)

    predicted = None
    # Second differences of epsilon are at worst -2. These strict ranges
    # give unique least permutation terms, without a TM determinant guess.
    if p > -38 and not gamma:
        predicted = N * (nu(m) + p * ch2(m)) - k2
    elif p < -42 and not gamma:
        predicted = sum(nu(k) + p * ch2(k) for k in diag) - k2
    bits = max(8192, (predicted or 100 * N**3) + 1024)
    source0 = sh.source(bits, "tm")
    val = sh.evalmod(sh.Poly(coeff), source0, 1 << bits)
    check(val, "finite source value nonzero")
    H = sh.valuation(val, 2)
    source1 = sh.source(bits + 257, "tm")
    check(source1 % (1 << bits) == source0, "full-word source cutoffs compatible")
    check(
        sh.valuation(sh.evalmod(sh.Poly(coeff), source1, 1 << (bits + 257)), 2) == H,
        "exact valuation at both source cutoffs",
    )
    if predicted is not None:
        check(H == predicted, "unique permutation source valuation")

    all_positive = all(x > 0 for x in coeff)
    if (not gamma and lam >= 1 / sh.csk.q) or (
        abs(gamma) <= 4 and lam >= sh.csk.q ** (-4)
    ):
        check(
            all_positive, "proved negative-real-root regime has positive coefficients"
        )
    lead_v3 = sh.valuation(coeff[-1], 3)
    if ell > 0 and not gamma:
        check(
            lead_v3 == 3 * N + ell * N * ch2(m) - k3, "primitive slope three exponent"
        )
    elif ell < 0 and not gamma:
        check(
            lead_v3 == 3 * N + ell * S - k3,
            "primitive slope negative-ell three exponent",
        )
    lower_norm = 3**lead_v3
    check(norm >= lower_norm, "unconditional primitive coefficient height lower bound")
    rec = {
        "N": N,
        "a": a,
        "p": p,
        "ell": ell,
        "gamma": gamma,
        "lambda_value": str(lam),
        "k2": k2,
        "k3": k3,
        "H": H,
        "predicted_H": predicted,
        "norm_bits": math.log2(norm),
        "gain": H - math.log2(norm),
        "gain_per_degree": (H - math.log2(norm)) / N,
        "positive_coefficients": all_positive,
        "positive_gain": norm < (1 << H),
        "odd_content": str(odd_content),
        "odd_content_bits": math.log2(odd_content),
        "leading_three_exponent": lead_v3,
        "unconditional_gain_upper": H - lead_v3 * math.log2(3),
        "bits": bits,
        "denominator": str(den),
        "full_gcd": str(content),
        "primitive_coefficients": [str(x) for x in coeff],
        "seconds": time.monotonic() - start,
    }
    return rec
