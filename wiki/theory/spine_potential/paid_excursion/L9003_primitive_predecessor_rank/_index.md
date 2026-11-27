---
name: theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank
desc: "Literal primitive predecessor chains give a well-founded rank and a coefficient record inequality."
tags: []
sources: []
id: L9003
statement: |
  For the positive shortcut-three map, T(n)=n/2 for even n and
  T(n)=(3n+1)/2 for odd n. A parity word W (letter 1 odd, 0 even) has
  coefficient lambda_W=3^(#ones(W))/2^|W|. W is literal at a positive
  integer n when it is the parity word of n,T(n),...,T^(|W|-1)(n);
  it then ends at T^|W|(n). Call a nonempty word W primitive when
  lambda_W>1 and every nonempty proper prefix V has lambda_V>lambda_W.
  An edge n->z means that some primitive W is literal at the positive
  integer n and ends at z. Let D(z) be the largest number of edges in
  a path of positive integers ending at z, including the empty path.
  Then every edge has n<z and 1<lambda_W<=3/2; D(z)<=z-1 and
  D(z)=max({0} union {D(n)+1:n->z}). For a positive integer m, let
  x_u=T^u(m), let o_u be the number of odd x_i with i<u, let
  lambda_u=3^o_u/2^u, and let sigma(m) be the first u>=1 with
  lambda_u<1 (infinite if there is none). Then
  lambda_u<=(3/2)^D(x_u) for every integer 0<=u<sigma(m).
status: proved
tier: 0
lean: Collatz.L9003.claim
depends_on: []
created: 2026-10-28T07:13:00Z
updated: 2026-11-23T16:45:28Z
---

# theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_proof|_proof]]: Proof of L9003.

***

This rank provides a triangular arithmetic recurrence rather than a
second unrestricted phase optimum. [[theory/spine_potential/paid_excursion/L9004_primitive_predecessor_cylinder_mass/_index|The primitive cylinder mass]]
controls its word sum; [[theory/spine_potential/paid_excursion/L9005_primitive_rank_height_price/_index|the integer-height price]] is the
separate open input needed to pay its endpoint. The rank is defined
on ordinary positive integers, not on rational prescribed branches or
on arbitrary 2-adic codes.

## Verification

Author-recorded proof with no claim dependencies; no independent
verification tier is asserted. Read [the argument](_proof.md). The
declaration named in the `lean:` field, `Collatz.L9003.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); no `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier stays as recorded (tier 0). The
[[research/spine_potential/paid_excursion/primitive_rank/evidence/_index|exact evidence]] checks the retained finite
objects, comparisons and native controls, not unproved infinite statements.
From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/primitive_rank/evidence/main.py`.
The optional `--quick` reduces only the rank and cylinder-cover ranges.

## Roadmap

The stated proposition has no open proof obligation at author standing. The [[research/spine_potential/paid_excursion/primitive_rank/_index|rank route]] retains its open integer-height supplier.
