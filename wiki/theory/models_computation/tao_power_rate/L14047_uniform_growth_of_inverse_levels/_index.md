---
name: theory/models_computation/tao_power_rate/L14047_uniform_growth_of_inverse_levels
desc: |
  The least weighted predecessor count and the count at a typical
  root have the same exponential rate at each positive weight.
tags: []
sources: []
id: L14047
statement: |
  Use the shortcut T on signed integers. For each fixed w>0 sum
  w^J over sources reaching a unit root y (3 does not divide y)
  at exactly n steps, J the odd count. The least and typical
  sums have nth root tending to 1+w/3 through w*=3a/(1-a) and
  w^a above w*, where h(a)=a log_2 3 and 0<a<1 for binary entropy h.
  For comparison the largest sum has nth root tending to
  max(1+w/3,w). Typical means convergence in probability for units
  sampled uniformly modulo 3^(n+1). Both extrema and the typical limit persist if only first
  visits from sources prime to three are counted. For 0<w<3/2 the
  weighted odd fraction concentrates at w/(3+w) with exponential
  tails uniformly in the root. The general lower bound uses L13848 and
  its finite-place rational Subspace Theorem input. For
  4/5<=w<=11/3 the conclusions also follow using L14048
  without this input.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13847, L13848, L14046, L14048]
created: 2026-12-17T10:29:53Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14047_uniform_growth_of_inverse_levels

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14047_uniform_growth_of_inverse_levels/_proof|_proof]]: Bound every count by its residue multiplicity. Reach the target through a larger odd unit.

***

## Weighted predecessors

Use binary logarithms. On the integers put $T(2v)=v$, $T(2v+1)=3v+2$ and let $J_n(x)$ count odd departures before date $n$. Write $P_n(y)=\{x:T^nx=y\}$ and let $A_n(y)$ consist of those sources in $P_n(y)$ prime to three whose first visit to $y$ is at $n$. For each integer $y$ prime to three choose any $A_n(y)\subseteq B_n(y)\subseteq P_n(y)$. Fix $w>0$ and put
$$
 W_n(y,w)=\sum_{x\in B_n(y)}w^{J_n(x)}.
$$
Let $h$ denote binary entropy, let $\alpha$ solve $h(\alpha)=\alpha\log3$ in $(0,1)$ and put $w_*=3\alpha/(1-\alpha)$. Over all such roots,
$$
 \lim_n\left(\max_y W_n(y,w)\right)^{1/n}=\max(1+w/3,w),
$$
$$
 \lim_n\left(\min_y W_n(y,w)\right)^{1/n}=
 \begin{cases}1+w/3&0<w\le w_*,\\ w^\alpha&w\ge w_*.\end{cases}
$$
For a uniform unit residue modulo $3^{n+1}$, using any one integer representative per residue, $W_n(y,w)^{1/n}$ converges in probability to the minimum rate. No periodicity of the first-visit restriction in $y$ is required.

For $0<w<3/2$ give sources in $B_n(y)$ probabilities proportional to their weights. Put $b=w/(3+w)$. For each $\epsilon>0$ there is $c>0$ such that uniformly in $y$ and the choices of $B_n$, at large $n$,
$$
 \Pr\left(|J_n(x)/n-b|\ge\epsilon\ \text{or}\
 \left|n^{-1}\log|x/y|-(1-b\log3)\right|\ge\epsilon\right)\le 2^{-cn}.
$$

The unweighted extremal exponents for pruned and unrestricted trees appear in [Garcia-Labiad, Theorem 1.3 and Corollary 1.4](https://doi.org/10.5281/zenodo.24295035). The proof here uses the prescribed-duration bound of L13848 for the minimum. For $4/5\le w\le11/3$, L14048 supplies the needed geometric laws without the finite-place rational Subspace Theorem. The concentration assertion still requires $w<3/2$. No constant-factor estimate is claimed.

## Roadmap

The equality of exponential rates leaves constant factors
undetermined.
