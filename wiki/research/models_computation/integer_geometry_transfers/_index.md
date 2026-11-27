---
name: research/models_computation/integer_geometry_transfers
title: "Integer transfer for parity folds and local polynomials"
desc: "Two complete conditional no-cycle sketches, with exact failures of their integer transfers and tested reopening conditions."
tags: []
sources: []
created: 2026-10-26T08:11:11Z
updated: 2026-10-27T10:17:11Z
---

# Integer transfer for parity folds and local polynomials

[[research/models_computation/_index|..]]

[[research/models_computation/integer_geometry_transfers/cycle_compression/_index|cycle_compression/]]: A complete strict-period descent sketch, exact integer boundary equations, terminal decoders, and tested failures of general selection.

[[research/models_computation/integer_geometry_transfers/evidence/_index|evidence/]]: Complete short-block exhaustion, control-cycle reconstructions, local interpolation tests, and finite conditional period consumers.

[[research/models_computation/integer_geometry_transfers/folding|folding]]: Successor-consistent block quotients, short-rule classification, and failures of integer and original-label transfer.

[[research/models_computation/integer_geometry_transfers/polynomial|polynomial]]: Exact congruence obstructions and conditional finite consumers for polynomial cycle-period bounds over the 3-adic integers.

***

The target is exclusion of every positive integer cycle of the shortcut map
T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n, except {1,2}.
Two source operations enable exact constructions but do not supply the
arithmetic transfer needed by a whole-cycle proof. The results and checks
here are author-recorded; the target remains open.

The [[research/models_computation/integer_geometry_transfers/folding|parity-fold sketch]]
constructs a successor-consistent quotient by a sliding Boolean rule. A
strictly smaller positive integer image cycle, together with recovery of
the original terminal labels, would contradict a least nontrivial period.
The positive-integer supplier fails for every nonidentity contiguous XOR
window, and globally integer-preserving rules of width at most four are
only ordinary iterates. Rational fibers above {1,2} expose the separate
original-label obligation. A cycle-restricted or wider nonlinear supplier
is not ruled out, but none is constructed here.

The [[research/models_computation/integer_geometry_transfers/polynomial|local-polynomial sketch]]
interpolates exact original labels, then would apply Pezda's published
period theorem and an exhaustive finite consumer. Full-cycle interpolation
over the 3-adic integers is equivalent to being the trivial cycle: every
hypothetical nontrivial integer cycle has a conflicting residue pair.
Removing even labels avoids that particular argument, but leaves an
unproved cycle-specific supplier, itself equivalent to the target with
the stated period theorem and finite consumer. The polynomial theorem
does not construct the required interpolant.

## Precise retained results

- [[theory/models_computation/L5120_short_block_integer_rigidity/_index|L5120]]
  classifies globally positive-integer-preserving block rules through width
  four by exact finite exhaustion.
- [[theory/models_computation/L5121_xor_fold_integer_obstruction/_index|L5121]]
  gives explicit integer inputs defeating every contiguous XOR window of
  width greater than one.
- [[theory/models_computation/L5122_cycle_polynomial_interpolation_barrier/_index|L5122]]
  proves the full-cycle interpolation equivalence by elementary residues
  and positivity, independently of any source period theorem.

Every serious mechanism is checked on the two positive 3x-1 cycles through
5 and 17, the two positive 5x+1 cycles through 13 and 17, and rational
realizations. The fold also has an incomplete finite positive chart that
fails at the next start. Each note names the failed hypothesis, the full
conditional consumer, repairs tested, and the exact reopening condition.

## Evidence and limits

From the repository root:

    uv run --no-sync python wiki/research/models_computation/integer_geometry_transfers/evidence/main.py

The [[research/models_computation/integer_geometry_transfers/evidence/_index|exact checker]]
reconstructs the controls and both finite consumers, using only retained
code and embedded rational inputs. It proves neither a period bound for an
arbitrary Collatz cycle nor an integer transfer from a 2-adic quotient.
No supported repair of either whole-target supplier is in hand.

The
[[research/models_computation/integer_geometry_transfers/cycle_compression/_index|cycle-specific arithmetic compression sketch]]
uses complete cyclic words, variable block lengths and full conductors
instead of requiring a global commuting rule. It retains exact deletion
criteria and terminal decoders, follows a successful rational gadget through
two failed scalable extensions, and leaves simultaneous integer selection
open. Its rational obstructions do not rule out arbitrary integer-only
operations.
