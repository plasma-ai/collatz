---
name: theory/spine_potential/paid_excursion/L8983_literal_source_carry_calculus
desc: "Exact literal carry admission, one- and four-step source defects, and a nonbranching carry decoder."
tags: []
sources: []
id: L8983
statement: |
  For shortcut T(n)=(3n+1)/2 at odd n and n/2 at even n, a length-u literal
  parity word with o odd letters has shifted action Q(x+1)=P(m+1)+E,
  P=3^o, Q=2^u. Its unique source residue is r=(-E/P-1) mod Q.
  Writing D=(u+1)Q(r+1)-P, an appended letter epsilon with source lift
  r'=r+Q*delta has D'=A*D+((2-A)u+4-A)(r+1)Q+2(u+2)Q^2*delta,
  A=3^epsilon, and exact guard epsilon=(y-1+P*delta) mod 2,
  y=(P(r+1)+E)/Q. A four-letter block y'=(A*y+C)/16 with lift
  r'=r+Q*b has E'=A*E+Q*C and
  D'=A*D+(16(u+5)-A(u+1))*(r+1)*Q+16(u+5)Q^2*b.
  If b>0, the latter defect is positive. For u,o nonnegative with o<=u,
  literal carry membership is decided exactly by the following recursion:
  E=0 requires u=o; E>0 forces a=v2(E), a<=o, a<u, followed by
  (u,o,E) <- (u-a-1,o-a,(E/2^a-3^(o-a))/2), with negative E rejected.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:25:59Z
updated: 2026-10-28T02:25:59Z
---

# theory/spine_potential/paid_excursion/L8983_literal_source_carry_calculus

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L8983_literal_source_carry_calculus/_proof|_proof]]: Proof of L8983.

***

The defect identities preserve all original source bits and all even-letter
carry. Their sign is not an invariant proved here: [[theory/spine_potential/paid_excursion/L8989_linear_original_source_price/_index|L8989 asks for that additional bound]].
For a fixed positive original, r=m mod 2^u eventually equals m, so fresh
source bits cannot pay indefinitely. The decoder supplies literal membership,
not a coefficient estimate.


## Verification

Author-recorded proof; no independent verification tier is asserted. Read [the complete argument](_proof.md). Finite witnesses are replayed by [[research/spine_potential/paid_excursion/evidence/_index|the shared exact evidence]], whose scope is finite. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/evidence/main.py`.

## Roadmap

The stated proposition has no open proof obligation at author standing. [[research/spine_potential/paid_excursion/_index|The whole-target sketch]] keeps the missing original-source upper charge separate from these results.
