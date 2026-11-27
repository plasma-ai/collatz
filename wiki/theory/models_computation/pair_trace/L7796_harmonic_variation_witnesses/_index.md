---
name: theory/models_computation/pair_trace/L7796_harmonic_variation_witnesses
desc: "Exact finite witnesses refute harmonic monotonicity, two-time loss and base-envelope shortcuts while leaving small paid variation."
tags: []
sources: []
id: L7796
statement: |
  With f, M_{n,k}, Delta and J as in L7795, put
  ell_n=(J^n Delta)(2,3). Let D_{n,k,i} be the mean terminal f with
  position i forced odd minus that with i forced even, averaged over
  k uniformly chosen other forced odd positions and all remaining fair bits.
  Define tau_{n,k}=7^{-n}sum_{j=k+1}^n binom(n,j)6^{n-j} and
  V_n=sum_{k=0}^{n-1}tau_{n,k}(M_{n,k+1}-M_{n,k})_+.
  Then
  M_{27,6}-M_{27,5} >= 3872849508218893/61024956925870080 > 63/1000;
  2 log(4/3)-ell_24-ell_25 > 39/10000;
  M_{28,8}-M_{28,0} >= 4295950450511546153/54678361405579591680 > 0;
  D_{5,0,3} >= 243748036270189512920842841099/
  1267650600228229401496703205376 > 0.
  Positions start at zero, applied first.
  All A_{27,k} and A_{28,k} are strictly negative, and
  0<V_27<1/8 and 0<V_28<1/8.
status: proved
tier: 0
depends_on: [L7795]
created: 2026-10-28T10:00:00Z
updated: 2026-10-28T10:17:10Z
---

# theory/models_computation/pair_trace/L7796_harmonic_variation_witnesses

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7796_harmonic_variation_witnesses/_proof|_proof]]: Rational enclosure method and exhaustive finite domains for the harmonic counterexamples.

***

This finite conjunction is proved by exhaustive integer interval checks
with the [analytic enclosure justification](_proof.md).
It refutes the proposed universal inequalities $M_{n,k+1}\le M_{n,k}$,
$\ell_n+\ell_{n+1}\ge2\log(4/3)$, $M_{n,k}\le M_{n,0}$ and
$D_{n,k,i}\le0$. The projected coefficient signs themselves survive the
stated tests. Neither those signs at arbitrary depth nor L529 is settled.

## Verification

Author-recorded, tier 0; no independent audit is asserted.
Run the full
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/evidence/_index|evidence entry point]].
Its reduced mode omits the deep witnesses and cannot verify this entire claim.
The full mode reconstructs every terminal state, every interval and the
variation payment; it reads no success cache.

## Roadmap

The finite witnesses are closed. The
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/_index|repaired argument]]
pays positive increments after averaging, instead of requiring them to vanish.
