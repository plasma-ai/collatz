---
name: theory/models_computation/tao_power_rate/L13823_fourier_entropy_at_every_time
desc: |
  An upper bound on the Fourier entropy of any unit-vector
  observation of the endpoint and odd count has a square
  root error in the bit length. Ordinary entropy has a
  binomial formula through the transition. Concentration
  permits an exceptional component.
tags: []
sources: []
id: L13823
statement: |
  Use shortcut T(2x)=x, T(2x+1)=3x+2, binary logarithms,
  S=log N, theta=log 3, gamma=1-theta/2. Let x be uniform
  on the integers in [N,2N), N an integer at least two.
  Set Z_k=(T^k x,J_k(x)), with J_k counting odd departures
  by time k. For every assignment F of Hilbert unit vectors
  to these pairs let p_a be the squared norm of the mean
  of F(Z_k) exp(-2 pi i ax/N), for a modulo N. Then p is
  a probability vector with Shannon entropy at most
  max(S-gamma k,0)+O(sqrt S), with an absolute constant.
  For orthogonal labels H(p)>=H(Z_k). For A binomial
  with parameters k,1/2, H(Z_k) equals
  E max(S-k+theta A,0) + (log(1+min(k,S)))/2 + o(log S),
  uniformly in integers k>=0 as N tends to infinity.
  For a sign G on positive integers with G(Tx)=G(x) for
  x>x_0, using G(x) in place of F(Z_k) gives entropy
  O_{x_0}(sqrt S). For k=ceil(130 S) use the sign which
  is positive exactly at endpoints 1 and 2. All positive
  integers reach one iff the sum of p_a over nonzero a
  with p_a>=2^(-sqrt(S) log S) has lower limit zero.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13744, L13756, L13778, L13782, L13790]
created: 2026-12-13T05:24:16Z
updated: 2026-12-13T05:40:25Z
---

# theory/models_computation/tao_power_rate/L13823_fourier_entropy_at_every_time

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13823_fourier_entropy_at_every_time/_proof|_proof]]: Split each progression by two and estimate the
information in the choice of lift. Transport signed
differences of ternary laws at fixed count. For the
ordinary entropy keep the time of entry into a fixed
range and the exact orbit thereafter.

***

**At the critical time both the entropy of the pair and
the Fourier entropy of its orthogonal encoding have order
the square root of the initial bit length.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ and binary logarithms. Set
$$
 S=\log N,\qquad \theta=\log 3,\qquad \gamma=1-\theta/2
$$
for integer $N\ge2$. Take a uniform integer $x$ in
$[N,2N)$. Write $J_k(x)$ for the number of odd states at
times $0,\ldots,k-1$ and $Z_k=(T^k x,J_k(x))$. For any
assignment $F$ of unit vectors in a complex Hilbert space
to the pairs, form the probability vector
$$
     p_a=\left\|\mathbb E F(Z_k)e^{-2\pi i ax/N}\right\|^2,
                       \qquad a\bmod N .
$$
With $H$ denoting Shannon entropy in bits, uniformly in
all integers $k\ge0$ and all such assignments,
$$
              H(p)\le (S-\gamma k)_++O(\sqrt S),               \tag{1}
$$
where $z_+=\max(z,0)$. For orthogonal vectors at distinct
pairs, $H(p)\ge H(Z_k)$. For $A_k$ binomial with
parameters $k,1/2$, uniformly in $k$ as $N\to\infty$,
$$
 H(Z_k)=\mathbb E(S-k+\theta A_k)_+
             +\tfrac12\log(1+\min(k,S))+o(\log S).             \tag{2}
$$
Replacing $F(Z_k)$ by any sign $G(x)$ satisfying
$G(Tx)=G(x)$ for $x>x_0$ gives $H(p)\ll_{x_0}\sqrt S$.

Take $k=\lceil130 S\rceil$ and use the sign
$2[T^k x\in\{1,2\}]-1$. All positive integers reach
one if and only if
$$
       \liminf_{N\to\infty}
       \sum_{\substack{a\ne0\\p_a\ge 2^{-\sqrt S\log S}}}p_a=0.
                                                               \tag{3}
$$

## What it says

At $k=\lfloor S/\gamma\rfloor$, (2) divided by $\sqrt S$
tends to $\theta/(2\sqrt{2\pi\gamma})$ by the central
limit theorem and the bounded second moment of the
normalized centered binomial. Thus the error order in
(1) is necessary even at one fixed choice of the date.
At $k=\lceil130 S\rceil$, (2) still has the term
$\tfrac12\log S$ even under full convergence. The
proof recovers this term from the uncertainty in the
first date the auxiliary walk reaches a fixed low height.

## What it does not give

The sign of ever visiting five satisfies the sign hypothesis
except at five. The sets of visitors to five and to 85
are disjoint, since the next odd state in each case
is one. Apply [[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]] to each target at $X=2N$.
Keep the odd starts in $[N,2N)$ and double those in
$(N/2,N)$. This injects both sets into the sampling
interval, preserving their visits. Thus both signs occur
with proportions bounded below. Concentration alone
permits positive mass above the threshold in (3).

## Comparison

The fair count in [[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]] describes the approach
to the transition. Formula (2) counts the information
retained even after a long continuation. Estimate (1)
controls the additive Fourier transform on the ordinary
starting interval. The comparison covers Fourier and
spectral entropy, entropy of the endpoint or odd count,
pair fusion, invariant signs, tilted minima and joint
digit mixing in the ledger, theory, research and library.

## Standing

Proved, tier 0, recorded by Plasma AI.
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_proof|L13744 (b1)]]
supplies the pair estimate for integer translations.
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_proof|L13756 (E2)]]
bounds the error in making one ternary digit uniform
while retaining the sum of the gaps.
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790, proof §1]]
permits the replacement of one step in the law of the pair.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] supplies the limiting law of the tilted
minimum and the existence of the visiting density.
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]] gives the positive lower counts used
to pass from that density to all ordinary starts.

## How to verify

Check the two different entropy terms in the splitting
of a list. Track the zero-depth correction in the trit
expansion and restore positive weights before the final
upper bound. In (2) keep the stop date in both the
count and the remaining number of steps. The bound on
its ambiguity can depend on the fixed stopping height.

## Roadmap

- [x] Bound the two entropies at every time and obtain
  the finite Fourier test.
- [ ] Independent adversarial verification for tier 1.
- [ ] Prove the upper estimate on nonzero mass in (3).
