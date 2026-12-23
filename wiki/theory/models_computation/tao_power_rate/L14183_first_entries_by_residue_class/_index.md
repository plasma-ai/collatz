---
name: theory/models_computation/tao_power_rate/L14183_first_entries_by_residue_class
desc: |
  At each first-entry date the reciprocal mass tends to
  half ln(4/3) times the density of the label. Residue
  classes split it equally for the shortcut map and can
  rotate periodically for the odd branch (3x+c)/2.
tags: []
sources:
  - "E. Sultanow, Same Shadows, Different Forests, version 4, Conjecture 2 (2026)"
  - "H. Nashida, A power saving in natural density for generalized Collatz maps, r5, Theorem 1.1 (2026)"
id: L14183
statement: |
  On positive integers take T_c with even branch x/2
  and odd branch (3x+c)/2 for odd c>=-1 prime to three.
  Every first-entry label of a nonempty finite target set,
  including a miss, has a natural density. Fix a hit label
  y of density d. The reciprocal mass R_t of inputs first
  entering at y at time t has finite total variation and
  limit d ln(4/3)/2. For fixed q>=1 put g=gcd(c,q) and let
  H be the orbit of y under multiplication by three modulo
  g. The mass in a fixed class a mod q differs by an
  absolutely summable sequence from g R_t/(q |H|) on
  a mod g in 2^t H, and from zero otherwise. Period four
  occurs for c=q=13. [map: shortcut T_c]
status: proved
tier: 0
depends_on: []
created: 2026-12-22T21:35:59Z
updated: 2026-12-22T21:35:59Z
---

# theory/models_computation/tao_power_rate/L14183_first_entries_by_residue_class

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14183_first_entries_by_residue_class/_proof|_proof]]: Cancel the odd residue bias before a possible entry.
Sum the difference of parent and child weights first
by level and then by size. Condition on the binary
prefix to recover the remaining classes.

***

**The reciprocal weight of one level of the backward tree
approaches a limit. Its distribution over residue classes can
rotate even when the total converges.**

## Statement

Fix an odd integer $c\ge-1$ prime to three. On positive integers
put $T_c(x)=x/2$ for even $x$ and $T_c(x)=(3x+c)/2$ otherwise.
Let $\tau$ be the first time in a nonempty finite target set
$A$ including a possible hit at time zero. Label each start by
the first site hit, with a separate label for never entering.
Every label has a natural density.

Fix $y\in A$ with label set $B_y$ and density $\delta_y$. Put
$$
 R_t(a;q)=\sum_{\substack{x\in B_y,\ \tau(x)=t\\ x\equiv a\bmod q}}
              \frac1x,\qquad R_t=R_t(0;1).
$$
Then
$$
 \sum_{t\ge0}|R_{t+1}-R_t|<\infty,\qquad
 R_t\longrightarrow\tfrac12\ln(4/3)\delta_y .
$$
For any fixed integer $q\ge1$, set $g=\gcd(c,q)$ and
$H=\{3^iy\bmod g:i\ge0\}$. For each $a\bmod q$,
$$
 \sum_{t\ge0}\left|R_t(a;q)-\frac gq\frac{R_t}{|H|}
                      1_{\{a\bmod g\in2^tH\}}\right|<\infty .
$$

## What it says

For $c=1$ all classes have limiting share $1/q$ when the
total has positive limit. For $c=q=13$ some interval of
targets has a label of positive density whose support modulo
$13$ rotates in a cycle of length four. For a cycle of $T_c$
take $A$ to be the cycle. Summing over labels and unit classes
modulo three gives the individual limits in the average asked
for in [Sultanow, Conjecture 2](https://www.preprints.org/manuscript/202610.2552/v4).

## What it does not give

The modulus is fixed, the level counts first entries, and
the weights are reciprocal. A positive limit for the total
does not assert density one for the basin.

## Standing

Proved, tier 0. The [proof](_proof.md) uses the residue and
renewal estimates in the paper. The bound for missing a long
initial interval is weaker than [Nashida, Theorem 1.1](https://doi.org/10.5281/zenodo.22986678)
and is proved directly.

## How to verify

See `entrance_level_mass` in
`paper/parts/p01_one_random_start/entrance_rates.tex`.
Check cancellation with all labels and dates in the partition.
When summing parent weights, separate the parents in $A$.
After rotating by $2^{-t}$ check the mean-zero part on the
single orbit of multiplication by three.

## Roadmap

The individual limits, summable residue errors and period-four
example are proved.
