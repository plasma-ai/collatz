---
name: theory/spine_potential/paid_excursion/L8987_necessary_original_three_exponent
desc: "The original three-adic exponent needs at least log_2(3/2) growth in a polynomial source price."
tags: []
sources: []
id: L8987
statement: |
  Let kappa=log_2(3/2). For every real beta<kappa, theta>=0 and C>0,
  there is a positive integer m=20*3^k-1 and a multiple of four u before
  its first coefficient dip such that lambda_u/(u+1)^theta>C*(k+1)^beta.
  Thus a universal polynomial price on sources m+1=2^a*3^b*d, gcd(d,6)=1,
  cannot have exponent beta<kappa in b+1 even on the fixed slice (a,d)=(2,5).
  In particular no finite price depending only on a,d and a fixed polynomial
  clock can bound all such live excursions. The native-five construction
  with shift 3m+1 and slice (a,d)=(2,7) instead forces beta>=log_2(5/2).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:25:59Z
updated: 2026-10-28T04:56:08Z
---

# theory/spine_potential/paid_excursion/L8987_necessary_original_three_exponent

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L8987_necessary_original_three_exponent/_proof|_proof]]: Proof of L8987.

***

The test makes the original power of three a necessary part of the proposed
payment. It gives a necessary exponent below the refuted 2/3 choice in [[theory/spine_potential/paid_excursion/L8988_original_source_core_price/_index|L8988]],
which lies strictly between log_2(3/2) and one. The originals vary here;
this does not refute a fixed-source asymptotic estimate.


## Verification

Author-recorded proof; no independent verification tier is asserted. Read [the complete argument](_proof.md). Finite witnesses are replayed by [[research/spine_potential/paid_excursion/evidence/_index|the shared exact evidence]], whose scope is finite. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/evidence/main.py`.

## Roadmap

The stated proposition has no open proof obligation at author standing. [[research/spine_potential/paid_excursion/_index|The whole-target sketch]] keeps the missing original-source upper charge separate from these results.
