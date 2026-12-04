---
name: theory/g1_tower/L3710_depth_multiplier_criterion
desc: Rationality and bounded normalized Hardy multiplier energy of the depth series characterize bounded positive integer shortcut orbits.
tags: []
sources: []
id: L3710
statement: |
  Let a>=3 be odd, c in {-1,1}, and x_t the positive integer orbit
  of one n under T(x)=x/2 for even x and (a*x+c)/2 for odd x.
  Assume (a-2)*x_t+c>0 for every t. Put d_t=v2((a-2)*x_t+c),
  Psi_N(s,u)=sum_{t<N} s^t*u^d_t, and Psi=sum_{t>=0} s^t*u^d_t.
  With normalized circle measures, the following are equivalent:
  (i) the orbit is bounded; (ii) Psi belongs to Q(u)(s);
  (iii) for cofinal N there are finite polynomials h_N in s with
  Laurent-polynomial coefficients in u, time-constant coefficient
  identically one, and uniformly bounded complete energy
  ||h_N||_2^2+||h_N*Psi_N||_2^2; (iv) liminf as N tends to infinity
  of integral log(1+|Psi_N|^2) is finite. The only excluded positive
  zero-marking state is x=1 for (a,c)=(3,-1), which is already fixed.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T02:54:52Z
updated: 2026-12-04T02:10:50Z
---

# theory/g1_tower/L3710_depth_multiplier_criterion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3710_depth_multiplier_criterion/_proof|_proof]]: Filtered Hankel determinants give rationality; specialization gives periodic parity, and integer divisibility gives periodic states.

[[theory/g1_tower/L3710_depth_multiplier_criterion/source_scope|source_scope]]: A formal tending-depth countermodel, exact source-lift identities and the costs of hard and independent-bit source selectors.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) includes the
integer-Hardy quotient argument, its required logarithmic normalization,
and the passage from a periodic parity sequence to a periodic integer
state. No independent verification or formal proof is claimed. Without
parameters the integer-Hardy quotient lemma is Salem's theorem (1945), and
its closing recurrence step is Kronecker's Hankel-determinant criterion
for rationality; no novelty is claimed for either. Neither source has a
library card, the attribution has not been checked against the primary
texts, and no literature search has been made on whether the
parameterized form is new.

This supplies a consumer for the depth-series construction in
[[theory/g1_tower/L3711_mixed_interface_corrections/_index|L3711]].
It supplies no bound under the tending-depth hypothesis of
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]. The
[formal-tape and source tests](source_scope.md) explain why that missing
estimate must retain one ordinary integer source.

**How to verify.** Read the proof and source-scope argument. The exact
[[theory/g1_tower/L3711_mixed_interface_corrections/evidence/_index|finite replay]]
checks depth conventions, cyclic controls, and the formal tape's discounted
maxima. These checks do not establish an infinite uniform estimate.

## Roadmap

The equivalence is proved at author standing. The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/_index|mixed-block application]]
remains open at a uniform full-energy or logarithmic-mass bound on an
actual source satisfying the tending-depth condition.

- [ ] The attributions to Salem (1945) and to Kronecker's Hankel-determinant
  criterion are unchecked against the primary texts, and neither source has a
  library card, as Standing says. A source card for each, with the cited
  statement read on the print, would close this.
