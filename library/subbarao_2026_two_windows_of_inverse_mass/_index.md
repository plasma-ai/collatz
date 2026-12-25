---
name: subbarao_2026_two_windows_of_inverse_mass
title: "Subbarao (2026), windows of inverse Collatz mass"
desc: |
  Subbarao separates cycle and escape densities by comparing
  two time averages of reciprocal masses on odd sites. He bounds
  the error in the component totals uniformly and gives a
  monotone estimate after merging sites.
tags: []
sources: []
license: unstated
created: 2026-12-24T16:29:47Z
updated: 2026-12-25T05:52:49Z
---

# Subbarao (2026), windows of inverse Collatz mass

[[_index|..]]

[[subbarao_2026_two_windows_of_inverse_mass/corollary_5_1|corollary_5_1]]: Transporting the average farther forward decreases its
positive mass outside one and gives the same limiting test.

[[subbarao_2026_two_windows_of_inverse_mass/equation_3_3|equation_3_3]]: A threshold tending to zero more slowly than the inverse
window length separates the two exceptional densities.

[[subbarao_2026_two_windows_of_inverse_mass/theorem_3_1|theorem_3_1]]: A time average of increments approaches a mixture of uniform
measures on cycles and moving intervals on rays. The error
tends to zero in total absolute mass.

[[subbarao_2026_two_windows_of_inverse_mass/theorem_4_1|theorem_4_1]]: The errors after summation by component have first norm
smaller than every inverse power of the starting date.

***

## Source and access

Muralidhara Subbarao, *Separating cycles from escape by comparing
two windows of inverse Collatz mass*, Ram Calculus and the Plasma
Collatz Program II, technical report, December 24, 2026, 12 pages.
The [author's report](https://github.com/muralisubbarao2/Collatzs-Conjecture-PlasmaAI-results-extended/blob/f898b0768b14ac7eac11c514b0347a1e08967399/Ram-Collatz-Plasma-II-Inverse-Mass.pdf) gives the
numbering used here. The PDF and the
[repository](https://github.com/muralisubbarao2/Collatzs-Conjecture-PlasmaAI-results-extended) displayed no explicit
license on December 24, 2026. No file of this source is held in
the public collection because no license on record permits
redistribution. There is no transcription under these terms.

## Setting

For a positive odd integer $x$ let $Sx$ be the odd part of
$3x+1$. Count all visits to a positive odd target $y$ by
$M_j(y)=\sum_{S^jx=y}1/x$. Write $L$ for transport along $S$,
adding masses with the same destination, and $Q$ for deletion
of site one. A component consists of starts whose forward paths
meet, possibly at different times. Its density $d_C$ counts all
positive starts, as do the densities $\rho,\delta_c,\delta_e$
of visitors to one, starts reaching other cycles and escaping
starts. Set $\kappa=\tfrac12\ln(4/3)$.

## Reading status

**Claims checked.** Sections 1–5 and 7.1 were read against the
print. The assumptions (2.1)–(2.3) on p. 3 are the summable
sources, their decay and their flux in the
[[../wiki/theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_proof|proof for single increments]].
Strict positivity is needed to infer a statement about every
start from a statement about densities. The
[[../wiki/theory/models_computation/tao_power_rate/L15020_separating_mass_on_cycles_and_rays/_proof|window argument]] derives the
displayed implications from these inputs. No numerical estimate
from the finite examples is used.
