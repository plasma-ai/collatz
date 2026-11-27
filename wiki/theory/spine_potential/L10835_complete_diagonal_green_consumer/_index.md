---
name: theory/spine_potential/L10835_complete_diagonal_green_consumer
desc: "Complete original diagonal Green finiteness alone implies no divergent orbit."
tags: []
sources: []
id: L10835
statement: |
  For shortcut T, let lambda_t(m)=3^o_t(m)/2^t,
  v(m)=2^v3(m+1)/(m+1)^(5/4), p=7/5 and sigma=7/20.
  Put ell(x)=max(1,floor(log_2 x)), R(x)=T^ell(x)(x), x_g=R^g(m),
  tau_0=0 and tau_(g+1)=tau_g+ell(x_g).
  If D=sum_(m>=1,g>=0) v(m)^p lambda_tau_g(m)^sigma is finite,
  every positive integer orbit is eventually periodic, so L529 holds.
  Under the same hypothesis there is a constant A, depending only on D
  and independent of m and t, such that
  T^t(m)<=A(m+1)^(8 log_2 3) for every positive integer m and t>=0.
  No diagonal finiteness or full merged Green norm is asserted.
status: proved
tier: 0
lean: Collatz.L10835.claim
depends_on: []
created: 2026-10-28T21:08:54Z
updated: 2026-11-23T16:45:28Z
---

# theory/spine_potential/L10835_complete_diagonal_green_consumer

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10835_complete_diagonal_green_consumer/_proof|_proof]]: Complete original diagonal energy controls every sampled coefficient and hence every distinct integer prefix.

***

**Standing.** Author-recorded, tier 0. The declaration named in the `lean:`
field, `Collatz.L10835.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, and no independent examination is asserted, so the
tier stays as recorded.

**Context.** [[theory/spine_potential/L8946_subcritical_maximum_consumer/_index|L8946's proof uses the same distinct-integer carry bound]]; the argument here proves that bound in full and consumes no statement of L8946. [[theory/spine_potential/L8976_complete_merger_renewal/_index|L8976 defines the diagonal J_p term used in the comparison with stronger norms]]; that comparison is not a premise.

The [complete argument](_proof.md) records the exact scope.

**Significance.** The [[research/spine_potential/late_source_green/diagonal_charge/_index|diagonal source-charge sketch]] states the conditional route to L529 and its remaining arithmetic gap.

**How to verify.** Read the argument and the [[research/spine_potential/late_source_green/diagonal_charge/evidence/_index|retained evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/diagonal_charge/evidence/main.py
```

Finite checks prove no uniform estimate and confer no independent tier.

## Roadmap

The stated result is closed at author scope. The linked research sketch keeps the full-source uniform charge open.
