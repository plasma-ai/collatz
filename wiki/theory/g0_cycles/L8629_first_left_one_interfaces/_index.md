---
name: theory/g0_cycles/L8629_first_left_one_interfaces
desc: "Only two valuation interfaces can survive the first critical boundary of the initial C=2 right-T reset family."
id: L8629
statement: |
  In the C=2, right-phase T initial crossing class of L8626, let the
  entry debt be e=24m+3, m>=1. If a positive ordinary left input first
  takes exponent one after j twos, write X=1+2^(2j+1)*v with positive
  odd v divisible by three, with j>=0 even at initial left phase B
  and odd at initial left phase T. Set s=7+v2(m). A paired path can
  survive beyond the right boundary reached after 16m+1 pure rows
  and its ensuing all-two segment only if either
  (I) s=1 mod4 and 2j+2>s, or (II) 2j+2=s.
  All other such paths stay in M<4^d until their forced grammar exit;
  the all-two left path stays in M<2^d. The ordinary critical-boundary
  formula is unconditional on later left survival, but the paired-path
  conclusion is conditional on both paths remaining in the grammar.
  No sufficiency or exclusion of interfaces (I) and (II) is asserted.
status: proved
tier: 0
depends_on: [L8626]
created: 2026-10-29T07:15:00Z
updated: 2026-10-29T07:31:06Z
---

# theory/g0_cycles/L8629_first_left_one_interfaces

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8629_first_left_one_interfaces/_proof|_proof]]: Only two valuation interfaces can survive the first critical boundary of the initial C=2 right-T reset family.

[[theory/g0_cycles/L8629_first_left_one_interfaces/evidence/_index|evidence/]]: Exact arithmetic replay for L8629.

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
uv run --no-sync python -O wiki/theory/g0_cycles/L8629_first_left_one_interfaces/evidence/main.py
```

The shared [[research/g0_cycles/nonone_returns/seeded_resets/evidence/_index|evidence account]] states the exact
domains and dependencies. Finite replay checks the formulas and witnesses;
only the symbolic proof supplies all-parameter quantifiers. Typical runtime
is under a few minutes.

## Roadmap

The stated result is complete at author standing. The
[[research/g0_cycles/nonone_returns/seeded_resets/interfaces|remaining mixed reset interfaces]] and arbitrary
source-conditioned first exits remain open.
