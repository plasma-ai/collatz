---
name: theory/models_computation/tao_power_rate/L13847_entropy_weights_on_inverse_words
desc: |
  For finite lists of inverse blocks the
  smallest optimized score per block has the
  same limit as its ternary mean. The score
  can include any nonnegative weight on the
  entropy of the chosen words.
tags: []
sources: []
id: L13847
statement: |
  Invert the odd return on positive odd units
  (prime to three) by gaps g>=1 taking y to
  (2^g y-1)/3 when integral. Fix r>=1 and a
  finite alphabet of distinct r-gap words.
  At each unit permit a subset of the words
  inverting to units and give them real scores,
  depending only on y mod 3^(r+1). Require both
  unit trits to be possible at the next site.
  For fixed a>=0 let L_n(y,a) be the maximum
  expected sum of scores plus a times binary
  entropy over laws on permitted n-block paths
  from y. The minimum and the mean of L_n(y,a)/n
  over unit residues mod 3^(rn+1) converge to
  the same limit.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-13T17:27:46Z
updated: 2026-12-13T17:31:03Z
---

# theory/models_computation/tao_power_rate/L13847_entropy_weights_on_inverse_words

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13847_entropy_weights_on_inverse_words/_proof|_proof]]: Vary the weight of entropy. A positive right
slope supplies many choices on an initial
segment. They translate the remaining trits
and increase entropy on finite cyclic groups.

***

**A comparison of inverse paths averaged over terminal trits
gives an asymptotic guarantee at every terminal.** The
optimization can give weight both to the scores along
the path and to the number of ways to attain them.

## Statement

Use $T(2x)=x,T(2x+1)=3x+2$. A unit here is a positive
odd integer prime to three. From a unit $y$ an inverse
gap $g\ge1$ takes the path to $(2^g y-1)/3$ if integral.
The result is positive and odd and first returns to an
odd state in $g$ shortcut steps. A block consists of
$r\ge1$ successive inverse gaps.

Fix a finite alphabet of distinct blocks. At each unit
permit some of its blocks, all integral and ending at
units. Give each permitted block a real score. Both
permission and score depend only on the initial unit
modulo $3^{r+1}$ and the block. Require that from each
unit both residues $1,2$ modulo three can be reached
in one permitted block.

For $a\ge0$ and $n\ge1$ write
$$
 L_n(y,a)=\max_\pi
   \left(E_\pi\sum_{i=1}^n f_i+a H(\pi)\right),
$$
where $\pi$ ranges over laws on permitted paths of $n$
blocks beginning at $y$, $f_i$ is the score of block
$i$ at its current site and $H$ is entropy in bits.
Use the uniform law on unit residues modulo $3^{rn+1}$
in the mean below. Each residue has positive odd lifts
and the choice of lift does not affect the score. Then
$$
 \boxed{\displaystyle
 \lim_{n\to\infty} \frac1n\min_y L_n(y,a)
       =\lim_{n\to\infty}\frac1n E_y L_n(y,a) .}              \tag{1}
$$

At $a=0$ the maximum is the largest total on a single
path. At $a>0$ it is $a$ times the binary log of the
sum of $2^{\sum f_i/a}$ over the paths, by the entropy
inequality with equality at the normalized weights.

## What it does not give

The individual scores can exceed the mean at specific
terminals. The convergence in (1) has no asserted rate
as the alphabet or the block length varies.

## Comparison

[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]] controls harmonic weights in progressions
for strict arrivals. Here the weights and permissions
are arbitrary on the finite list with the stated
connection property. The comparison covers inverse
durations, entropy of inverse paths, trit classes and
strict arrivals in the ledger, theory, research and
library.

## Standing

Proved, tier 0, recorded by Plasma AI.
The proof uses only finite entropy inequalities and
the affine formula for the inverse steps.

## How to verify

Check the trit read at each connection, the sign of
the value comparison when changing $a$, and the
independence after giving the duration and the next
unit trit. Keep the entropy gain on a fixed finite
group while increasing the full length.

## Roadmap

- [x] Prove equality of the two limiting scores.
- [ ] Independent adversarial verification for tier 1.
- [ ] Obtain a rate uniform over bounded classes of scores.
