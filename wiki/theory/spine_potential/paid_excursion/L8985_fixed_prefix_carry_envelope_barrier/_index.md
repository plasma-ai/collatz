---
name: theory/spine_potential/paid_excursion/L8985_fixed_prefix_carry_envelope_barrier
desc: "Any fixed-prefix scalar carry envelope admits false crossings of the proposed source defect."
tags: []
sources: []
id: L8985
statement: |
  Fix a positive original m, a literal live prefix of length k with data
  P_k=3^o_k,Q_k=2^k,E_k,y_k=x_k+1 and Gamma_k=y_k/(P_k/Q_k).
  Fix rational Gamma_k<A<B and an integer ell>=0. For all sufficiently
  large u divisible by four there exist integers 0<=o<=u,y>0,E>0 with
  P=3^o,Q=2^u,Q*y=P*(m+1)+E, least source residue m, and
  A<y/(P/Q)<B. The defect (u+1)Q(m+1)-P is nonnegative, but becomes
  negative after four literal future odd steps from x=y-1. There are ell
  literal odd steps ending at x. With L=u-k-ell,b=o-o_k-ell,
  y_pre=2^ell*y/3^ell and C=2^L*y_pre-3^b*y_k, the full prefix
  composition E=3^ell*(3^b*E_k+Q_k*C) holds and
  2^L-2^b<=C<=3^b*(2^(L-b)-1). Thus retaining a fixed initial word,
  the exact source residue, a bounded scalar Gamma interval, fixed literal
  terminal odd steps and both extreme middle-carry bounds does not make
  the source-defect inequality invariant. Literal middle membership is
  not asserted for these constructed data.
status: proved
tier: 0
depends_on: [L8983]
created: 2026-10-28T02:25:59Z
updated: 2026-10-28T02:25:59Z
---

# theory/spine_potential/paid_excursion/L8985_fixed_prefix_carry_envelope_barrier

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L8985_fixed_prefix_carry_envelope_barrier/_proof|_proof]]: Proof of L8985.

***

The assertion concerns an explicitly enlarged state space. It is not a
native counterexample to [[theory/spine_potential/paid_excursion/L8989_linear_original_source_price/_index|the open linear source bound]].
[[theory/spine_potential/paid_excursion/L8983_literal_source_carry_calculus/_index|The literal decoder]] rejects the retained finite examples;
adaptive methods retaining increasing exact history are outside this barrier.


## Verification

Author-recorded proof; no independent verification tier is asserted. Read [the complete argument](_proof.md). Finite witnesses are replayed by [[research/spine_potential/paid_excursion/evidence/_index|the shared exact evidence]], whose scope is finite. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/evidence/main.py`.

## Roadmap

The stated proposition has no open proof obligation at author standing. [[research/spine_potential/paid_excursion/_index|The whole-target sketch]] keeps the missing original-source upper charge separate from these results.
