---
name: theory/g1_tower/L3586_deep_tiny_carry_control
desc: An explicit fully deep integer pd interval has tiny relative carry and a large signed weighted-resource loss.
tags: []
sources: []
id: L3586
statement: |
  Use the finite envelopes of L3600 with w_r=2^(1-r), s=8,
  kappa=1/100. Put f_k(M)=E_w(2^k M-1)-(k-s)_+,
  H_k(M)=max_(a>=0)(f_k(3^a M)-(kappa+2)a), and
  R_k(m,d)=max_(b>=d)(E_w(3^b m-1)-kappa*b)-H_k(m).
  The explicit CRT source in the proof is a positive integer with prefix
  1^32 0^160 1^128 0 1^128. Its anchors at times 0,192,321 are globally pd;
  every pd time through the middle exit at time 320 has depth at least 13.
  Writing A=2^160-1, B0=2^288 m-A, and B1=3^128 m for its first two
  exit banks, one has 0<A/B0<2^(-746), H_288(m)=0,
  E_w(3^256 m-1)=432, and R_288(m,128)>=10736/25.
  The normalized-carry ratio across that interval is 1+A/B0.
  Consequently R_k<=(s+2)+2^700*(Q_next/Q_previous-1) fails on this
  actual fully deep pd interval. No infinite H1 orbit is constructed.
status: proved
tier: 0
depends_on: [L3600]
created: 2026-10-26T22:40:00Z
updated: 2026-10-26T22:42:33Z
---

# theory/g1_tower/L3586_deep_tiny_carry_control

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3586_deep_tiny_carry_control/_proof|_proof]]: A two-sided CRT construction, exact terminating-tail pd certificate, and elementary high-price tail bound.

[[theory/g1_tower/L3586_deep_tiny_carry_control/evidence/_index|evidence/]]: Exact CRT witness, all future pd scores through termination, and a certified high-price maximum.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
has not been independently reviewed or formally verified. No conclusion
about the existence of an infinite H1 orbit is claimed.

**Dependency role.** [[theory/g1_tower/L3600_vanishing_rank_energy/_index|L3600
makes the low-price tail maximum finite and attained]], conditional on
its published arithmetic premise. The explicit low candidate and the
elementary certificate for the high maximum are exact finite calculations.

**How to verify.** Read the complete proof. Run the [[theory/g1_tower/L3586_deep_tiny_carry_control/evidence/_index|exact retained evidence]]
for the explicitly declared finite calculations. Its scope is separate
from any all-parameter argument.

## Roadmap

The witness refutes the displayed pointwise charge. An eventual
cofinal signed estimate on one infinite H1 orbit, with a fixed initial-bank
payment, remains open in the [[research/spine_potential/g1_tower_kill_l527/price_transport/phase_capacity/_index|whole-target argument]].
