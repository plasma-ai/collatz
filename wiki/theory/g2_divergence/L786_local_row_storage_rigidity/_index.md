---
name: theory/g2_divergence/L786_local_row_storage_rigidity
desc: |
  A bounded-below finite-pattern energy of two adjacent binary carry
  rows, with constant or affine column weights, is bounded if every
  high finite Collatz segment increases it by at most a uniform
  constant plus odd reciprocal mass. This is a storage restriction,
  not a bound on certified pd events or a divergence exclusion.
tags: []
sources: []
id: L786
statement: |
  For the shortcut map T, let E be a two-row finite-pattern energy
  as defined in the proof: fixed finite-radius observations of the
  bits and addition carries of x and T(x), their two parities and
  genuine bottom/top markers, summed with fixed coefficients
  a(P)+i*b(P) over columns 0<=i<=h(x)+r+3. Here h(x) is binary
  length, the carries in an even row are zero, and no history or
  globally computed labels are allowed. Suppose there are constants
  X>=1, D>=0, B>=0 and C>=0 such that E(x)>=-D for all integers
  x>=X, and, for every M>=1 and positive integer x whose orbit
  x_j=T^j(x) satisfies x_j>=X for 0<=j<=M,
  E(x_M)<=E(x)+B+C*sum_(0<=j<M, x_j odd) 1/x_j.
  Then E is uniformly bounded on all positive integers. The radius,
  coefficients and constants are fixed independently of x and M.
  No bound on pd events, and no statement about divergence-only
  or history-dependent energies, is asserted. [map: shortcut T]
status: proved
tier: 0
lean: Collatz.L786.claim
depends_on: []
created: 2026-10-21T00:45:00Z
updated: 2026-10-21T00:46:17Z
---

# theory/g2_divergence/L786_local_row_storage_rigidity

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L786_local_row_storage_rigidity/_proof|_proof]]: Synchronizing carry graphs, exact reciprocal-power and long-odd
families, and finite-top equalization prove boundedness of local
row energies satisfying a uniform reciprocal almost-decrease law.

[[theory/g2_divergence/L786_local_row_storage_rigidity/evidence/_index|evidence/]]: Exact finite checks of the synchronizing two-row carry graph,
its literal integer alignment, and the two orbit families in
L786. Averaging limits and arbitrary-radius rigidity remain
the written proof's obligations, not enumeration claims.

***

## Significance

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/carry_balance|finite-support
carry-balance sketch]] seeks nonnegative storage to pay completed
bounded-depth pd certificates from a finite initial reserve and the odd
reciprocal sum. Its zero-charge inequality already forces every energy
in the stated local class to be bounded. Increasing the fixed horizontal
radius does not create an extensive reserve in this class.

This conclusion does not refute the proposed balance: with bounded
storage it still asks for a direct reciprocal bound on completed
certificates. A reserve retaining the initial seed or the certificate
history, nonlocal top data, and an inequality assumed only on divergent
orbits are outside the claim.

## Proof

The [[theory/g2_divergence/L786_local_row_storage_rigidity/_proof|proof]]
defines the local class exactly. Two families of high positive integer
segments compare the costs of a long all-one block and of a free binary
block. Nonnegativity then makes the local weights coboundaries. Affine
weights first reduce to constant weights and a finite top-state term;
the actual top markers allow that term to be absorbed.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L786_local_row_storage_rigidity/evidence/main.py
```

The finite checks verify the two-row transducer, its synchronizing
states, and the exact orbit families. They do not establish the
averaging limits, the arbitrary-radius conclusion or the theorem by
enumeration; those are proved in the text.

## Current standing

Proved, tier 0: author-recorded by Plasma AI. The declaration named in
the `lean:` field, `Collatz.L786.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide); no `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained (no
report, grade or decision record naming its subject date, paths, scope
and verdict), so the tier stays as recorded. No outside theorem or other
claim is used as a premise.

## Roadmap

The scoped storage restriction is closed at author standing. The linked
carry-balance sketch still owes a nonidentity payment law for one fixed
positive integer orbit; this claim supplies no such law.
