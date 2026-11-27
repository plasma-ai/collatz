---
name: theory/g0_cycles/L2803_multiplier_power_returns
desc: "Multiplier-power means give integer outputs, exact decorated inverses and a finite weight bound for nonconstant bounded returns."
tags: []
sources: []
id: L2803
statement: |
  For distinct positive odd integers x,y, h>=1, q=3^h and an integer
  0<c<q, put s=(c*x+(q-c)*y)/q. Let T(z)=(3z+1)/2^v_2(3z+1)
  on positive rational 2-adic units. Then F=T^h(s) is a positive odd
  integer. If s has t transient phases followed by a nonconstant cycle
  of ell phases, all cycle phases are positive odd integers. If t+ell<=K,
  reducing c/3^h to c0/3^h0 gives h0<=v_3(x-y)+K-2. For any literal
  source arc y=(3^k*x+C_u)/2^a and transient from s to target phase Y
  with t steps, total B and carry C_v, the decorated inverse is
  s=(2^B*Y-C_v)/3^t and
  x=(q*2^a*s-(q-c)*C_u)/(c*2^a+(q-c)*3^k).
  These are source-generated inverse rows, not inverse admission on
  arbitrary decorations. No periodic return or rank decrease is asserted
  without checking those conditions on the resulting target.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-28T00:00:56Z
---

# theory/g0_cycles/L2803_multiplier_power_returns

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2803_multiplier_power_returns/_proof|_proof]]: Proof of integer clearing, complete cycle integrality, the inverse and the exact finite weight bound.

***

**Standing.** Author-recorded proof, tier 0. No independent verification or
Lean warrant is asserted. Read [_proof.md](_proof.md); the universal deductions
are separate from the finite control tests.

The [[research/g0_cycles/nonaffine_words/literal_returns/_index|literal-return
sketch]] uses this constructor with the original primitive rank fixed. The
[[research/g0_cycles/nonaffine_words/literal_returns/weighted_means|rational
control]] removes 186793 and changes primitive period 15 to 5. It does not
establish the missing ordinary selection theorem.

The [[theory/g0_cycles/L2805_weighted_inverse_range/_index|unrestricted
inverse-range theorem]] constructs weights and positive finite transients
for supplied ordinary targets. It uses this claim's integer clearing in its
cycle-range corollary and still does not supply a new target cycle.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/literal_returns/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/literal_returns/evidence/_index|evidence
contract]] identifies the exact inputs, controls and limitations.

## Roadmap

The stated constructor, inverse and finite bound are complete at author
standing. Uniform selection of a nontrivial smaller ordinary cycle remains
open on the linked research sketch.
