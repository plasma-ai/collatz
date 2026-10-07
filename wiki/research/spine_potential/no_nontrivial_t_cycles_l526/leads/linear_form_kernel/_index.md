---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/linear_form_kernel
desc: |
  Expanded over the state interval instead of the sites, the whole
  fixed-defect census is one integer vector plus a bounded
  perturbation pushed through a single Z-linear form
  Phi(n) = beta * SUM_z n_z G^z (mod D_r), whose kernel is a lattice
  of determinant ell in dimension |I|; at (7, 5) all 505 census
  collisions are minimal-length kernel vectors realizing the conductor
  identities.  Reformulation, equivalent; the forcing instrument it
  opens is geometry of numbers, not exponential sums.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T05:38:35Z
updated: 2026-10-07T20:55:08Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/linear_form_kernel

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/_index|..]]

***

**Standing: author-recorded, tier 0.** A reformulation entry, carried by an
exact finite check on all 32,444 realized triples at (7, 5). It asserts no
tier and touches no ledger row. The route's retained evidence verifies its
form (2′) on those triples; no script behind this page's kernel-vector
counts is retained, and those figures are author-recorded.

## The observation

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit/_index|conductor-discrepancy
orbit route]]'s normalized form (2′) sums over the K word boundaries. Summing
over the **state interval** instead collapses the census to a single linear
form. Let I be the state interval (46 states at (7, 5)), m_z the
multiplicity of state z among the boundaries s = 0, ..., K−1, and mu_z the
defect adjustment (+1 at a c = +1 site, −1/2 at a c = −1 site). Then,
exactly,

  x  ==  beta * SUM_{z in I} (m_z + mu_z) G^z   (mod D_r),
  beta = 3^{-1} (G^delta − 1)^{-1}.

So the entire fixed-defect census is **one integer vector plus a bounded
perturbation**, pushed through the Z-linear form Phi(n) = beta * SUM n_z G^z.
Verified against the direct D_j^{-1}(rho + SUM) pin on all 32,444 realized
triples at (7, 5) with zero mismatches; there SUM_z m_z = 306 with
per-state multiplicities between 1 and 8.

## What it buys

**The collision structure becomes lattice geometry.** ker Phi is a lattice
of determinant ell in dimension |I|. At (7, 5) modulo P = 44,835,377,399
that is determinant P in dimension 46, so Minkowski's bound puts the
shortest nonzero kernel vector at l-infinity norm at most P^{1/46} ≈ 1.70:
the kernel is saturated with very short vectors, which is exactly why
32,444 triples collapse to 31,939 residues.
All 505 collision differences are exact kernel vectors, and they are
minimal-length ones — support 0 (10 of them), 3 (239) or 4 (256); l-infinity
norm 2, 3, 4 or 6; l1 norm 6, 8, 10 or 12.

**The conductor identities are the short vectors.** Exhaustive search over
kernel vectors of support <= 2 with entries in {±1, ..., ±4} returns exactly
the identities G^17 = 4/3, G^24 = 3/2 and G^41 = 2, translated along the
interval. The exponent spread of the realized collision kernel vectors is 24
or 41–45 only: the spread-17, spread-7 and spread-3 relations exist in the
kernel but their coefficient ratios (4:3, 9:8, 256:243) lie outside the ±6
range a three-defect difference can produce, so the census cannot express
them.

**A previously unrecorded exact cancellation.** Ten collisions have zero
difference vector, because lambda_{+1} + 2 lambda_{−1} = 1 + 2(−1/2) = 0: one
c = +1 and two c = −1 defects at the *same* state cancel identically and
leave the base pin.

## Implication direction and bridge obligation

**Equivalent**, not a reduction: the miss at a prime ell is exactly the
statement that the affine set 2m + 2Delta in Z^{|I|} (Delta the defect
vector mu, so 2Delta has at most three nonzero defect contributions, each
2 or −1) avoids Phi^{-1}({2, 4, ..., 2W}), since Phi(2m + 2Delta) = 2x; a
union of W cosets of ker Phi. Nothing is gained or lost by the rewriting;
what changes is which tools apply.

**Bridge obligation.** The instrument this shape invites is an inhomogeneous
closest-vector bound — geometry of numbers — rather than an exponential-sum
or equidistribution estimate. That matters because a CVP bound is a function
of m, hence of rho, hence **not** translation-invariant: it lives in exactly
the class the route's companion admission-price lead leaves open. Until such
a bound is proved and filed, this entry is a reformulation, not progress on
the miss.

**Honest counterweight, recorded here so it is not rediscovered.** The naive
covering-radius argument is *vacuous* at (7, 5): the kernel's covering radius
is O(1) and the perturbation box has l-infinity radius 2 with support 3, so
separating the box from W = 203,490 cosets in dimension 46 is a tight regime,
not a soft one. A usable bound has to beat that, and no bound is claimed
here.

**The vacuity is a theorem at the corner's own modulus.** It is no
accident of (7, 5): the door's
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/relative_phase_wall|relative_phase_wall
page]] (reviewed whole under the refutation charge, refutation failed; no
claim tier) proves every phase-blind summary — covering radius, successive
minima, short-vector saturation, Fourier magnitudes, even the complete
kernel and dual lattices — coexists with both distance verdicts at the
full modulus Delta (and already at P = 44,835,377,399: at least
38,336,110,289 phases avoid while a phase hits, on identical lattice
data). A usable bound here must consume the inhomogeneous phase itself
— exactly this lead's bridge obligation, forced by that theorem.

**Ranking.** The corner door's
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/degree_two_carry_forms|degree-two
decision]] routes the whole surviving Delta-consumption of the
S-degree-<=2 carry-form class to exactly this instrument class: pivot
realizability of the linear closure form is a small-residue containment
— the least nonnegative residue of a Z-linear form must land in an
explicit sparse set — and a PROVED containment bound is the corner
residue demand's single named object. The corner instantiation differs
from this page's (7, 5) exemplar in one load-bearing way: it lives at
the full modulus Delta (the closure form's pivot congruence), not at a
fixed prime divisor, so the fixed-conductor fence does not reach it.
This lead is the front's top pose candidate for that demand; the
bridge obligation above is its posed sub-problem shape.

## Fences and sign

Twin-neutral: this is a finite-place identity, consumed only jointly with the
realized Archimedean window (L5); it spends no +1, and the 3x−1 twin remains
inhabited at pin 17 at every divisor of D_5 above 203,490, as the companion
admission-price lead records beside its rows (the L118 fence). Stated at
(7, 5) only; no all-j claim, no well-founded W (L167). No S-unit finiteness
on a moving quotient. No equidistribution — every figure above is an exact
count.
