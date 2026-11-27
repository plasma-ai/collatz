---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/phase_interface
title: The normalized S-unit interface for a phase eliminant
desc: |
  The direct phase determinant has no dyadic excess beyond its first monomial; fixed-arity valuation and solution-count theorems do not supply a hidden height saving.
tags: []
sources:
- Bugeaud and Laurent, J. Number Theory 61 (1996), Theorem 3.
- Evertse, Compositio Mathematica 53 (1984), Theorem 2, display (14).
- Evertse, Schlickewei and Schmidt, Annals of Mathematics 155 (2002), Theorem 1.1.
created: 2026-10-26T22:00:00Z
updated: 2026-10-26T22:00:00Z
---

# The normalized S-unit interface for a phase eliminant

[[theory/g2_divergence/L4313_phase_eliminant_contact/_index|L4313]]
gives the complete dyadic valuation of
$H_{u,v}=a_uE_v-a_vE_u$ from the first mismatch of $u^\infty,v^\infty$.
Its collected expansion has no excess over its termwise minimum
valuation, even after formal polynomial factors are removed.
This is an elementary proof independent of the published estimates
discussed below.

## Retained cross-level test

The [evidence](evidence/_index.md) reconstructs 150 crossing words
from the retained adjacent-depth selectors. Multiplication by
$D=(Y-1)(X^2-Y^3)$ clears the geometric zero-tail and $110$-filler
sums and satisfies $D(3,2)=1$.

| Selector | Collected terms in $H$ | Collected terms in $DH$ | Dyadic excess |
| --- | ---: | ---: | ---: |
| Slow de Bruijn | 126--37552 | 64--4742 | 0 |
| Slow Thue--Morse | 126--37554 | 64--4742 | 0 |
| Distinct tail | 228--111888 | 66--3596 | 0 |

The largest cleared coefficient is one in absolute value for the
slow selectors and two for the distinct-tail selector. These counts
describe the specified expansions. They are not lower bounds on every
sparse representation; short windows still have bounded-term formulas.
The zero excess is the consequence relevant to the proposed estimate.

## What the published estimates would require

**Read status.** The retained source statements are claims checked,
with their published proofs not verified here. No claim L4313--L4316
depends on them. The following calculation diagnoses an attempted
application; it does not import a new height premise.

[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud--Laurent Theorem 3]]
requires multiplicatively independent $p$-adic units and includes both
base heights. At $p=2$, the base two is not a unit. After equal
two-valuations of two pure $\{2,3\}$-unit terms are removed, their
remaining powers of three are dependent; elementary lifting of the
exponent is the relevant calculation. Moving coefficients cannot be
absorbed into a height-independent constant.

Conditionally applying
[[../library/evertse_1984_sums_of_s_units/_index|Evertse's Theorem 2, display (14)]],
take $K=\mathbb Q$, fixed $S$ containing infinity and two, and
$T=\{2\}$. For a fixed number $n$ of nonzero integer $S$-units
$x_i$ with no vanishing nonempty subsum, the product over $S$ of
each term's absolute values is one. Taking logarithms of (14) gives

$$
v_2\left(\sum_i x_i\right)-\min_i v_2(x_i)
\le\epsilon\log_2\max_i|x_i|+C_{\epsilon,S,n}.
$$

Both $S$ and arity must be fixed. The bound has an ineffective
constant at the source's stated strength. Omitting the minimum is
false: $2^m+3\cdot2^m$ contradicts that assertion for fixed small
$\epsilon$ as $m$ grows. In the canonical phase expansion the
normalized left side is already zero by L4313. Therefore this
application yields no new restriction on it.

[[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/theorem_1_1|ESS Theorem 1.1]]
counts nondegenerate solutions of a fixed equation in a fixed-rank
multiplicative group. It is not a valuation estimate or an effective
onset bound. The required same-history occurrence and full height
cannot be obtained merely by changing which theorem is cited.

A different representation with controlled coefficients, fixed arity,
proved nondegeneracy and genuine extra cancellation would be new
input. Large odd numerical content and different multiple-form
families lie outside the phase identity's obstruction.
