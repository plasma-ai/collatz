---
name: theory/g0_cycles/L1137_quartet_forcing_barrier
desc: >-
  Literal forcing prevents every normalized one-step move of a positive
  quartet from decreasing its two-place norm when the original sum has
  sufficiently large valuations at two and three.
tags: []
sources: []
id: L1137
statement: >-
  Let R be a positive rational number with R>=4, a=v_2(R)>=3,
  b=v_3(R), and let E>=1 be an integer with 3^b>2^(E+1).
  For integers u,v>=0 with 1<=u+v<=4 and integers 1<=f_j<=E
  for 1<=j<=v, put B=u/3-sum_(j=1)^v 2^(-f_j).
  Then B is nonzero, R+B is positive, and
  H(R+B)>max(1,H(R)), where H(z)=|z||z|_2|z|_3.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T21:38:00Z
updated: 2026-10-24T21:44:37Z
---

# theory/g0_cycles/L1137_quartet_forcing_barrier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1137_quartet_forcing_barrier/_proof|_proof]]: Valuation bounds for four exact affine boundary terms and a necessary resonance condition for a more general small-norm repair.

***

**Standing.** Source-free author-recorded proof, tier 0. The
[argument](_proof.md) bounds the valuations of the exact forcing term
and uses the product norm of a nonzero element of $\mathbb Z[1/6]$.
It is an all-parameter statement, not an extrapolation from a finite test.
No independent review or Lean warrant is claimed.

For an accelerated rational cycle satisfying
$2^{e_i}x_{i+1}=3x_i+1$, normalize a forward move as
$(2^{e_i}/3)x_{i+1}=x_i+1/3$ and a backward move as
$(3/2^{e_{i-1}})x_{i-1}=x_i-2^{-e_{i-1}}$.
Moving any nonempty selection of four summands, each once forward or
backward, changes their sum by exactly the displayed $B$. The theorem
therefore rules out these local norm-decreasing repairs under its
hypotheses, even though all coefficients remain positive smooth units.

The result does not exclude any cycle. It can even destroy an existing
small-norm certificate. Longer normalized segments or unweighted changes
of phases fall outside its one-step hypotheses. A necessary valuation
resonance condition for more general additive changes is proved alongside
the theorem; it is not a sufficient selector.

[[theory/g0_cycles/L1138_quartet_local_minima/_index|The exact quartet examples]]
instantiate this barrier and also obstruct a bounded longer-segment
repair and strict one- or two-phase exchange. Those finite assertions
have their own executable evidence. No computation is needed for the
present short algebraic proof.

## Roadmap

The stated obstruction is complete at author standing. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/complementary_transfer/_index|whole-cycle residue-height route]]
still needs a uniform certificate supplier outside the failed local ranks.
