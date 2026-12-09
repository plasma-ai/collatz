---
name: theory/g0_cycles/L13577_signed_dual_lattice_l1_barrier
desc: |
  Signed cross-polytope barrier for the dual lattice Lambda = L^(-T) Z^K at
  K = 10 (no non-integer vector with l1 norm at most 1) and exact hyperplane
  kernel identity showing why generic lambda_K bounds on L_M are tautological.
tags: []
sources: []
id: L13577
statement: |
  Let w = (e_0, ..., e_(K-1)) (K >= 1) be a word of positive integers with
  A = sum_(i=0)^(K-1) e_i, E_0 = 0, E_(i+1) = E_i + e_i, conductor
  Delta = 2^A - 3^K > 0, states x_i = r_i / Delta satisfying
  2^(e_i) x_(i+1) - 3 x_i = 1, reduced denominator
  q(w) = Delta / gcd(Delta, r_0), and reduced numerator vector
  X = q(w) x in Z^K. Let (L u)_i = 2^(e_i) u_(i+1) - 3 u_i,
  Lambda = L^(-T) Z^K = {lambda in Q^K : L^T lambda in Z^K},
  v_i = 2^(E_i) 3^(-i) mod Delta, and for 0 <= t < Delta let
  h_sig(t) in (-1/2, 1/2)^K have coordinates
  h_(sig,i)(t) = smod(t v_i, Delta) / Delta, where smod(a, Delta) is the
  unique residue of a modulo Delta in [-(Delta - 1)/2, (Delta - 1)/2].
  (1) Signed coset minimizer and K = 10 cross-polytope barrier: the vectors
  h_sig(t) (0 <= t < Delta) form a complete system of coset representatives
  for Lambda / Z^K, and each h_sig(t) is the unique simultaneous minimizer of
  ||lambda||_p (1 <= p <= infinity) over h_sig(t) + Z^K. On the length-10
  word w = (1, 1, 2, 1, 2, 2, 1, 2, 2, 2) (A = 16, Delta = q(w) = 6487),
  min_(1 <= t < 6487) ||h_sig(t)||_1 = 6867/6487 > 1; hence no vector
  lambda in Lambda \ Z^K satisfies ||lambda||_1 <= 1 and no nonzero vector
  lambda in Lambda \ {0} satisfies ||lambda||_1 < 1.
  (2) Cycle-relation kernel and lambda_K(L_M) tautology (K >= 2): for every
  integer M >= 1 let L_M = {c in Z^K : 2^M divides c . X},
  H_X = {c in Z^K : c . X = 0}, and L_0 the sublattice spanned by the K - 1
  cycle differences (2^(e_i) b_(i+1) - 3 b_i) - (2^(e_0) b_1 - 3 b_0)
  (1 <= i <= K - 1). Then X is primitive with every coordinate odd,
  L_0 subset H_X subset L_M, [H_X : L_0] = Delta / q(w) = gcd(Delta, r_0),
  det(H_X) = q(w) ||x||_2, det(L_0) = Delta ||x||_2, and det(L_M) = 2^M. The
  K-th Euclidean successive minimum of L_M always satisfies
  lambda_K(L_M, ||.||_2) >= 2^M / (q(w) ||x||_2) (and
  lambda_K(L_M, ||.||_inf) >= 2^M / (K q(w) x_max)); moreover, whenever
  lambda_(K-1)(H_X, ||.||_2) < 2^M / (q(w) ||x||_2), one has
  lambda_i(L_M, ||.||_2) = lambda_i(H_X, ||.||_2) for 1 <= i <= K - 1 and
  2^M / (q(w) ||x||_2) <= lambda_K(L_M, ||.||_2) <= (2^K / omega_K) *
  (2^M / (q(w) ||x||_2)), where omega_K is the volume of the Euclidean unit
  ball in R^K.
  [map: exact (3x + 1)/2^e steps]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T08:15:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13577_signed_dual_lattice_l1_barrier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13577_signed_dual_lattice_l1_barrier/_proof|_proof]]: Proof of L13577: signed dual-lattice coset minimization and K = 10
cross-polytope barrier, plus exact covolume identities and two-sided
lambda_K(L_M) bounds for the cycle-relation hyperplane H_X.

[[theory/g0_cycles/L13577_signed_dual_lattice_l1_barrier/evidence/_index|evidence/]]: Exact integer and rational checks for L13577: exhaustive 6486-coset
verification of w = (1, 1, 2, 1, 2, 2, 1, 2, 2, 2), exact L^T inversion
on the minimizing coset, and exact covolume and kernel identity checks.

***

**Relaxing step B from nonnegative dual vectors to the signed $\ell_1$-ball
$\|\lambda\|_1\le1$ still fails already at $K=10$, and generic
$\lambda_K(\mathcal L_M)$ lattice bounds on the congruence lattice
$\mathcal L_M$ collapse tautologically onto the cycle-relation hyperplane
$H_X$.**

## Statement

Let $w=(e_0,\dots,e_{K-1})$ ($K\ge1$) be a word of positive integers,
indexed modulo $K$, with $A=\sum_{i=0}^{K-1}e_i$, $E_0=0$,
$E_{i+1}=E_i+e_i$, and positive conductor $\Delta=2^A-3^K>0$. Let
$r_i=\sum_{d=0}^{K-1}3^{K-1-d}2^{E_{i+d}-E_i}$, $x_i=r_i/\Delta$,
$q(w)=\Delta/\gcd(\Delta,r_0)$, and $X=q(w)x\in\mathbb Z^K$, so that
$2^{e_i}x_{i+1}-3x_i=1$ and $2^{e_i}X_{i+1}-3X_i=q(w)$. Let $L$ be the
$K\times K$ matrix with $(Lu)_i=2^{e_i}u_{i+1}-3u_i$, let
$\Lambda=L^{-\mathsf T}\mathbb Z^K=\{\lambda\in\mathbb Q^K:L^{\mathsf T}\lambda\in\mathbb Z^K\}$,
and let $\mathbf b_0,\dots,\mathbf b_{K-1}$ be the standard basis of
$\mathbb Z^K$. For $0\le i<K$, let $v_i\equiv 2^{E_i}3^{-i}\pmod{\Delta}$.
For $0\le t<\Delta$, define $h_{\mathrm{sig}}(t)\in(-1/2,1/2)^K$ by

$$
h_{\mathrm{sig},i}(t)=\frac{\operatorname{smod}(t v_i,\Delta)}{\Delta},
$$

where $\operatorname{smod}(a,\Delta)$ is the unique integer congruent to
$a\pmod{\Delta}$ in $[-(\Delta-1)/2,(\Delta-1)/2]$.

**Claim.**

- **(1) Signed coset minimizer and $K=10$ cross-polytope barrier.** The
  $\Delta$ vectors $h_{\mathrm{sig}}(t)$ ($0\le t<\Delta$) form a
  complete set of coset representatives for $\Lambda/\mathbb Z^K$, and
  each $h_{\mathrm{sig}}(t)$ is the unique simultaneous minimizer of
  $\|\lambda\|_p$ ($1\le p\le\infty$) over its coset
  $h_{\mathrm{sig}}(t)+\mathbb Z^K$. For the length-$10$ word
  $w=(1,1,2,1,2,2,1,2,2,2)$ ($A=16$, $\Delta=q(w)=6487$),

  $$
  \min_{1\le t<6487}\|h_{\mathrm{sig}}(t)\|_1=\frac{6867}{6487}>1.
  $$

  Consequently, no vector $\lambda\in\Lambda\setminus\mathbb Z^K$
  satisfies $\|\lambda\|_1\le1$, and no nonzero vector
  $\lambda\in\Lambda\setminus\{0\}$ satisfies $\|\lambda\|_1<1$.

- **(2) Cycle-relation kernel and $\lambda_K(\mathcal L_M)$ tautology.**
  Assume $K\ge2$. For every integer $M\ge1$, define

  $$
  \mathcal L_M:=\{c\in\mathbb Z^K:2^M\mid c\cdot X\},\qquad
  H_X:=\{c\in\mathbb Z^K:c\cdot X=0\},
  $$

  and let $\mathcal L_0\subset\mathbb Z^K$ be the sublattice spanned by
  the $K-1$ cycle differences
  $v^{(i)}:=(2^{e_i}\mathbf b_{i+1}-3\mathbf b_i)-(2^{e_0}\mathbf b_1-3\mathbf b_0)$
  ($1\le i\le K-1$). Then:

  - $X$ is primitive in $\mathbb Z^K$ with every coordinate odd;
  - $\mathcal L_0\subset H_X\subset\mathcal L_M$, with exact index
    $[H_X:\mathcal L_0]=\Delta/q(w)=\gcd(\Delta,r_0)$ and exact
    covolumes $\det(H_X)=q(w)\|x\|_2$, $\det(\mathcal L_0)=\Delta\|x\|_2$,
    and $\det(\mathcal L_M)=2^M$;
  - the $K$-th successive minima of $\mathcal L_M$ satisfy unconditionally

    $$
    \lambda_K(\mathcal L_M,\|\cdot\|_2)\ge\frac{2^M}{q(w)\|x\|_2},
    \qquad
    \lambda_K(\mathcal L_M,\|\cdot\|_\infty)\ge\frac{2^M}{K\,q(w)\,x_{\max}},
    $$

    where $x_{\max}=\max_i x_i$; and whenever
    $\lambda_{K-1}(H_X,\|\cdot\|_2)<2^M/(q(w)\|x\|_2)$, one has
    $\lambda_i(\mathcal L_M,\|\cdot\|_2)=\lambda_i(H_X,\|\cdot\|_2)$
    for $1\le i\le K-1$ and

    $$
    \frac{2^M}{q(w)\|x\|_2}\le\lambda_K(\mathcal L_M,\|\cdot\|_2)
    \le\frac{2^K}{\omega_K}\cdot\frac{2^M}{q(w)\|x\|_2},
    $$

    where $\omega_K=\pi^{K/2}/\Gamma(K/2+1)$ is the volume of the
    Euclidean unit ball in $\mathbb R^K$.

## What it says

**Signed $\ell_1$-witnesses fail beyond nonnegative step B.**
[[theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/_index|L13570 (tier 0)]]
proved that nonnegative dual witnesses ($\lambda_i\ge0$,
$0<\sum_i\lambda_i<1$) fail on every $\{1,2\}$-word whose states are all
at least $3$. Replacing nonnegativity with the signed cross-polytope
condition $\|\lambda\|_1<1$ (which still forces $|\sum_i\lambda_i|<1$)
recovers signed witnesses on many small $\{1,2\}$-words, but clause (1)
exhibits an explicit $\{1,2\}$-word at $K=10$ (with conductor
$\Delta=q(w)=6487$) on which even the full signed cross-polytope
$\|\lambda\|_1\le1$ contains no non-integer dual vector. Heuristically
this reflects the volume collapse $\mathrm{Vol}(\|\lambda\|_1\le1)=2^K/K!$,
which already drops below $1/\Delta$ near $K=10$.

**Why generic geometry-of-numbers bounds on $\mathcal L_M$ cannot prove a
denominator floor.** A non-vanishing vector $c\in\mathcal L_M\setminus H_X$
implies $2^M\le|c\cdot X|\le\|c\|_2\,q(w)\|x\|_2$, hence
$q(w)\ge 2^M/(\|c\|_2\|x\|_2)$. Clause (2) shows that the $(K-1)$-dimensional
vanishing hyperplane $H_X$ (which contains the explicit cycle-relation
sublattice $\mathcal L_0$) already has covolume $q(w)\|x\|_2$, forcing
$\lambda_K(\mathcal L_M,\|\cdot\|_2)$ itself to sit within a $K$-dependent
factor of $2^M/(q(w)\|x\|_2)$ as soon as $2^M$ exceeds
$\|X\|_2\,\lambda_{K-1}(H_X,\|\cdot\|_2)=q(w)\|x\|_2\,\lambda_{K-1}(H_X,\|\cdot\|_2)$. Bounding $\lambda_K(\mathcal L_M)$ from above by
Minkowski's theorem and determinant/minimum estimates on $H_X$ therefore
requires knowing $q(w)$ from below already; an external word-structure
input (such as the repeat-separation vector outside $H_X$ used in
[[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|L13575]])
is indispensable.

## What it does not give

- **No barrier against signed witnesses with $\|\lambda\|_1>1$ and
  $0<|\sum_i\lambda_i|<1$.** On the same $K=10$ word $w$, signed coset
  vectors with $\|\lambda\|_1>1$ can still have coordinate sum strictly
  between $-1$ and $1$; clause (1) rules out the $\ell_1$-ball criterion
  $\|\lambda\|_1\le1$ (and $\|\lambda\|_1<1$), not every signed linear
  functional on $\Lambda$.
- **No exclusion of any cycle.** Like `L13570`, this claim maps a
  barrier on two proof strategies rather than excluding cycles.
- **No lower bound on $\lambda_K(\mathcal L_M)$ for small $M$ beyond the
  universal inequality.** The upper half of the sandwich in clause (2)
  requires $\lambda_{K-1}(H_X,\|\cdot\|_2)<2^M/(q(w)\|x\|_2)$.

## What was on file and what is new

- **On file:**
  [[theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/_index|L13570 (tier 0)]]
  classifies nonnegative dual witnesses on $\{1,2\}$-words;
  [[research/g0_cycles/integer_root_arithmetic/denominator_floor|the denominator-floor research page]]
  discusses congruence-lattice approaches to bounding $q(w)$.
- **New here:** the signed coset minimizer property and explicit $K=10$
  cross-polytope counterexample $6867/6487>1$, and the exact index,
  covolume, and two-sided $\lambda_K(\mathcal L_M)$ sandwich for
  $\mathcal L_0\subset H_X\subset\mathcal L_M$.

**The search behind "new".** Checked on 2026-12-07 across
`wiki/lemmas.md`, `wiki/theory/g0_cycles/`, and
`wiki/research/g0_cycles/` for `6487`, `6867`, `h_sig`, `cross-polytope`,
`L_0`, and `lambda_K`. No ledger row or page stated the $K=10$ signed
$\ell_1$ counterexample or the exact $\mathcal L_0\subset H_X\subset\mathcal L_M$
covolume sandwich.

## Standing

**Proved, tier 0 (author-recorded).** No tier-granting review record is
filed in the corpus, and no Lean proof covers this claim. An independent
second reader audited both clauses on 2026-12-07 and verified the $K=10$
minimum $6867/6487$ via exact Gauss-Jordan inversion of $L^{\mathsf T}$
and exhaustive coset enumeration (`refutation-failed`).

**Dependency roles.** None; the proof is self-contained and uses only
exact linear algebra, Hadamard's inequality, and Minkowski's Second
Theorem.

## How to verify

Read [_proof.md](_proof.md), then run the evidence from the repository
root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13577_signed_dual_lattice_l1_barrier/evidence/main.py

## Roadmap

- [ ] File an independent review under `docs/verification.md` to promote
  to tier 1 (no unreviewed dependencies).
- [ ] Determine whether any non-$\ell_1$ signed dual-lattice criterion
  avoids the $K=10$ volume collapse while remaining constructive.
