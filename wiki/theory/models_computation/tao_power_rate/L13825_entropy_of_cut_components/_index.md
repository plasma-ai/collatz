---
name: theory/models_computation/tao_power_rate/L13825_entropy_of_cut_components
desc: |
  The entropy of the component at a finite cut
  under reciprocal sampling has two limiting terms.
  A maximum of a fair walk accounts for first exits.
  The remaining term vanishes precisely under full
  convergence.
tags: []
sources: []
id: L13825
statement: |
  For shortcut T on the positive integers retain both ends
  of each edge in [1,Y], discarding other edges, and take
  weak components C. Let L_Y(x) be the minimum in the
  component of x, Z_s=sum_{x<=Y} x^(-s) and
  W_s=sum_C (sum_{x in C} x^(-s))^(1/s).
  Use Shannon entropy H in nats. Let d be the probability
  vector of natural densities of full components, J_j
  the cumulative count in j independent fair bits,
  and b=E ln sup_{j>=0} 3^(J_j)/2^j. Jointly as
  Y tends to infinity and s approaches 1 from above,
  (W_s-Z_s^(1/s))/(1-Y^(1-s)) tends to b+H(d)<infinity.
  This also holds at s=1 by continuous extension.
  For X on [1,Y] of mass 1/(x Z_1), H(L_Y(X)) tends to
  b+H(d). Its lower limit is at most b iff every start
  reaches one.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13782, L13790, L13824]
created: 2026-12-13T06:32:57Z
updated: 2026-12-13T06:33:08Z
---

# theory/models_computation/tao_power_rate/L13825_entropy_of_cut_components

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13825_entropy_of_cut_components/_proof|_proof]]: Bound the tail of the late labels on each shell.
Sum the early labels by exit time. Control the
overlap after normalization even as the order
approaches one arbitrarily quickly.

***

**Sampling with probability proportional to the reciprocal
of the input, the entropy of its component tends to a fixed
constant plus the entropy of the full component densities.**

## Statement

Use $T(2x)=x,T(2x+1)=3x+2$ on the positive integers.
Use weak components, keeping only edges with both ends
in $[1,Y]$ at an integer cut $Y\ge2$. Denote the partition
by $\mathcal C_Y$ and take $\mathcal C_\infty$ to be the
full partition. Use natural logarithms and Shannon entropy
$H(p)=-\sum p_i\ln p_i$ with zero terms set to zero. Put
$$
    W_s(Y)=\sum_{C\in\mathcal C_Y}
                    \left(\sum_{x\in C}x^{-s}\right)^{1/s}.
$$

For each full component $C$ let $d_C$ be its natural
density. Let $e_i$ be independent fair bits and put
$$
 A_j=2^{-j}3^{\sum_{i=1}^j e_i},\quad A_0=1,\qquad
 b=\mathbb E\ln\sup_{j\ge0} A_j.
$$
The constant $b$ is finite and positive. Indeed
$\mathbb E\sqrt{A_j}=((1+\sqrt3)/(2\sqrt2))^j$ and
$\ln^+ z\le 2\sqrt z$. This also bounds the error from
truncating at any depth geometrically. Define
$Z=Z_s(Y)=\sum_{x\le Y}x^{-s}$. Then
$$
 \boxed{\displaystyle
 \lim_{\substack{Y\to\infty\\s\downarrow1}}
 \frac{W_s(Y)-Z^{1/s}}{1-Y^{1-s}}=b+H((d_C)_C).}                 \tag{1}
$$
The expression extends to $s=1$ by its right limit at
each $Y>1$. This limit is $Z_1(Y)/\ln Y$ times the entropy
of the cut component for a random input of probability
$1/(x Z_1(Y))$. In particular, writing $L_Y(x)$ for the
least integer in the cut component of $x$, one has
$$
       \lim_Y H(L_Y(x))=b+H((d_C)_C)                            \tag{2}
$$
for this harmonic input.
and the limit is finite. All positive starts reach one
if and only if this entropy has lower limit at most $b$.

## What it says

There is no restriction on $(s-1)\ln Y$ in (1).
The small mass of starts exiting promptly carries a
positive amount of information about the cut component.
The remaining information in the limit comes from the
partition of the ordinary positive integers by eventual
meeting.

## What it does not give

The argument supplies no rate for convergence of the
partition on a growing initial segment. The upper bound
$b$ in (2) stays open. Even the contribution of just
one additional full component would violate it.

## Comparison

[[theory/models_computation/tao_power_rate/L13824_reciprocal_minima_at_a_cut/_proof|L13824]] uses a fixed order $s>1$ or $s=\infty$.
The exponent in the bound on late sites there tends
to zero with $s-1$. Here a uniform tail on the numerical
labels controls their entropy even as the order approaches
one. The comparison covers component sizes and minima,
weighted sums over first exits and entropy in the ledger,
theory, research and library.

## Standing

Proved, tier 0, recorded by Plasma AI.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives the density law for invariant sets.
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
supplies strictly positive lower counts.
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790 §2]]
couples the count and the state to a stopped fair path.
[[theory/models_computation/tao_power_rate/L13824_reciprocal_minima_at_a_cut/_proof|L13824]]
bounds the number of late labels and the cost of long
paths before a first exit.

## How to verify

Keep the state as well as the count in the coupling.
For (4) retain the factor $1-\alpha$ in the power
of the support size. In (7) check truncation in the
regime $(s-1)\ln Y\to0$. A bound on the unnormalized
mass alone would lose precision there.

## Roadmap

- [x] Compute the joint limit and identify its value at
  the entropy endpoint.
- [ ] Independent adversarial verification for tier 1.
- [ ] Bound the lower limit in (2) by $b$.
