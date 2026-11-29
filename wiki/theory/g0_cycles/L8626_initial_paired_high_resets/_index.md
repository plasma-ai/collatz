---
name: theory/g0_cycles/L8626_initial_paired_high_resets
desc: "Eight parameter and phase classes contain every initial high-precision negative crossing at debt at least nine."
id: L8626
statement: |
  Let (d,L,p,q) be a native paired crossing seed, and let its first row produce
  (e,-M,pprime,qprime), with d>=9. Set h=(73,101,143,103) in phases (B,O1,O2,T)
  and Uprime=17M+h_pprime*2^e-h_qprime. If v2(Uprime)>=e, then
  M=(C*2^e+h_qprime)/17, with (qprime,C,pprime,e mod8) in exactly the following
  necessary list: (O1,1,{O1,O2},0), (O1,4,{O1,O2},6),
  (O1,2,{B,T},7), (O2,7,{O1,O2},4), (B,7,{O1,O2},7),
  (T,1,{O1,O2},4), (T,4,{O1,O2},2), (T,2,{B,T},3).
  No claim is made that the list classifies later internal resets.
status: proved
tier: 0
lean: Collatz.L8626.claim
depends_on: []
created: 2026-10-29T07:15:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/g0_cycles/L8626_initial_paired_high_resets

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8626_initial_paired_high_resets/_proof|_proof]]: Eight parameter and phase classes contain every initial high-precision negative crossing at debt at least nine.

[[theory/g0_cycles/L8626_initial_paired_high_resets/evidence/_index|evidence/]]: Exact arithmetic replay for L8626.

***

**Standing.** Author-recorded proof, tier 0, in [_proof.md](_proof.md).
The declaration named in the `lean:` field, `Collatz.L8626.claim`, exists
in the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier stays as recorded.
The scope is the stated native ordinary families or symbolic inverse stage.
No universal seeded bound or nontrivial-cycle exclusion is asserted.

Use the native odd map $F_a(x)=(3x+1)/2^a$, where
$a=v_2(3x+1)$, and the paired fragment phases
$B\xrightarrow{1}O_1\xrightarrow{1}O_2$,
$B,O_1,O_2\xrightarrow{2}T$, $T\xrightarrow{2}B$.
For an actual pair $Y=2^dX+L$, one simultaneous row has
$d'=d+a-b$ and $L'=(3L+1-2^d)/2^b$.
A crossing seed has $d\ge3$, positive odd $L$ and $3L+1<2^d$.
All paths below have strictly positive intervening debts. An ordinary
open pair is not a closed source, and does not supply either half-conductor.

The [[research/g0_cycles/nonone_returns/seeded_resets/_index|reset analysis]] explains the use in the open
[[theory/g0_cycles/L8625_seeded_debt_height_bound/_index|seeded cone bound]].

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8626_initial_paired_high_resets/evidence/main.py
```

The shared [[research/g0_cycles/nonone_returns/seeded_resets/evidence/_index|evidence account]] states the exact
domains and dependencies. Finite replay checks the formulas and witnesses;
only the symbolic proof supplies all-parameter quantifiers. Typical runtime
is under a few minutes.

## Roadmap

The stated result is complete at author standing. The
[[research/g0_cycles/nonone_returns/seeded_resets/interfaces|remaining mixed reset interfaces]] and arbitrary
source-conditioned first exits remain open.
