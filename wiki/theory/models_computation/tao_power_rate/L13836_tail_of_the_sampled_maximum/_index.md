---
name: theory/models_computation/tao_power_rate/L13836_tail_of_the_sampled_maximum
desc: |
  Sampling the trits from an inverse path
  changes the greatest offset tail from inverse
  square to inverse first power. The fraction
  realized by that path has a limiting law
  independent of the depth transition.
tags: []
sources: []
id: L13836
statement: |
  Let independent gaps have P(g=j)=2^(-j)
  for j>=1. Let X,Z be the real and ternary
  offsets on this path, M=M(Z) as in L13832,
  R the density of Z as in L13779. Put L=3*2^(-g_1),
  mu=ln3-(4/3)ln2. For every observable F between
  zero and K(M+R(Z)) for some constant K with
  F>=L F' where the prime shifts once, Y P(F>Y)
  tends to E(F-L F')/mu. Given M>Y, the pair
  (M/Y,X/M) has independent limiting coordinates,
  the first with tail 1/v on v>=1, the second
  strictly between zero and one. The indicator
  of M_a(Z)>Y has an independent Bernoulli
  limit with parameter Phi(-s) in the window
  of L13835.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13779, L13832, L13833, L13834, L13835]
created: 2026-12-13T12:39:50Z
updated: 2026-12-13T12:49:40Z
---

# theory/models_computation/tao_power_rate/L13836_tail_of_the_sampled_maximum

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13836_tail_of_the_sampled_maximum/_proof|_proof]]: Integrate the positive difference on a
single sampled path. Stop at a multiplier
before comparing with the common affine stop
of the inverse witnesses.

***

**The same maximum has a different tail when the
trits come from a sampled inverse path.**

## Statement

For the shortcut $T(2x)=x,T(2x+1)=3x+2$, read odd
gaps in inverse order. Take independent $g_i$ with
$P(g_i=j)=2^{-j}$ for $j=1,2,\ldots$. Use
$$
 a_g=2^{-g},\quad L_g=3a_g,\quad
 \phi_g(u)=a_g+L_g u,\quad W_n=\prod_{i\le n} L_{g_i}.
$$
Let $X,Z$ be the real and ternary limits of
$\phi_{g_1}\cdots\phi_{g_n}(0)=\sum_{i=1}^n W_i/3$.
Write $R$ for the density of $Z$ relative to ternary
Haar probability as in [[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]].
Write $M_n(z)$ for the greatest offset among the words
of length $n$ with ternary unit inverse at $z$, zero
on an empty list, and $M(z)=\sup_n M_n(z)$ as in
[[theory/models_computation/tao_power_rate/L13832_odd_threshold_crossings/_index|L13832]].
Use $M$ without an argument for $M(Z)$.

Let $F$ be any measurable function of the gaps and $F'$
the same function with the first gap dropped. Put
$L=L_{g_1}$ and $\mu=\ln3-(4/3)\ln2$. Suppose almost surely
$$
 0\le F\le K(M+R(Z)),\qquad F\ge L F'
$$
for a finite constant $K$. Then
$$
       \lim_{Y\to\infty} Y P(F>Y)=c_F
                =\frac{E(F-L F')}{\mu}<\infty .               \tag{1}
$$
The subtraction is inside the expectation. In particular
$c_M>c_X=1/(3\mu)$ and $c_{M-X}=c_M-c_X$.

As $Y\to\infty$, given $M>Y$,
$$
                  (M/Y,X/M)\ \Longrightarrow\ (V,B),          \tag{2}
$$
where $V,B$ are independent, $P(V>v)=1/v$ for $v\ge1$
and $0<B<1$ almost surely. Write $\nu$ for the law of $B$.
It satisfies $E B=c_X/c_M$ and
$$
              E\min(1,B/t)=c_{\min(M,X/t)}/c_M\quad(t>0).
$$
If also $n\to\infty$ and
$$
     \frac{\ln Y-\mu n}{(2\ln2/3)\sqrt n}\to s
$$
in the extended real line, the indicator of $M_n(Z)>Y$
converges jointly in (2) to an independent Bernoulli
variable of mean $\Phi(-s)$, with $\Phi$ the standard
normal distribution function.

## What it says

An inverse word drawn from the given gap law realizes
a positive fraction of the maximum at large heights.
There is also a positive fraction left over.

## What it does not give

No trit class is prescribed here. In particular a
conditional estimate on an ordinary representative
does not follow by taking a shrinking cylinder.

## Comparison

[[theory/models_computation/tao_power_rate/L13834_tail_of_the_greatest_offset/_index|L13834]] gives the inverse square law at
uniform trits. The sampled law here weights those
trits by the density $R$. The log multiplier after
tilting has the same law in the two experiments.

The search covered sampled offsets, the angular law
and the sampled fraction in the ledger, theory,
research and library.

## Standing

Proved, tier 0, recorded by Plasma AI. The inverse
recursion is from [[theory/models_computation/tao_power_rate/L13833_rates_of_ternary_residuals/_index|L13833]].
The common stop for competing witnesses is from
[[theory/models_computation/tao_power_rate/L13835_depth_of_large_ternary_residuals/_index|L13835]].

## How to verify

Check the signed integral against the positive
difference on each sampled path. Compare the stop
on the multiplier to the stop on the affine state
before drawing a conclusion about the first witness.

## Roadmap

- [x] Identify the first power tail and depth window.
- [ ] Independent adversarial verification for tier 1.
- [ ] Give relative estimates on shrinking trit classes.
