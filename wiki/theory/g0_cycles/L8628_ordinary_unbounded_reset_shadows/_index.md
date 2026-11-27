---
name: theory/g0_cycles/L8628_ordinary_unbounded_reset_shadows
desc: "Ordinary crossing seeds have arbitrarily long rational-shadow tails after the first pure reset run, while staying in a strict subcone."
id: L8628
statement: |
  For every integer N>=1 there is a positive integer m, m=4 mod8, with
  3^(16m)=6377/2025 modulo 2^(8+5N). Put e=24m+3 and
  L=(3*2^e-143)/17. The positive ordinary seed pair Xseed=1,
  Yseed=2^e+L, with initial phases (T,B), has native first row (2,2).
  At the resulting phases (B,T), the right input follows 16m+1 pure paired
  R2 rows and then 2222(122)^N. The left input is 1 and follows twos.
  Every state from its first negative row onward has positive debt and 0<M<2^d.
  Thus the post-pure tail length has no universal constant bound even in
  this initial C=2 class. This is an ordinary open-pair construction.
status: proved
tier: 0
depends_on: [L8626]
created: 2026-10-29T07:15:00Z
updated: 2026-10-29T07:31:06Z
---

# theory/g0_cycles/L8628_ordinary_unbounded_reset_shadows

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8628_ordinary_unbounded_reset_shadows/_proof|_proof]]: Ordinary crossing seeds have arbitrarily long rational-shadow tails after the first pure reset run, while staying in a strict subcone.

[[theory/g0_cycles/L8628_ordinary_unbounded_reset_shadows/evidence/_index|evidence/]]: Exact arithmetic replay for L8628.

***

**Standing.** Author-recorded proof, tier 0, in [_proof.md](_proof.md).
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
uv run --no-sync python -O wiki/theory/g0_cycles/L8628_ordinary_unbounded_reset_shadows/evidence/main.py
```

The shared [[research/g0_cycles/nonone_returns/seeded_resets/evidence/_index|evidence account]] states the exact
domains and dependencies. Finite replay checks the formulas and witnesses;
only the symbolic proof supplies all-parameter quantifiers. Typical runtime
is under a few minutes.

## Roadmap

The stated result is complete at author standing. The
[[research/g0_cycles/nonone_returns/seeded_resets/interfaces|remaining mixed reset interfaces]] and arbitrary
source-conditioned first exits remain open.
