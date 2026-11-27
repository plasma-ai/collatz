---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/verify/consumer_review/instructions
title: Reconstructing the focused Hardy examination
desc: Reading and hand-checking instructions for the retained derivations, adversarial
  witnesses and exact subject extracts.
tags: []
sources: []
created: '2026-10-26T20:26:18Z'
updated: 2026-10-26T20:35:38Z
---

# Reconstructing the focused Hardy examination

This package contains the focused examination of the frozen L4404 and L4405
extracts identified by original repository path and UTC date in
[report.md](report.md).

Keep these files together:

- [report.md](report.md): question, assumptions, independence facts, findings,
  dependency order, limits, and verdict.
- [derivations.md](derivations.md): the independent mathematical derivations
  of every supplied implication.
- [attacks.md](attacks.md): exact adversarial witnesses and signed/quinary
  controls, including the hypotheses that exclude each attempted
  counterexample.
- [subject/L4404_statement.md](../../assets/consumer_review/subject/L4404_statement.md) and
  [subject/L4404_proof.md](../../assets/consumer_review/subject/L4404_proof.md): unchanged supplied extracts.
- [subject/L4405_statement.md](../../assets/consumer_review/subject/L4405_statement.md) and
  [subject/L4405_proof.md](../../assets/consumer_review/subject/L4405_proof.md): unchanged supplied extracts.

The copies in evidence/assets/consumer_review/subject/ are the assessed inputs. Their omission markers are
part of the supplied extraction. Reconstruct the assessment from those
copies rather than substituting later versions at the original repository
paths.

No mathematical program was run and there is no executable keeper, cached
success output, or generated input to reproduce. No software dependency is
needed. To repeat the checks:

1. Expand the finite rectangle in derivations Section 1. Check the symbolic
   size-two matrix and its determinant.
2. Apply the finite-head/infinite-tail estimate, then polynomial
   factorization on the unit circle, to recover the fixed determinant
   separation in Section 2.
3. Perform the simultaneous column transformation of Section 3. Check the
   concrete matrices for 1+s^4 in attacks A; they expose a premature use
   of vanishing leading minors.
4. Follow the coefficient boundary and compactness constructions in
   Sections 4, 6, and 7. Check the finite coefficient sums and the simple
   dual-function formula for the logarithmic functional. Attacks B--E
   show failures of the relevant weakened hypotheses.
5. Compose the two affine branches to obtain (5.2), then use oddness and
   fixed-lag separation to exclude the polynomial recurrence. Attack F
   checks that arbitrary positive integer sequences cannot replace orbits.
6. Count the exact initial, interior, and terminal time rows in Section 8.
   Substitute the small cycle states in attacks G into the map and energy
   formula. Check the boundary-zero examples in attacks H.

These steps reconstruct the universal derivations and every exact witness.
The finite examples alone are not the proof. The package is portable:
the authored navigation links and required mathematical inputs are relative
to this directory. Links inside the unchanged extracts are inert and need
not be followed. No private path or revision is needed.
