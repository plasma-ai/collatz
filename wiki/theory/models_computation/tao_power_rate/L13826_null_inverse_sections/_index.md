---
name: theory/models_computation/tao_power_rate/L13826_null_inverse_sections
desc: |
  For every ordinary odd target the closure of the real
  offsets of inverse words with geometrically decreasing
  prefix weights has length zero. The same holds for the
  accumulated corrections over all components together.
tags: []
sources: []
id: L13826
statement: |
  Use odd returns S of shortcut T on the positive integers.
  For positive gaps with running sums H_i set w_i=3^i/2^H_i
  and Y_j=sum_{i=1}^j w_i/3. Fix b>0 and a positive odd v.
  Over all lengths j>=0 with Y_j=v mod 3^j and w_i<=2^(-bi)
  for i=1,...,j the real closure of the Y_j has Lebesgue
  measure zero. In each weak component take the odd paths
  up to first arrival at the least odd cycle site, or forever
  in the absence of a cycle. On each path multiply
  (1+1/(3x))^(-1) over its odd departures x. The closure
  of the set of all products has measure zero. The sum over
  components of the supremum of the negative logarithm of
  the product in each component is finite.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13787]
created: 2026-12-13T08:33:16Z
updated: 2026-12-13T08:48:32Z
---

# theory/models_computation/tao_power_rate/L13826_null_inverse_sections

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_proof|_proof]]: Pass from a singular joint law to nullity of the offset
sections. Integrate over scales at a fixed target and
use the first tilted minima across all components.

***

**The inverse offsets occupy zero length at every
ordinary odd target, even after taking limits.**

## Statement

Use $T(2x)=x,T(2x+1)=3x+2$ on positive integers and
$Sx=(3x+1)/2^{g(x)}$ on positive odds, where
$g(x)=v_2(3x+1)$. For a word of positive integral
gaps $a_1,\ldots,a_j$ put
$$
 H_i=\sum_{k=1}^i a_k,\qquad w_i=3^i2^{-H_i},\qquad
 Y_i=\tfrac13\sum_{k=1}^i w_k
$$
with $H_0=Y_0=0,w_0=1$. Read the word from the
target back toward the source. At $v\in\mathbb Z_3$
admit a word if $Y_j\equiv v\bmod 3^j$. For $b>0$
let $E_b(v)$ be the real closure of the offsets $Y_j$
of all admitted words of all lengths with
$w_i\le2^{-bi}$ at each prefix. Include zero.

For **each positive odd integer** $v$ and every $b>0$,
$$
                         |E_b(v)|=0,                           \tag{1}
$$
where $|\cdot|$ denotes Lebesgue measure.

In each weak component $C$ of $T$ that contains a cycle,
choose the least odd site on the cycle. For odd $x\in C$ let
$r(x)$ be the first odd return time to that site, allowing
zero. In components without a cycle put $r(x)=\infty$.
Write
$$
 q(x)=\prod_{0\le i<r(x)}(1+1/(3S^i x))^{-1}.
$$
Over all positive integers together,
$$
 \sum_C\sup_{x\in C,\ x\text{ odd}}(-\ln q(x))<\infty,\qquad
 \left|\overline{\{q(x):x\text{ positive odd}\}}\right|=0.     \tag{2}
$$
In particular $q(x)\ge\kappa$ for an absolute $\kappa>0$.

## What it says

The limit points matter. A countable set of offsets
could have closure containing an interval. Here the
closure still leaves the entire length to the open gaps.

## What it does not give

The proof does not give a uniform rate for the length
of neighborhoods of these closed sets. It does not
identify the components or exclude any of them.

## Comparison

[[theory/models_computation/tao_power_rate/L13787_sparse_unit_classes/_proof|L13787 §1]]
concerns a probability law on two coordinates.
Here a cover by inverse images gives a null section at
almost every ternary address. Summing over ordinary
predecessors gives (1) at each required address.
The comparison covers inverse offsets, joint singularity,
sections and tilted minima in the ledger, theory,
research and library.

## Standing

Proved, tier 0, recorded by Plasma AI.
[[theory/models_computation/tao_power_rate/L13787_sparse_unit_classes/_index|L13787]]
supplies the singularity argument in the first section
of its proof.

## How to verify

Check the volume factor in (3) of the proof. In (5)
integrate over every scale crossed by a large gap.
Count repeat visits to a cycle site with their weights.
For (2) check the boundary of the union of intervals,
including limits of distinct intervals.

## Roadmap

- [x] Prove (1) and (2) for ordinary positive integers.
- [ ] Independent adversarial verification for tier 1.
- [ ] Bound the length of small neighborhoods quantitatively.
