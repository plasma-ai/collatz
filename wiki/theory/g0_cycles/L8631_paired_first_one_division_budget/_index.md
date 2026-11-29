---
name: theory/g0_cycles/L8631_paired_first_one_division_budget
desc: "A first-left-one division budget confines native paired carry, with an extension retaining the actual entrance height."
id: L8631
statement: |
  Let Y=2^e X-M0 be a positive ordinary odd pair with e>=7 and
  0<M0<2^e. Both native exponent words follow the automaton
  B--1-->O1--1-->O2, B/O1/O2--2-->T, T--2-->B, starting at any
  phases. Let j be the number of initial left twos before its first
  one. At an accepted paired cut t=j+r, r>=1, write B_t for the
  right division sum and Q_t=B_t-e-2j. If Q_t<=2, or more generally
  11e-5Q_t>80, all cuts through t have positive debt d and 0<M<4^d.
  If there is no left one, 0<M<2^d persists. For a general entrance
  e>=1, 0<M0<4^e, put z_j=M_j/2^d_j after its initial left twos and
  C=max(1,z_j). The sufficient condition is instead
  11e-5Q_t>80+16log2(C). One may use
  C<=1+(3/4)^j max(M0/2^e-1,0), or any larger power of two.
  Every first negative row of a positive crossing seed satisfies
  M0/2^e<2^(-a)<=1/2, where a is that row's left exponent.
  No all-time supply of the sufficient division budget is asserted.
status: proved
tier: 0
lean: Collatz.L8631.claim
depends_on: []
created: 2026-10-29T10:40:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/g0_cycles/L8631_paired_first_one_division_budget

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8631_paired_first_one_division_budget/_proof|_proof]]: A first-left-one division budget confines native paired carry, with an extension retaining the actual entrance height.

[[theory/g0_cycles/L8631_paired_first_one_division_budget/evidence/_index|evidence/]]: Exact arithmetic replay for L8631.

***

**Standing.** Author-recorded proof, tier 0, in [_proof.md](_proof.md). No independent verification, universal seeded bound or nontrivial-cycle exclusion is claimed.
The declaration named in the `lean:` field, `Collatz.L8631.claim`, exists
in the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier stays as recorded.

The proof derives the paired suffix bound directly from the four-state grammar; it imports no universal order or seed-confinement premise.

The [[research/g0_cycles/nonone_returns/seeded_resets/paid_windows|division-budget argument]] and
[[research/g0_cycles/nonone_returns/seeded_resets/residual_covers|residual-cover account]] explain the use and the
remaining source-conditioned gap. An ordinary open pair supplies no closed
source conductor. Primitive source minimality is not invoked by this claim.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8631_paired_first_one_division_budget/evidence/main.py
```

The [[research/g0_cycles/nonone_returns/seeded_resets/evidence/_index|shared evidence account]] states the complete
checked domains. The program reconstructs its certificates and witnesses;
saved output is not an input. The symbolic argument supplies the infinite
quantifiers, with any finite residue exhaustion explicitly identified.

## Roadmap

The stated result is complete at
author standing. The remaining residual branches and cumulative height price
are open in the [[research/g0_cycles/nonone_returns/seeded_resets/residual_covers|continuation argument]].
