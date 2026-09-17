---
name: library/mazur_2026_positive_density_log_time/section_8
title: 'Section 8: the explicit density and cutoff recipe'
desc: |
  The finite arithmetic definitions behind Theorem 1.1, including the
  mixing coefficient, bounded seed, fixed modulus, and all-history cutoff.
  Explicit does not mean practically evaluable; the definitions are checked.
tags: []
sources:
- Lech Mazur, Explicit Positive-Density Collatz Convergence in Logarithmic Time,
  version 2, Section 8, equations (8.1)-(8.6).
created: 2026-09-06T22:00:00Z
updated: 2026-09-07T00:00:00Z
---

# Section 8: the explicit density and cutoff recipe

[[library/mazur_2026_positive_density_log_time/_index|Source digest]]

***

This page records the finite definitions of `c` and `X0` in
[[library/mazur_2026_positive_density_log_time/theorem_1_1|Theorem 1.1]].
They contain no unspecified mixing constant, chosen seed, or eventuality
threshold. They are not a claim of a usable numerical range, and no decimal
evaluation of the enormous recurrences is recorded here.

**Read status: claims checked; proof not independently verified here.** The
formulas were checked against the rendered Section 8, pages 10-13, of the
[version 2 paper](https://www.proofatlas.ai/papers/positive-density-log-time-collatz/Mazur_Explicit_Positive_Density_Collatz_Convergence_in_Logarithmic_Time_v2.pdf).
In particular, the quantitative renewal and Fourier bounds underlying the
mixing coefficient are only summarized in the paper; their detailed proofs
are delegated to the companion formal development. See the
[[library/mazur_2026_positive_density_log_time/formalization|formalization record]]
for retained source and checking scope.

## Numerical mixing coefficient: Section 8.1

The following are mathematical formulas, not commands to execute. Exponents
have their usual mathematical meaning. Starred subscripts are written with
`_star`; names in this subsection are local to the mixing recipe.

    A_star = 6409
    E_star = 2^170
    L_star = 2^80
    T_star = 10 A_star 2^(3 E_star)
    R_star = 2^E_star (T_star + 3(8192+3) + 1) + 1

    g(t) = t + 10 · 8^32768 (t+1)^3 + 1 + T_star
    P_star = g iterated (R_star-1) times, starting at T_star
    P = P_star + 1
    S_star = 2^34 (P_star+1)

    D1 = (128 A_star 2^(3 E_star))^2 + 2
    Dpt = 2(D1 + L_star^2 + 1) + 4
    Dexp = 2^(8192 A_star 2^(3 E_star))
    D2 = max(Dpt,Dexp,2)
    Dsc = 2 + P + P_star^10 + (8^32768 (1+P_star)^3)^3 + (100 S_star)^2
    Dbad = (2^38 A_star)^2 + 2^38 (P+65)
    D3 = max(1,Dsc,Dbad)
    D_star = max(D1,D2,D3)
    C_star = (32 A_star D_star)^A_star
    C = 2 C_star 20^6409 + 2 + 2^481

The iterate count in `P_star` is specified in advance; it is not an
unbounded search for a stopping condition. Lemma 8.1 states that, for
integers `1 <= m <= q`,

    mean_(Z/3^q Z) |rho_q - rho_m composed with reduction| <= 2C/(3m^6).

The mean is over the **full** residue group. Here
`rho_q = (2/3) 3^q mu_q` has mean `2/3`; this normalization is paid once.
The complete definition of this reference law is in Section 2 of the source.

## Density and cutoff: Section 8.2

Set `b = 2^80` and use overshoot caps `K_j = 16 + floor(j/100)`.
The cap index is the generation `j`, not the scale `b_j`. Write
`ell(u) = ceil(log_2 u)` for positive integers and `v_plus = max(v,0)`.

    F = 2^467 b 16^b (C+1)
    N = 20000(ell(F)+64)
    Nt = 20000(ell(21F)+96)
    beta(0) = b
    beta(j+1) = beta(j) + floor(beta(j)/100)

    Q(u,k,0) = k
    Q(u,k,j+1) = u + floor(3u/5) + Q(u+floor(u/100),k,j)
    q = Q(b,floor(beta(N)/4),N)
    M_bound = 4^(2b+1+3^q)
    m = floor((88 M_bound C)^(1/6)) + 1
    J = max(N+Nt,200(ell(m)-78)_plus,20 · 10^9)

    t(u) = 2u - floor(19u/12)
    E(0) = 0
    E(j+1) = E(j) + 17 + floor(j/100) + t(beta(j))
    B = E(J) + floor(2 beta(J)/3)

    c = 3/(256 M_bound 2^m)
    X0 = 32(2^B M_bound + 1)

`M_bound` is the paper's calligraphic `M`, an explicit **upper bound** on
the chosen seed. It is not the seed itself. The proof chooses
`M = (4^v-1)/3` with `16^b < M < M_bound` and `S(M)=1` in a favorable
ternary residue class. Rational division defines `c`; integer quotients in
the recurrences are explicitly rounded down.

## What the explicit recipe establishes

Section 8.3 obtains restricted marked mass at least `2/3`, keeping the same
fixed root. Section 8.4 replaces the crude height bound for the reference
density by `rho_m <= (2/3) 2^m`, giving

    U_(n,X) >= 3/(8 · 2^m)

once the displayed generation thresholds hold. The residue modulus remains
`3^m`; the factor `2^m` is a density-height bound, not a binary modulus.
Section 8.5 bounds **all** generation-`J` history endpoints and makes the
scale-overlap threshold effective. Applying source charge at scale `Y/32`
then gives the stated `cY` bound for every integer `Y >= X0`. The selected
sources retain the complete ordinary-time estimate of
[[library/mazur_2026_positive_density_log_time/lemma_7_3|Lemma 7.3]].

## Native arithmetic interface

[[theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715]]
names the coefficient `Collatz.L715.densityConstant : ℚ` and the threshold
`Collatz.L715.cutoff : ℕ`. Their
[Constants.lean](../../../lean/Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Constants.lean)
contains finite arithmetic definitions independent of the analytic proof
modules. The native `Section8/ConstantsBridge.lean` proves equality to the
adapted native copies of the corrected release's public unit-seed definitions;
the [source map](../../../lean/Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Attribution/source-map.json)
ties those copies to the upstream files at the release commit. The bridge
separates arithmetic values from structures carrying proofs, without replacing
the coefficient or cutoff by existential witnesses or evaluated approximations.
The [[library/mazur_2026_positive_density_log_time/formalization|formalization record]]
explains the pinned `Nat.clog` and `Nat.nthRoot` specifications used for the
ceiling logarithm and floor sixth root. The claim card records the adaptation's
verification standing.
