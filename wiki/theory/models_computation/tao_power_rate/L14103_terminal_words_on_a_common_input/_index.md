---
name: theory/models_computation/tao_power_rate/L14103_terminal_words_on_a_common_input
desc: |
  Determine when the empirical distribution of terminal
  parity words on consecutive powers of three applied to
  one uniform input approaches uniformity or has vanishing
  overlap with it. Give a weighted sufficient condition
  allowing arbitrary intercepts.
tags: []
sources: []
id: L14103
statement: |
  Let T(2x)=x, T(2x+1)=3x+2. Take B,l positive integers,
  P=2^l and one uniform U mod 2^(B+l). Let B tend to
  infinity. For sqrt(B)=o(K), K<=B, let d be expected
  total variation from uniform mod P of the empirical law
  of T^B(3^j U) mod P over 0<=j<K. Set r=P sqrt(B)/K.
  Then d tends to 0 iff r tends to 0 and d tends to 1
  iff r tends to infinity. If r tends to a in (0,infinity)
  then erfc(1/a)<=liminf d<=limsup d<=D(2a/sqrt(pi)),
  where D(v)=sqrt(v)/2 for 0<=v<=1 and v/(1+v) for v>=1.
  For any deterministic finite probability mixture of
  T^B(3^i U+c) mod P with integers 0<=i<=B and arbitrary
  integer c, write w_i for total weight at i. Expected
  total variation from uniform tends to 0 if
  P sum_{i,j} w_i w_j exp(-(i-j)^2/(2B)) tends to 0.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13744, L14102]
created: 2026-12-19T01:12:31Z
updated: 2026-12-19T01:12:31Z
---

# theory/models_computation/tao_power_rate/L14103_terminal_words_on_a_common_input

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14103_terminal_words_on_a_common_input/_proof|_proof]]: Smooth each row by a short translation. Control low
frequencies by averaging slopes and high frequencies
by looking back through the last valuation block.
Count earlier equal words to bound the distance below.

***

**A list of $K$ consecutive powers of three acting on the
same input gives nearly uniform word frequencies precisely
when the alphabet size is $o(K/\sqrt B)$ at date $B$.**

## Statement

Let $T(2x)=x$, $T(2x+1)=3x+2$ on integers. Take positive
integers $B,l$, put $P=2^l$ and draw one $U$ uniformly
modulo $2^{B+l}$. Let $m_P$ be uniform modulo $P$. Put
$$
 \nu_U=K^{-1}\sum_{0\le j<K}\delta_{T^B(3^j U)\bmod P},
 \qquad d=\mathbb E\|\nu_U-m_P\|_{\rm TV},
 \qquad r=P\sqrt B/K .
$$
Total variation is half the sum of absolute differences.
Allow $K,l$ to vary as $B\to\infty$, with $\sqrt B=o(K)$
and $K\le B$. Then
$$
 d\to0\iff r\to0,\qquad d\to1\iff r\to\infty .             \tag{1}
$$
If $r\to a$ with $0<a<\infty$, then
$$
 0<\operatorname{erfc}(1/a)\le\liminf d
 \le\limsup d\le D(2a/\sqrt\pi)<1,                         \tag{2}
$$
where $\operatorname{erfc}(x)=2\pi^{-1/2}\int_x^\infty
\exp(-u^2)\,du$ and $D(v)=\sqrt v/2$ for $0\le v\le1$,
$D(v)=v/(1+v)$ for $v\ge1$.

More generally take a deterministic finite probability
mixture of the residues $T^B(3^iU+c)\bmod P$ for integers
$0\le i\le B$ and arbitrary integer intercepts $c$. Combine
the weights at exponent $i$ into $w_i$. The expected distance
of this random measure from $m_P$ tends to zero if
$$
 P\sum_{i,j}w_iw_j\exp(-(i-j)^2/(2B))\to0 .                \tag{3}
$$
The weights and intercepts may vary with $B$.

## What it says

At each date one new low bit of the input determines the
next parity, with odd coefficient. Thus the residue modulo
$P$ can equally be read as the next $l$ departure parities.
Every individual word is uniform. The result controls the
whole histogram, including the excess mass of sets chosen
after inspection of the common input. Translating all the
exponents in the consecutive list by the same nonnegative
integer preserves its law.

## What it does not give

The bounds in (2) leave open whether $d$ has a limit
depending only on $a$. They concern an average over a full
binary period. No conclusion is drawn for a prescribed
short interval of inputs. Condition (3) is only sufficient
with arbitrary intercepts. For example the equally weighted
rows $U+2^B h$ for $0\le h<P$ give the uniform measure
exactly since the first $B$ departures agree and the
coefficient of $h$ at date $B$ is odd.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14102_affine_correlations_of_one_parity_bit/_index|L14102]]
classifies correlations of one parity bit. Its neighboring
merger bound already limits the expected number of distinct
words. Even convergence of the law of each separated pair
to product in total variation would allow a large empirical
error. For instance sample independently from a common
random uniform subset of $\lfloor\sqrt P\rfloor$ symbols.
The pair law differs from product uniform only in the
total weight on and off the diagonal, with distance tending
to zero. The histogram has distance tending to one. Here
the proof controls collisions at the scale $1/P$ after a
perturbation small in expected total variation.

## Standing

Proved, tier 0, recorded by the author.
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]]
gives the fair merger bound after a translation.
L14102 supplies the count difference estimates, the
short frequency calculation and the merger profile.
The proof uses no hypothesis about convergence.

## How to verify

Keep both suffix counts when a shift falls inside a block.
Take conditional means before comparing collisions at two
resolutions. At the critical scale charge paths reaching a
zero gap only once. For the lower bound count earlier equal
copies within each word.

## Roadmap

- [x] Determine both thresholds and bound the distance at fixed ratio.
- [ ] Determine whether the limiting distance exists at each positive finite ratio.
- [ ] Independent adversarial verification for tier 1.
