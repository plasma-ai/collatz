---
name: theory/g2_divergence/L4725_persistent_carry_potential
title: Persistent normalized carries transport divergence and potential
desc: A positive ordinary coupling transfers the limiting potential without merging; bounded excess also transfers globally bounded odd-run depth.
tags: []
sources: []
id: L4725
statement: >-
  Let n,y be positive odd integers with y=2^s0*n+K0.
   Match their actual odd-step orbits x_j,y_j, starting at n,y, with
   total halving exponents L_j,E_j. Suppose for every j there are
   integers s_j>=0 and K_j satisfying y_j=2^s_j*x_j+K_j,
   s_j=s0+L_j-E_j and 0<=K_j<C*2^s_j for one finite C>0.
   If the original shortcut orbit diverges, so does the companion and
   Lambda(y)=2^s0*Lambda(n), with Lambda as in L4721.
   If also s_j<=S and every original odd-run depth is at most D,
   every companion odd-run depth is at most (S+1)D, and the companion
   has cofinal bounded-depth present-dominated times.
status: proved
tier: 0
depends_on: [L4706]
created: 2026-10-28T07:20:21Z
updated: 2026-10-28T08:29:00Z
---

# Persistent normalized carries transport divergence and potential

[[theory/g2_divergence/_index|..]]

***

**Standing.** Complete author-recorded argument and exact finite checks,
tier 0. No independent verification or solution of L528 is claimed.

## Proof of potential transport

Since y_j>=x_j and every intervening even state is at least the next
odd state, actual divergence of x implies actual divergence of y.
Both are ordinary positive integer orbits, so
[[theory/g2_divergence/L4706_drop_charged_occupancy/_index|L4706]]
supplies finite limiting potentials and P_j=3^j/2^L_j tending to
infinity. Put P'_j=3^j/2^E_j. The exact exponent relation gives

$$\frac{y_j}{P'_j}=2^{s_0}\left(
\frac{x_j}{P_j}+\frac{K_j}{2^{s_j}P_j}\right).$$

The second summand is bounded between zero and C/P_j and therefore
vanishes. This proves the stated identity. Bounded s is not required
for this part. If an actual positive source k reaches y with price
Q>2^s0, common-tail transport additionally gives
Lambda(k)=Lambda(y)/Q<Lambda(n).

## Bounded-depth transfer

Along a companion odd run, each exponent e=1 corresponds to an original
exponent a>=1 and changes s by a-1. Thus it cannot decrease s; every
original odd-run boundary a>=2 increases s at least once. If 0<=s<=S,
at most S such boundaries occur inside that companion run. It joins
at most S+1 original runs, each containing at most D odd states.
Its depth is at most (S+1)D.

For any globally bounded depth sequence d_t, the integer score
3d_t-2t tends to minus infinity. Beyond any chosen index it has an
attained maximum; a maximizing time is pd and has the same depth
bound. These times are cofinal. Hence bounded depth supplies H2.

## Controls and the exact remaining gap

The argument uses two actual ordinary positive sources and the
positive ternary occupancy theorem, not merely two formal tapes with
bounded clock displacement. The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/persistence|phase analysis]]
gives a formal bounded-clock pair with H2 only on one side; its
exact seed residues fail the strong small-carry guard in the tested
range. For K=2^s-1, depths obey d_y=d_x+s, and the record scores obey

$$3d_y-2E_j=3d_x-2L_j+5s_j-2s_0.$$

[[theory/g2_divergence/L4726_actual_carry_h2/_index|Subunit absorption and actual-carry depth transfer]]
prove general H2 transfer when s is bounded, without assuming bounded
original depths. With unbounded s, unbounded original halving exponents
force a merge; the remaining transfer case has bounded original
halving exponents and normalized carry at least one. The
signed cycle has zero normalized potential and does not meet the
positive divergent hypotheses. The covariance recurrence also exists
for 5x+1, but this proof does not supply its ternary occupancy input.

## Roadmap

The conditional transport and globally bounded-depth statement are
complete. To contradict a global minimum within divergent-H2 sources,
a construction must supply the useful tail and actual coupling. L4726
supplies H2 transfer under bounded excess, or a merge when the original
halving exponents are unbounded; the remaining unbounded-excess case
is open. A component minimum cannot compare an unrelated companion.
Neither normalization preserves the F language.

## Evidence

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/evidence/_index|portable source-phase driver]]
recomputes the declared finite checks and controls. Its owning page gives
the command and exact domains. These checks do not extend the scope of
the proof to an unproved infinite supplier.
