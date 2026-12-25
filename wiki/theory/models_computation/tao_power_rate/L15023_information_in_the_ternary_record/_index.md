---
name: theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record
desc: |
  For a stationary gap or binary source the entropy of the
  root digits is the mean of the componentwise minima.
  The complete root has the same conditional rate as the
  finite record.
tags: []
sources: []
id: L15023
statement: |
  Use a stationary process of bits or of lists of m positive
  inverse gaps, m fixed. Assume finite mean duration. Code a
  bit a as E O^a and a list as successive strings E^g O.
  Write K_n for the count of O through n symbols and let
  Z=sum_j 3^(j-1)2^(-a_j), where a_j counts E before O_j.
  On an ergodic component let h be the entropy rate in bits,
  p the mean count of O per symbol. The rate of the record
  (K_n,Z mod 3^K_n) is the component mean of min(h,p log_2 3).
  The conditional rate of the symbols given either the record
  or Z is the component mean of (h-p log_2 3)_+.
  [map: inverse shortcut strings on the 3-adic integers]
status: proved
tier: 0
depends_on: [L14301]
created: 2026-12-24T17:27:52Z
updated: 2026-12-24T17:27:52Z
---

# theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_proof|_proof]]: Bound the information cost on each ergodic component.
Weighted inverse blocks give the reverse inequality.
The chain rule compares the finite and infinite records.

***

**Mixing sources requires computing the entropy loss on each
component before averaging.**

## Statement

Use binary logs. Take a stationary sequence $X_i$ of bits or
of lists of $m$ positive gaps for fixed $m\ge1$. Encode a bit
$a$ by $EO^a$ and a list by the concatenation of $E^gO$ for
its gaps $g$, all in inverse order of travel. Suppose the mean
number of $E$ per symbol is finite. Write $K_n$ for the count
of $O$ through symbol $n$, and $a_j$ for the number of $E$
before the $j$th $O$. Set
$$
 Z=\sum_j3^{j-1}2^{-a_j},\qquad
 D_n=(K_n,Z\bmod 3^{K_n}).
$$
Write $\tau$ for the distribution of stationary ergodic
components $\nu$, $h_\nu$ for the entropy rate per symbol and
$p_\nu$ for the mean number of $O$ per symbol. Put $\theta=\log_2 3$.
For $X^n=(X_1,\ldots,X_n)$ the rates of $H(D_n)$,
$H(X^n\mid D_n)$ and $H(X^n\mid Z)$, after division by $n$,
are respectively
$$
 \int\min(h_\nu,\theta p_\nu)\,d\tau,\qquad R,\qquad R,
 \qquad R=\int(h_\nu-\theta p_\nu)_+\,d\tau .
$$

## Standing

[[../library/bobcik_2026_uniform_growth_of_pruned_trees/theorem_5_1|Bobčík, Theorem 5.1 and §4]]
gives the ergodic single-gap formulas. The argument here uses
the [[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|weighted block estimate]]
for all the sources. See `ph_record_entropy` and
`ph_random_rules` in `paper/parts/p04_backward_tree/prescribed_histories.tex`.

## How to verify

The stationary information theorem is used for finite alphabets
before passing to unbounded gaps. On binary components of zero
one-density the input is identically zero and no digit is read.

## Roadmap

The residual rate counts
[[theory/models_computation/tao_power_rate/L15024_pattern_frequencies_at_one_target/_index|words at a single target]].
For [[theory/models_computation/tao_power_rate/L15026_stationary_laws_of_inverse_rules/_index|random block choices]]
it forces the full rate of trit entropy.
