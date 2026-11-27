---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification
desc: "Exact nonzero-charge corrections, complementary ordinary-mode controls and the open unit-source existence step."
tags: []
sources: []
created: 2026-10-27T09:25:43Z
updated: 2026-10-27T12:05:14Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/binary_repairs|binary_repairs]]: Exact binary interfaces and inverse branches distinguish local repairs from global ordinary closure.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|evidence/]]: Exact source, correction, switch and finite-path checks, with complete minimum reductions and explicitly bounded larger censuses.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/exchanged_seam|exchanged_seam]]: Midpoint and returned-sum repairs fail; an exact exchanged valuation seam leaves a tested but open ordinary unit non-reversal statement.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/finite_correction|finite_correction]]: A complete finite correction procedure keeps both source modes, all carry boundaries and a nonzero quotient; unit-source nonemptiness remains open.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/formal_limits|formal_limits]]: Corrected switch lifts and precise failures of polynomial, size, modulus, norm and count transfers.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_sources|joint_sources]]: Complementary ordinary-mode controls, a finite crossing escape and the nonzero switch charge identify what a joint unit argument must retain.

***

The target is [[theory/g0_cycles/L7902_ordinary_unit_rectification_supplier/_index|L7902]]:
a primitive ordinary positive literal unit cycle of odd period 2t,
t odd, exponent total 2a and nonconstant absolute half-height
should supply an ordinary positive unit cycle represented by a
positive t-word of total a. This is one restricted reconstruction
step toward L526. Even half periods, constant height, the availability
of the even-even reduction, and odd-gcd or coprime coverage are
separate questions. No solution of any whole cycle-exclusion
statement is asserted.

## End-to-end argument

1. **Proved encoding.** For the one source word, form the
   [[theory/g0_cycles/L2100_coupled_height_decomposition/_index|coupled coordinates]]
   P,Q,S=P+Q,U=P-Q, positive t-word alpha, heights ell,r,H
   and conductors D=2^a-3^t, M=2^a+3^t.
   P and Q exchange after t; U is antiperiodic.
   The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/full_m_transfer|full-conductor analysis]]
   explains why ordinary S alone does not give an ordinary source.
2. **Proved exact consumer.** Put A_j=sum of alpha before j and
   c_j=3^(t-1-j)2^A_j. A closed integer q with minimum zero and
   v_i=alpha_i+q_(i+1)-q_i positive gives
   N(q)=sum c_j2^q_j=2^q_0 rho(v). Every positive t-word of total a
   arises. [[theory/g0_cycles/L7900_cyclic_unit_rectification_identity/_index|L7900]]
   proves the unique positive rational target, its exact signed
   correction to P, and its full ordinary-integrality criterion D|N(q).
3. **Proved finite partial construction; [GAP R] existence.** The
   [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/finite_correction|bounded correction procedure]]
   exhausts ordinary rows 1<=R_i<S_i, including their finite upper
   carry boundary. It checks the twisted correction seam, full
   D-integrality and a nonzero charge D(Q_0-R_0). It recovers the
   retained interior and boundary changed-forcing targets. Proving
   that an eligible unit source supplies any such row is open;
   neither this box nor the strip 0<=q<=H is known to contain every
   possible target. Unrestricted ordinary selection is equivalent
   to the restricted target, not a certified weaker keystone.
4. **Proved downstream conclusion.** An integral target is positive
   and odd, avoids 1, shares no source odd value and has primitive
   odd period dividing t and primitive shortcut period at most a.
   Both are strictly below the original source periods 2t and 2a.

For the source in the target statement, D>0 follows by unrolling
its positive recurrence. Since all its odd values are at least 3,
multiplying 2^e_i=3+1/x_i gives 2^(2a)<4^(2t), hence a<2t.
The downstream consumer therefore has its required inequalities.

An explicit change of forcing is available rationally. Solve
$$2^{\alpha_i}W_{i+1}
 =3W_i+1+2^{H_i}-2^{q_i+1},\qquad W_t=W_0.$$
Then R=(S-W)/2 has literal target forcing 2^q_i and conductor D.
This changes both the forcing and conductor, but ordinary R still
requires D|N(q). The periodic negative-multiplier trace
V_i=(-1)^i U_i retains conductor M and does not supply that divisibility.

## What the controls decide

The retained ordinary changed-forcing source words are

- forcing 59: (1,1,1,2,1,4), with (t,a,D,M)=(3,5,5,59);
- forcing 2741:
  (1,1,1,1,3,1,1,1,4,2,3,3,3,2,1,1,1,4), with
  (t,a,D,M)=(9,17,111389,150755).

Dividing their ordinary values by their forcing gives rational
unit cycles with ordinary S but nonordinary U. All 6 and 12870
positive half words, respectively, fail D|rho(v). The full legal
height strips have 7 and 2430 choices, including 4 and 21 boundary
choices, with no integral target. Because each forcing is coprime
to D, the same half cells are empty at its original forcing.
These are exact failures of transferring the relaxed source data;
they are not counterexamples to L7902.

The forcing-one specialization requires the missing ordinary
coordinate from the same source. Finite ordinary unit orbit
segments can match these rational unit rows to arbitrarily many
low bits and still fail closure. Positivity, local literal carries,
and a finite observed return congruence cannot replace the full
ordinary closed source.

## Repairs and their exact limits

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/binary_repairs|Binary and inverse repairs]] give the local
three-state unit interface, a failure of matching only the binary
carry, a known interior target requiring changes at donor agreement
bits, and the exact inverse options. The
[[theory/g0_cycles/L7901_compatible_one_cut_seam_obstruction/_index|compatible one-cut protocol is impossible]]
for a primitive source, even with cut resets. This class result
does not exclude simultaneous corrections or several interfaces.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/formal_limits|Formal, switch-point, modulus and count tests]]
record the polynomial seam restriction, the corrected switch-point
integer lift, an invalid size estimate, and the precise failure
of the proposed norm and count transfers. None is a prohibition
on all nonlinear rectification.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_sources|The complementary ordinary-mode controls]]
also refute dropping ordinary S while retaining all ordinary U.
The exact boundary identity is dN=DQ_0-3^t Phi_d, and
[[theory/g0_cycles/L7903_nonzero_boundary_switch_charge/_index|Phi_d cannot be zero for a legal primitive-source half target]].
Internal switches retain both endpoint terms. A successful
correction must select a nonzero charge divisible by the full D.

The live construction asks for a unit-specific exchange of finite
carry paths that makes the bounded feasible set nonempty, or a
repair of its positive-box restriction. Source-dependent scoring
does not establish nonemptiness: the feasibility test itself
still rewrites in S and alpha. Both ordinary modes from the same
source must enter the missing existence argument globally.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/exchanged_seam|exchanged-seam route]]
is a parallel tested question about ordinary finite unit paths.
Its exact binary-cylinder criterion and uniqueness bound are
proved; the non-reversal assertion is open. If proved, it would
exclude the source rather than construct the requested target.
Neither route is retired merely because its missing step would
imply the restricted supplier.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|exact evidence]] retains all words and
recomputes the displayed finite tests. General claims are
author-recorded proofs; the supplier remains open.
