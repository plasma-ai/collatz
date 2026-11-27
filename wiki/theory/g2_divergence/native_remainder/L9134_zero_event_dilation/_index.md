---
name: theory/g2_divergence/native_remainder/L9134_zero_event_dilation
title: L9134 Zero-event dilation transports bounded-depth returns
desc: Bounded affine error between corresponding zero times transfers the full discounted-depth condition; an explicit product condition transfers divergence.
tags: []
sources: []
id: L9134
statement: |
  Let z_t=T^t(n)+1 and Z_t=T^t(m)+1 be two positive ordinary shortcut
  orbits. Let U_k,V_k, indexed from k=0, be their positions immediately
  before even T steps. Suppose c>0, d real, B>=0 and
  |V_k-c U_k-d|<=B for all k. Put depth(t)=v2(z_t),
  D(t)=max_{r>=0}(3 depth(t+r)-2r), and call t pd when
  D(t)=3 depth(t), with the same definitions for Z.
  If z has cofinal pd times of depth at most W, then Z has cofinal
  bounded-depth pd times. At every sufficiently late such source time p,
  a=ceil(c p+d-B) satisfies D_Z(a)<=3cW+6B+5c+2.
  If z diverges and c>=1, then Z diverges. For 0<c<1 this divergence
  conclusion holds if sup_k (3/2)^((c-1)U_k) mu_z(U_k)=infinity,
  where mu_z(t)=3^O_z(t)/2^t counts odd source steps before t.
status: proved
tier: 0
depends_on: [L9133]
created: 2026-10-28T04:18:10Z
updated: 2026-10-28T04:18:10Z
---

# L9134 Zero-event dilation transports bounded-depth returns

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9134_zero_event_dilation/_proof|_proof]]: A comparison of remaining odd runs controls every future depth; bounded discounted depth gives pd returns and record products give growth.

***

The constants belong to one pair of ordinary originals. Their clock phase
$V_k-U_k$ may be unbounded. The theorem is a conditional consumer; it does
not construct a smaller $m$ or bound its zero times from source data.

**Standing.** Author-recorded proof, tier 0, without independent review or
formal verification. The
[[theory/g2_divergence/native_remainder/L9134_zero_event_dilation/_proof|proof]]
uses [[theory/g2_divergence/native_remainder/L9133_ordinary_record_product/_index|L9133]]
only for growth. Its full-future depth estimate is proved separately.
The [[research/g2_native_remainder/evidence/_index|evidence]] tests the
rounding inequality off integer slopes and includes compressed clocks and
unbounded phase controls.

## Roadmap

The conditional implication is proved. The
[[research/g2_native_remainder/_index|remaining supplier]] must establish
its hypotheses for one smaller positive original. Bounded displacement of
odd-event times alone is insufficient, as the
[[research/g2_native_remainder/failures|opposite-horn word control]] shows.
