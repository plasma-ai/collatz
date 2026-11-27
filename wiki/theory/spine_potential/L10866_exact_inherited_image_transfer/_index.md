---
name: theory/spine_potential/L10866_exact_inherited_image_transfer
desc: "Two source-bit lifts give an exact parity-image recurrence with the even permutation and guarded odd injection retained."
tags: []
sources: []
id: L10866
statement: |
  For the positive shortcut map extended to nonnegative integers and
  integers H,o>=0, let
  f_(H,o)(b) count a in [0,2^H) with o odd inputs in its first H steps
  and T^H(a)=b, with value zero when this set is empty.
  Then b ranges over 0<=b<3^o, the mass at o is
  binom(H,o), and the corresponding source z=2^H+a has T^H(z)=3^o+b.
  Starting with f_(0,0)(0)=1, each state (o,b) has exactly the two
  source-bit extensions (o+epsilon,T(b+t3^o)), t=0,1,
  epsilon=(b+t3^o) mod 2. Equivalently, for o>=1,
  f_(H+1,o)(b)=f_(H,o)(2b mod 3^o)
  +1_(b=2 mod 3)f_(H,o-1)(((2b-1)/3) mod 3^(o-1)).
  The o=0 boundary is given by the two-lift recurrence.
status: proved
tier: 0
lean: Collatz.L10866.claim
depends_on: []
created: 2026-10-29T04:27:30Z
updated: 2026-11-23T20:33:20Z
---

# theory/spine_potential/L10866_exact_inherited_image_transfer

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10866_exact_inherited_image_transfer/_proof|_proof]]: Author argument for L10866 at its stated scope.

***

**Standing.** Proved, author tier 0. The declaration named in the `lean:`
field, `Collatz.L10866.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the card stays author-recorded (tier 0).

The complete argument is in [_proof.md](_proof.md).

**Significance.** [[research/spine_potential/late_source_green/source_paid_returns/_index|The source-paid return sketch locates this result, its controls and its remaining gap]].

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/source_paid_returns/evidence/_index|the exact scope of the portable evidence]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_paid_returns/evidence/main.py
```

Finite diagnostics do not prove uniform suppliers or confer independent standing.

## Roadmap

The stated claim is resolved at author standing. The aggregate supplier in [[theory/spine_potential/L10872_fixed_source_return_power_bound/_index|L10872]] remains open.
