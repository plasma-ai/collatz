---
name: theory/g2_divergence/L926_actual_bridge_core_escape
desc: |
  On a divergent positive orbit, a run bridge with polynomial primitive
  height relative to its minimum value has growing primitive odd-core
  cofactors. Bounded cofactors require height beyond every fixed power.
tags: []
sources: []
id: L926
statement: |
  Let T(x)=(3x+1)/2 for odd positive integers and T(x)=x/2 for even
  positive integers. There exist constants gamma in (0,1) and K>0,
  independent of the divergent positive orbit x_t=T^t(n), such that
  sum_{t:x_t>=M} 1/x_t <= K M^(-gamma) for every integer M>=1.
  Consider two maximal odd runs starting at a<b with depths d,d'>=1
  and b>=a+d+1. Put m=(x_a+1)/2^d, m'=(x_b+1)/2^d', and let the
  actual separator h have length L=b-a-d, weight J and affine carry c_h.
  Define Q=c_h+2^L-3^J, H=2^(L+d')m', D=3^(J+d)m, g=gcd(H,D),
  mathcal_H=H/g, chi=Q/H, and M=min_{a+d<=t<b} x_t.
  For odd positive q write R(q)=q/3^v3(q), and put
  B=R(m)R(m')/R(g)^2. Then B is a positive integer, Q=H-D>0,
  chi<=K M^(-gamma), and for every fixed epsilon>0 there is a
  c_epsilon>0 independent of the orbit and the run pair such that
  B>=c_epsilon M^gamma mathcal_H^(-epsilon).
  In particular, for every A>0 and 0<beta<gamma there is M_0(A,beta)
  such that a pair with M>=M_0 and mathcal_H<=M^A has B>=M^beta.
  On any sequence of these actual pairs with a tending to infinity
  and B bounded by one constant, mathcal_H>M^A eventually for EVERY
  fixed A>0. If H2_V holds and odd depths are unbounded, L882's
  guaranteed actual pairs have M tending to infinity and satisfy
  the same alternatives. No bounded-core return, upper height bound,
  mechanical inventory, bounded lift, or DEEP exclusion is asserted.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L882]
created: 2026-10-21T09:02:00Z
updated: 2026-12-05T07:02:38Z
---

# theory/g2_divergence/L926_actual_bridge_core_escape

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L926_actual_bridge_core_escape/_proof|_proof]]: Garcia--Tal's uniform spatial count gives a value-cutoff tail rate;
Evertse's two-term estimate retains the exact primitive cofactors.
Their comparison distinguishes the actual minimum from bridge height.

***

## Significance

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/_index|fixed-orbit
DEEP sketch]] needs a quantitative comparison between an actual bridge's
carry and its arithmetic height. Mere reciprocal summability has no
such rate. The stronger counting input behind FLOOR does give a power
rate in the **minimum actual value**, with constants independent of the
orbit. This claim keeps that variable distinct from primitive height.

The result constrains an actual inventory even when no mechanical event
family exists. It does not force the favorable side of its inequalities.
In particular, large primitive cofactors and very large bridge heights
remain possible. Neither alternative contradicts divergence.

**Dependency role.** [[theory/g2_divergence/L882_pd_separated_deep_bridge_growth/_index|L882
supplies the positive bridge identity and the cofinal run selection under
H2 and unbounded depths]], at tier 0. No conclusion about the global
orbit follows from the finite controls below.

## Proof and source boundary

The [[theory/g2_divergence/L926_actual_bridge_core_escape/_proof|proof]]
uses Garcia--Tal (1999), published display (6) on page 249, and
Evertse (1984), published Theorem 2, display (14) on page 228.
The source constants are qualitative; this claim computes no exponent,
constant or onset. Its power-rate assertion uses the counting theorem,
not merely the statement of L683. L683's author-tier-0 standing and
separate export qualification are not strengthened.

## Current standing

Proved, tier 0: author-recorded by Plasma AI. The argument inherits its
stated published source inputs. No independent review or formalization
is claimed.
[[../library/heppner_1978_bemerkung_hasse_syracuse_algorithmus/satz_1|Heppner's Satz 1, the theorem behind Garcia--Tal's Proposition 1]],
is read in print at claims-checked status, its proof not independently
verified. The original Schlickewei proof remains unread. The exact reading
and specialization limits are in the proof.

## How to verify

The infinite and uniform assertions rest on the written proof and its
source inputs. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/evidence/_index|research
evidence]] checks primitive normalization, actual products and splicing,
including whole-future pd controls. It does not compute the source
constants or certify existence of a divergent orbit.

## Roadmap

The claim's implications are complete at author standing. To exclude
DEEP through them, the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/core_recurrence|actual
core-return attempt]] still owes a common cofinal family with small
primitive cofactors and polynomial primitive height. No such supplier
is asserted here.
