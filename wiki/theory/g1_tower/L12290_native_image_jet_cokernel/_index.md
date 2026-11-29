---
name: theory/g1_tower/L12290_native_image_jet_cokernel
title: The complete native image as a contact-jet cokernel
desc: Adjacent degree caps at the same contact order determine the complete original-image cokernel; a literal integer example has index 75 beyond the original-value congruence.
tags: []
sources: []
id: L12290
statement: |
  Let F be an integral formal series, n>=3 and N>=n. Let U_m consist
  of integral tuples (Q_0,...,Q_4) with deg Q_0<=m-1 and
  deg Q_j<=m-2 for j=1,...,4. Put T_N(Q)=sum Q_j F^j mod z^N,
  K_(m,N)=ker(T_N on U_m), and E_n(Q)=(3^(n-1)Q_j(2/3))_(j=0)^4.
  With B=Z x (3Z)^4, the complete original image satisfies
  B/E_n(K_(n,N)) is isomorphic to
  T_N(U_n)/((3z-2)T_N(U_(n-1))). The rank of E_n(K_(n,N)) is
  5+rank T_N(U_(n-1))-rank T_N(U_n), and equals five exactly when
  T_N(U_(n-1)) has rank N. In that case, writing
  b_(m,N)=[Z^N:T_N(U_m)], its determinant in Z^5 is
  3^4*2^N*b_(n-1,N)/b_(n,N).
  The zero-image kernel is (3z-2)K_(n-1,N), at this same N.
  At n=8,N=14 the positive shortcut source x_0=109630790,
  C=x_0+1, has a complete original image of relative index 75 in
  {v in B: sum_j (-1)^j v_j C^j is divisible by 786432}.
  Thus even the exact original-value gcd and the four ternary factors
  need not specify the full image lattice. No coefficient-price or
  fixed-source eventual obstruction is asserted.
status: proved
tier: 0
lean: Collatz.L12290.claim
depends_on: []
created: 2026-10-29T12:15:00Z
updated: 2026-11-25T01:24:40Z
---

# The complete native image as a contact-jet cokernel

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12290_native_image_jet_cokernel/_proof|_proof]]: Exact quotient sequences at the same contact order give the native image, its rank and determinant, with a literal factor-75 counterexample to the single-congruence description.

[[theory/g1_tower/L12290_native_image_jet_cokernel/_quotient|_quotient]]: Real and integral prices of whole native image fibers, the quotient dual and the exact Euclidean correction formula.

[[theory/g1_tower/L12290_native_image_jet_cokernel/evidence/_index|evidence/]]: Re-runnable exact checks of full native images, same-order kernels, literal controls and selected integral representatives with complete old prefixes.

***

The [proof](_proof.md) identifies the full image and its exact zero-image
kernel. The [quotient metric](_quotient.md) separates real relaxation from
the integral correction within a complete original-image fiber.

**Standing.** Author-recorded proof and exact finite evidence, tier 0.
The [evidence](evidence/_index.md) recomputes the literal factor-75 witness,
small-order whole-image controls and selected complete-prefix representatives.
It certifies finite upper prices, not an asymptotic price or optimality of a
lattice basis. The declaration named in the `lean:` field,
`Collatz.L12290.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide):
it states every clause of the statement, the algebraic identities for an
arbitrary integral series and the literal factor-75 example, and proves
them without hypotheses. No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded.

The rank criterion complements
[[theory/g1_tower/L12285_native_contact_cofinal_image_rank/_index|L12285's cofinal rank-five result]];
neither supplies the price required by the
[[theory/g1_tower/L12288_native_dyadic_profile_content/_index|unchanged-source integer consumer]].
The integral correction is essential, as the
[[theory/g1_tower/L12286_native_whole_image_correction_gap/_index|whole-fiber lower bound]]
shows. The [selection argument](../../../research/spine_potential/g1_tower_kill_l527/native_image_fibers.md)
states the remaining joint choice of an image and its integral lift.

## Roadmap

The cokernel, kernel and finite witness are established at author standing.
An estimate of their indices is not an estimate of an integral section's
coefficient norm. Controlling a useful selected class on one complete literal
source remains open.
