---
name: theory/g0_cycles/L12168_rational_reset_admission
desc: "Rational reset coefficients give an unbounded conditional binary supplier and thirty separate ordinary binary target languages."
tags: []
sources: []
id: L12168
statement: |
  Fix r>=1 and a cyclic order of J labels in {4,4+r}, with m>0
  labels different from four. Suppose positive integers Z_j congruent
  to 184 modulo251 satisfy
  2^(36+l_j)Z_(j+1)=3^(21+l_j)Z_j+16*3^l_j-81*2^l_j.
  Set t=25J+rm, a=40J+rm, D=2^a-3^t>0 and q=3^r-2^r.
  There is a positive rational periodic unit target of totals (t,a)
  with boundary z=(H_r Z+Y)/251, Y in {27781,29287},
  H_r=(1689149457835110*3^r-636724606664704*2^r)/(27q).
  Its reduced boundary denominator is q/gcd(q,4192927693906*Z).
  In particular gcd(D,q)=1 admits an ordinary nonfixed target.
  For each r=1,...,30 separately, the retained alternative reset
  words admit an ordinary nonfixed target for every such source
  when J is odd, without the gcd(D,q)=1 assumption.
  These are separate binary languages, not their union. The targets
  are box-free; arbitrary mixed label orders remain outside the claim.
status: proved
tier: 0
depends_on: [L11060, L11064]
created: 2026-10-29T11:35:00Z
updated: 2026-10-29T11:37:48Z
---

# theory/g0_cycles/L12168_rational_reset_admission

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12168_rational_reset_admission/_proof|_proof]]: Symbolic reset identities, whole-conductor denominator admission, and explicit finite prime-order certificates.

[[theory/g0_cycles/L12168_rational_reset_admission/controls|controls]]: A finite ordinary window and a prime-local rational closure retain a target pole; the thirty coefficients cannot be joined by formal clock redistribution.

[[theory/g0_cycles/L12168_rational_reset_admission/evidence/_index|evidence/]]: Standalone exact reset words, denominator and prime-order certificates, local pole controls and finite interface checks.

***

The [_proof.md](_proof.md) separates a rational word identity from the
ordinary admission of its periodic target. Rational coefficients can work
even when integer coefficients of the same merger family do not.

**Dependency roles.**
[[theory/g0_cycles/L11060_anticycle_conductor_resonance/_index|L11060 supplies the literal boundary recurrence and its least-source context]].
[[theory/g0_cycles/L11064_signed_inverse_macro_targets/_index|L11064 supplies the signed inverse coordinate and two-state merger mechanism]].
The word identities and admission argument are given directly here.

**Standing.** Author-recorded proof and exact finite certificates, tier 0.
No ordinary source is constructed. Only after a target is ordinary may
its primitive period at most t exclude a least source of primitive period
2t. This does not prove the complete changing-height implication.

**Area frame.**
[[research/g0_cycles/full_u_weighted_selection/actual_order_selection|The actual-order sketch retains the mixed-language and arbitrary-source gaps]].
[controls.md](controls.md) records the common-prime and coefficient-interface
limitations without extending them to general suppliers.

## How to verify

Read the proof and [evidence index](evidence/_index.md), then run:

    uv run --no-sync python -O wiki/theory/g0_cycles/L12168_rational_reset_admission/evidence/main.py

## Roadmap

The conditional supplier and thirty binary languages are closed at author
standing. An unpaid common prime in the unbounded family or incompatible
coefficients in a mixed order still require an ordinary-source argument
or a new target construction.
