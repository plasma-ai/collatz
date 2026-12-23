---
name: theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement
desc: |
  The probability of permanent failure to agree in both site
  and adjusted odd count has a relative asymptotic for moving affine
  parameters. Conditional on failure the two first-visit labels
  are asymptotically independent.
tags: []
sources:
  - "David Leen, Exact rates in Collatz synchronization, version 1, Theorems 7.2 and 7.3"
  - "David Leen, Late synchronization and the geometry of Collatz families, version 1, Theorem 9.4 and Corollary 9.5"
  - "u/lean_assurance_lab, The asymptotic frequency of permanent disagreements between affine Collatz starts, version 1, main display and C1358"
id: L14401
statement: |
  Use T(2n)=n, T(2n+1)=3n+2. Write J_j for the odd count
  before j. Let y=3^d x+I with integers d>=0, I not both zero.
  Let D_j=d+J_j(y)-J_j(x), tau the first j with D_j=0
  and T^j x=T^j y, infinity if none. L is d plus the sum
  over j>=0 of the probabilities of D_j=0, D_(j+1)!=0
  on fair low bits. For d=O(sqrt m), ln(2+|I|)=o(m),
  Pr_fair(tau>m)~erf(L/sqrt m). Now take B=log_2 X,
  d=O(sqrt B), ln(2+|I|)=o(B), gamma=1-(log_2 3)/2 and
  P=erf(L sqrt(gamma/B)). Uniformly on positive x<=X with
  y positive, optionally in one class mod 3^ell for ell=o(B),
  Pr(tau=infinity)~P. Label each start by the first visit to
  a fixed finite set F or by its eventual meeting component
  if there is no visit. Conditional on tau=infinity the joint
  law tends in total variation to two independent copies of
  the natural label law. Unequal labels with finite tau have
  probability o(P). The label result uses the finite-place
  rational Subspace Theorem. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14130, L14131, L14135, L14311]
created: 2026-12-23T03:05:54Z
updated: 2026-12-23T03:11:45Z
---

# theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_proof|_proof]]: Count the remaining departures from ties. Expose an
initial block of bits and erase the resulting ternary class.
On surviving pairs the two scales separate beyond the
remaining square root fluctuations.

***

**Persistent disagreement of two starts.** For a positive shift
$k=X^{o(1)}$ the number of $x\le X$ for which $x,x+k$ never
agree in both site and count is asymptotic to
$$
             2L_{0,k}\sqrt{\gamma/\pi}\ X/\sqrt{\log_2 X}.
$$
The factor $L_{0,k}$ is at least one and may depend on $X$.
For any bounded real mark $f$, meaning that $f(Tx)=f(x)$
except on finitely many positive integers, the expected square
of $f(x)-f(y)$ in the experiment of the statement is
$$
                   2\operatorname{Var}_d(f)P+o(P)
$$
with natural variance. In particular the probability that
exactly one of the two visits $1$ is $2\rho(1-\rho)P+o(P)$
for visitor density $\rho$.

## What it does not give

The relative probability concerns simultaneous agreement in site
and count. It can be positive even when all starts visit one. The
coefficient for a change of visitor status vanishes if $\rho=1$.
The result does not decide whether $\rho=1$.

## Standing

Proved, tier 0. Fresh mathematical readers checked the fair
constant, the digit comparison and the label argument separately.
The readings use the manuscript results as inputs. Leen's two
preprints cited above cover fixed states and translations in
the fair experiment. The third preprint counts the two orders
of a binary disagreement for fixed parameters. The conditional
law here concerns positive integers and the absence of agreement
at every date.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]]
is the fixed-parameter starting point. We reuse its argument at
the final cutoff. Its broader progression assertion for fixed
parameters is separate. The pair comparison of
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
gives the survival limit from the residual gap on fair bits.
Theorem A(2) and (3) of the manuscript,
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
and [[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]],
supply the tight landing site and the window of order the square
root of the log height for its time. The lemma
`tracks_label_densities` supplies the completed label marginals.
The manuscript's separated scales lemma uses the finite-place
rational Subspace Theorem for the conditional label assertion.

## How to verify

Read `pair_absolute_gap` through `neighbours_constants` and
`tracks_erasing_residue` in
`paper/parts/p02_two_starts/pair_law.tex`. In the proof of
`eng_digit_lemma` part (b), check the two size requirements
of each round separately. For the product law compare
`lem_separated_scales` in `shifts_and_residues.tex`.

## Roadmap

For $d/\sqrt B\to a>0$ the limiting probability of permanent
disagreement is $\operatorname{erf}(a\sqrt\gamma)$. Translations
of polynomial size still require a different analysis.
