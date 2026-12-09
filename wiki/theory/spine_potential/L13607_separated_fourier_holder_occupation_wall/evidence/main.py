"""Evidence for L13607: universal separated Fourier-Holder occupation barrier."""

from __future__ import annotations

from fractions import Fraction

import flint
import numpy as np

from tools import Checker, evidence_parser

flint.ctx.prec = 256


def dft_batch(mod_m: int, vecs: list[list[int]]) -> list[list[flint.acb]]:
    """Compute certified 256-bit flint.acb DFTs for a batch of length-mod_m integer vectors."""
    two_pi = 2 * flint.arb.pi()
    roots = [flint.acb(0, -two_pi * r / mod_m).exp() for r in range(mod_m)]
    w_mat = flint.acb_mat(
        [[roots[(j * k) % mod_m] for k in range(mod_m)] for j in range(mod_m)]
    )
    v_mat = flint.acb_mat(
        [
            [flint.acb(vecs[col][row]) for col in range(len(vecs))]
            for row in range(mod_m)
        ]
    )
    res = w_mat * v_mat
    return [[res[row, col] for row in range(mod_m)] for col in range(len(vecs))]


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
    tol_eq = flint.arb(1) / 10**50
    configs_ge2: list[tuple[int, tuple[Fraction | None, ...]]] = [
        (32, (Fraction(2), Fraction(2))),
        (64, (Fraction(3), Fraction(3), Fraction(3))),
        (45, (Fraction(5, 2), Fraction(4), Fraction(20, 7))),
        (50, (Fraction(2), Fraction(4), Fraction(4))),
        (60, (Fraction(4), Fraction(4), Fraction(4), Fraction(4))),
        (36, (Fraction(2), Fraction(3), Fraction(6))),
        (40, (Fraction(2), Fraction(2), None)),
    ]
    ge2_ok = True
    for mod_m, ps in configs_ge2:
        if (
            sum(
                (Fraction(0) if p is None else Fraction(1) / p for p in ps), Fraction(0)
            )
            != 1
        ):
            ge2_ok = False
        batch_vecs: list[list[int]] = []
        for trial in range(trials):
            for gi in range(len(ps)):
                if trial == 0:
                    vec = [
                        1 if idx < max(1, mod_m // (gi + 2)) else 0
                        for idx in range(mod_m)
                    ]
                elif trial == 1:
                    vec = [0] * mod_m
                    vec[gi % mod_m] = 7 + gi
                else:
                    arr = rng.poisson(lam=0.8 + 0.5 * gi, size=mod_m).astype(np.int64)
                    vec = [int(x) for x in arr.tolist()]
                    if sum(vec) == 0:
                        vec[0] = 1
                batch_vecs.append(vec)
        batch_hats = dft_batch(mod_m, batch_vecs)
        n_groups = len(ps)
        for trial in range(trials):
            vecs_t = batch_vecs[trial * n_groups : (trial + 1) * n_groups]
            hats_t = batch_hats[trial * n_groups : (trial + 1) * n_groups]
            w_sizes = [sum(v) for v in vecs_t]
            norms: list[flint.arb] = []
            for fhat, p in zip(hats_t, ps, strict=True):
                mags = [abs(c) for c in fhat]
                if p is None:
                    max_m = flint.arb(0)
                    for mag in mags:
                        max_m = max_m.max(mag)
                    norms.append(max_m)
                else:
                    p_arb = flint.arb(p.numerator) / p.denominator
                    mean_p = sum((mag**p_arb for mag in mags), flint.arb(0)) / mod_m
                    norms.append(mean_p ** (1 / p_arb))
            b_fh = flint.arb(1)
            for norm in norms:
                b_fh *= norm
            prod_w = 1
            for w_s in w_sizes:
                prod_w *= w_s
            lb_zero = flint.arb(prod_w) / mod_m
            lb_parseval = flint.arb(prod_w).sqrt()
            if not bool(b_fh > lb_zero):
                ge2_ok = False
            exact_parseval_eq = all(p == Fraction(2) for p in ps) and all(
                all(x in (0, 1) for x in v) for v in vecs_t
            )
            if exact_parseval_eq:
                if not (
                    b_fh.overlaps(lb_parseval)
                    and bool(abs(b_fh - lb_parseval) < tol_eq)
                ):
                    ge2_ok = False
            elif not bool(b_fh > lb_parseval):
                ge2_ok = False
    chk.check(
        'Clause (a) finite zero-mode and Parseval bounds across 7 Holder tuples', ge2_ok
    )

    lt2_ok = True
    m_list = (24, 64) if quick else (24, 64, 97)
    p_list = (Fraction(1), Fraction(5, 4), Fraction(3, 2), Fraction(7, 4))
    kinds = ('interval', 'point', 'random_sparse', 'random_dense')
    for mod_m in m_list:
        batch_vecs_c: list[list[int]] = []
        meta_c: list[tuple[Fraction, list[int]]] = []
        for p_fr in p_list:
            for kind in kinds:
                if kind == 'interval':
                    vec = [1 if idx < mod_m // 3 else 0 for idx in range(mod_m)]
                elif kind == 'point':
                    vec = [0] * mod_m
                    vec[0] = 5
                elif kind == 'random_sparse':
                    arr = rng.binomial(1, 0.2, size=mod_m).astype(np.int64)
                    vec = [int(x) for x in arr.tolist()]
                    vec[0] += 1
                else:
                    arr = rng.poisson(2.0, size=mod_m).astype(np.int64) + 1
                    vec = [int(x) for x in arr.tolist()]
                batch_vecs_c.append(vec)
                meta_c.append((p_fr, vec))
        batch_hats_c = dft_batch(mod_m, batch_vecs_c)
        for (p_fr, vec), fhat in zip(meta_c, batch_hats_c, strict=True):
            w_size = sum(vec)
            p_arb = flint.arb(p_fr.numerator) / p_fr.denominator
            mags = [abs(c) for c in fhat]
            lp_val = (sum((mag**p_arb for mag in mags), flint.arb(0)) / mod_m) ** (
                1 / p_arb
            )
            l4_val = (sum((mag**4 for mag in mags), flint.arb(0)) / mod_m) ** (
                flint.arb(1) / 4
            )
            hy_floor = flint.arb(w_size) ** (1 - 1 / p_arb)
            sqrt_w = flint.arb(w_size).sqrt()
            interp_lb = sqrt_w * ((sqrt_w / l4_val) ** (2 * (2 - p_arb) / p_arb))
            if w_size == 1:
                if not (
                    lp_val.overlaps(hy_floor)
                    and bool(abs(lp_val - hy_floor) < tol_eq)
                    and lp_val.overlaps(interp_lb)
                    and bool(abs(lp_val - interp_lb) < tol_eq)
                ):
                    lt2_ok = False
            elif not (bool(lp_val > hy_floor) and bool(lp_val > interp_lb)):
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
