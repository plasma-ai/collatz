---
name: theory/models_computation/tao_power_rate/L14318_entropy_at_a_growing_height_cut
desc: |
  For harmonic starts the entropy of the component at height Y
  has a correction of order ln ln Y over ln Y from early exits.
  The remaining entropy uses the actual partition of the tilted
  minima at Y. Its rate of decrease to the full component entropy
  is uncontrolled.
tags: []
sources: []
id: L14318
statement: |
  On the positive integers use T(2u)=u and T(2u+1)=3u+2. At each
  integer Y>=1 keep edges with both ends in [1,Y], using weak
  components and leaving each integer above Y alone. Let L_Y(x)
  be the minimum in the resulting class of x. Sample X_Y on
  [1,Y] proportionally to 1/x. Let pi be the limiting law for
  uniform starts of the site at the first minimum over i>=0
  of 2^(i/128) T^i x. Use Shannon entropy in nats. Write h_Y
  for the entropy of L_Y under pi and p for the law of full
  components by natural density. With J_i the number of ones
  in the first i independent fair bits, put
  b=E ln sup_(i>=0) (3^(J_i)/2^i). Then 0<b<infinity,
  h_Y is nonincreasing with limit H(p)<infinity, and as Y
  tends to infinity
  H(L_Y(X_Y))=b+h_Y+b ln ln Y/ln Y+O(1/ln Y).
  For some c>0, h_Y-H(p) equals the sum over k>=0 with
  6k+2>Y of the entropy losses from merging the classes of
  4k+1 and 3k+1 under pi at cut 6k+1, plus O(Y^(-c)).
  A coincident pair costs zero. For each fixed a>1, replacing
  Y by floor(Y^a) strictly decreases H(L_Y(X_Y)) eventually.
  H(L_Y(X_Y))-b=O((ln Y)^(-delta)) for some delta>0 iff
  every x reaches one with maximum through that visit at most
  exp(O(x^A)) for some fixed A>0. The upper bound
  H(L_Y(X_Y))<=b+b ln ln Y/ln Y+O(1/ln Y) would imply
  convergence with maximum at most exp(O(x/ln x)) for large x.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13814]
created: 2026-12-23T00:37:28Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14318_entropy_at_a_growing_height_cut

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14318_entropy_at_a_growing_height_cut/_proof|_proof]]: Sum early exits through a growing parity length. Compare the
other labels to the law of the first tilted minimum with a
logarithmic weight on the errors. Inserting one height at a
time identifies the remaining entropy losses.

***

**Early exits contribute a positive correction to the entropy of
the cut component. The other contribution is the entropy of the
tilted minima grouped by the connections present at that height.**

## Statement

Use $T(2u)=u$ and $T(2u+1)=3u+2$ on positive integers. At an integer
height $Y\ge1$ keep the edges with both ends in $[1,Y]$ and take
weak components. Each site above $Y$ forms its own class. Let $L_Y(x)$
be the least member of the class of $x$. Put
$$
 Z_Y=\sum_{x\le Y}\frac1x,\qquad
 \Pr(X_Y=x)=\frac1{xZ_Y}\quad(1\le x\le Y).
$$
Use entropy $H$ in nats with $0\ln 0=0$.

Write $P(x)$ for the site $T^i x$ at the first minimum of
$2^{i/128}T^i x$ over $i\ge0$. Let $\pi$ be the limiting law of
$P(x)$ for uniform $x$ through a growing bound. Let $p$ assign
each full component its natural density. Put
$$
 H_Y=H(L_Y(X_Y)),\qquad h_Y=H(L_Y(U))\quad(U\sim\pi).
$$
For independent fair bits with $J_i$ ones in the first $i$, put
$b=\mathbb E\ln\sup_{i\ge0}(3^{J_i}/2^i)$, including $J_0=0$.
Then $0<b<\infty$, $h_Y\downarrow H(p)<\infty$, and
$$
 H_Y=b+h_Y+b\frac{\ln\ln Y}{\ln Y}
                         +O(1/\ln Y).                           \tag{1}
$$

For $k\ge0$ take the classes of $4k+1$ and $3k+1$ at cut $6k+1$.
If they coincide set $\Delta_k=0$. Otherwise, with $u,v$ their
respective $\pi$ masses, put
$$
 \Delta_k=(u+v)\ln(u+v)-u\ln u-v\ln v.
$$
For some absolute $c>0$,
$$
 h_Y-H(p)=\sum_{6k+2>Y}\Delta_k+O(Y^{-c}).                      \tag{2}
$$
For each fixed $a>1$,
$$
 H_Y-H_{\lfloor Y^a\rfloor}
 \ge b(1-1/a)\frac{\ln\ln Y}{\ln Y}-O_a(1/\ln Y).             \tag{3}
$$
In particular this difference is eventually positive.

These conditions are equivalent.

1. $H_Y-b=O((\ln Y)^{-\delta})$ for some fixed $\delta>0$.
2. Every positive integer $x$ reaches one with maximum through
   that visit at most $\exp(O(x^A))$ for some fixed $A>0$.

The upper bound $H_Y\le b+b\ln\ln Y/\ln Y+O(1/\ln Y)$ would
imply convergence with maximum at most $\exp(O(x/\ln x))$
for large $x$.

## What it says

The cut entropy eventually exceeds $b+H(p)$. Even if every start
reaches one, it exceeds $b$ at every sufficiently large cut.
At the precision of (1), the only remaining contribution above
$b+H(p)+b\ln\ln Y/\ln Y$ comes from joins at the even heights
$6k+2$ in (2).

## What it does not give

The error in (1) does not bound $h_Y-H(p)$. The strict decrease
in (3) holds regardless of the number of full components. It gives
neither the upper bound in condition 1 nor a proof of convergence.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13825_entropy_of_cut_components/_index|L13825 (2)]]
gives the limit $b+H(p)$ for these labels. Its proof takes a
fixed truncation of the early exits before passing to the limit.
[[theory/models_computation/tao_power_rate/L13824_reciprocal_minima_at_a_cut/_index|L13824]]
separates exits for component norms of fixed order above one.
[[theory/models_computation/tao_power_rate/L14187_mass_of_stopped_components/_index|L14187]]
treats truncated powers below one of the component masses.
[[theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/_index|L14192 (3)]]
controls filtered reciprocal masses in absolute sum. To estimate
entropy on a growing set of labels, (1) also controls the errors
weighted by the logarithms of the head sizes and the cost of
combining early and late paths in a single label.

**The search behind this comparison.** A search on 2026-12-23
covered the ledger, theory and research pages and library cards
for “cut entropy”, “entropy of cut”, “component entropy”,
“harmonic starts”, “delayed joins”, `H(L_Y`, “ln ln Y/ln Y”
and L13825. The comparison is confined to the corpus. There
was no literature search.

## Standing

Proved, tier 0, recorded by Plasma AI. The statement and argument
come from a working text on entropy at a height cut. One Astra
reader reconstructed the proof and another checked it for gaps.
They read the working text independently of each other and of
the author of this card. The [proof](_proof.md) derives the
expansion, the sum over joins and the height implications from
the two inputs below. The inputs are used at tier 0 without
rederiving their proofs. No independent verification record
is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]]
give the law $\pi$, its support, the mass bounds on that support
and the full component densities.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (2)]]
gives the uniform reciprocal sum for strict arrivals, with the
coefficient at a head identified by the same card. This controls
both the late paths and the weighted error in the head law.

## How to verify

In [the proof](_proof.md) check the growing truncation of the
early exits and the restart at the minimum through a late exit.
Keep all the reference masses when estimating the entropy of
labels charged by heads divisible by three. For (2) insert one
site at a time. For the height implication keep the cut fixed
when comparing the two separated classes. No numerical input
is needed.

## Roadmap

The expansion and the height criterion hold on the stated inputs.
An upper estimate forcing $H(p)=0$ would give convergence. A power
saving in $\ln Y$ for $H_Y-b$ would also bound the peaks.
