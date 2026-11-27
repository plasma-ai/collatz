---
name: research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets
desc: "Complete finite signed-support classes, ordered paths with paid losses, and the remaining H1-specific normalization problem."
tags: []
sources: []
created: 2026-10-26T20:40:00Z
updated: 2026-10-26T22:23:00Z
---

# research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets

[[research/spine_potential/g1_tower_kill_l527/resonance_transport/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets/evidence/_index|evidence/]]: Deterministic exact support enumeration, integer realization certificates, ordered-loss optimization, and bounded construction controls.

[[research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets/normalization|normalization]]: Quality-derived exhaustive coefficient and clock ranges, finite signed repairs, and the exact scope of the next width obstruction.

[[research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets/ordered_loss|ordered_loss]]: Complete same-orbit support graphs, exact accumulated-loss optima, a width-five repair, and the limits of grouping transported atoms.

[[research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets/toll_accounting|toll_accounting]]: The exact staircase and shallow-toll charges, the failure of a uniform rebased height bound, and repeated-block compression with every denominator paid.

***

The [[research/spine_potential/g1_tower_kill_l527/resonance_transport/_index|whole-target
sketch]] needs cofinal strong packets at one original positive integer.
These author-recorded results test its adaptive-normalization step.
The finite resource is
[[theory/g1_tower/L3532_envelope_signed_packets/_index|L3532]]:
at fixed M,r,lambda>1,kappa>0, nondegenerate packets of quality

```
Q=V-lambda*log2(P)-kappa*E>1
```

are finite, when all dyadic clocks are at most V and all ternary clocks
at most the charged envelope E. P includes the marked bank multiplier
and every correction coefficient. The correction supports and bank
ancestry are retained throughout; a width/product pair alone does not
describe what can cancel after transport.

## Exact transport and every raw charge

At M' let the bank coordinate be b*2^u0*3^e*M', the total valuation V,
and envelope E. Across 2^k M'=3^d M+T with T odd and signed, the raw
coordinates are

```
b*2^u0*3^(e+d)*M,
b*2^u0*3^e*T,
c_i*2^(u_i+k)*3^v_i.
```

Put q=min(u0,k+min_i u_i), with the minimum over corrections, and use
the convention that an empty minimum is infinity. Normalize the toll
coefficient by removing its factors 3. With
E_raw=max(E,e+d,e+v3(T)), division by 2^q gives

```
V_raw=V+k-q,
P_raw=P*|b|*out(T),
Q_raw-Q=k-q-lambda*log2(|b|*out(T))-kappa*(E_raw-E).    (1)
```

This uses the displayed envelope even if it is larger than the actual
largest correction clock. An additional reduction of that envelope is
a separate, explicitly priced operation. The repeated factor |b| is
charged. A bank shift may be consumed by the next primitive division.
Raw transport can introduce a zero subsum; it is then an identity
carrier, not a valid nondegenerate packet. A replacement must check all
its subsums again, including those containing the marked bank.

For selected pd stretches, d includes intervening odd steps and T is
the full stretch toll. Shallow bursts cannot be replaced by a unit toll.
The [[research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets/toll_accounting|toll
and block calculations]] retain the resulting charges explicitly.

## What the finite tests decide

The [[research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets/normalization|normalization
calculation]] derives finite exhaustive ranges from the quality
inequality. It gives a P=11 width-three repair for depths 3,3,2,2;
unique strict width-four repairs for two nonstationary four-reset
chains; and a precisely scoped width-four obstruction on the next ramp.
Primitive shifts and modular wrapping are also excluded in the
specified two-correction classes. They are not excluded for arbitrary
width or changed marked exponents.

The [[research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets/ordered_loss|ordered
path calculation]] uses complete support lists on one finite realized
orbit. The four-reset ramp has a zero-loss path even though separate
local maxima lose quality. The perturbed chain has exact minimum
accumulated negative quality (1/2)log2(42875/42592) in its stated
width-four class. Width five repairs the next ramp. These results
demonstrate both the value and the limits of joint choices.

[[theory/g1_tower/L3533_ramp_packet_merging_barrier/_index|L3533]] then
rules out every fixed-width policy confined to grouping the transported
atoms of the successful ramp repair. Its proof covers arbitrary groups
and all fixed admissible prices. Fresh signed identities lie outside it.

## Whole-target standing and the next test

The missing implication is still:

```
one actual integer H1 orbit
  -> cofinal nondegenerate strong packets at its original bank,
     with fixed width and a diverging clock,
     or a subcritical arithmetic loss when width grows.             (GAP)
```

Together with fixed-bank finiteness this would prove L527. Restricted
only to hypothetical H1 orbits it is equivalent to L527 by implication
and vacuity; no strictly weaker keystone is claimed. The arithmetic
alternative remains the actual-chain dimension-loss estimate in
[[research/spine_potential/g1_tower_kill_l527/resonance_transport/arithmetic_budget|the
arithmetic budget]].

Renewal by fresh signed identities using the actual toll recurrence
has first tests including the
P=595 and P=697 replacements and the width-five repair. They show
that replacing a whole correction support can succeed where grouping
or separately normalizing its old pieces fails. To carry this further,
one must find and bound the cost of such replacements under actual pd
selection, including long shallow stretches. The current finite
terminal-pole fixtures are tests, not a supply of terminal poles from H1.
A search on the next nonstationary continuation must allow new atoms
and retain full support identities; repeating the excluded merging
policy cannot answer that question. The
[[research/spine_potential/g1_tower_kill_l527/resonance_transport/ordered_packets/_index|ordered
width analysis]] proves that unrestricted layouts cannot have a
linear width price, repairs the bank term in transport, and isolates
the unresolved arithmetic estimate on actual chains. The finite
signed repairs do not yet give a mechanism that supplies that bound.

## Controls and integrality

For qx+sigma put y=(q-2)x+sigma. Actual resets have
2^(g+d') M'=q^d M+sigma*(2^g-1). The positive 3x-1 cycle through 5
has M=1,d=2,g=1 and toll -1. The positive 5x+1 cycle through 1 has
M=1,d=2,g=3 and toll 7; its states also satisfy y=1 modulo 3.
Writing F=q^d-2^(g+d), the constant-cycle compressed vector

```
F*q^(dr)*M + toll*q^(dr) - toll*2^((g+d)r)
```

has its first two coordinates sum to zero. It is rejected, as is the
corresponding 3x+1 cycle. No offset sign is discarded. The seed-seven
fixture remains Delta(s)=9(s-7)/4096 with admissible root s=7.

Each finite realization keeps exactly one positive integer through all
its suffix lists. The family parameter changes that integer. Neither
these changing realizers nor a rational limit is an infinite H1 orbit.

## Reproducible evidence

The [[research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets/evidence/_index|evidence]]
recomputes the exact searches, identities and graph optima from their
definitions. Counts and absence statements have only the explicit
classes and prices stated on the linked pages. No cached output or
chosen exponent truncation warrants a global normalization claim.
