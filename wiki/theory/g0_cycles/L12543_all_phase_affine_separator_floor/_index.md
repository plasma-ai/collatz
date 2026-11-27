---
name: theory/g0_cycles/L12543_all_phase_affine_separator_floor
desc: "A primitive native source survives every dyadic height of four affine families over its complete shortcut period."
tags: []
sources: []
id: L12543
statement: |
  There exists a primitive positive odd integer 3x+c cycle with
  K=306, A=485, c=2^485-3^306, gcd(c,rho(e))=1, exactly 151
  exponents above one, and minimum greater than 6621c, such that,
  for its complete 485 shortcut states Y_i and every i<=j, each
  nonzero value among Y_i-Y_j, Y_i+Y_j-2c, 2Y_i-Y_j-c and
  2Y_j-Y_i-c has absolute odd part at least c. Among all 471420
  evaluations exactly 485 are zero and the minimum nonzero odd
  part is c. Consequently no seed c+2^h*abs(L) from these forms,
  at any integer height h making it an odd integer, has an exact
  exponent-two step with both endpoints above c and error less
  than 2c. For this same source, L=Y_378-Y_400 has valuation 11,
  n=abs(L)/2^11 satisfies c<n<3c and v2(n-c)=2, so
  d=(n-c)/4 gives a literal open path c+8d to c+6d with 0<d<c.
  The source word and repair integers are retained in
  wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/evidence/assets/joint_selector_adversary_witness.json.
  This is a fixed-family native obstruction, not an ordinary-source
  exclusion or an obstruction to every multi-row or higher-support path.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T11:15:00Z
updated: 2026-10-29T11:20:02Z
---

# theory/g0_cycles/L12543_all_phase_affine_separator_floor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12543_all_phase_affine_separator_floor/_proof|_proof]]: Exact all-phase enumeration and its uniform dyadic-height consequence, with a scalar repair of the same witness.

***

**Standing.** Author-recorded finite proof, tier 0. No independent review
or formal verification is asserted.

The [_proof.md](_proof.md) gives the exact witness reduction, the complete
finite form domain and the implication for every legal dyadic height.
The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/affine_obstructions|selection argument]]
places both the failure and its scalar repair at their restricted scopes.

**How to verify.** Run the complete evidence from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/evidence/main.py
```

## Roadmap

The displayed native example and repair are complete at author standing.
Joint ordinary word selection and broader coefficient or path families
remain open.
