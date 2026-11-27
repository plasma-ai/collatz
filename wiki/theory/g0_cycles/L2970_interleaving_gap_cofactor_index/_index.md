---
name: theory/g0_cycles/L2970_interleaving_gap_cofactor_index
desc: "Actual sorted parity order determines a rank-one gap kernel with every cofactor index retained and exact source forcing and height."
tags: []
sources: []
id: L2970
statement: >-
  Let p>=2 distinct ordinary integer labels form one primitive shortcut cycle with odd multiplier mu>=3 and nonzero odd forcing c, containing both parities. Sort them as z_0<...<z_(p-1), write epsilon_i=z_i mod 2, pi(i) for the actual successor rank, k=sum epsilon_i and D=2^p-mu^k. For each consecutive same-parity pair i<j form the gap row C_(i,j),l=2([l<pi(j)]-[l<pi(i)])-(1+(mu-1)epsilon_i)([l<j]-[l<i]). Then C has rank p-2. Its signed maximal cofactors J, divided by their full gcd delta and oriented positively, give a primitive integer kernel vector h. The actual gaps equal t*h for a positive integer t. With Z_i=sum_(l<i)h_l, any even anchor e and odd anchor o give beta=Z_e-2Z_pi(e), alpha=(2-mu)beta+2Z_pi(o)-mu Z_o, independently of the anchors. The minimum is t*beta, forcing is t*alpha, maximum is t*(beta+sum h), and delta*|alpha|=|D|. Thus positive unit forcing requires t=alpha=1. No impossibility of alpha=1,beta>1 is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:58:36Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L2970_interleaving_gap_cofactor_index

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2970_interleaving_gap_cofactor_index/_proof|_proof]]: Actual sorted parity order determines a rank-one gap kernel with every cofactor index retained and exact source forcing and height.

***

**Verification record.** This is a complete author-recorded argument,
tier 0, with finite author checks. No independent review, formal proof,
claim of priority or proof of L526 is asserted. The
[[research/g0_cycles/cyclic_lag_minors/closed_source_units/evidence/_index|portable exact evidence]]
reconstructs its stated controls. The general deductions use the written
proof; numerical experiments are not a universal premise.

**Conventions and scope.** The [complete proof](_proof.md) defines every
matrix and residue convention. All components, indices, forcing factors
and native multipliers are retained. Positivity and integrality are
separate hypotheses. Finite controls do not imply an all-cycle selector.

## How to verify

Read the complete proof and run, from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/closed_source_units/evidence/main.py
```

## Roadmap

The stated identities and bounds are complete at author standing. The
[[research/g0_cycles/cyclic_lag_minors/closed_source_units/_index|uniform ordinary-source certificate and height supplier]]
remains open; these results do not settle it.
