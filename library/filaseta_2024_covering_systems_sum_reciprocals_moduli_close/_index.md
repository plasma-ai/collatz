---
name: filaseta_2024_covering_systems_sum_reciprocals_moduli_close
title: "Filaseta–Kalogirou (2024): Covering systems with the sum of the reciprocals of the moduli close to 1"
desc: |
  Proves that a finite distinct covering system with minimum modulus above four
  has reciprocal modulus sum bounded away from one. A possible technique for
  the cover-density trade-off of the non-lift congruence cover on L568.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-08T16:39:21Z
---

# Filaseta–Kalogirou (2024): Covering systems with the sum of the reciprocals of the moduli close to 1

[[_index|..]]

[[filaseta_2024_covering_systems_sum_reciprocals_moduli_close/theorem_1|theorem_1]]: Filaseta and Kalogirou's theorem that every finite covering system with
distinct moduli, all exceeding 4, has reciprocal modulus sum at least
1 + exp(-3.363054 x 10^21), confirming the belief of Erdős and Selfridge.

[[filaseta_2024_covering_systems_sum_reciprocals_moduli_close/theorem_2|theorem_2]]: Filaseta and Kalogirou's theorem that a finite distinct covering system
whose 3-smooth moduli leave uncovered a density Delta in (0, 1/12) has
reciprocal modulus sum at least 1 + exp(-(5.846 x 10^20 - 1.242 x 10^19 log
Delta)/Delta), whatever its minimum modulus.

***

Michael Filaseta, Alexandros Kalogirou, Covering systems with the sum of the
reciprocals of the moduli close to 1. arXiv preprint (2024). arXiv:2407.15280.

The copy read for this card is arXiv:2407.15280v1 (30 pages, dated 23 July
2024), the only version on the arXiv record. The paper answers a problem of
Davenport, reported by Erdos in 1952, by proving the belief Erdos and Selfridge
stated in 1973. Theorem 1 (PDF p. 2): every finite distinct covering system
whose minimum modulus exceeds 4 has reciprocal modulus sum at least
1+exp(-3.363054*10^21). The authors note that what matters is the density Delta
of integers left uncovered by the congruences with 3-smooth moduli: a minimum
modulus above 4 forces Delta > 1/12, the proof of Theorem 1 gives the same bound
whenever Delta >= 1/12, and Theorem 2 (PDF p. 3) gives, for a finite distinct
covering system with Delta in (0, 1/12), the lower bound
1+exp(-(5.846*10^20-1.242*10^19*log(Delta))/Delta). The proofs use the
distortion method of Balister, Bollobas, Morris, Sahasrabudhe and Tiba together
with ideas of E. Lewis. The arXiv record names arXiv's non-exclusive
distribution license (arXiv:2407.15280), every other right reserved.

Source: <https://arxiv.org/abs/2407.15280v1>.

**Results.**

- [[filaseta_2024_covering_systems_sum_reciprocals_moduli_close/theorem_1|Theorem 1]]
  (p. 2): minimum modulus above 4 forces reciprocal sum at least
  1+exp(-3.363054*10^21); the page also records the remark on Delta >= 1/12
  (p. 3).
- [[filaseta_2024_covering_systems_sum_reciprocals_moduli_close/theorem_2|Theorem 2]]
  (p. 3): the Delta-dependent bound for Delta in (0, 1/12).

**Read status.** Claims checked for Theorems 1 and 2, the definition of Delta
and the remarks on pp. 2-3; the reduction in Section 3 (pp. 6-12) was read for
its structure, and Lemmas 1 to 4 and their proofs (pp. 6-26) were not checked.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** A possible technique, not a consumed result, for the
cover-density trade-off of
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/routes/nonlift_congruence_cover/_index|the non-lift congruence cover on L568]].
That route licenses anchors by residue classes modulo a certified divisor $m$
of the period, with classes covering $\mathbb Z/m$, and notes that
sub-covering designs trade density for width: a class set hitting every
length-$W$ cyclic pattern serves all $W$-windows at density
$|\text{classes}|/m$. The paper prices covers of another kind. A finite
covering system with distinct moduli, all above $4$, has reciprocal modulus
sum at least $1+\exp(-3.363054\cdot10^{21})$ (Theorem 1), so its classes
overcount the integers by at least that density, and Theorem 2 gives a bound
depending on the density $\Delta$ left uncovered by the $3$-smooth moduli.
The route's recorded covers use one modulus per rung and partition the period
at multiplicity one, where the reciprocal sum is exactly $1$ and the
distinct-moduli hypothesis fails, so neither theorem applies to them. The
theorems would bear on a cover built from distinct moduli, and the distortion
method of
[[balister_2018_erdos_covering_problem_density_uncovered_set/_index|Balister, Bollobás, Morris, Sahasrabudhe and Tiba]]
that the proofs use is the technique on offer. No lead or claim consumes the
paper.
