---
name: theory/spine_potential/paid_excursion/L9028_relaxed_unbounded_record_shadow
desc: "A fixed positive rational branch prescription has finite shifted carry and a strong census but unbounded shadow at future minima."
tags: []
sources: []
id: L9028
statement: |
  There is an explicit branch-prescribed sequence starting at27,
  using x->(3x+1)/2 and x->x/2 without enforcing native parity,
  whose states are positive and distinct, whose every nonempty
  coefficient prefix exceeds1, and for which lambda_u tends to infinity
  with log(lambda_u)/u tending to0. Its shifted carry
  Gamma_u=(x_u+1)/lambda_u tends to Gamma<29, its counting function
  is at most6 sqrt(X) for X>=27 and is zero below27, but
  theta_u=Gamma lambda_u-x_u is unbounded along future coefficient
  minima. Native parity first fails at input62, producing187/2;
  thereafter the reduced denominator doubles at every step.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:03:05Z
---

# theory/spine_potential/paid_excursion/L9028_relaxed_unbounded_record_shadow

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9028_relaxed_unbounded_record_shadow/_proof|_proof]]: Author proof of L9028 with its precise domain and controls.

[[theory/spine_potential/paid_excursion/L9028_relaxed_unbounded_record_shadow/evidence/_index|evidence/]]: Exact finite tests supporting L9028, with the infinite scope left to its proof.

***

This result is author-recorded. It establishes only its stated
conditional conclusion or countermodel, with no independent verification
and no proof of L529. Read [the full argument](_proof.md).



## Verification

From the repository root run
`uv run --no-sync python -O wiki/theory/spine_potential/paid_excursion/L9028_relaxed_unbounded_record_shadow/evidence/main.py`.
The [evidence scope](evidence/_index.md) distinguishes the finite tests
from the all-horizon argument.

## Roadmap

The stated proposition has an author proof. The
[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/_index|arithmetic continuation analysis retains the unresolved source price and ordinary tail]].
