---
name: theory/g2_divergence/L12999_adaptive_source_exchange_blocks
title: "Adaptive source exchange with complete joint reset blocks"
desc: "Three finite schedules retain one source and initial payment, permit native auxiliary rescaling, and pay new-divisor acquisition and terminal transport."
tags: []
sources: []
id: L12999
statement: |
  For the shortcut-three source n=59718906902231428199135911 and initial
  primitive original (133734320049626216811,308396621495008988467), set
  q0=n+308396621495008988467/133734320049626216811,
  qA=q0*8388603/8388608 and qB=qA*1487503360/1487503359.
  There are the following three complete finite schedules, with first payment71.
  (a) Put z=qB*37/32805, r=513z, w=r*33554432/33480783.
  Acquire qA,qB,z,r,w at cuts71,104,109,143,144 and pay w at145.
  (b,c) For h=16 or48 put qC=qB*(3^h-1)/3^h and
  qD=qC*59090754911338496/59090754911164263. Acquire qA,qB,qC,qD
  at71,104,107,148 and pay qD at149.
  At every edge at cut t, with X=T^t(n), both local leadings are at most X^(3/2), both positive
  values are at most2X, their maximum is at least X/2, the complete price
  satisfies Jstar^16<=X^15 and4Jstar<X, and the outgoing row pays its
  next selected cut. Every nonnative ratio denominator divides the same
  incoming numerator core. Each outgoing numerator and affine coefficient
  lambda=2(1-q'/q) has nonnative prime support in the initial numerator core
  and actual pair differences observed by that cut. The auxiliary identity
  q'=q+lambda(q/2-q) holds and q/2 pays its current body; auxiliary
  acquisition is not asserted. Within each path all originals and unordered
  primitive triples are distinct. Path(a) has consumed cores1,311,5,1,7;
  paths(b,c) have1,311,1,287. The latter introduce41 before consuming7*41.
  Their net native changes from qB are(+37,-46) and(+37,-78), with real
  multipliers respectively below and above1, within3*10^(-8) of1.
  The composed direct z-to-w edge fails Jstar<X at143 and144;
  the composed direct qB-to-qD edges fail it at107 and148.
  The ordinary source first descends at149 and reaches1 at658.
status: proved
tier: 0
depends_on: ['L12988']
created: 2026-10-30T09:59:31Z
updated: 2026-10-30T10:02:50Z
---

# Adaptive source exchange with complete joint reset blocks

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L12999_adaptive_source_exchange_blocks/_proof|_proof]]: An exact original-row replay checks three finite schedules and distinguishes adaptive auxiliary support from fixed-return support.

[[theory/g2_divergence/L12999_adaptive_source_exchange_blocks/evidence/_index|evidence/]]: Primitive-row replays separate from discovery check three complete schedules, alongside regenerated finite comparisons of fixed and adaptive auxiliary conventions.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and
[exact replay](evidence/_index.md) establish only the displayed finite schedules.
No independent review or infinite-source forcing is claimed.

**Dependency roles.** [[theory/g2_divergence/L12988_paid_source_schedule_compactness/_index|L12988 defines the complete original-row price and source-cancellation convention used here]].
The initial fixture also occurs in [[theory/g2_divergence/L12992_paid_source_supported_exchange_paths/_index|L12992's finite source-supported paths]].

The incoming q and q/2 are a wider auxiliary convention than the fixed
observed-return basis of [[theory/g2_divergence/L12993_paid_affine_return_blocks/_index|L12993's affine return blocks]].
No fixed-basis absence assertion is corrected or refuted by these paths.
Divisor-one interior edges are permitted explicitly. Every acquired edge
still pays its whole primitive price and actual next-cut transport.

## How to verify

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L12999_adaptive_source_exchange_blocks/evidence/main.py
```

The default also regenerates the scoped finite comparisons used by the
[adaptive construction](../../../research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/adaptive_native_blocks.md).
The optional `--quick` replays all three full witnesses only.

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/adaptive_native_blocks|The joint-block construction]]
retains the open implication from full H2 and global leastness to
arbitrarily long complete schedules from one initial payment. These
finite paths repair local restrictions; they do not supply that implication.
