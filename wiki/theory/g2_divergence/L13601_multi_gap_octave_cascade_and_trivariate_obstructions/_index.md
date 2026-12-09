---
name: theory/g2_divergence/L13601_multi_gap_octave_cascade_and_trivariate_obstructions
desc: |
  Explicit window-to-squared-log gap and cycle-circuit cascade, multi-gap
  bad-octave dichotomy for 0 <= k <= 900 (k + 1 long gaps in more than
  half of lambda_k-octaves), exact trivariate (MG_2) double-resonance
  characterization and Sylvester resultant uniqueness via L591(A.1),
  explicit 15-dimensional Kronecker-defect kernel with A_(0,0,0) = 0, and
  the periodic rational barrier C_k > k.
tags: []
sources: []
id: L13601
statement: |
  Let T be the shortcut Collatz map, alpha = log_2 3, delta = alpha - 1,
  delta_+ = 179/306, b(n) = floor(log_2 n) + 1, and rho_t(n) the number
  of gaps among the first t terms of n.
  (a) EXPLICIT WINDOW-TO-SQUARED-LOG CASCADE: if a window gap floor
  rho_N(m) > c log_2 N holds for all m >= 1 and integers
  N >= max(N_0, C(1 + b(m))) (C >= 5, c > 0, N_0 >= 2^10), put
  lambda = floor(2 + C delta_+) + 1 and
  U = max(ceil(N_0 / (lambda - 1)), 2 C(2 + b(n))). Then for every
  n >= 1 and t >= lambda U, with J = floor(log_lambda(t / U)),
  rho_t(n) > (c log_2 lambda / 2) J(J - 1) + J(c log_2((lambda - 1) U) - 1).
  On any positive cycle with K >= 2 odd elements and m circuits,
  b(x_min) <= 14.3 log_2 K + 9 (by L328), yielding
  m >= (c / (2 log_2 lambda)) (log_2 K)^2 - O_(C,c,N_0)(log_2 K) for
  K >= lambda U.
  (b) MULTI-GAP BAD-OCTAVE DICHOTOMY: for each integer 0 <= k <= 900,
  let C_k be the entrance of L13599, lambda_k = floor(2 + C_k delta_+) + 1,
  and U_k(n) = max(ceil(10 C_k 2^1000 / (lambda_k - 1)), 2 C_k(2 + b(n))).
  For t >= lambda_k^2 U_k(n), J = floor(log_(lambda_k)(t / U_k(n))) >= 2,
  and windows W_j = [lambda_k^j U_k(n), lambda_k^(j+1) U_k(n)) of length
  N_j: every gap meets at most two windows W_j; every bad window
  (rho(W_j) <= log_2(N_j / (10 C_k))/100) contains at least k + 1
  distinct blocks of even terms of length exceeding
  3.5 * 10^(-6) C_k^(-4/5) N_j^(4/5) / log_2 N_j; and globally either
  rho_t(n) > ((log_2 lambda_k)/800) J^2 or more than J/2 of the windows
  W_j are bad (with the same dichotomy for positive cycles with K odd
  elements and m circuits).
  (c) TRIVARIATE (MG_2) OBSTRUCTIONS AND RESULTANT UNIQUENESS: for
  A(X, Y_1, Y_2) in Z[X, Y_1, Y_2] (0 <= i <= D, j_1 + j_2 <= J <= 4,
  height <= H, 3^d > H) at (q^d, 2^(G_1), 2^(G_1 + G_2)) with kept band
  d/Lambda (Lambda >= 100 J^3): (1) kept support points have affine
  dimension <= 2, and <= 1 unless some 1 <= q_0 <= 2 J^2 satisfies
  ||q_0 G_1/(delta d)|| <= 4 J / Lambda and
  ||q_0(G_1 + G_2)/(delta d)|| <= 4 J / Lambda; when affine dimension
  <= 1 with primitive direction (k, t_1, t_2), L13600(a) applies
  provided k != 0 (guaranteed if no nonzero (t_1, t_2) with
  max(|t_1|, |t_2|, |t_1 + t_2|) <= J has |t_1 G_1 + t_2(G_1 + G_2)| <=
  d/Lambda); (2) if L = log_2(2 N) >= 2^80 J^2 Lambda, d >= 35 L^2,
  log_2 H_g <= d/L^2, 3^d > 2^34 H_g^8, d <= b_1, b_2 <= J N,
  |a_1|, |a_2| <= 5 J N, and max(|log_2 theta_1|, |log_2 theta_2|) <=
  d/(4000 J^4 Lambda) (theta_r = 2^(a_r)/3^(b_r)), then at most one
  irreducible g in Z[u, v] (up to sign) of total degree <= J and height
  <= H_g satisfies |g(theta_1, theta_2)| <= 2^(-d/(1000 J^2 Lambda));
  (3) at (m, D, J, l_1, l_2, d, G_1, G_2) = (16, 9, 2, 3, 14, 100, 10, 10)
  with S_0 = -X^3, S_1 = X^3 + X^14, S_2 = X^14, the trivariate Pade
  kernel has dimension 15 and satisfies A_(0,0,0) = 0 identically; and
  (4) periodic rational orbits O^K E^G show that every rational-blind
  proof of (MG_k(C_k)) requires C_k > k. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13564, L328, L591, L13599, L13600]
created: 2026-12-07T09:42:30Z
updated: 2026-12-09T08:08:24Z
---

# theory/g2_divergence/L13601_multi_gap_octave_cascade_and_trivariate_obstructions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13601_multi_gap_octave_cascade_and_trivariate_obstructions/_proof|_proof]]: Proof of L13601: explicit window-to-squared-log cascade, multi-gap
bad-octave dichotomy, trivariate double-resonance characterization,
Sylvester resultant uniqueness via L591(A.1), Kronecker-defect kernel,
and periodic rational barrier.

[[theory/g2_divergence/L13601_multi_gap_octave_cascade_and_trivariate_obstructions/evidence/_index|evidence/]]: Exact integer, rational, symbolic, and 256-bit arb checks for L13601:
octave ratios, bad-octave constants, L328 cycle bit-length constant,
exact 15-dimensional Kronecker-defect nullspace with A_(0,0,0) = 0,
Sylvester resultant constants, and periodic rational barrier O^K E^G.

***

**Explicit window-to-squared-log gap and cycle-circuit cascade,
unconditional multi-gap bad-octave dichotomy forcing `k + 1` long gaps
in more than half of `lambda_k`-octaves, and the exact double-resonance,
Sylvester resultant-uniqueness, Kronecker-defect, and rational-barrier
analysis for trivariate `(MG_2)`.**

## Statement

Let `T` be the shortcut map, `alpha = log_2 3`, `delta = alpha - 1`,
`delta_+ = 179/306`, `b(n) = floor(log_2 n) + 1`, and `rho_t(n)` the
number of gaps among the first `t` terms of `n`.

- **(a) Explicit window-to-squared-log cascade.** Given a window gap
  floor `rho_N(m) > c log_2 N` at entrance `C >= 5` (`N >= max(N_0, C(1 + b(m)))`,
  `N_0 >= 2^10`), with `lambda = floor(2 + C delta_+) + 1` and
  `U = max(ceil(N_0 / (lambda - 1)), 2 C(2 + b(n)))`, every `n >= 1`
  and `t >= lambda U` (`J = floor(log_lambda(t / U))`) satisfy
  `rho_t(n) > (c log_2 lambda / 2) J(J - 1) + J(c log_2((lambda - 1) U) - 1)`.
  For any positive cycle with `K >= 2` odd elements and `m` circuits,
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] gives
  `b(x_min) <= 14.3 log_2 K + 9`, yielding
  `m >= (c / (2 log_2 lambda)) (log_2 K)^2 - O_(C,c,N_0)(log_2 K)`.
- **(b) Multi-gap bad-octave dichotomy (`0 <= k <= 900`).** With `C_k`
  from [[theory/g2_divergence/L13599_elementary_multi_gap_even_step_floor/_index|L13599]],
  `lambda_k = floor(2 + C_k delta_+) + 1`, and
  `W_j = [lambda_k^j U_k(n), lambda_k^(j+1) U_k(n))` of length `N_j`:
  every gap meets at most two windows `W_j`; every bad window
  (`rho(W_j) <= log_2(N_j / (10 C_k))/100`) contains at least `k + 1`
  distinct blocks of even terms of length exceeding
  `3.5 * 10^(-6) C_k^(-4/5) N_j^(4/5) / log_2 N_j`; and globally either
  `rho_t(n) > ((log_2 lambda_k)/800) J^2` or more than half of the `J`
  windows are bad (same dichotomy for positive cycles).
- **(c) Trivariate `(MG_2)` obstructions and resultant uniqueness.**
  In the trivariate Padé setup (`j_1 + j_2 <= J <= 4`, height `<= H`,
  `3^d > H`, kept band `d/Lambda`, `Lambda >= 100 J^3`): (1) kept
  points have affine dimension `<= 2`, and `<= 1` unless some
  `1 <= q_0 <= 2 J^2` places both `q_0 G_1/(delta d)` and
  `q_0(G_1 + G_2)/(delta d)` within `4 J / Lambda` of integers; when
  affine dimension `<= 1`,
  [[theory/g2_divergence/L13600_complete_bivariate_mg1_and_hybrid_bisection/_index|L13600(a)]]
  applies provided `k != 0` (guaranteed if no nonzero `(t_1, t_2)` with
  `max(|t_1|, |t_2|, |t_1 + t_2|) <= J` satisfies
  `|t_1 G_1 + t_2(G_1 + G_2)| <= d/Lambda`); (2) at most one
  irreducible `g in Z[u, v]` (up to sign) of degree `<= J` and height
  `<= H_g` satisfies `|g(theta_1, theta_2)| <= 2^(-d/(1000 J^2 Lambda))`
  under the hypotheses in the frontmatter; (3) the explicit Collatz-shaped
  `(16, 9, 2)` instance has a 15-dimensional trivariate Padé kernel
  with `A_(0,0,0) = 0` identically; and (4) periodic rational orbits
  `O^K E^G` force `C_k > k` for every rational-blind `(MG_k(C_k))` proof.

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) formally proves the unchecked section 4 transfer on
[[research/g2_divergence/growth_ceiling_l984/gap_counts|the gap-counts page]]
with explicit constants. Clause (b) combines it with
[[theory/g2_divergence/L13599_elementary_multi_gap_even_step_floor/_index|L13599]]
to force `k + 1` distinct long gaps in a majority of octaves whenever
an orbit or cycle fails to accumulate `Omega((log_2 t)^2)` gaps.
Clause (c) isolates the exact obstructions to proving fixed-entrance-10
`(MG_2)` directly via trivariate Padé approximants (double resonance
where every grid stride is resonant, exact `k = 0` cancellation, and
Kronecker-defect vanishing of `A_(0,0,0)`), while proving that any
hypothetical small bivariate factor is unique via Sylvester resultants
and `L591(A.1)`.

## Standing

**Proved, tier 0.** Consumes
[[theory/g2_divergence/L13564_terminal_gap_even_step_floor/_index|L13564]],
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
[[theory/g1_tower/L591_linear_forms_import_row/_index|L591(A.1)]],
[[theory/g2_divergence/L13599_elementary_multi_gap_even_step_floor/_index|L13599]],
and
[[theory/g2_divergence/L13600_complete_bivariate_mg1_and_hybrid_bisection/_index|L13600]].
Note that clause (b) uses only `L13599` (hence `L13564(a)`), plus `L328`
for the cycle corollary; clause (c)(2) uses `L591(A.1)`, while clauses
(c)(3) and (c)(4) are self-contained.

## Scope

This card proves no unconditional window gap floor `(GF)` and leaves
fixed-entrance-10 `(MG_2)` open.

## Evidence

[The evidence script](evidence/main.py) verifies all octave ratios
`lambda_k`, the bad-octave constant `> 3.5e-8`, the `L328` cycle
bit-length constant `120 / ln 2 < 256`, the exact `sympy` 15-dimensional
nullspace with `A_(0,0,0) = 0` identically, the Sylvester height
bound `< 2^34` and resultant `L591(A.1)` constant `< 2^64`, and exact
`Fraction` periodic rational twin identities `O^K E^G`.

## Roadmap

- [ ] Independent adversarial verification under `docs/verification.md` for tier-1 promotion.
- [ ] Establish an unconditional window gap floor `(GF)` or overcome the trivariate double-resonance and Kronecker-defect obstructions to fixed-entrance-10 `(MG_2)`.
