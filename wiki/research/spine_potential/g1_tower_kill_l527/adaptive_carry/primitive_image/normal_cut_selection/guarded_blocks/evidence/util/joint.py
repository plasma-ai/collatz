"""Complete source refinement and exact norm comparison."""

# ruff: noqa: E402
from bootstrap import OUT, _require
from fractions import Fraction as F
from math import log2

HERE = OUT
from bootstrap import exchange, norms, cs
from bootstrap import integral as integral
import blocks as B8


def lg(x):
    x = F(x)
    return log2(abs(x.numerator)) - log2(x.denominator)


def matmul(A, Bm):
    return [
        [sum((A[i][t] * Bm[t][j] for t in range(2))) for j in range(2)]
        for i in range(2)
    ]


def inv_unimodular(U):
    (a, c), (b, d) = U
    det = a * d - b * c
    _require(abs(det) == 1, "abs(det) == 1")
    return [[d * det, -b * det], [-c * det, a * det]]


def cols_to_mat(U):
    (a, c), (b, d) = U
    return [[a, b], [c, d]]


def precompose_mat(T, Mx):
    cols = ((Mx[0][0], Mx[1][0]), (Mx[0][1], Mx[1][1]))
    return exchange.precompose(T, cols)


def ratio_max(oldT, newT):
    return exchange.operator(oldT, newT)[0]


def joint(old, new, M=None):
    dH = new["H"] - old["H"]
    Qn = 1 << old["H"]
    k_num = new["rho"] - old["rho"]
    _require(k_num % Qn == 0, "k_num % Qn == 0")
    k = k_num // Qn
    R = [[1, 0], [-k, 1 << dH]]
    Un_inv = inv_unimodular(old["U"])
    S = matmul(matmul(Un_inv, R), cols_to_mat(new["U"]))
    detS = S[0][0] * S[1][1] - S[0][1] * S[1][0]
    _require(abs(detS) == 1 << dH, "abs(detS) == 1 << dH")
    phi_max = ratio_max(old["T"], new["T"]) * F(old["scale"], new["scale"])
    phi_min = 1 / (ratio_max(new["T"], old["T"]) * F(new["scale"], old["scale"]))
    chartS = precompose_mat(old["chartT"], S)
    s_max = ratio_max(old["chartT"], chartS)
    s_min = 1 / ratio_max(chartS, old["chartT"])
    C = ratio_max(old["chartT"], new["chartT"]) * F(old["denom"], new["denom"])
    two = F(1, 1 << dH)
    lo, hi = (phi_min * s_max * two, phi_max * s_max * two)
    _require(lo <= C <= hi, "lo <= C <= hi")
    adj = [[S[1][1], -S[0][1]], [-S[1][0], S[0][0]]]
    persist = [all((adj[r][i] % detS == 0 for r in range(2))) for i in range(2)]
    root_old = (Un_inv[0][0], Un_inv[1][0])
    root_old_g = F(exchange.norm(old["chartT"], root_old), old["denom"])
    first_g = F(exchange.norm(old["chartT"], (1, 0)), old["denom"])
    out = dict(
        oldN=old["N"],
        newN=new["N"],
        dH=dH,
        k_bits=abs(k).bit_length(),
        k_zero=k == 0,
        log_phi_max=lg(phi_max),
        log_phi_min=lg(phi_min),
        log_S_max=lg(s_max),
        log_S_min=lg(s_min),
        log_cond=lg(s_max / s_min),
        area_defect=lg(s_max * s_min) - dH,
        log_C=lg(C),
        sandwich_lo=lg(lo),
        sandwich_hi=lg(hi),
        half_cond_minus_dH=(lg(s_max / s_min) - dH) / 2,
        persist_first=persist[0],
        persist_second=persist[1],
        candidate_root_is_first_chart_vector=abs(root_old[0]) == 1 and root_old[1] == 0,
        log_candidate_root_cost_over_first=lg(root_old_g / first_g),
        S=[[hex(x) for x in row] for row in S],
    )
    if M is not None:
        gm = norms.gamma(new, M)[0]
        gn = norms.gamma(old, M)[0]
        out.update(
            rho_is_M=old["rho"] == M % Qn and old["rho"] == M,
            log_Gamma_old=lg(gn),
            log_Gamma_new=lg(gm),
            log_pairgain_old=lg(old["pair_gain"]),
            log_lower_pair_over_Gamma=lg(old["pair_gain"] / gm),
            lower_ok=old["pair_gain"] / gm <= C,
        )
        _require(old["pair_gain"] / gm <= C, "old['pair_gain'] / gm <= C")
    return out


def cuts_for(kind, Ns):
    original = norms.setup
    word = None
    if kind in ("log", "logburst"):
        word = B8.letters(kind)

        def new_setup(_, N):
            old_burst = cs.burst_word
            cs.burst_word = lambda _: word
            try:
                return original("burst", N)
            finally:
                cs.burst_word = old_burst

        norms.setup = new_setup
    try:
        out = []
        for N in Ns:
            S = exchange.setup(kind, N)
            if S is not None:
                out.append(S)
        return out
    finally:
        norms.setup = original


def coeffs(kind, Nmax):
    if kind in ("log", "logburst"):
        return cs.word_coefficients(B8.letters(kind), Nmax + 1)
    if kind == "tm":
        return cs.coefficients(norms.forms.depths("tm", 2000), Nmax + 1)
    if kind == "quadratic":
        return cs.coefficients([4 + i * i for i in range(1000)], Nmax + 1)
    if kind == "burst":
        return cs.word_coefficients(cs.burst_word(300), Nmax + 1)
    if kind.startswith("seed"):
        return cs.orbit_coefficients(int(kind[4:]), Nmax + 1)
    raise ValueError(kind)
