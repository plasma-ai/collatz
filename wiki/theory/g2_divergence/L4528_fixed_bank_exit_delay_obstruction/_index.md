---
name: theory/g2_divergence/L4528_fixed_bank_exit_delay_obstruction
title: "An affordable fixed source bank can have arbitrarily late shallow exits"
desc: "Positive finite constructions combine a true shallow input pd cut, a long source-minimum history and three cheap outputs with no uniformly prompt full-depth exit."
tags: []
sources: []
id: L4528
statement: |
  Let T be the positive shortcut Collatz map, d(x)=v2(x+1),
  P_x(t)=3^(number of odd steps before t)/2^t,
  K_x(t)=(T^t(x)+1)/P_x(t), and
  D(x)=max_{h>=0}(3d(T^h(x))-2h).
  For every integer b>=5 put M=4+3b, O=4+2b,
  Y=2*3^O+1, and c=ceil(3*bit_length(Y)/2). Let n be
  the least positive integer realizing 1111(110)^b 0^c.
  Then n>6, T^s(n)>=n for 0<=s<=M, and
  d(T^4(n))=2, D(T^4(n))=6. For m_i=n-2i, i=1,2,3,
  the depths at clock four are respectively 2,1,0, and
  K_(m_i)(s)<=n+145/81<n+2 for every 0<=s<=M.
  Nevertheless D(T^s(m_i))>6 for every 4<=s<=M-3
  and every i. More generally, for fixed W>=0, if 3M-42>W,
  no member has D(T^s(m_i))<=W at any integer clock
  4<=s<M-floor(W/3). These are separate finite positive
  sources for each b, not one infinite counterexample.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T10:00:00Z
updated: 2026-12-09T08:08:24Z
---

# An affordable fixed source bank can have arbitrarily late shallow exits

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4528_fixed_bank_exit_delay_obstruction/_proof|_proof]]: A rational template yields finite positive sources whose three affordable outputs have arbitrarily distant full-depth exits.

[[theory/g2_divergence/L4528_fixed_bank_exit_delay_obstruction/evidence/_index|evidence/]]: Five reconstructed positive sources, full input and output envelopes, fifteen first exits, and two exact local height counterexamples.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
constructs one ordinary positive integer for each parameter and
certifies the complete input depth envelope. The
[[theory/g2_divergence/L4528_fixed_bank_exit_delay_obstruction/evidence/_index|exact evidence]]
recomputes five instances and the first actual shallow exits of
their three fixed source streams.

This refutes a uniform exit-delay bound from the displayed local
data, even with an arbitrarily long verified source-minimum
history. It does not refute a supplier conditioned on global
least-counterexample minimality, or an extraction argument that
allows arbitrarily late exits on the same selected source.
The construction deliberately permits later input descent.

## How to verify

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L4528_fixed_bank_exit_delay_obstruction/evidence/main.py
~~~

The evidence also retains two exact finite failures of a proposed
factor-two height bound. They do not meet global divergent-minimum
hypotheses.

## Roadmap

The stated local exit-delay obstruction is closed at author standing (tier 0; no independent review or Lean formalization). Designing a descent supplier conditioned on global least-counterexample minimality or allowing arbitrarily late exits remains open.
