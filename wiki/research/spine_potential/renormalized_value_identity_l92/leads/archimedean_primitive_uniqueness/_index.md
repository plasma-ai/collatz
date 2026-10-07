---
name: research/spine_potential/renormalized_value_identity_l92/leads/archimedean_primitive_uniqueness
desc: |
  Open lead: a cheap kill-lemma candidate extending the wall's
  pricing to the archimedean forward channel. The real place's
  forward coboundary primitive is
  y_inf = x_0 + (1/3) sum_j 2^{e_j}/3^j -- L92's renormalized
  value read at infinity -- and the series converges only on
  divergent orbits, though not on a banded-forever one, which would
  diverge with y_p -> infinity. The claimed lemma: y_inf is the
  unique bounded forward-determined affine-equivariant real
  coordinate on the convergence class, so every such instrument
  factors through (R_n, y_inf).
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-27T00:00:00Z
updated: 2026-10-07T21:12:35Z
---

# research/spine_potential/renormalized_value_identity_l92/leads/archimedean_primitive_uniqueness

[[research/spine_potential/renormalized_value_identity_l92/leads/_index|..]]

***

**Status: open.**

**The observation.** The forward coboundary equation of the affine
cocycle, solved at the real place, has as its candidate bounded
solution the limit of
[[theory/spine_potential/L92_renormalized_value_identity/_index|L92]]'s
renormalized value: y_inf = x_0 + (1/3) sum_j 2^{e_j}/3^j, the
p -> infinity limit of identity (i) in L92's notation (increments
(1/3) R_j^{-1}). Where the series converges, the orbit diverges: the
summands tend to 0, so R_j -> infinity and x_j = R_j y_j >= R_j x_0
-> infinity. The converse does not hold as a matter of course. L92's
own consequence is that an orbit level-W marginal forever (every R_j
in a fixed band) diverges at linear rate, while each summand stays at
least 6^{-W}/3, so y_p -> infinity and no primitive exists there. In
the density terms of
[[theory/wall/foundations/L31_divergent_boundary_conditions/_index|L31]]'s
divergence window [log2/log6, 1/2], the series converges when the odd
density stays above log2/log6 by a fixed margin and diverges when it
stays below that edge; on the edge itself, where the marginal regime
sits, it can go either way. So the primitive exists only on divergent
orbits, and its existence on all of them is not established: equating
the two would exclude the marginal regime, which L92 leaves as the open
target.
Every ingredient is corpus-held; the statement stands nowhere.

**The claimed kill-lemma.** A three-line twisted-eigenfunction
argument should show y_inf is the UNIQUE bounded forward-determined
affine-equivariant real coordinate on the convergence class, so every
instrument of that type factors through the pair (R_n, y_inf). That
would close the forward-determined-real-coordinate instrument family
the way
[[theory/wall/foundations/L66_no_affine_linearization/_index|L66]] closed the
abelian-algebraic family and
[[theory/wall/sign_datum/L154_signed_term_stress_test/_index|L154]] refuted
the signed additive term as the universally missing +1 input: any future
forward-defined Lyapunov or value-coordinate proposal on the convergence
class is rejected before compute, by citation.

**What this cites rather than duplicates.** The 3-adic forward
primitive is L66(3)'s slaved fiber -- the same coboundary equation
solved at the other completion (in the literature it is the Syracuse
random variable of
[[../library/tao_2019_almost_all_orbits/_index|Tao's almost-all theorem
(the Syracuse random variable, (1.22))]]). This lead is its archimedean
sibling: the third completion's primitive, with the convergence class
as its exact domain of existence.

**Upgrade condition.** Write out the twisted-eigenfunction argument;
machine-check the convergence domain against the window -- convergence
above the lower edge log2/log6 by a margin, divergence below it, and
the edge cases, banded words included -- calibrated on L31's certified
boundary data; and run L154's self-vacuity check explicitly (its
closure-integrality leg reproduces the window that produced it) -- does
pairing with (R_n, y_inf) merely reproduce the window that produced
it? -- filing the trap-check result either way.
