"""Evidence for L13607: universal separated Fourier-Holder occupation barrier."""

from __future__ import annotations

import math

import flint
import numpy as np

from tools import Checker, evidence_parser

flint.ctx.prec = 256


def check_asymptotic_constants(chk: Checker) -> None:
    """Certify beta_FH, eta_FH, and L^* in 256-bit arb."""
    ln2 = flint.arb(2).log()
    alpha = flint.arb(3).log() / ln2
    theta = flint.arb(1) / alpha
    h_val = (-theta * theta.log() - (1 - theta) * (1 - theta).log()) / ln2
    eta_star = 1 - h_val
    beta_fh = h_val / (2 - h_val)
    eta_fh = 2 * eta_star / (1 + eta_star)
    l_star = 2 / (2 - h_val)

    chk.check(
        'equality 1 - L^* eta^* == L^* h / 2 to 1e-70',
        bool(abs((1 - l_star * eta_star) - (l_star * h_val / 2)) < flint.arb('1e-70')),
    )
    chk.check(
        'identity 1 - beta_FH == eta_FH to 1e-70',
        bool(abs((1 - beta_fh) - eta_fh) < flint.arb('1e-70')),
    )
    chk.check(
        'beta_FH in (0.9046812318, 0.9046812319)',
        bool(
            beta_fh > flint.arb('0.9046812318') and beta_fh < flint.arb('0.9046812319')
        ),
    )
    chk.check(
        'eta_FH in (0.0953187681, 0.0953187682)',
        bool(eta_fh > flint.arb('0.0953187681') and eta_fh < flint.arb('0.0953187682')),
    )
    chk.check(
        'L^* in (1.9046812318, 1.9046812319)',
        bool(l_star > flint.arb('1.9046812318') and l_star < flint.arb('1.9046812319')),
    )


def check_finite_inequalities(chk: Checker, quick: bool) -> None:
    """Check Clause (a) (p_i >= 2) and Clause (c) (1 <= p < 2) on finite distributions."""
    rng = np.random.default_rng(20261207)
    trials = 5 if quick else 15
    configs_ge2 = [
        (32, (2.0, 2.0)),
        (64, (3.0, 3.0, 3.0)),
        (45, (2.5, 4.0, 20.0 / 7.0)),
        (50, (2.0, 4.0, 4.0)),
        (60, (4.0, 4.0, 4.0, 4.0)),
        (36, (2.0, 3.0, 6.0)),
        (40, (2.0, 2.0, math.inf)),
    ]
    ge2_ok = True
    for mod_m, ps in configs_ge2:
        if abs(sum(0.0 if math.isinf(p) else 1.0 / p for p in ps) - 1.0) >= 1e-12:
            ge2_ok = False
        for trial in range(trials):
            vecs: list[np.ndarray] = []
            for gi in range(len(ps)):
                if trial == 0:
                    vec = np.zeros(mod_m, dtype=np.int64)
                    vec[: max(1, mod_m // (gi + 2))] = 1
                elif trial == 1:
                    vec = np.zeros(mod_m, dtype=np.int64)
                    vec[gi % mod_m] = 7 + gi
                else:
                    vec = rng.poisson(lam=0.8 + 0.5 * gi, size=mod_m).astype(np.int64)
                    if int(np.sum(vec)) == 0:
                        vec[0] = 1
                vecs.append(vec)
            w_sizes = [int(np.sum(v)) for v in vecs]
            norms: list[float] = []
            for v, p in zip(vecs, ps, strict=True):
                fhat = np.fft.fft(v)
                if math.isinf(p):
                    norms.append(float(np.max(np.abs(fhat))))
                else:
                    norms.append((float(np.mean(np.abs(fhat) ** p))) ** (1.0 / p))
            b_fh = math.prod(norms)
            lb_zero = math.prod(w_sizes) / mod_m
            lb_parseval = math.prod(math.sqrt(w) for w in w_sizes)
            if b_fh < lb_zero * (1.0 - 1e-12) or b_fh < lb_parseval * (1.0 - 1e-12):
                ge2_ok = False
    chk.check(
        'Clause (a) finite zero-mode and Parseval bounds across 7 Holder tuples', ge2_ok
    )

    lt2_ok = True
    m_list = (24, 64) if quick else (24, 64, 97)
    for mod_m in m_list:
        for p in (1.0, 1.25, 1.5, 1.75):
            for kind in ('interval', 'point', 'random_sparse', 'random_dense'):
                vec = np.zeros(mod_m, dtype=np.int64)
                if kind == 'interval':
                    vec[: mod_m // 3] = 1
                elif kind == 'point':
                    vec[0] = 5
                elif kind == 'random_sparse':
                    vec = rng.binomial(1, 0.2, size=mod_m).astype(np.int64)
                    vec[0] += 1
                else:
                    vec = rng.poisson(2.0, size=mod_m).astype(np.int64) + 1
                w_size = int(np.sum(vec))
                fhat = np.abs(np.fft.fft(vec))
                lp_val = float(np.mean(fhat**p)) ** (1.0 / p)
                l4_val = float(np.mean(fhat**4)) ** 0.25
                hy_floor = w_size ** (1.0 - 1.0 / p)
                interp_lb = math.sqrt(w_size) * (
                    (math.sqrt(w_size) / l4_val) ** (2.0 * (2.0 - p) / p)
                )
                if lp_val < hy_floor * (1.0 - 1e-12) or lp_val < interp_lb * (
                    1.0 - 1e-12
                ):
                    lt2_ok = False
    chk.check(
        'Clause (c) finite Hausdorff-Young and L^p-L^4 anti-flatness bounds (1 <= p < 2)',
        lt2_ok,
    )


def main() -> int:
    """Run all L13607 verification checks."""
    args = evidence_parser(
        'L13607 universal separated Fourier-Holder barrier'
    ).parse_args()
    chk = Checker()
    check_asymptotic_constants(chk)
    check_finite_inequalities(chk, args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
