---
name: theory/g0_cycles/L2626_exact_row_zones
desc: Height-dependent joint cylinders force exact rows near the record; flat feasibility is literal integrality, while steep feasibility supplies a large ordinary prefix gain.
tags: []
sources: []
id: L2626
statement: |
  In the setting of L2623, put H=K/[3(1-rho)], B=ceil(log2 H)+2,
  t=B-1, and M_i=2^(F_i+1)*3^t, where F_i sums the next t exponents.
  Call a nonclosing row size-forced when 3*u_i*(H-1)<=M_i and
  call the closing row size-forced. Every size-forced row is literal
  in every ordered assignment at depths (t,t). This includes every
  nonclosing row with u_i<=4*H^(log2 3). If all rows are size-forced,
  feasibility is equivalent to integrality of the rational cycle,
  and the only feasible assignment is that cycle. Otherwise, at the
  first unforced row a, every feasible assignment supplies an ordinary
  positive odd start p_0<H whose literal trajectory follows the word
  through a+t rows and has u_a>4*H^(log2 3)>4*p_0^(log2 3).
  The maximal forced closing suffix similarly extends by t prescribed
  literal inverse rows.
status: proved
tier: 0
lean: Collatz.L2626.claim
depends_on: [L2623]
created: 2026-10-28T06:45:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/g0_cycles/L2626_exact_row_zones

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2626_exact_row_zones/_proof|_proof]]: An integer row defect inside one modulus must vanish; the resulting exact zones classify flat and steep assignments.

***

**Standing.** Author-recorded proof, tier 0. The declaration named in the
`lean:` field, `Collatz.L2626.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and no independent review is
claimed, so the tier stays as recorded. The [proof](_proof.md) states the
exact bounds and their implication directions.

**Dependency role.** [[theory/g0_cycles/L2623_ordered_transport_capacity/_index|L2623 supplies the transported intervals, shared CRT classes and overlap row bounds]]; the Lean proof uses its modules.

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/_index|record-zone sketch]]
separates the remaining flat integrality question from the steep excursion
question. This theorem supplies neither exclusion.

[[theory/g0_cycles/L10315_shifted_gain_record_bounds/_index|L10315 expresses the forcing ratio exactly as a shifted gain]]
and gives the sharper necessary ordinary-prefix bound
$u_{a+t}>6H^{2\log_2 3-1}$. Its record comparison retains the chosen
phase; a necklace may have both flat and steep admissible records.

## How to verify

Read the proof. From the repository root, the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/evidence/_index|finite evidence]]
recomputes 86 exact zone certificates and the literal controls:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/evidence/main.py
```

## Roadmap

The conditional classification is proved. Excluding flat integer cycles and
supplying a uniform ordinary excursion bound remain separate open inputs;
L2625 remains open on its stated rational domain.
