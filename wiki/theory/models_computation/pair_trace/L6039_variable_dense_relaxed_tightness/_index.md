---
name: theory/models_computation/pair_trace/L6039_variable_dense_relaxed_tightness
desc: "One ternary set of conditional measure at least 3/16 is tight for every variable dense word and every incoming count; fixed ternary integers three and seven also work but fail forward integer parity."
tags: []
sources: []
id: L6039
statement: |
  Let D be all finite prefixes of concatenations of blocks 1^d0,
  d>=2, in the shortcut positive 3x+1 affine branches. There is a set
  E in Z_3 of Haar measure at least 3/16 such that for every u in E,
  every w in D and every fully ternary-guarded incoming word v at
  F_w(3u), A(v)<=A(w), with no bound on incoming count or length.
  The fixed initial ternary coordinates n=3 and n=7 also satisfy
  this all-word, all-head assertion. These coordinates are independent
  of the prescribed binary word: positive-integer realization is not
  asserted. For a positive real initial coordinate n, every infinite
  dense affine word, with length-t prefix w_t and A_t=A(w_t), has
  finite completion L=lim F_(w_t)(n)/A_t<=n+5 and shadow
  0<=L*A_t-F_(w_t)(n)<=10 at every t.
status: proved
tier: 0
depends_on: ['L6038']
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:59:44Z
---

# theory/models_computation/pair_trace/L6039_variable_dense_relaxed_tightness

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6039_variable_dense_relaxed_tightness/_proof|_proof]]: A backward-closed discrepancy certificate and a squared-clock flow prove a common all-word relaxed survivor set, with explicit finite-pool integer-coordinate examples.

[[theory/models_computation/pair_trace/L6039_variable_dense_relaxed_tightness/evidence/_index|evidence/]]: Exact predecessor closure, complete small-source pools and a separate direct full-guard screen support the variable dense relaxed theorem.

***

The [proof](_proof.md) takes the exact boundary from
[[theory/models_computation/pair_trace/L6038_dense_word_geodesics/_index|L6038]] as its algebraic premise. A 22-state
backward-closed certificate eliminates all small boundary discrepancies
except $h=1$. A squared-clock first-crossing flow then covers the same
countable boundary set for all words, all times and all incoming counts.

[[theory/models_computation/pair_trace/L6037_dense_relaxed_tightness/_index|The periodic relaxed bound]]
is a comparison: its sharper numerical bounds concern one prescribed
periodic word and include a positive-measure unit class. Here the word
can vary arbitrarily within the dense language; the positive-measure
claim is for the nonunit class, with a separate fixed unit example.

## Integrality and scope

At $n=3$, the formal prefix $1101$ ends at $13/2$. At $n=7$,
$111011$ ends at $61/2$. Full ternary guards, fixed positive initial
coordinates and bounded real shadow therefore leave a genuine forward
integer-parity requirement. The theorem is no counterexample to C,
and cannot refute a supplier using that requirement.

## Verification

Author-recorded, tier 0. The [evidence](evidence/_index.md) checks the
complete predecessor certificate, finite source pools and direct full
guards. The infinite flow and countable-union reductions are written
arguments, not inferred from those finite tests.

## Roadmap

The joint fixed-integer
source supplier remains open; before substantial reliance, the small
boundary certificate and common all-word union are suitable review targets.
