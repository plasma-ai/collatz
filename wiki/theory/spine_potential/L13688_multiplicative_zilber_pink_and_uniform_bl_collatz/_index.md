---
name: theory/spine_potential/L13688_multiplicative_zilber_pink_and_uniform_bl_collatz
desc: |
  Conditional on provisional Alpoge statements L13675, L13676, and
  L13671, constructs an explicit MixedShimura.Datum realizing G_m^d(C),
  proves uniform word-length-independent bounds <= ack(26, d + 6) on
  algebraic seeds along post-gap Collatz curves C'_d admitting any two
  multiplicative relations modulo <mu_infty, 2, 3> with arbitrary wild
  primes p >= 5 (plus a 4-step L13676 height/degree bridge), and proves
  the L13671 k = 2 Kummer lift over arbitrary Q(t) alongside the sharp
  k >= 3 affine-line wall.
tags: []
sources: []
id: L13688
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13675, L13676, L13671).
  (a) CONCRETE EFFECTIVE MULTIPLICATIVE ZILBER-PINK ON G_m^d AND
  ARBITRARY-PRIME COLLATZ RESONANCES (from L13675, L13676, L580,
  L13499, L13503):
  (a1) For every integer d >= 1, equipping Z^(d+1) (basis e_0, ..., e_d)
  with [e_0, e_j] = 2 e_j, [e_j, e_0] = -2 e_j (1 <= j <= d), all other
  brackets 0, grading w = e_0, D.u = 0, J_0 = 0, and mu_0 = -e_0 / 2
  defines a valid MixedShimura.Datum (d + 1) satisfying Small D (d + 1)
  with period domain X = {-e_0 / 2 + s : s in C^d}, full arithmetic
  group Gamma_full = {I + ad(u) : u in ((1/2) Z)^d}, and level-2
  congruence subgroup Gamma_(G_m^d) = {I + ad(u) : u in Z^d} such that
  Gamma_(G_m^d) \ X is isomorphic to G_m^d(C) with Special subvarieties
  precisely the torsion cosets zeta * T subset G_m^d(C).
  (a2) For any fixed Collatz parity word w in {0, 1}^L with at least
  d - 1 even steps (d >= 2) and indices 0 = t_0 < t_1 < ... < t_(d-1) <= L
  having at least one even step strictly between t_(j-1) and t_j for
  every 1 <= j <= d - 1, the 1-dimensional post-gap parametric curve
  C'_d = {(2, 3, y_(t_0)(x), ..., y_(t_(d-1))(x)) : y_(t_j)(x) != 0
  for all j} subset G_m^(d+2) (where y_t(x) = a_t(x + 1) + b_t is the
  shifted shortcut iterate) lies in no proper torsion coset and is cut
  out in uniform Fourier weight delta_w = 2 independent of w and L.
  Hence by L13675 there are at most ack(26, d + 6) algebraic seeds
  x in Qbar (with y_(t_j)(x) != 0 for all j, uniformly independent of
  word length L) for which (y_(t_0)(x), ..., y_(t_(d-1))(x)) satisfies
  any two multiplicatively independent relations modulo
  <mu_infty, 2, 3> involving arbitrary wild primes p >= 5; by L13676
  (via a 4-step global monomiality, dual-lattice recovery, Eqns at
  U_0 = Q e_0, and 0-dimensional elimination bridge), every such seed x
  has effectively computable algebraic degree and Weil-height bounds.
  (a3) For any 2-dimensional parametric surface V subset G_m^d (d >= 5)
  defined by d non-constant affine-linear forms l_1, ..., l_d on A^2
  whose affine zero lines in A^2 are pairwise distinct (hence all
  distinct from the line at infinity W = 0 in P^2), V lies in no proper
  torsion coset and is cut out in G_m^d by d - 2 affine-linear equations
  of uniform Fourier weight delta = 2. Hence by L13675 all atypical
  intersections of V — including every intersection with a
  codimension-(>= 3) torsion coset AND every excess (1-dimensional)
  intersection with a codimension-2 torsion coset — lie in at most
  ack(26, d + 4) optimal subvarieties (while 0-dimensional codimension-2
  intersections are typical and unbounded-length Collatz targets remain
  outside fixed d).
  (b) UNIFORM BOMBIERI-LANG KUMMER LIFT (k = 2) AND SHARP k >= 3 WALL
  (from L13671):
  (b1) For any algebraically independent subset t subset C (finite or
  infinite), any finite extension K / Q(t) of degree D = [K : Q(t)],
  sigma = max(4, D), and every nonzero triple (a, b, c) in (K^x)^3,
  #{(u, v) in Gamma_({2,3})^2 : a u + b v = c} <= 256 * ack(23, sigma + 1)
  (and for any rank-r subgroup Gamma <= K^x with w roots of unity,
  <= w^2 4^(2 r) ack(23, sigma + 1), divided by 4 if -1 in Gamma).
  (b2) For every k >= 3, every Kummer exponent d >= 1, and every
  alpha_1, ..., alpha_k in K^x, the Fermat hypersurface
  S_d : sum_(i=1)^k alpha_i X_i^d = Z^d subset P^k_(Kbar) contains at
  least 3 d^2 distinct projective lines over Kbar (which are Q-rational
  only for special coefficients such as alpha_1 + (-1)^d alpha_2 = 0,
  alpha_3 = 1; in general S_d need not even have K-rational points, e.g.
  K = Q, k = 3, d = 2, alpha_i = -1). Because each line P^1_(Kbar) has
  genus 0, the GeneralType hypothesis of L13671.Count fails identically
  on S_d (while the lines themselves have cancelling proper subsums),
  leaving L13671.Lang unable to close nondegenerate (k + 1)-term
  {2, 3}-unit finiteness without a separate multiplicative-torus
  theorem.
status: proved
tier: 0
depends_on: [L580, L13499, L13503, L13671, L13675, L13676]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13688_multiplicative_zilber_pink_and_uniform_bl_collatz

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13688_multiplicative_zilber_pink_and_uniform_bl_collatz/_proof|_proof]]: Proof of L13688: explicit MixedShimura.Datum realizing G_m^d(C),
uniform weight delta_w = 2 and divisor criterion on post-gap Collatz
curves C'_d, complete 4-step L13676 existential-model height bridge,
L13671 k = 2 Kummer lift over arbitrary Q(t), and 3 d^2 lines
refuting L13671.Count for all k >= 3.

[[theory/spine_potential/L13688_multiplicative_zilber_pink_and_uniform_bl_collatz/evidence/_index|evidence/]]: Exact integer, Fraction, matrix, and complex coordinate-inversion
verification suite (9 checks) for L13688: MixedShimura.Datum Lie
lattice, grading, Killing form, IsAut, and period map for d = 1..5,
post-gap Collatz root chain, Gamma_full chi = -2 e uniform weight
delta_w = 2, 4-step L13676 dual-lattice inversion sign, k = 2 Kummer
lift, and k >= 3 generic 75-line Fermat GeneralType obstruction.

***

**Conditional on provisional Alpöge statements `L13675`, `L13676`, and `L13671`, this card embeds $\mathbb{G}_m^d(\mathbb{C})$ explicitly into `MixedShimura` to prove word-length-independent bounds $\le \operatorname{ack}(26, d + 6)$ on arbitrary-prime multiplicative resonances along post-gap Collatz curves, and establishes the exact $k = 2$ reach and $k \ge 3$ projective-line wall of `UniformBombieriLang`.**

## Significance and scope

Clause (a) demonstrates genuine beyond-Subspace-Theorem leverage from
`L13675` (`ZilberPinkConjecture`) and `L13676` (`ZilberPinkHeights`).
While `L13653` (`EffectiveSubspace`) requires fixing a finite prime set
$S_0 = \{2, 3\}$ in advance, embedding $\mathbb{G}_m^{d+2}(\mathbb{C})$
into `MixedShimura.Datum (d + 3)` and sampling shifted Collatz iterates
across at least $d - 1$ even steps produces a post-gap curve $C'_d$
with strictly decreasing affine roots $0 = r_{t_0} > r_{t_1} > \dots > r_{t_{d-1}}$
(contrasting with pure odd runs, where three consecutive iterates lie
on the proper subtorus $z_1 z_3 z_2^{-2} = 1$). Because every defining
equation of $C'_d$ is affine-linear, its Fourier defining weight is
$\delta_w = 2$ uniformly for all parity words $w$ of arbitrary length
$L$, giving a uniform seed count $\le \operatorname{ack}(26, d + 6)$
for any two independent multiplicative relations modulo
$\langle \mu_\infty, 2, 3 \rangle$ involving arbitrary wild primes
$p \ge 5$, together with an explicit 4-step `L13676` existential-model
bridge to degree and Weil-height bounds.

Clause (b) pins down `L13671` (`UniformBombieriLang`) on varying-coefficient
$\{2, 3\}$-unit equations: at $k = 2$, a degree-$4$ Kummer lift into
$1024$ smooth genus-$3$ quartics yields complete uniformity over
arbitrary transcendental extensions $K/\mathbb{Q}(t)$ of unbounded
transcendence degree, whereas for every $k \ge 3$ and $d \ge 1$ the
Fermat hypersurface contains at least $3 d^2$ lines, identically
blocking `L13671.Count`.

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13675_zilber_pink_conjecture/_index|L13675]]
  and [[../library/alpoge_2026_diophantine_statements/zilber_pink_conjecture|zilber_pink_conjecture]]:
  supplies `MixedShimuraBounds.EffectiveBound`, yielding the model-free
  uniform count $\le \operatorname{ack}(26, d + 6)$ in Clause (a2) and
  the 2D surface count in Clause (a3).
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13676_zilber_pink_heights/_index|L13676]]
  and [[../library/alpoge_2026_diophantine_statements/zilber_pink_heights|zilber_pink_heights]]:
  supplies `MixedShimuraBounds.Models.Heights` (`Model`, `Eqns`,
  `HeightsAtMost`) transferred to standard $\mathbb{G}_m^D$ seed
  heights via the 4-step bridge in Clause (a2).
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13671_uniform_bombieri_lang/_index|L13671]]
  and [[../library/alpoge_2026_diophantine_statements/uniform_bombieri_lang|uniform_bombieri_lang]]:
  supplies `Count` and `Lang` for the $k = 2$ Kummer lift and $k \ge 3$
  obstruction in Clause (b).
- [[theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580]],
  [[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499]],
  and [[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503]]:
  supply the bounded-bank, few-circuit, and varying-coefficient unit
  contexts where Clauses (a3) and (b) apply and hit their fixed-dimension
  ceilings.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from
the repository root:

```sh
uv run --no-sync python -O wiki/theory/spine_potential/L13688_multiplicative_zilber_pink_and_uniform_bl_collatz/evidence/main.py
```

Both the default run and `--quick` execute all 9 checks in under one
second.

## Current standing

Proved conditionally, tier 0. This card has **provisional conditional
standing**: its positive conclusions depend on the unreleased
statements-only imports `L13675`, `L13676`, and `L13671` (from
`statements_only.tar.gz`, treated as proved for now pending release of
their proofs), while the $\mathbb{G}_m^d \subset \mathrm{MixedShimura}$
datum construction, post-gap root-chain divisor criterion, and $k \ge 3$
line obstruction hold unconditionally. Every step — including the
uniform $\delta_w = 2$ normalization, puncture exclusion $y_{t_j}(x) \neq 0$,
and 4-step `L13676` existential-model bridge — survived independent
fresh-context hostile verification.

## Roadmap

- [ ] Re-evaluate conditional standing once proofs for `L13675`,
      `L13676`, and `L13671` are publicly released and audited.
- [ ] Explore higher-dimensional post-gap Collatz surfaces ($d \ge 5$)
      where codimension-$\ge 3$ wild-prime resonances arise naturally.
