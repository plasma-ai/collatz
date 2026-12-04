---
name: theory/models_computation/pair_trace/L6038_dense_word_geodesics
desc: "Variable blocks with at least two odd symbols between even symbols admit no shorter guarded low-count head; their exact discrepancy boundary retains higher incoming conductors."
tags: []
sources: []
id: L6038
statement: |
  For the shortcut positive 3x+1 map, let w be any finite prefix of a
  concatenation of blocks 1^d0 with d>=2, with length t and odd count O.
  For any initial coordinate n in Z_3, let x=F_w(n) be the affine endpoint.
  Every incoming word v of length M
  and odd count P<=O whose whole inverse path from x is in Z_3 has
  3^P/2^M <= 3^O/2^t. Equality holds only for v=w. For P>O, after
  O inverse odd operations its state is z=2^delta*n+h, delta>=0;
  delta=0 forces the original suffix and h=0, whereas delta>0 has
  odd 1<=h<=5*2^delta-3. A strict gain then requires the remaining
  incoming head at z to have clock greater than 2^delta. There are
  aperiodic exponentially expanding infinite words all of whose
  prefixes satisfy this low-count tightness, and at least
  2^floor(t/4) distinct length-t such prefixes. These are word
  statements, not positive-integer orbit or all-count tightness claims.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:59:44Z
---

# theory/models_computation/pair_trace/L6038_dense_word_geodesics

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6038_dense_word_geodesics/_proof|_proof]]: A discrepancy induction proves all-length low-count tightness, strict return exclusion and the exact higher-count boundary for variable dense words.

***

The [proof](_proof.md) uses a synchronized inverse discrepancy,
including every candidate zero gap. It covers every incoming length,
not a finite search radius. The higher-count conclusion is an exact
boundary reduction, not a restriction of the remaining conductor.

[[theory/models_computation/pair_trace/L6039_variable_dense_relaxed_tightness/_index|The common relaxed survivor set]]
uses this low-count theorem and a finite backward-closed certificate to
bound all higher-count gains in a separated-coordinate model.
[[theory/models_computation/pair_trace/L6040_dense_boundary_joins/_index|The actual boundary families]]
show that some higher-count gains do occur for positive integers.

The two word consequences refute eventual-periodicity and zero-entropy
forcing for the entire low-count-tight expanding language. They leave
open whether a fixed positive integer can sustain a tight infinite word.

## Verification

Author-recorded, tier 0. The induction and the uniqueness argument are
written in full. The finite certificate and direct guard tests consumed
by L6039 have [executable evidence](../L6039_variable_dense_relaxed_tightness/evidence/_index.md).
No independent verification or convergence conclusion is asserted.

## Roadmap

The live extension must account for consecutive even symbols or an odd
run of length one, while retaining the same original integer and clock.
The 39-symbol shorter-head example in the source-join argument falls
outside the dense hypothesis and is a required test of such an extension.
